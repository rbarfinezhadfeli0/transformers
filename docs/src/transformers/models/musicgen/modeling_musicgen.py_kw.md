# Keywords: modeling_musicgen.py

**File**: `src/transformers/models/musicgen/modeling_musicgen.py`
**Keywords extracted**: 384

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_musicgen.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ... Seq2SeqLMOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_musicgen.py_docs.md)

### `AutoConfig`

Occurrences: 4

Context: ...le, logging from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel from ....

[View in documentation](modeling_musicgen.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...mport AutoConfig from ..auto.modeling_auto import AutoModel from .configuration_musicgen import MusicgenConfi...

[View in documentation](modeling_musicgen.py_docs.md)

### `AutoModelForTextEncoding`

Occurrences: 2

Context: ...one:             from ..auto.modeling_auto import AutoModelForTextEncoding              text_encoder = AutoModelForTextEncod...

[View in documentation](modeling_musicgen.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, MusicgenForConditionalGeneration         >>> imp...

[View in documentation](modeling_musicgen.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 5

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Model...

[View in documentation](modeling_musicgen.py_docs.md)

### `BaseStreamer`

Occurrences: 5

Context: ...CHECKING:     from ...generation.streamers import BaseStreamer  logger = logging.get_logger(__name__)   @datacla...

[View in documentation](modeling_musicgen.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...r] = None,         attention_mask: Optional[torch.BoolTensor] = None,         input_values: Optional[torch.Flo...

[View in documentation](modeling_musicgen.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_musicgen.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rt math import random from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_musicgen.py_docs.md)

### `ClassifierFreeGuidanceLogitsProcessor`

Occurrences: 3

Context: ...coderDecoderCache from ...generation import (     ClassifierFreeGuidanceLogitsProcessor,     GenerationConfig,     GenerationMixin,     G...

[View in documentation](modeling_musicgen.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_musicgen.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ...th                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             streamer (`BaseStreame...

[View in documentation](modeling_musicgen.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import ( ...

[View in documentation](modeling_musicgen.py_docs.md)

### `EncodecModel`

Occurrences: 12

Context: ...edict audio codes,             such as with the [`EncodecModel`]. See [`EncodecModel.encode`] for details.      ...

[View in documentation](modeling_musicgen.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import (     ClassifierFreeGui...

[View in documentation](modeling_musicgen.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...           "Resizing the embedding layers via the EncoderDecoderModel directly is not supported. Please use the"       ...

[View in documentation](modeling_musicgen.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...om ...modeling_flash_attention_utils import (     FlashAttentionKwargs, ) from ...modeling_layers import GradientCheckpo...

[View in documentation](modeling_musicgen.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...tput):     r"""     encoder_outputs (`tuple[torch.FloatTensor]` of length 1, with tensor shape `(batch_size, se...

[View in documentation](modeling_musicgen.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 2

Context: ...needed to avoid deadlocking with                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             streame...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerateBeamDecoderOnlyOutput`

Occurrences: 2

Context: ...OnlyOutput`],                     - [`~generation.GenerateBeamDecoderOnlyOutput`]                  If the model is an encoder-dec...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 2

Context: ...oderOutput`],                     - [`~generation.GenerateBeamEncoderDecoderOutput`]         """         # 1. Handle `generation_con...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerateDecoderOnlyOutput`

Occurrences: 2

Context: ...] types are:                      - [`~generation.GenerateDecoderOnlyOutput`],                     - [`~generation.GenerateBe...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 2

Context: ...] types are:                      - [`~generation.GenerateEncoderDecoderOutput`],                     - [`~generation.GenerateBe...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerationConfig`

Occurrences: 9

Context: ... (     ClassifierFreeGuidanceLogitsProcessor,     GenerationConfig,     GenerationMixin,     GenerationMode,     Log...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...uidanceLogitsProcessor,     GenerationConfig,     GenerationMixin,     GenerationMode,     LogitsProcessorList,    ...

[View in documentation](modeling_musicgen.py_docs.md)

### `GenerationMode`

Occurrences: 5

Context: ...r,     GenerationConfig,     GenerationMixin,     GenerationMode,     LogitsProcessorList,     StoppingCriteriaLis...

[View in documentation](modeling_musicgen.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...ee the "                 "following discussion on GitHub: https://github.com/huggingface/transformers/issu...

[View in documentation](modeling_musicgen.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...AttentionKwargs, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_musicgen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_musicgen.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_musicgen.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...n_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = Music...

[View in documentation](modeling_musicgen.py_docs.md)

### `LogitsProcessorList`

Occurrences: 7

Context: ...fig,     GenerationMixin,     GenerationMode,     LogitsProcessorList,     StoppingCriteriaList, ) from ...modeling_att...

[View in documentation](modeling_musicgen.py_docs.md)

### `LongTensor`

Occurrences: 27

Context: ...he text encoder model.     attention_mask (`torch.LongTensor`)  of shape `(batch_size, sequence_length)`, *opt...

[View in documentation](modeling_musicgen.py_docs.md)

### `ModelOutput`

Occurrences: 12

Context: ...tions,     CausalLMOutputWithCrossAttentions,     ModelOutput,     Seq2SeqLMOutput, ) from ...modeling_utils im...

[View in documentation](modeling_musicgen.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...fig.vocab_size + 1         self.embed_tokens = nn.ModuleList(             [nn.Embedding(embed_dim, config.hidd...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicGen`

Occurrences: 9

Context: ...)   @auto_docstring(     custom_intro="""     The MusicGen decoder model with a language modelling head on t...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class MusicgenAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenConfig`

Occurrences: 7

Context: ...ort AutoModel from .configuration_musicgen import MusicgenConfig, MusicgenDecoderConfig   if is_torch_flex_attn_av...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenDecoder`

Occurrences: 2

Context: ...zeros_(module.weight[module.padding_idx])   class MusicgenDecoder(MusicgenPreTrainedModel):     """     Transformer...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenDecoderConfig`

Occurrences: 6

Context: ...om .configuration_musicgen import MusicgenConfig, MusicgenDecoderConfig   if is_torch_flex_attn_available():     from ......

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class MusicgenDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenForCausalLM`

Occurrences: 6

Context: ...a language modelling head on top.     """ ) class MusicgenForCausalLM(MusicgenPreTrainedModel, GenerationMixin):     ou...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenForConditionalGeneration`

Occurrences: 9

Context: ...dio encoder and Musicgen decoder,     """ ) class MusicgenForConditionalGeneration(MusicgenPreTrainedModel, GenerationMixin):     co...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenModel`

Occurrences: 3

Context: ...rn encoder_attention_mask   @auto_docstring class MusicgenModel(MusicgenPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenPreTrainedModel`

Occurrences: 6

Context: ...s)         return outputs   @auto_docstring class MusicgenPreTrainedModel(PreTrainedModel):     config: MusicgenDecoderConf...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenSinusoidalPositionalEmbedding`

Occurrences: 2

Context: ...d_token_id)      return shifted_input_ids   class MusicgenSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_musicgen.py_docs.md)

### `MusicgenUnconditionalInput`

Occurrences: 2

Context: ...gger(__name__)   @dataclass @auto_docstring class MusicgenUnconditionalInput(ModelOutput):     r"""     encoder_outputs (`tupl...

[View in documentation](modeling_musicgen.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..._embeddings(self, *args, **kwargs):         raise NotImplementedError(             "Resizing the embedding layers via t...

[View in documentation](modeling_musicgen.py_docs.md)

### `PreTrainedModel`

Occurrences: 10

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_musicgen.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Musicgen model."""  import copy import inspect im...

[View in documentation](modeling_musicgen.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 7

Context: ...     GenerationMode,     LogitsProcessorList,     StoppingCriteriaList, ) from ...modeling_attn_mask_utils import (     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...m dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, Union  import torch import torch....

[View in documentation](modeling_musicgen.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_torch_flex_attn_available, lo...

[View in documentation](modeling_musicgen.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_musicgen.py_docs.md)

### `ValueError`

Occurrences: 20

Context: ... if decoder_start_token_id is None:         raise ValueError("Make sure to set the decoder_start_token_id attr...

[View in documentation](modeling_musicgen.py_docs.md)

### `__init__`

Occurrences: 15

Context: ... positional embeddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int):   ...

[View in documentation](modeling_musicgen.py_docs.md)

### `_get_decoder_start_token_id`

Occurrences: 2

Context: ...nsure that.         decoder_start_token_id = self._get_decoder_start_token_id(decoder_start_token_id, bos_token_id)         if ...

[View in documentation](modeling_musicgen.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         std = self.config.initiali...

[View in documentation](modeling_musicgen.py_docs.md)

### `_maybe_initialize_input_ids_for_generation`

Occurrences: 1

Context: ...self.text_encoder._requires_grad = False      def _maybe_initialize_input_ids_for_generation(         self,         inputs: Optional[torch.Ten...

[View in documentation](modeling_musicgen.py_docs.md)

### `_prepare_audio_encoder_kwargs_for_generation`

Occurrences: 2

Context: ...dden_state)          return model_kwargs      def _prepare_audio_encoder_kwargs_for_generation(         self, input_values, model_kwargs, model_...

[View in documentation](modeling_musicgen.py_docs.md)

### `_prepare_decoder_input_ids_for_generation`

Occurrences: 2

Context: ...       "use_cache": use_cache,         }      def _prepare_decoder_input_ids_for_generation(         self,         batch_size: int,         m...

[View in documentation](modeling_musicgen.py_docs.md)

### `_prepare_text_encoder_kwargs_for_generation`

Occurrences: 2

Context: ...  return decoder_input_ids, model_kwargs      def _prepare_text_encoder_kwargs_for_generation(         self,         inputs_tensor: torch.Tenso...

[View in documentation](modeling_musicgen.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...ge(num_codebooks))          attention_mask = self._update_causal_mask(             attention_mask,             input_sh...

[View in documentation](modeling_musicgen.py_docs.md)

### `_update_cross_attn_mask`

Occurrences: 2

Context: ...,         )         encoder_attention_mask = self._update_cross_attn_mask(             encoder_hidden_states,             e...

[View in documentation](modeling_musicgen.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          self.self_at...

[View in documentation](modeling_musicgen.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_musicgen.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_musicgen.py_docs.md)

### `add_cross_attention`

Occurrences: 8

Context: ...coder_config.is_decoder is True or encoder_config.add_cross_attention is True:                     logger.info(        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_musicgen.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_musicgen.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_musicgen.py_docs.md)

### `apply_delay_pattern_mask`

Occurrences: 5

Context: ...y the delay pattern mask         input_ids = self.apply_delay_pattern_mask(input_ids, delay_pattern_mask)          if guidan...

[View in documentation](modeling_musicgen.py_docs.md)

### `arguments`

Occurrences: 11

Context: ...mplement the default logits processors built from arguments and                 generation config. If a logit...

[View in documentation](modeling_musicgen.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             is_decoder=True,             bias=Fa...

[View in documentation](modeling_musicgen.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_musicgen.py_docs.md)

### `attention_mask`

Occurrences: 68

Context: ... of the last layer of the text encoder model.     attention_mask (`torch.LongTensor`)  of shape `(batch_size, sequ...

[View in documentation](modeling_musicgen.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...m = nn.LayerNorm(config.hidden_size)         self.attn_implementation = config._attn_implementation          self.gradi...

[View in documentation](modeling_musicgen.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_musicgen.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_channels`

Occurrences: 6

Context: ...nel_codebooks = num_codebooks // 2 if self.config.audio_channels == 2 else num_codebooks         # we only apply t...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_codes`

Occurrences: 16

Context: ...**kwargs_audio_encoder,             )             audio_codes = audio_encoder_outputs.audio_codes             f...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_codes_left`

Occurrences: 4

Context: ...ft = encoder.encode(**encoder_kwargs)             audio_codes_left = audio_encoder_outputs_left.audio_codes         ...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_codes_right`

Occurrences: 2

Context: ...ht = encoder.encode(**encoder_kwargs)             audio_codes_right = audio_encoder_outputs_right.audio_codes        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder`

Occurrences: 36

Context: ...ncoder: Optional[PreTrainedModel] = None,         audio_encoder: Optional[PreTrainedModel] = None,         decode...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder_`

Occurrences: 6

Context: ... the audio encoder configuration, use the prefix *audio_encoder_* for each configuration                   paramet...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `audio_encoder_model` is not defined as an argument, an `audio_encoder...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder_outputs`

Occurrences: 5

Context: ...ne and decoder_inputs_embeds is None:             audio_encoder_outputs = self.audio_encoder(                 input_value...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder_outputs_left`

Occurrences: 3

Context: ..._input_name] = input_values[:, :1, :]             audio_encoder_outputs_left = encoder.encode(**encoder_kwargs)             au...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder_outputs_right`

Occurrences: 3

Context: ..._input_name] = input_values[:, 1:, :]             audio_encoder_outputs_right = encoder.encode(**encoder_kwargs)             au...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_encoder_pretrained_model_name_or_path`

Occurrences: 8

Context: ...model_name_or_path: Optional[str] = None,         audio_encoder_pretrained_model_name_or_path: Optional[str] = None,         decoder_pretrained...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_samples`

Occurrences: 1

Context: ...t_unconditional_inputs(num_samples=1)         >>> audio_samples = model.generate(**unconditional_inputs, max_new_...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_scales`

Occurrences: 18

Context: ...s = audio_encoder_outputs.audio_codes             audio_scales = audio_encoder_outputs.audio_scales             ...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_scales_left`

Occurrences: 3

Context: ...udio_encoder_outputs_left.audio_codes             audio_scales_left = audio_encoder_outputs_left.audio_scales        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_scales_right`

Occurrences: 3

Context: ...dio_encoder_outputs_right.audio_codes             audio_scales_right = audio_encoder_outputs_right.audio_scales       ...

[View in documentation](modeling_musicgen.py_docs.md)

### `audio_values`

Occurrences: 3

Context: ...         audio_scales=audio_scales,             ).audio_values         else:             codec_outputs_left = se...

[View in documentation](modeling_musicgen.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_torch_flex_attn_available, logging from ..aut...

[View in documentation](modeling_musicgen.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...inedModel):     config: MusicgenDecoderConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_musicgen.py_docs.md)

### `batch_size`

Occurrences: 46

Context: ...ch.FloatTensor]` of length 1, with tensor shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_musicgen.py_docs.md)

### `bos_token_id`

Occurrences: 21

Context: ...ght(labels, self.config.pad_token_id, self.config.bos_token_id)          outputs = self.model(             input...

[View in documentation](modeling_musicgen.py_docs.md)

### `build_delay_pattern_mask`

Occurrences: 5

Context: ...             input_ids, delay_pattern_mask = self.build_delay_pattern_mask(                 input_ids,                 pad_t...

[View in documentation](modeling_musicgen.py_docs.md)

### `cache`

Occurrences: 6

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_musicgen.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_musicgen.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_musicgen.py_docs.md)

### `channel_codebooks`

Occurrences: 6

Context: ... device=input_ids.device) * -1         )          channel_codebooks = num_codebooks // 2 if self.config.audio_channel...

[View in documentation](modeling_musicgen.py_docs.md)

### `chunk_length`

Occurrences: 2

Context: ...ng is "                     "disabled by setting `chunk_length=None` in the audio encoder."                 )   ...

[View in documentation](modeling_musicgen.py_docs.md)

### `codebook_labels`

Occurrences: 2

Context: ...uous().view(-1, logits.shape[-1])                 codebook_labels = labels[..., codebook].contiguous().view(-1)    ...

[View in documentation](modeling_musicgen.py_docs.md)

### `codebook_logits`

Occurrences: 2

Context: ...range(self.config.num_codebooks):                 codebook_logits = logits[:, codebook].contiguous().view(-1, logit...

[View in documentation](modeling_musicgen.py_docs.md)

### `codec_outputs_left`

Occurrences: 2

Context: ...         ).audio_values         else:             codec_outputs_left = self.audio_encoder.decode(output_ids[:, :, ::2,...

[View in documentation](modeling_musicgen.py_docs.md)

### `codec_outputs_right`

Occurrences: 2

Context: ...ft = codec_outputs_left.audio_values              codec_outputs_right = self.audio_encoder.decode(output_ids[:, :, 1::2...

[View in documentation](modeling_musicgen.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...opy import inspect import math import random from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_musicgen.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... else:             if not isinstance(config, self.config_class):                 raise ValueError(f"Config: {con...

[View in documentation](modeling_musicgen.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...is_torch_flex_attn_available, logging from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto impor...

[View in documentation](modeling_musicgen.py_docs.md)

### `configuration_musicgen`

Occurrences: 1

Context: ... from ..auto.modeling_auto import AutoModel from .configuration_musicgen import MusicgenConfig, MusicgenDecoderConfig   if...

[View in documentation](modeling_musicgen.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_musicgen.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_musicgen.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 7

Context: ... {self.config_class}")          if config.decoder.cross_attention_hidden_size is not None:             if config.decoder.cross_...

[View in documentation](modeling_musicgen.py_docs.md)

### `cross_attentions`

Occurrences: 8

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_musicgen.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...kwargs.         irrelevant_prefix = ["decoder_", "cross_attn", "use_cache"]         encoder_kwargs = {        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_musicgen.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_musicgen.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_musicgen.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The MusicGen decoder model with a languag...

[View in documentation](modeling_musicgen.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...ons = config.max_position_embeddings         self.d_model = config.hidden_size         self.num_codebooks =...

[View in documentation](modeling_musicgen.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](modeling_musicgen.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... random from collections.abc import Callable from dataclasses import dataclass from typing import TYPE_CHECKING...

[View in documentation](modeling_musicgen.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_musicgen.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_musicgen.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_attention_mask`

Occurrences: 18

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_config`

Occurrences: 11

Context: ...f "config" not in kwargs_decoder:                 decoder_config, kwargs_decoder = AutoConfig.from_pretrained(    ...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_delay_pattern_mask`

Occurrences: 8

Context: ...cache=None,         encoder_outputs=None,         decoder_delay_pattern_mask=None,         guidance_scale=None,         cache_...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_input_ids`

Occurrences: 51

Context: ...        raise ValueError("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_input_ids_start`

Occurrences: 3

Context: ...is None:             device = self.device         decoder_input_ids_start = (             torch.ones((batch_size * self.dec...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `decoder_model` is not defined as an argument, a `decoder_pretra...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_outputs`

Occurrences: 15

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=input_ids, ...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_pad_token_mask`

Occurrences: 5

Context: ...ethod     def apply_delay_pattern_mask(input_ids, decoder_pad_token_mask):         """Apply a delay pattern mask to the de...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_pretrained_model_name_or_path`

Occurrences: 12

Context: ...model_name_or_path: Optional[str] = None,         decoder_pretrained_model_name_or_path: Optional[str] = None,         *model_args,      ...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_signature`

Occurrences: 2

Context: ...model without and LM Head"             )          decoder_signature = set(inspect.signature(self.decoder.forward).par...

[View in documentation](modeling_musicgen.py_docs.md)

### `decoder_start_token_id`

Occurrences: 22

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_musicgen.py_docs.md)

### `delay_pattern`

Occurrences: 6

Context: ...e upper triangular part (the EOS padding)         delay_pattern = torch.triu(             torch.ones((channel_cod...

[View in documentation](modeling_musicgen.py_docs.md)

### `delay_pattern_mask`

Occurrences: 8

Context: ..._key_values=None,         use_cache=True,         delay_pattern_mask=None,         guidance_scale=None,         **kwar...

[View in documentation](modeling_musicgen.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ... generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of generation st...

[View in documentation](modeling_musicgen.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...all_hidden_states += (hidden_states,)             dropout_probability = random.uniform(0, 1)             if self.traini...

[View in documentation](modeling_musicgen.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_musicgen.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ...num_embeddings: int, embedding_dim: int):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_musicgen.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_musicgen.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...ge(config.num_codebooks)]         )          self.embed_positions = MusicgenSinusoidalPositionalEmbedding(         ...

[View in documentation](modeling_musicgen.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ...num_codebooks = config.num_codebooks         self.embed_scale = math.sqrt(config.hidden_size) if config.scale_e...

[View in documentation](modeling_musicgen.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...   embed_dim = config.vocab_size + 1         self.embed_tokens = nn.ModuleList(             [nn.Embedding(embed_...

[View in documentation](modeling_musicgen.py_docs.md)

### `embedding_dim`

Occurrences: 10

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int):         super().__init__()         self.em...

[View in documentation](modeling_musicgen.py_docs.md)

### `enc_to_dec_proj`

Occurrences: 2

Context: ...n_hidden_size is None         ):             self.enc_to_dec_proj = nn.Linear(self.text_encoder.config.hidden_size,...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_accepts_wildcard`

Occurrences: 4

Context: ...ct.signature(encoder.forward).parameters)         encoder_accepts_wildcard = "kwargs" in encoder_signature or "model_kwargs"...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_attention_mask`

Occurrences: 34

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )      def pr...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = MusicgenAttention(             self.embed_dim, ...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_config`

Occurrences: 12

Context: ...nfig" not in kwargs_text_encoder:                 encoder_config, kwargs_text_encoder = AutoConfig.from_pretrained...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...put_modalities = "audio"     base_model_prefix = "encoder_decoder"     main_input_name = "input_ids"     supports_g...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_hidden_states`

Occurrences: 33

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_input_ids`

Occurrences: 2

Context: ...nput_ids_seq_length=input_ids_length,             encoder_input_ids=input_ids,             prefix_allowed_tokens_fn=N...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_kwargs`

Occurrences: 18

Context: ...= ["decoder_", "cross_attn", "use_cache"]         encoder_kwargs = {             argument: value             for a...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_outputs`

Occurrences: 31

Context: ...cgenUnconditionalInput(ModelOutput):     r"""     encoder_outputs (`tuple[torch.FloatTensor]` of length 1, with ten...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_sequence_length`

Occurrences: 6

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):             Sequence...

[View in documentation](modeling_musicgen.py_docs.md)

### `encoder_signature`

Occurrences: 8

Context: ...(p) for p in irrelevant_prefix)         }         encoder_signature = set(inspect.signature(encoder.forward).paramete...

[View in documentation](modeling_musicgen.py_docs.md)

### `expand_size`

Occurrences: 2

Context: ...             input_ids=input_ids,                 expand_size=generation_config.num_return_sequences,          ...

[View in documentation](modeling_musicgen.py_docs.md)

### `ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.ffn_dim, bias=False)         self.fc2 = nn.Linear(config....

[View in documentation](modeling_musicgen.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...ffn_dim, self.embed_dim, bias=False)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_musicgen.py_docs.md)

### `first_codebook_ids`

Occurrences: 2

Context: ...odebook (since it has no codebook offset)         first_codebook_ids = input_ids[:, 0, :]         start_ids = (first_c...

[View in documentation](modeling_musicgen.py_docs.md)

### `first_start_id`

Occurrences: 3

Context: ...[:, 1]         if len(start_ids) > 0:             first_start_id = min(start_ids)         else:             # we h...

[View in documentation](modeling_musicgen.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...h_flex_attn_available():     from ...integrations.flex_attention import make_flex_block_causal_mask   if TYPE_CHEC...

[View in documentation](modeling_musicgen.py_docs.md)

### `forward`

Occurrences: 19

Context: ...    if hasattr(self, "weights"):             # in forward put the weights on the correct dtype and device o...

[View in documentation](modeling_musicgen.py_docs.md)

### `freeze_audio_encoder`

Occurrences: 1

Context: ...resize_token_embeddings(...))"         )      def freeze_audio_encoder(self):         """         Freeze the audio encod...

[View in documentation](modeling_musicgen.py_docs.md)

### `freeze_text_encoder`

Occurrences: 1

Context: ...elf.audio_encoder._requires_grad = False      def freeze_text_encoder(self):         """         Freeze the text encode...

[View in documentation](modeling_musicgen.py_docs.md)

### `from`

Occurrences: 62

Context: ...ort copy import inspect import math import random from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_musicgen.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...          text_encoder = AutoModelForTextEncoding.from_config(config.text_encoder)          if audio_encoder is...

[View in documentation](modeling_musicgen.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...     >>> model = MusicgenForConditionalGeneration.from_pretrained("./musicgen-ft")         ```"""          kwargs_t...

[View in documentation](modeling_musicgen.py_docs.md)

### `from_sub_models_pretrained`

Occurrences: 4

Context: ...eddings(new_embeddings)      @classmethod     def from_sub_models_pretrained(         cls,         text_encoder_pretrained_mod...

[View in documentation](modeling_musicgen.py_docs.md)

### `generate`

Occurrences: 13

Context: ...   return input_ids      @torch.no_grad()     def generate(         self,         inputs: Optional[torch.Ten...

[View in documentation](modeling_musicgen.py_docs.md)

### `generate_config`

Occurrences: 2

Context: ...nal*):                 Ad hoc parametrization of `generate_config` and/or additional model-specific kwargs that wil...

[View in documentation](modeling_musicgen.py_docs.md)

### `generation_config`

Occurrences: 103

Context: ...     input_ids,                 pad_token_id=self.generation_config.pad_token_id,                 max_length=self.gen...

[View in documentation](modeling_musicgen.py_docs.md)

### `generation_mode`

Occurrences: 7

Context: ...ion_config,             model_kwargs,             generation_mode=None,             batch_size=batch_size,         ...

[View in documentation](modeling_musicgen.py_docs.md)

### `generation_mode_kwargs`

Occurrences: 4

Context: ...te it, and validate the resulting objects         generation_mode_kwargs = self._extract_generation_mode_kwargs(None, kwar...

[View in documentation](modeling_musicgen.py_docs.md)

### `generation_strategies`

Occurrences: 2

Context: ...amples, check out the [following         guide](./generation_strategies).          </Tip>          Parameters:           ...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_audio_encoder`

Occurrences: 2

Context: ...set accordingly         self.post_init()      def get_audio_encoder(self):         return self.audio_encoder      def...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...r):         self.model.decoder = decoder      def get_decoder(self):         return self.model.decoder      @au...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...beddings, 1)], dim=1)         return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, in...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ..., embedding_dim: int):         emb_weights = self.get_embedding(num_embeddings, embedding_dim)         if hasattr...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...(self):         return self.text_encoder      def get_encoder(self):         # get the text encoder to compute ...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_generation_mode`

Occurrences: 3

Context: ... mode         generation_mode = generation_config.get_generation_mode()          # 9. prepare batched CFG externally (t...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.decoder.embed_tokens  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n.streamers import BaseStreamer  logger = logging.get_logger(__name__)   @dataclass @auto_docstring class Musi...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_output_embeddings`

Occurrences: 4

Context: ... self.model.decoder.embed_tokens = value      def get_output_embeddings(self):         return self.lm_heads      def set_...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_text_encoder`

Occurrences: 3

Context: ...self):         return self.audio_encoder      def get_text_encoder(self):         return self.text_encoder      def ...

[View in documentation](modeling_musicgen.py_docs.md)

### `get_unconditional_inputs`

Occurrences: 2

Context: ...  else:             return output_values      def get_unconditional_inputs(self, num_samples=1):         """         Helper ...

[View in documentation](modeling_musicgen.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...ation = config._attn_implementation          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_musicgen.py_docs.md)

### `guidance_scale`

Occurrences: 25

Context: ...t masked**, 0 for tokens that are **masked**.     guidance_scale (`float`, *optional*):         Guidance scale for...

[View in documentation](modeling_musicgen.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_musicgen.py_docs.md)

### `has_default_max_length`

Occurrences: 7

Context: ...   input_ids_length = input_ids.shape[-1]         has_default_max_length = kwargs.get("max_length") is None and generation...

[View in documentation](modeling_musicgen.py_docs.md)

### `has_default_min_length`

Occurrences: 6

Context: ... generation_config.max_length is not None         has_default_min_length = kwargs.get("min_length") is None and generation...

[View in documentation](modeling_musicgen.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_musicgen.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ... with tensor shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_musicgen.py_docs.md)

### `hidden_states`

Occurrences: 60

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_musicgen.py_docs.md)

### `index_select`

Occurrences: 1

Context: ..., self.embedding_dim)         return self.weights.index_select(0, position_ids.view(-1)).detach()   # Copied fro...

[View in documentation](modeling_musicgen.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_musicgen.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.initializer_factor         if isinstance(module, nn.Linear):        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_features`

Occurrences: 2

Context: ... of                 `input_ids`, `input_values`, `input_features`, or `pixel_values`.             generation_confi...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_ids`

Occurrences: 119

Context: ...: Optional[float] = None   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_ids_length`

Occurrences: 12

Context: ...th` depending on other stopping criteria.         input_ids_length = input_ids.shape[-1]         has_default_max_len...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_ids_seq_length`

Occurrences: 2

Context: ... generation_config=generation_config,             input_ids_seq_length=input_ids_length,             encoder_input_ids=i...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_ids_shifted`

Occurrences: 6

Context: ...ne else self.generation_config.max_length         input_ids_shifted = (             torch.ones((bsz, num_codebooks, m...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_shape`

Occurrences: 12

Context: ... num_codebooks, seq_len = input.shape             input_shape = (bsz, seq_len)         elif inputs_embeds is no...

[View in documentation](modeling_musicgen.py_docs.md)

### `input_values`

Occurrences: 13

Context: ...an represent any of                 `input_ids`, `input_values`, `input_features`, or `pixel_values`.           ...

[View in documentation](modeling_musicgen.py_docs.md)

### `inputs_embeds`

Occurrences: 31

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_musicgen.py_docs.md)

### `inputs_tensor`

Occurrences: 12

Context: ...   model_input_name=model_input_name,             inputs_tensor=input_ids,             input_ids_length=input_ids...

[View in documentation](modeling_musicgen.py_docs.md)

### `inspect`

Occurrences: 4

Context: ..."""PyTorch Musicgen model."""  import copy import inspect import math import random from collections.abc im...

[View in documentation](modeling_musicgen.py_docs.md)

### `io_same_device`

Occurrences: 2

Context: ...ncoder, "_hf_hook"):             encoder._hf_hook.io_same_device = True          # 2. Prepare encoder args and enc...

[View in documentation](modeling_musicgen.py_docs.md)

### `irrelevant_prefix`

Occurrences: 4

Context: ...rgs and encoder kwargs from model kwargs.         irrelevant_prefix = ["decoder_", "cross_attn", "use_cache"]        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...lse,         bias: Optional[bool] = True,         is_causal: Optional[bool] = False,         config: Optional...

[View in documentation](modeling_musicgen.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_musicgen.py_docs.md)

### `is_decoder`

Occurrences: 14

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_musicgen.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ... is *not* an encoder-decoder model (`model.config.is_encoder_decoder=False`), the possible                 [`~utils.Mo...

[View in documentation](modeling_musicgen.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, is_torch_flex_attn_available, logging from ..auto.configuration_auto import Au...

[View in documentation](modeling_musicgen.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_musicgen.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_musicgen.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_musicgen.py_docs.md)

### `kwargs`

Occurrences: 55

Context: ...al[float] = None,     dropout: float = 0.0,     **kwargs: Unpack[TransformersKwargs], ):     if scaling is...

[View in documentation](modeling_musicgen.py_docs.md)

### `kwargs_audio_encoder`

Occurrences: 10

Context: ...nt.startswith("text_encoder_")         }          kwargs_audio_encoder = {             argument[len("audio_encoder_") :]...

[View in documentation](modeling_musicgen.py_docs.md)

### `kwargs_decoder`

Occurrences: 12

Context: ...t.startswith("audio_encoder_")         }          kwargs_decoder = {             argument[len("decoder_") :]: valu...

[View in documentation](modeling_musicgen.py_docs.md)

### `kwargs_has_attention_mask`

Occurrences: 4

Context: ...k = "encoder_outputs" not in model_kwargs         kwargs_has_attention_mask = model_kwargs.get("attention_mask", None) is not...

[View in documentation](modeling_musicgen.py_docs.md)

### `kwargs_text_encoder`

Occurrences: 10

Context: ...etrained("./musicgen-ft")         ```"""          kwargs_text_encoder = {             argument[len("text_encoder_") :]:...

[View in documentation](modeling_musicgen.py_docs.md)

### `last_hidden_state`

Occurrences: 14

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_musicgen.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ... config: Optional[MusicgenConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_musicgen.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.layer_norm = nn.LayerNorm(config.hidden_size)         self.a...

[View in documentation](modeling_musicgen.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...layerdrop):                 continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `lm_heads`

Occurrences: 4

Context: ...num_codebooks = config.num_codebooks         self.lm_heads = nn.ModuleList(             [nn.Linear(config.hi...

[View in documentation](modeling_musicgen.py_docs.md)

### `lm_logits`

Occurrences: 7

Context: ...   )          hidden_states = outputs[0]          lm_logits = torch.stack([head(hidden_states) for head in se...

[View in documentation](modeling_musicgen.py_docs.md)

### `logits_processor`

Occurrences: 22

Context: ...onfig: Optional[GenerationConfig] = None,         logits_processor: Optional[LogitsProcessorList] = None,         st...

[View in documentation](modeling_musicgen.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ... lm_logits[:, :, -labels.shape[1] :]              loss_fct = CrossEntropyLoss()             loss = torch.zer...

[View in documentation](modeling_musicgen.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...io"     base_model_prefix = "encoder_decoder"     main_input_name = "input_ids"     supports_gradient_checkpointing...

[View in documentation](modeling_musicgen.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 4

Context: ...):     from ...integrations.flex_attention import make_flex_block_causal_mask   if TYPE_CHECKING:     from ...generation.stream...

[View in documentation](modeling_musicgen.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...  self.embedding_dim = embedding_dim         self.make_weights(num_positions, embedding_dim)      def make_weigh...

[View in documentation](modeling_musicgen.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...00 labels are ignored             labels = labels.masked_fill(labels == self.config.pad_token_id, -100)        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_musicgen.py_docs.md)

### `math`

Occurrences: 3

Context: ...cgen model."""  import copy import inspect import math import random from collections.abc import Callabl...

[View in documentation](modeling_musicgen.py_docs.md)

### `max_cache_length`

Occurrences: 4

Context: ...sed to determine the maximum cache length         max_cache_length = generation_config.max_length - 1         if (  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `max_length`

Occurrences: 28

Context: ...f.generation_config.pad_token_id,                 max_length=self.generation_config.max_length,             ) ...

[View in documentation](modeling_musicgen.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ... samples to unconditionally generate.             max_new_tokens (int, *optional*):                 Number of toke...

[View in documentation](modeling_musicgen.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...erdrop         self.max_target_positions = config.max_position_embeddings         self.d_model = config.hidden_size        ...

[View in documentation](modeling_musicgen.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...   self.layerdrop = config.layerdrop         self.max_target_positions = config.max_position_embeddings         self.d_m...

[View in documentation](modeling_musicgen.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...None         has_default_min_length = kwargs.get("min_length") is None and generation_config.min_length is not...

[View in documentation](modeling_musicgen.py_docs.md)

### `model`

Occurrences: 115

Context: ...imitations under the License. """PyTorch Musicgen model."""  import copy import inspect import math impor...

[View in documentation](modeling_musicgen.py_docs.md)

### `model_args`

Occurrences: 4

Context: ...odel_name_or_path: Optional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `model_input_name`

Occurrences: 24

Context: ...     # 3. Define model inputs`         input_ids, model_input_name, model_kwargs = self._prepare_model_inputs(      ...

[View in documentation](modeling_musicgen.py_docs.md)

### `model_kwargs`

Occurrences: 81

Context: ...config = copy.deepcopy(generation_config)         model_kwargs = generation_config.update(**kwargs)  # All unuse...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...rocessorList,     StoppingCriteriaList, ) from ...modeling_attn_mask_utils import (     _prepare_4d_attention_mask,     _pre...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_auto`

Occurrences: 3

Context: ....configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel from .configuration_musicgen imp...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...detach()   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...pare_4d_causal_attention_mask_for_sdpa, ) from ...modeling_flash_attention_utils import (     FlashAttentionKwargs, ) from ...mode...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tils import (     FlashAttentionKwargs, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_musicgen.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...,     ModelOutput,     Seq2SeqLMOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_musicgen.py_docs.md)

### `my_model_directory`

Occurrences: 3

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              audio_encoder_pretrained_model_na...

[View in documentation](modeling_musicgen.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...elf.lm_heads      def set_output_embeddings(self, new_embeddings):         self.lm_heads = new_embeddings      def...

[View in documentation](modeling_musicgen.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...debook             audio_codes = audio_codes_left.new_ones((frames, bsz, 2 * codebooks, seq_len))           ...

[View in documentation](modeling_musicgen.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...transpose(1, 2)     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[..., 1:] =...

[View in documentation](modeling_musicgen.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, input_ids: torch.Tensor, ...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_beams`

Occurrences: 4

Context: ...parameters to generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of ...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_codebooks`

Occurrences: 58

Context: ...o the right.     """     # transpose to get (bsz, num_codebooks, seq_len)     input_ids = input_ids.transpose(1, ...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...tions, embedding_dim)      def make_weights(self, num_embeddings: int, embedding_dim: int):         emb_weights = ...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: Optional[float] = 0.0,    ...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`MusicgenDecoderLayer`]...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int):         super().__init...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_return_sequences`

Occurrences: 4

Context: ...EDY_SEARCH):             # expand input_ids with `num_return_sequences` additional sequences per batch             input...

[View in documentation](modeling_musicgen.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ut_values      def get_unconditional_inputs(self, num_samples=1):         """         Helper function to get nu...

[View in documentation](modeling_musicgen.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...tion_mask = torch.cat(                     (torch.ones_like(decoder_attention_mask)[:, :1], decoder_attention...

[View in documentation](modeling_musicgen.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_ids`

Occurrences: 21

Context: ...ation_config.return_dict_in_generate:             output_ids = outputs.sequences         else:             out...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_modalities`

Occurrences: 2

Context: ...LM(MusicgenPreTrainedModel, GenerationMixin):     output_modalities = "audio"      def __init__(self, config: Musicge...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_values`

Occurrences: 4

Context: ...f.decoder.config.audio_channels == 1:             output_values = self.audio_encoder.decode(                 outp...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_values_left`

Occurrences: 2

Context: ..., ::2, :], audio_scales=audio_scales)             output_values_left = codec_outputs_left.audio_values              co...

[View in documentation](modeling_musicgen.py_docs.md)

### `output_values_right`

Occurrences: 2

Context: ... 1::2, :], audio_scales=audio_scales)             output_values_right = codec_outputs_right.audio_values              o...

[View in documentation](modeling_musicgen.py_docs.md)

### `pad_token_id`

Occurrences: 19

Context: ...  def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_musicgen.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_musicgen.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...lues: Optional[torch.FloatTensor] = None,         padding_mask: Optional[torch.BoolTensor] = None,         decod...

[View in documentation](modeling_musicgen.py_docs.md)

### `past_key_values`

Occurrences: 52

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_musicgen.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...()     def forward(self, input_ids: torch.Tensor, past_key_values_length: int = 0):         bsz, codebooks, seq_len = inpu...

[View in documentation](modeling_musicgen.py_docs.md)

### `pattern_mask`

Occurrences: 2

Context: ...seq_len) -> (bsz, num_codebooks, seq_len)         pattern_mask = input_ids.reshape(bsz * num_codebooks, -1)     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...input_ids`, `input_values`, `input_features`, or `pixel_values`.             generation_config (`~generation.Gen...

[View in documentation](modeling_musicgen.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...he position ids from the input token ids.         position_ids = (torch.arange(seq_len) + past_key_values_length...

[View in documentation](modeling_musicgen.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_musicgen.py_docs.md)

### `pre_processing`

Occurrences: 2

Context: ..._scale = None          # 10. prepare distribution pre_processing samplers         logits_processor = self._get_log...

[View in documentation](modeling_musicgen.py_docs.md)

### `prefill_outputs`

Occurrences: 1

Context: ...e prefill outputs         generation_mode_kwargs["prefill_outputs"] = self._prefill(input_ids, generation_config, m...

[View in documentation](modeling_musicgen.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 2

Context: ...         encoder_input_ids=input_ids,             prefix_allowed_tokens_fn=None,             logits_processor=logits_process...

[View in documentation](modeling_musicgen.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...audio_scales         return model_kwargs      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_musicgen.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...ions=outputs.cross_attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         attenti...

[View in documentation](modeling_musicgen.py_docs.md)

### `pretrained`

Occurrences: 4

Context: ...or three base classes of the         library from pretrained model checkpoints.           The model is set in ...

[View in documentation](modeling_musicgen.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_musicgen.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_musicgen.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `query_length`

Occurrences: 1

Context: ...  encoder_attention_mask,                         query_length=input_shape[-1],                         is_causa...

[View in documentation](modeling_musicgen.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_musicgen.py_docs.md)

### `random`

Occurrences: 2

Context: ...""  import copy import inspect import math import random from collections.abc import Callable from datacla...

[View in documentation](modeling_musicgen.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_musicgen.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...fashion             delay_pattern = delay_pattern.repeat_interleave(2, dim=0)          mask = ~delay_pattern.to(input...

[View in documentation](modeling_musicgen.py_docs.md)

### `requires_attention_mask`

Occurrences: 4

Context: ... is not None else StoppingCriteriaList()          requires_attention_mask = "encoder_outputs" not in model_kwargs         k...

[View in documentation](modeling_musicgen.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...elf.audio_encoder.parameters():             param.requires_grad = False         self.audio_encoder._requires_grad...

[View in documentation](modeling_musicgen.py_docs.md)

### `resize_token_embeddings`

Occurrences: 3

Context: ...en_id, self.config.decoder.bos_token_id)      def resize_token_embeddings(self, *args, **kwargs):         raise NotImplemen...

[View in documentation](modeling_musicgen.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_musicgen.py_docs.md)

### `return_dict_in_generate`

Occurrences: 8

Context: ...`torch.LongTensor`: A [`~utils.ModelOutput`] (if `return_dict_in_generate=True`             or when `config.return_dict_in_...

[View in documentation](modeling_musicgen.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..."],         ...     padding=True,         ...     return_tensors="pt",         ... )          >>> pad_token_id = m...

[View in documentation](modeling_musicgen.py_docs.md)

### `return_unused_kwargs`

Occurrences: 3

Context: ...rained_model_name_or_path, **kwargs_text_encoder, return_unused_kwargs=True                 )                  if encode...

[View in documentation](modeling_musicgen.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...ed using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              au...

[View in documentation](modeling_musicgen.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...d_scale = math.sqrt(config.hidden_size) if config.scale_embedding else 1.0          embed_dim = config.vocab_size +...

[View in documentation](modeling_musicgen.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_musicgen.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...self.embed_dim = config.hidden_size          self.self_attn = MusicgenAttention(             embed_dim=self.e...

[View in documentation](modeling_musicgen.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...dropout = config.activation_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.encod...

[View in documentation](modeling_musicgen.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_musicgen.py_docs.md)

### `seq_len`

Occurrences: 32

Context: ...  """     # transpose to get (bsz, num_codebooks, seq_len)     input_ids = input_ids.transpose(1, 2)     sh...

[View in documentation](modeling_musicgen.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...or]` of length 1, with tensor shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_musicgen.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ...:         self.lm_heads = new_embeddings      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_musicgen.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...        return self.decoder.embed_tokens      def set_input_embeddings(self, value):         self.decoder.embed_tokens =...

[View in documentation](modeling_musicgen.py_docs.md)

### `set_output_embeddings`

Occurrences: 3

Context: ...ings(self):         return self.lm_heads      def set_output_embeddings(self, new_embeddings):         self.lm_heads = ne...

[View in documentation](modeling_musicgen.py_docs.md)

### `shape`

Occurrences: 59

Context: ...uple[torch.FloatTensor]` of length 1, with tensor shape `(batch_size, sequence_length, hidden_size)`):   ...

[View in documentation](modeling_musicgen.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...     guidance_scale: Optional[float] = None   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_musicgen.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...en)     input_ids = input_ids.transpose(1, 2)     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_musicgen.py_docs.md)

### `src_len`

Occurrences: 4

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_musicgen.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]                 encoder_attention_mask = _prepar...

[View in documentation](modeling_musicgen.py_docs.md)

### `start_ids`

Occurrences: 3

Context: ...  first_codebook_ids = input_ids[:, 0, :]         start_ids = (first_codebook_ids == -1).nonzero()[:, 1]     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `stopping_criteria`

Occurrences: 20

Context: ...or: Optional[LogitsProcessorList] = None,         stopping_criteria: Optional[StoppingCriteriaList] = None,         s...

[View in documentation](modeling_musicgen.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...DecoderConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["MusicgenDecoderL...

[View in documentation](modeling_musicgen.py_docs.md)

### `synced_gpus`

Occurrences: 6

Context: ...a: Optional[StoppingCriteriaList] = None,         synced_gpus: Optional[bool] = None,         streamer: Optiona...

[View in documentation](modeling_musicgen.py_docs.md)

### `target_sequence_length`

Occurrences: 18

Context: ...m shape `(batch_size * num_codebooks,             target_sequence_length)` to `(batch_size, num_codebooks, target_sequence...

[View in documentation](modeling_musicgen.py_docs.md)

### `text_encoder`

Occurrences: 43

Context: ... config: Optional[MusicgenConfig] = None,         text_encoder: Optional[PreTrainedModel] = None,         audio_...

[View in documentation](modeling_musicgen.py_docs.md)

### `text_encoder_`

Occurrences: 6

Context: ...e the text encoder configuration, use the prefix *text_encoder_* for each configuration                   paramet...

[View in documentation](modeling_musicgen.py_docs.md)

### `text_encoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `text_encoder_model` is not defined as an argument, a `text_encoder_p...

[View in documentation](modeling_musicgen.py_docs.md)

### `text_encoder_pretrained_model_name_or_path`

Occurrences: 8

Context: ... from_sub_models_pretrained(         cls,         text_encoder_pretrained_model_name_or_path: Optional[str] = None,         audio_encoder_pret...

[View in documentation](modeling_musicgen.py_docs.md)

### `tgt_len`

Occurrences: 9

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_musicgen.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...lse:                 # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]                 encoder_attention_m...

[View in documentation](modeling_musicgen.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...er = decoder          if self.text_encoder.config.to_dict() != self.config.text_encoder.to_dict():         ...

[View in documentation](modeling_musicgen.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ... are passed                 through `streamer.put(token_ids)` and the streamer is responsible for any further...

[View in documentation](modeling_musicgen.py_docs.md)

### `torch`

Occurrences: 153

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch import torch.nn as nn from torch.nn import CrossE...

[View in documentation](modeling_musicgen.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...ECKING, Any, Optional, Union  import torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from...

[View in documentation](modeling_musicgen.py_docs.md)

### `transformers`

Occurrences: 5

Context: ..., position_ids.view(-1)).detach()   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_musicgen.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ..., position_ids.view(-1)).detach()   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_musicgen.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](modeling_musicgen.py_docs.md)

### `unconditional_inputs`

Occurrences: 2

Context: ...onal (or 'null') inputs for the model         >>> unconditional_inputs = model.get_unconditional_inputs(num_samples=1)  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `use_cache`

Occurrences: 38

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_musicgen.py_docs.md)

### `use_model_defaults`

Occurrences: 3

Context: ...treamer: Optional["BaseStreamer"] = None,         use_model_defaults: Optional[bool] = None,         **kwargs,     ): ...

[View in documentation](modeling_musicgen.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_musicgen.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_musicgen.py_docs.md)

### `value_layer`

Occurrences: 1

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_musicgen.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...ey_values.layers[self.layer_idx].keys             value_states = curr_past_key_values.layers[self.layer_idx].val...

[View in documentation](modeling_musicgen.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...le_embedding else 1.0          embed_dim = config.vocab_size + 1         self.embed_tokens = nn.ModuleList(   ...

[View in documentation](modeling_musicgen.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_musicgen.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...ate = torch.concatenate([last_hidden_state, torch.zeros_like(last_hidden_state)], dim=0)             if "atten...

[View in documentation](modeling_musicgen.py_docs.md)

