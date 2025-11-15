# Keywords: modular_moonshine.py

**File**: `src/transformers/models/moonshine/modular_moonshine.py`
**Keywords extracted**: 237

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...r, check_model_inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modular_moonshine.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_moonshine.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 5

Context: ... array into                 `input_values`, the [`AutoFeatureExtractor`] should be used for padding                 and ...

[View in documentation](modular_moonshine.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoProcessor, MoonshineForConditionalGeneration         >>> fr...

[View in documentation](modular_moonshine.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modular_moonshine.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modular_moonshine.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modular_moonshine.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...config...

[View in documentation](modular_moonshine.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_moonshine.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...configuration_utils ...

[View in documentation](modular_moonshine.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_moonshine.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...dpa from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_moonshine.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ... Unpack[TransformersKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_moonshine.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modular_moonshine.py_docs.md)

### `GlmAttention`

Occurrences: 2

Context: ...urn_tuple, logging from ..glm.modeling_glm import GlmAttention, GlmRotaryEmbedding, apply_rotary_pos_emb from .....

[View in documentation](modular_moonshine.py_docs.md)

### `GlmRotaryEmbedding`

Occurrences: 2

Context: ...ging from ..glm.modeling_glm import GlmAttention, GlmRotaryEmbedding, apply_rotary_pos_emb from ..llama.modeling_llama...

[View in documentation](modular_moonshine.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_moonshine.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...nel_size=3, stride=2)         self.groupnorm = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=1e-5)  ...

[View in documentation](modular_moonshine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_moonshine.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...der_hidden_act)         self.input_layernorm = nn.LayerNorm(config.hidden_size, bias=False)         self.post...

[View in documentation](modular_moonshine.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...rotary_pos_emb from ..llama.modeling_llama import LlamaDecoderLayer, LlamaModel, eager_attention_forward from ..whisp...

[View in documentation](modular_moonshine.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ... ..llama.modeling_llama import LlamaDecoderLayer, LlamaModel, eager_attention_forward from ..whisper.modeling_...

[View in documentation](modular_moonshine.py_docs.md)

### `LongTensor`

Occurrences: 21

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         key_value_states: Optional[torch...

[View in documentation](modular_moonshine.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ls=embed_dim, eps=1e-5)          self.layers = nn.ModuleList(             [MoonshineEncoderLayer(config, idx) ...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineAttention`

Occurrences: 7

Context: ...ryEmbedding(GlmRotaryEmbedding):     pass   class MoonshineAttention(GlmAttention):     def __init__(         self,   ...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineConfig`

Occurrences: 12

Context: ...t   logger = logging.get_logger(__name__)   class MoonshineConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineDecoder`

Occurrences: 1

Context: ...ast_hidden_state=hidden_states,         )   class MoonshineDecoder(LlamaModel):     main_input_name = "input_ids"   ...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineDecoderLayer`

Occurrences: 4

Context: ...LayerNorm(config.hidden_size, bias=False)   class MoonshineDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineDecoderMLP`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MoonshineDecoderMLP(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineEncoder`

Occurrences: 1

Context: ... + 1)          return output_conv3_length   class MoonshineEncoder(MoonshinePreTrainedModel):     """     Transforme...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineEncoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class MoonshineEncoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineEncoderMLP`

Occurrences: 2

Context: ...token_id,             **kwargs,         )   class MoonshineEncoderMLP(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineForConditionalGeneration`

Occurrences: 4

Context: ...for automatic speech recognition.     """ ) class MoonshineForConditionalGeneration(MoonshinePreTrainedModel, GenerationMixin):     _...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineModel`

Occurrences: 9

Context: ...iguration class to store the configuration of a [`MoonshineModel`]. It is used to instantiate a Moonshine     mode...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshinePreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class MoonshinePreTrainedModel(PreTrainedModel):     config: MoonshineConfig    ...

[View in documentation](modular_moonshine.py_docs.md)

### `MoonshineRotaryEmbedding`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MoonshineRotaryEmbedding(GlmRotaryEmbedding):     pass   class MoonshineAt...

[View in documentation](modular_moonshine.py_docs.md)

### `Optional`

Occurrences: 74

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_moonshine.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ....nn as nn  from transformers.utils.generic import OutputRecorder, check_model_inputs  from ...activations import A...

[View in documentation](modular_moonshine.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...erDecoderCache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modular_moonshine.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_moonshine.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ModelOutput, ) from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_moonshine.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_moonshine.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_moonshine.py_docs.md)

### `UsefulSensors`

Occurrences: 7

Context: ...milar configuration to that of the Moonshine     [UsefulSensors/moonshine-tiny](https://huggingface.co/UsefulSens...

[View in documentation](modular_moonshine.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_moonshine.py_docs.md)

### `WhisperModel`

Occurrences: 2

Context: ...on_forward from ..whisper.modeling_whisper import WhisperModel, shift_tokens_right   logger = logging.get_logger...

[View in documentation](modular_moonshine.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...ers": "encoder_num_hidden_layers",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_moonshine.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...ross / self coming from different layer?      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modular_moonshine.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_attention_mask_for_sdpa from ...mode...

[View in documentation](modular_moonshine.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[hidden_act]         self.fc1 = nn.Linear...

[View in documentation](modular_moonshine.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ling_glm import GlmAttention, GlmRotaryEmbedding, apply_rotary_pos_emb from ..llama.modeling_llama import LlamaDecoderLa...

[View in documentation](modular_moonshine.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_moonshine.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_moonshine.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ayer_idx, cache_kwargs                 )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_moonshine.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...uple[torch.Tensor, torch.Tensor]] = None,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_moonshine.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...alue_states, (0, self.head_dim_padding))          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_moonshine.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...(0, self.head_dim_padding))          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_moonshine.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_key_value_heads": "encoder_num_k...

[View in documentation](modular_moonshine.py_docs.md)

### `audio_length`

Occurrences: 3

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, audio_length)`):                 Float values of the raw speec...

[View in documentation](modular_moonshine.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..glm.modeling_gl...

[View in documentation](modular_moonshine.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: MoonshineConfig     base_model_prefix = "model"     main_input_name = "input_values"   ...

[View in documentation](modular_moonshine.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...okens=100)          >>> transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modular_moonshine.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...     input_values (`torch.FloatTensor` of shape `(batch_size, audio_length)`):                 Float values of...

[View in documentation](modular_moonshine.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         bos_token_id (`int`, *optional*, defaults to 1):             D...

[View in documentation](modular_moonshine.py_docs.md)

### `cache`

Occurrences: 1

Context: ...can subsequently re-use all key/value_states from cache                 past_key_values.is_updated[self.l...

[View in documentation](modular_moonshine.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...  if past_key_values is not None:                 cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_moonshine.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         key_v...

[View in documentation](modular_moonshine.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modular_moonshine.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..glm.modeling_glm import GlmAttent...

[View in documentation](modular_moonshine.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_moonshine.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...transformers.utils.generic import OutputRecorder, check_model_inputs  from ...activations import ACT2FN from ...cache_...

[View in documentation](modular_moonshine.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_moonshine.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modular_moonshine.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modular_moonshine.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.cross_attention_cache             else:                 past_key_values...

[View in documentation](modular_moonshine.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ... "hidden_states": MoonshineDecoderLayer,         "cross_attentions": OutputRecorder(MoonshineAttention, index=1, lay...

[View in documentation](modular_moonshine.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...# use key_value_states if cross attention         current_states = key_value_states if key_value_states is not Non...

[View in documentation](modular_moonshine.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The Moonshine Model with a language model...

[View in documentation](modular_moonshine.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...FeatureExtractor, MoonshineModel         >>> from datasets import load_dataset          >>> model = Moonshin...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_config`

Occurrences: 2

Context: ...o calculate the position embeddings up to `config.decoder_config.max_position_embeddings`          Example:       ...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_hidden_act`

Occurrences: 5

Context: ...tion (function or string) in the encoder.         decoder_hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_input_ids`

Occurrences: 11

Context: ...pt|>" token, which is automatically used when no `decoder_input_ids`             are provided to the `generate` funct...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ...es: Optional[EncoderDecoderCache] = None,         decoder_inputs_embeds: Optional[tuple[torch.FloatTensor]] = None,      ...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states.shape[-2]                 )          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 9

Context: ...tention layer in the Transformer encoder.         decoder_num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         decoder_num_hidden_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_num_key_value_heads`

Occurrences: 10

Context: ...ult to             `num_attention_heads`.         decoder_num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_outputs`

Occurrences: 6

Context: ...attention_mask=attention_mask, **kwargs)          decoder_outputs: BaseModelOutputWithPastAndCrossAttentions = self...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_position_ids`

Occurrences: 7

Context: ...ptional[tuple[torch.FloatTensor]] = None,         decoder_position_ids: Optional[tuple[torch.LongTensor]] = None,       ...

[View in documentation](modular_moonshine.py_docs.md)

### `decoder_start_token_id`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         decoder_start_token_id (`int`, *optional*, defaults to 1):             C...

[View in documentation](modular_moonshine.py_docs.md)

### `different`

Occurrences: 2

Context: ...ize of the Moonshine model. Defines the number of different tokens that can be represented by the            ...

[View in documentation](modular_moonshine.py_docs.md)

### `downsample_stride`

Occurrences: 4

Context: ...put_lengths(attention_mask.shape[-1])             downsample_stride = 64 * 3 * 2  # conv strides             attentio...

[View in documentation](modular_moonshine.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...eling_llama import LlamaDecoderLayer, LlamaModel, eager_attention_forward from ..whisper.modeling_whisper import WhisperMod...

[View in documentation](modular_moonshine.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...it__(config)         self.config = config         embed_dim = config.hidden_size          self.conv1 = nn.Con...

[View in documentation](modular_moonshine.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_attention_mask`

Occurrences: 17

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...coder_num_key_value_heads,         )         self.encoder_attn = MoonshineAttention(             config=config, ...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_hidden_act`

Occurrences: 5

Context: ...     optimized attention implementations.         encoder_hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         encoder_num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         encoder_num_hidden_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_num_key_value_heads`

Occurrences: 10

Context: ...tention layer in the Transformer decoder.         encoder_num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_position_embeddings`

Occurrences: 1

Context: ...uple[torch.Tensor, torch.Tensor]] = None,         encoder_position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_position_ids`

Occurrences: 1

Context: ...n_ids: Optional[torch.LongTensor] = None,         encoder_position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_moonshine.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):             Sequence...

[View in documentation](modular_moonshine.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... Denotes beginning of sequences token id.         eos_token_id (`int`, *optional*, defaults to 2):             D...

[View in documentation](modular_moonshine.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...ained("UsefulSensors/moonshine-tiny")         >>> feature_extractor = AutoFeatureExtractor.from_pretrained("UsefulSen...

[View in documentation](modular_moonshine.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...Norm(config.hidden_size, bias=False)         self.final_layernorm = nn.LayerNorm(config.hidden_size, bias=False)   ...

[View in documentation](modular_moonshine.py_docs.md)

### `forward`

Occurrences: 8

Context: ...g.intermediate_size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modular_moonshine.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...uration     >>> configuration = MoonshineConfig().from_pretrained("UsefulSensors/moonshine-tiny")      >>> # Initia...

[View in documentation](modular_moonshine.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...> input_values = inputs.input_values          >>> generated_ids = model.generate(input_values, max_new_tokens=100...

[View in documentation](modular_moonshine.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modular_moonshine.py_docs.md)

### `get_encoder`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.model.get_encoder()   ...

[View in documentation](modular_moonshine.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...ointing = False         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modular_moonshine.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...isperModel, shift_tokens_right   logger = logging.get_logger(__name__)   class MoonshineConfig(PreTrainedConfi...

[View in documentation](modular_moonshine.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...         return self.model.get_decoder()      def get_output_embeddings(self):         return self.proj_out      def set_...

[View in documentation](modular_moonshine.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_moonshine.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...nshineRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.post_init()      def get_inp...

[View in documentation](modular_moonshine.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...)         self.is_causal = is_causal         self.head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](modular_moonshine.py_docs.md)

### `head_dim_padding`

Occurrences: 8

Context: ...ultiple - 1) // target_multiple)             self.head_dim_padding = target_head_dim - self.head_dim         else:  ...

[View in documentation](modular_moonshine.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...derMLP(nn.Module):     def __init__(self, config, hidden_act):         super().__init__()         self.config ...

[View in documentation](modular_moonshine.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...` passed when calling [`MoonshineModel`].         hidden_size (`int`, *optional*, defaults to 288):            ...

[View in documentation](modular_moonshine.py_docs.md)

### `hidden_states`

Occurrences: 81

Context: ..._size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_moonshine.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_moonshine.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_moonshine.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...nshineDecoder(LlamaModel):     main_input_name = "input_ids"     _can_record_outputs = {         "attentions"...

[View in documentation](modular_moonshine.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ...P(config, config.encoder_hidden_act)         self.input_layernorm = nn.LayerNorm(config.hidden_size, bias=False)   ...

[View in documentation](modular_moonshine.py_docs.md)

### `input_lengths`

Occurrences: 2

Context: ...?      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modular_moonshine.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_moonshine.py_docs.md)

### `input_values`

Occurrences: 23

Context: ...ase_model_prefix = "model"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_moonshine.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_moonshine.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MoonshineModel`].         ...

[View in documentation](modular_moonshine.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](modular_moonshine.py_docs.md)

### `is_causal`

Occurrences: 10

Context: ... MoonshineConfig,         layer_idx: int,         is_causal: bool,         num_attention_heads: int,         ...

[View in documentation](modular_moonshine.py_docs.md)

### `is_cross_attention`

Occurrences: 5

Context: ...self.head_dim).transpose(1, 2)         )          is_cross_attention = key_value_states is not None         if past_ke...

[View in documentation](modular_moonshine.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ...nd keys which will have rotary embedding.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_moonshine.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...      if past_key_values is not None:             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modular_moonshine.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...:             key_states = (                 self.k_proj(current_states)                 .view(bsz, -1, se...

[View in documentation](modular_moonshine.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...ize          self.conv1 = nn.Conv1d(1, embed_dim, kernel_size=127, stride=64, bias=False)         self.conv2 = ...

[View in documentation](modular_moonshine.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...n and past_key_values and is_updated:             key_states = past_key_values.layers[self.layer_idx].keys    ...

[View in documentation](modular_moonshine.py_docs.md)

### `key_value`

Occurrences: 2

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_moonshine.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         key_value_states: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_moonshine.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "moonshine"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](modular_moonshine.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,         )   class MoonshineDecoder...

[View in documentation](modular_moonshine.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...   self,         config: MoonshineConfig,         layer_idx: int,         is_causal: bool,         num_attent...

[View in documentation](modular_moonshine.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...ons": OutputRecorder(MoonshineAttention, index=1, layer_name="self_attn"),         "hidden_states": MoonshineD...

[View in documentation](modular_moonshine.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...ncoder_num_hidden_layers)]         )         self.layer_norm = nn.LayerNorm(embed_dim, bias=False)         sel...

[View in documentation](modular_moonshine.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 2

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> inputs...

[View in documentation](modular_moonshine.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ..., MoonshineModel         >>> from datasets import load_dataset          >>> model = MoonshineModel.from_pretrain...

[View in documentation](modular_moonshine.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_moonshine.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...onshineConfig     base_model_prefix = "model"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_moonshine.py_docs.md)

### `mask_len`

Occurrences: 4

Context: ...       if attention_mask is not None:             mask_len = self._get_feat_extract_output_lengths(attention...

[View in documentation](modular_moonshine.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_attn_m...

[View in documentation](modular_moonshine.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ... >>> generated_ids = model.generate(input_values, max_new_tokens=100)          >>> transcription = processor.batch...

[View in documentation](modular_moonshine.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_moonshine.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "moonshine"     keys_to_ignore_at_inference = [...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_at...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...mask, _prepare_4d_attention_mask_for_sdpa from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_glm`

Occurrences: 1

Context: ...o_docstring, can_return_tuple, logging from ..glm.modeling_glm import GlmAttention, GlmRotaryEmbedding, apply_ro...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...otaryEmbedding, apply_rotary_pos_emb from ..llama.modeling_llama import LlamaDecoderLayer, LlamaModel, eager_atten...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_moonshine.py_docs.md)

### `modeling_whisper`

Occurrences: 1

Context: ...lamaModel, eager_attention_forward from ..whisper.modeling_whisper import WhisperModel, shift_tokens_right   logger ...

[View in documentation](modular_moonshine.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...elf.proj_out      def set_output_embeddings(self, new_embeddings):         self.proj_out = new_embeddings      def...

[View in documentation](modular_moonshine.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...it is not specified, will default to             `num_attention_heads`.         decoder_num_key_value_heads (`int`, *op...

[View in documentation](modular_moonshine.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...      self.groupnorm = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=1e-5)          self.layers = nn.Mo...

[View in documentation](modular_moonshine.py_docs.md)

### `num_groups`

Occurrences: 1

Context: ..., stride=2)         self.groupnorm = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=1e-5)          sel...

[View in documentation](modular_moonshine.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...n_heads": "encoder_num_attention_heads",         "num_hidden_layers": "encoder_num_hidden_layers",     }      def __i...

[View in documentation](modular_moonshine.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ..."past_key_values"]     attribute_map = {         "num_key_value_heads": "encoder_num_key_value_heads",         "num_att...

[View in documentation](modular_moonshine.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..._len, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_moonshine.py_docs.md)

### `pad_head_dim_to_multiple_of`

Occurrences: 6

Context: ...           `decoder_num_attention_heads`.         pad_head_dim_to_multiple_of (`int`, *optional*):             Pad head dimensi...

[View in documentation](modular_moonshine.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ns_right(                     labels, self.config.pad_token_id, self.config.decoder_start_token_id              ...

[View in documentation](modular_moonshine.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to 0.9):          ...

[View in documentation](modular_moonshine.py_docs.md)

### `past_key_values`

Occurrences: 42

Context: ...= "moonshine"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_key_value_he...

[View in documentation](modular_moonshine.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_moonshine.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_moonshine.py_docs.md)

### `position_ids`

Occurrences: 18

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modular_moonshine.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...Norm(config.hidden_size, bias=False)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, bias=False)   ...

[View in documentation](modular_moonshine.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modular_moonshine.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_moonshine.py_docs.md)

### `proj_out`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"proj_out.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modular_moonshine.py_docs.md)

### `q_len`

Occurrences: 4

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len = hidden_states.shape[:-1]          query_states ...

[View in documentation](modular_moonshine.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...e[:-1]          query_states = (             self.q_proj(hidden_states).view(bsz, q_len, self.config.num_k...

[View in documentation](modular_moonshine.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...   bsz, q_len = hidden_states.shape[:-1]          query_states = (             self.q_proj(hidden_states).view(b...

[View in documentation](modular_moonshine.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...puts = feature_extractor(ds[0]["audio"]["array"], return_tensors="pt")         >>> input_values = inputs.input_val...

[View in documentation](modular_moonshine.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_moonshine.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...lues attentions (not used by all models).         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_moonshine.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_moonshine.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_moonshine.py_docs.md)

### `rotary_emb`

Occurrences: 3

Context: ... nn.LayerNorm(embed_dim, bias=False)         self.rotary_emb = MoonshineRotaryEmbedding(config=config)        ...

[View in documentation](modular_moonshine.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.self_attention_cache          # use key_value_states if cross attentio...

[View in documentation](modular_moonshine.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...super().__init__(config, layer_idx)          self.self_attn = MoonshineAttention(             config=config, ...

[View in documentation](modular_moonshine.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):                 Mask to avoid per...

[View in documentation](modular_moonshine.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modular_moonshine.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ings(self):         return self.proj_out      def set_output_embeddings(self, new_embeddings):         self.proj_out = ne...

[View in documentation](modular_moonshine.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...m ..whisper.modeling_whisper import WhisperModel, shift_tokens_right   logger = logging.get_logger(__name__)   class M...

[View in documentation](modular_moonshine.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...scription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> transcription         'Mr. Q...

[View in documentation](modular_moonshine.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_moonshine.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _no_split_modules = ["MoonshineEncoder...

[View in documentation](modular_moonshine.py_docs.md)

### `target_head_dim`

Occurrences: 2

Context: ...lf.config.pad_head_dim_to_multiple_of             target_head_dim = target_multiple * ((self.head_dim + target_mult...

[View in documentation](modular_moonshine.py_docs.md)

### `target_multiple`

Occurrences: 4

Context: ..._head_dim_to_multiple_of is not None:             target_multiple = self.config.pad_head_dim_to_multiple_of        ...

[View in documentation](modular_moonshine.py_docs.md)

### `target_sequence_length`

Occurrences: 2

Context: ...on_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`):             Indices of positions of each inpu...

[View in documentation](modular_moonshine.py_docs.md)

### `torch`

Occurrences: 78

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modular_moonshine.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from transformers.utils.generic import Out...

[View in documentation](modular_moonshine.py_docs.md)

### `transformers`

Occurrences: 4

Context: ..., Union  import torch import torch.nn as nn  from transformers.utils.generic import OutputRecorder, check_model_...

[View in documentation](modular_moonshine.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ..., Union  import torch import torch.nn as nn  from transformers.utils.generic import OutputRecorder, check_model_inputs  from ....

[View in documentation](modular_moonshine.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dec...

[View in documentation](modular_moonshine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_moonshine.py_docs.md)

### `use_cache`

Occurrences: 20

Context: ...rocess depending on             the task.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_moonshine.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...            value_states = (                 self.v_proj(current_states)                 .view(bsz, -1, se...

[View in documentation](modular_moonshine.py_docs.md)

### `value_states`

Occurrences: 10

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 past_key_values.is_upd...

[View in documentation](modular_moonshine.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_moonshine.py_docs.md)

