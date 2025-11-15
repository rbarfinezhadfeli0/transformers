# Keywords: modeling_moonshine.py

**File**: `src/transformers/models/moonshine/modeling_moonshine.py`
**Keywords extracted**: 275

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...r, check_model_inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_moonshine.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_moonshine.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 5

Context: ... array into                 `input_values`, the [`AutoFeatureExtractor`] should be used for padding                 and ...

[View in documentation](modeling_moonshine.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoProcessor, MoonshineForConditionalGeneration         >>> fr...

[View in documentation](modeling_moonshine.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modeling_moonshine.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_moonshine.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_moonshine.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_moonshine.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_moonshine.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_moonshine.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...dpa from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_moonshine.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ... Unpack[TransformersKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_moonshine.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_moonshine.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_moonshine.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...nel_size=3, stride=2)         self.groupnorm = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=1e-5)  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_moonshine.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...der_hidden_act)         self.input_layernorm = nn.LayerNorm(config.hidden_size, bias=False)         self.post...

[View in documentation](modeling_moonshine.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         key_value_states: Optional[torch...

[View in documentation](modeling_moonshine.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ls=embed_dim, eps=1e-5)          self.layers = nn.ModuleList(             [MoonshineEncoderLayer(config, idx) ...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineAttention`

Occurrences: 7

Context: ...ass], dim=-1)     return q_embed, k_embed   class MoonshineAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineConfig`

Occurrences: 12

Context: ...return_tuple from .configuration_moonshine import MoonshineConfig   class MoonshineEncoderMLP(nn.Module):     def _...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineDecoder`

Occurrences: 2

Context: ...=hidden_states,         )   @auto_docstring class MoonshineDecoder(MoonshinePreTrainedModel):     main_input_name = ...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineDecoderLayer`

Occurrences: 4

Context: ...idden_states         return hidden_states   class MoonshineDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineDecoderMLP`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MoonshineDecoderMLP(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineEncoder`

Occurrences: 2

Context: ... + 1)          return output_conv3_length   class MoonshineEncoder(MoonshinePreTrainedModel):     """     Transforme...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineEncoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class MoonshineEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineEncoderMLP`

Occurrences: 2

Context: ...guration_moonshine import MoonshineConfig   class MoonshineEncoderMLP(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineForConditionalGeneration`

Occurrences: 4

Context: ...for automatic speech recognition.     """ ) class MoonshineForConditionalGeneration(MoonshinePreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineModel`

Occurrences: 5

Context: ...     return spec_aug_mask   @auto_docstring class MoonshineModel(MoonshinePreTrainedModel):     def __init__(self,...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshinePreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class MoonshinePreTrainedModel(PreTrainedModel):     config: MoonshineConfig    ...

[View in documentation](modeling_moonshine.py_docs.md)

### `MoonshineRotaryEmbedding`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class MoonshineRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_moonshine.py_docs.md)

### `Optional`

Occurrences: 63

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_moonshine.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ....nn as nn  from transformers.utils.generic import OutputRecorder, check_model_inputs  from ...activations import A...

[View in documentation](modeling_moonshine.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_moonshine.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_moonshine.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_moonshine.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_moonshine.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from .configura...

[View in documentation](modeling_moonshine.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_moonshine.py_docs.md)

### `UsefulSensors`

Occurrences: 4

Context: ...      >>> model = MoonshineModel.from_pretrained("UsefulSensors/moonshine-tiny")         >>> feature_extractor = ...

[View in documentation](modeling_moonshine.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_moonshine.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...g   class MoonshineEncoderMLP(nn.Module):     def __init__(self, config, hidden_act):         super().__init...

[View in documentation](modeling_moonshine.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...ey_values if use_cache else None,         )   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_moonshine.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...ross / self coming from different layer?      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_moonshine.py_docs.md)

### `_mask_input_features`

Occurrences: 1

Context: ...       self.encoder._freeze_parameters()      def _mask_input_features(         self,         input_features: torch.Floa...

[View in documentation](modeling_moonshine.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_attention_mask_for_sdpa from ...mode...

[View in documentation](modeling_moonshine.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[hidden_act]         self.fc1 = nn.Linear...

[View in documentation](modeling_moonshine.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... torch.stack((-x2, x1), dim=-1).flatten(-2)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_moonshine.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_moonshine.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_moonshine.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_moonshine.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_moonshine.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ayer_idx, cache_kwargs                 )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_moonshine.py_docs.md)

### `attention_mask`

Occurrences: 46

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_moonshine.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_moonshine.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_moonshine.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_moonshine.py_docs.md)

### `audio_length`

Occurrences: 3

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, audio_length)`):                 Float values of the raw speec...

[View in documentation](modeling_moonshine.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from .configuration_moonshine i...

[View in documentation](modeling_moonshine.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: MoonshineConfig     base_model_prefix = "model"     main_input_name = "input_values"   ...

[View in documentation](modeling_moonshine.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...okens=100)          >>> transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_moonshine.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_moonshine.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_moonshine.py_docs.md)

### `cache`

Occurrences: 1

Context: ...can subsequently re-use all key/value_states from cache                 past_key_values.is_updated[self.l...

[View in documentation](modeling_moonshine.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...  if past_key_values is not None:                 cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_moonshine.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         key_v...

[View in documentation](modeling_moonshine.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_moonshine.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from .configuration_moonshine import MoonshineCon...

[View in documentation](modeling_moonshine.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_moonshine.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...transformers.utils.generic import OutputRecorder, check_model_inputs  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_moonshine.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_moonshine.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_moonshine.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_moonshine.py_docs.md)

### `configuration_moonshine`

Occurrences: 1

Context: ...ersKwargs, auto_docstring, can_return_tuple from .configuration_moonshine import MoonshineConfig   class MoonshineEncoderML...

[View in documentation](modeling_moonshine.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_moonshine.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.cross_attention_cache             else:                 past_key_values...

[View in documentation](modeling_moonshine.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ... "hidden_states": MoonshineDecoderLayer,         "cross_attentions": OutputRecorder(MoonshineAttention, index=1, lay...

[View in documentation](modeling_moonshine.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...# use key_value_states if cross attention         current_states = key_value_states if key_value_states is not Non...

[View in documentation](modeling_moonshine.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...  return shifted_input_ids   @auto_docstring(     custom_intro="""     The Moonshine Model with a language model...

[View in documentation](modeling_moonshine.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...FeatureExtractor, MoonshineModel         >>> from datasets import load_dataset          >>> model = Moonshin...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_config`

Occurrences: 2

Context: ...o calculate the position embeddings up to `config.decoder_config.max_position_embeddings`          Example:       ...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_hidden_act`

Occurrences: 1

Context: ...    self.mlp = MoonshineDecoderMLP(config, config.decoder_hidden_act)         self.input_layernorm = nn.LayerNorm(conf...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ...es: Optional[EncoderDecoderCache] = None,         decoder_inputs_embeds: Optional[tuple[torch.FloatTensor]] = None,      ...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states.shape[-2]                 )          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 2

Context: ...usal=True,             num_attention_heads=config.decoder_num_attention_heads,             num_key_value_heads=config.decoder_n...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 1

Context: ...DecoderLayer(config, idx) for idx in range(config.decoder_num_hidden_layers)]         )         self.norm = nn.LayerNorm(conf...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_num_key_value_heads`

Occurrences: 2

Context: ...ion_heads,             num_key_value_heads=config.decoder_num_key_value_heads,         )         self.encoder_attn = MoonshineA...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_outputs`

Occurrences: 6

Context: ...attention_mask=attention_mask, **kwargs)          decoder_outputs: BaseModelOutputWithPastAndCrossAttentions = self...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_position_ids`

Occurrences: 7

Context: ...ptional[tuple[torch.FloatTensor]] = None,         decoder_position_ids: Optional[tuple[torch.LongTensor]] = None,       ...

[View in documentation](modeling_moonshine.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...input_ids = torch.tensor([[1, 1]]) * model.config.decoder_start_token_id         >>> last_hidden_state = model(input_value...

[View in documentation](modeling_moonshine.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_moonshine.py_docs.md)

### `different`

Occurrences: 1

Context: ...w do we separate when it cross / self coming from different layer?      def _get_feat_extract_output_lengths(...

[View in documentation](modeling_moonshine.py_docs.md)

### `downsample_stride`

Occurrences: 4

Context: ...put_lengths(attention_mask.shape[-1])             downsample_stride = 64 * 3 * 2  # conv strides             attentio...

[View in documentation](modeling_moonshine.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_moonshine.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_moonshine.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_moonshine.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...it__(config)         self.config = config         embed_dim = config.hidden_size          self.conv1 = nn.Con...

[View in documentation](modeling_moonshine.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_attention_mask`

Occurrences: 17

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   def shift...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...coder_num_key_value_heads,         )         self.encoder_attn = MoonshineAttention(             config=config, ...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_hidden_act`

Occurrences: 1

Context: ...    self.mlp = MoonshineEncoderMLP(config, config.encoder_hidden_act)         self.input_layernorm = nn.LayerNorm(conf...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 1

Context: ...sal=False,             num_attention_heads=config.encoder_num_attention_heads,             num_key_value_heads=config.encoder_n...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_num_hidden_layers`

Occurrences: 1

Context: ...EncoderLayer(config, idx) for idx in range(config.encoder_num_hidden_layers)]         )         self.layer_norm = nn.LayerNor...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_num_key_value_heads`

Occurrences: 1

Context: ...ion_heads,             num_key_value_heads=config.encoder_num_key_value_heads,         )          self.mlp = MoonshineEncoderML...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_position_embeddings`

Occurrences: 1

Context: ...uple[torch.Tensor, torch.Tensor]] = None,         encoder_position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_position_ids`

Occurrences: 1

Context: ...n_ids: Optional[torch.LongTensor] = None,         encoder_position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_moonshine.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):             Sequence...

[View in documentation](modeling_moonshine.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...ained("UsefulSensors/moonshine-tiny")         >>> feature_extractor = AutoFeatureExtractor.from_pretrained("UsefulSen...

[View in documentation](modeling_moonshine.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...Norm(config.hidden_size, bias=False)         self.final_layernorm = nn.LayerNorm(config.hidden_size, bias=False)   ...

[View in documentation](modeling_moonshine.py_docs.md)

### `forward`

Occurrences: 10

Context: ...g.intermediate_size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_moonshine.py_docs.md)

### `freeze_encoder`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_encoder(self):         """         Calling this function ...

[View in documentation](modeling_moonshine.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ... load_dataset          >>> model = MoonshineModel.from_pretrained("UsefulSensors/moonshine-tiny")         >>> featu...

[View in documentation](modeling_moonshine.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...> input_values = inputs.input_values          >>> generated_ids = model.generate(input_values, max_new_tokens=100...

[View in documentation](modeling_moonshine.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_moonshine.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...       self.decoder.embed_tokens = value      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_moonshine.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...ointing = False         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modeling_moonshine.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...         return self.model.get_decoder()      def get_output_embeddings(self):         return self.proj_out      def set_...

[View in documentation](modeling_moonshine.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_moonshine.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...nshineRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.post_init()      def get_inp...

[View in documentation](modeling_moonshine.py_docs.md)

### `head_dim`

Occurrences: 23

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_moonshine.py_docs.md)

### `head_dim_padding`

Occurrences: 8

Context: ...ultiple - 1) // target_multiple)             self.head_dim_padding = target_head_dim - self.head_dim         else:  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...derMLP(nn.Module):     def __init__(self, config, hidden_act):         super().__init__()         self.config ...

[View in documentation](modeling_moonshine.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...N[hidden_act]         self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn....

[View in documentation](modeling_moonshine.py_docs.md)

### `hidden_states`

Occurrences: 104

Context: ..._size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_features`

Occurrences: 8

Context: ...  def _mask_input_features(         self,         input_features: torch.FloatTensor,         attention_mask: Optio...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...MoonshinePreTrainedModel):     main_input_name = "input_ids"     _can_record_outputs = {         "attentions"...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...P(config, config.encoder_hidden_act)         self.input_layernorm = nn.LayerNorm(config.hidden_size, bias=False)   ...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_length`

Occurrences: 9

Context: ...m.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, compute how many...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...?      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_moonshine.py_docs.md)

### `input_values`

Occurrences: 23

Context: ...ase_model_prefix = "model"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modeling_moonshine.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_moonshine.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_moonshine.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...   class MoonshineRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_moonshine.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_moonshine.py_docs.md)

### `is_causal`

Occurrences: 10

Context: ... MoonshineConfig,         layer_idx: int,         is_causal: bool,         num_attention_heads: int,         ...

[View in documentation](modeling_moonshine.py_docs.md)

### `is_cross_attention`

Occurrences: 5

Context: ...self.head_dim).transpose(1, 2)         )          is_cross_attention = key_value_states is not None         if past_ke...

[View in documentation](modeling_moonshine.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...      if past_key_values is not None:             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_moonshine.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... = (q_rot * cos) + (rotate_half(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half(k_rot) * sin)     ...

[View in documentation](modeling_moonshine.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modeling_moonshine.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_moonshine.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modeling_moonshine.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...ize          self.conv1 = nn.Conv1d(1, embed_dim, kernel_size=127, stride=64, bias=False)         self.conv2 = ...

[View in documentation](modeling_moonshine.py_docs.md)

### `key_states`

Occurrences: 14

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_moonshine.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         key_value_states: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_moonshine.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,         )   @auto_docstring class ...

[View in documentation](modeling_moonshine.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...   self,         config: MoonshineConfig,         layer_idx: int,         is_causal: bool,         num_attent...

[View in documentation](modeling_moonshine.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...ons": OutputRecorder(MoonshineAttention, index=1, layer_name="self_attn"),         "hidden_states": MoonshineD...

[View in documentation](modeling_moonshine.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...ncoder_num_hidden_layers)]         )         self.layer_norm = nn.LayerNorm(embed_dim, bias=False)         sel...

[View in documentation](modeling_moonshine.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 2

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> inputs...

[View in documentation](modeling_moonshine.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ..., MoonshineModel         >>> from datasets import load_dataset          >>> model = MoonshineModel.from_pretrain...

[View in documentation](modeling_moonshine.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_moonshine.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...onshineConfig     base_model_prefix = "model"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_feature_indices`

Occurrences: 4

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_feature_prob`

Occurrences: 2

Context: ...es[mask_time_indices] = 0          if self.config.mask_feature_prob > 0 and self.training:             # generate ind...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_len`

Occurrences: 4

Context: ...       if attention_mask is not None:             mask_len = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_time_indices`

Occurrences: 6

Context: ...s & apply SpecAugment along time axis             mask_time_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_moonshine.py_docs.md)

### `mask_time_prob`

Occurrences: 2

Context: ...h = input_features.size()          if self.config.mask_time_prob > 0 and self.training:             # generate ind...

[View in documentation](modeling_moonshine.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_moonshine.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_attn_m...

[View in documentation](modeling_moonshine.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ... >>> generated_ids = model.generate(input_values, max_new_tokens=100)          >>> transcription = processor.batch...

[View in documentation](modeling_moonshine.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_moonshine.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_moonshine.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_moonshine.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_moonshine.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_at...

[View in documentation](modeling_moonshine.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...mask, _prepare_4d_attention_mask_for_sdpa from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_moonshine.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_moonshine.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_moonshine.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_moonshine.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_moonshine.py_docs.md)

### `modular_moonshine`

Occurrences: 2

Context: ... generated from src/transformers/models/moonshine/modular_moonshine.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_moonshine.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_moonshine.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...elf.proj_out      def set_output_embeddings(self, new_embeddings):         self.proj_out = new_embeddings      def...

[View in documentation](modeling_moonshine.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_moonshine.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...      self.groupnorm = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=1e-5)          self.layers = nn.Mo...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_groups`

Occurrences: 1

Context: ..., stride=2)         self.groupnorm = nn.GroupNorm(num_groups=1, num_channels=embed_dim, eps=1e-5)          sel...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ..."""     Transformer encoder consisting of *config.num_hidden_layers* layers. Each layer is a [`MoonshineEncoderLayer`...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_key_value_heads`

Occurrences: 16

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_moonshine.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_moonshine.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...llable from typing import Optional, Union  import numpy as np import torch import torch.nn as nn  from tr...

[View in documentation](modeling_moonshine.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_moonshine.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_moonshine.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_moonshine.py_docs.md)

### `pad_head_dim_to_multiple_of`

Occurrences: 2

Context: ...e next specified multiple.         if self.config.pad_head_dim_to_multiple_of is not None:             target_multiple = self.c...

[View in documentation](modeling_moonshine.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_moonshine.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_moonshine.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `past_key_values`

Occurrences: 44

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_moonshine.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_moonshine.py_docs.md)

### `position_embeddings`

Occurrences: 14

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_moonshine.py_docs.md)

### `position_ids`

Occurrences: 32

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_moonshine.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_moonshine.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...Norm(config.hidden_size, bias=False)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, bias=False)   ...

[View in documentation](modeling_moonshine.py_docs.md)

### `post_init`

Occurrences: 4

Context: ... self.gradient_checkpointing = False         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_moonshine.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_moonshine.py_docs.md)

### `proj_out`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"proj_out.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_moonshine.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_moonshine.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half(q_rot) * sin)     ...

[View in documentation](modeling_moonshine.py_docs.md)

### `q_len`

Occurrences: 4

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len = hidden_states.shape[:-1]          query_states ...

[View in documentation](modeling_moonshine.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modeling_moonshine.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...         self.is_causal = is_causal          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_moonshine.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modeling_moonshine.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...   bsz, q_len = hidden_states.shape[:-1]          query_states = (             self.q_proj(hidden_states).view(b...

[View in documentation](modeling_moonshine.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: MoonshineConfig,...

[View in documentation](modeling_moonshine.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_moonshine.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_moonshine.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...puts = feature_extractor(ds[0]["audio"]["array"], return_tensors="pt")         >>> input_values = inputs.input_val...

[View in documentation](modeling_moonshine.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_moonshine.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_moonshine.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_moonshine.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_moonshine.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modeling_moonshine.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ... nn.LayerNorm(embed_dim, bias=False)         self.rotary_emb = MoonshineRotaryEmbedding(config=config)        ...

[View in documentation](modeling_moonshine.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ous()      return attn_output, attn_weights   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_moonshine.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.self_attention_cache          # use key_value_states if cross attentio...

[View in documentation](modeling_moonshine.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = MoonshineAttention(             config=config, ...

[View in documentation](modeling_moonshine.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_moonshine.py_docs.md)

### `sequence_length`

Occurrences: 21

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):                 Mask to avoid per...

[View in documentation](modeling_moonshine.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modeling_moonshine.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ings(self):         return self.proj_out      def set_output_embeddings(self, new_embeddings):         self.proj_out = ne...

[View in documentation](modeling_moonshine.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...tions=encoder_outputs.attentions,         )   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_moonshine.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_moonshine.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...scription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> transcription         'Mr. Q...

[View in documentation](modeling_moonshine.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_moonshine.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_moonshine.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_moonshine.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _no_split_modules = ["MoonshineEncoder...

[View in documentation](modeling_moonshine.py_docs.md)

### `target_head_dim`

Occurrences: 2

Context: ...lf.config.pad_head_dim_to_multiple_of             target_head_dim = target_multiple * ((self.head_dim + target_mult...

[View in documentation](modeling_moonshine.py_docs.md)

### `target_multiple`

Occurrences: 4

Context: ..._head_dim_to_multiple_of is not None:             target_multiple = self.config.pad_head_dim_to_multiple_of        ...

[View in documentation](modeling_moonshine.py_docs.md)

### `target_sequence_length`

Occurrences: 2

Context: ...on_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`):             Indices of positions of each inpu...

[View in documentation](modeling_moonshine.py_docs.md)

### `torch`

Occurrences: 123

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modeling_moonshine.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...al, Union  import numpy as np import torch import torch.nn as nn  from transformers.utils.generic import Out...

[View in documentation](modeling_moonshine.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/moonshine/modular_moonshine.py. #         ...

[View in documentation](modeling_moonshine.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...py as np import torch import torch.nn as nn  from transformers.utils.generic import OutputRecorder, check_model_inputs  from ....

[View in documentation](modeling_moonshine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_moonshine.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_moonshine.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_moonshine.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_moonshine.py_docs.md)

### `value_states`

Occurrences: 12

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_moonshine.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_moonshine.py_docs.md)

