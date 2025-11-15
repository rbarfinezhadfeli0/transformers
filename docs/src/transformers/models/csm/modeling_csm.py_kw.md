# Keywords: modeling_csm.py

**File**: `src/transformers/models/csm/modeling_csm.py`
**Keywords extracted**: 288

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_csm.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_csm.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from .configuration_csm import CsmConfig, CsmDept...

[View in documentation](modeling_csm.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ... transformers import CsmForConditionalGeneration, AutoProcessor         >>> from datasets import load_dataset, Au...

[View in documentation](modeling_csm.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ers.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_csm.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_csm.py_docs.md)

### `Cache`

Occurrences: 15

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_csm.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_csm.py_docs.md)

### `CsmAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class CsmAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_csm.py_docs.md)

### `CsmBackboneModel`

Occurrences: 3

Context: ...      return input_embeds   @auto_docstring class CsmBackboneModel(CsmPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_csm.py_docs.md)

### `CsmBackboneModelEmbeddings`

Occurrences: 2

Context: ...sition_ids")          return model_inputs   class CsmBackboneModelEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_csm.py_docs.md)

### `CsmCodebooksHead`

Occurrences: 4

Context: ...nit_weights(module)         if isinstance(module, CsmCodebooksHead):             num_codebooks = module.num_codebook...

[View in documentation](modeling_csm.py_docs.md)

### `CsmConfig`

Occurrences: 6

Context: ...o import AutoModel from .configuration_csm import CsmConfig, CsmDepthDecoderConfig from .generation_csm impor...

[View in documentation](modeling_csm.py_docs.md)

### `CsmDecoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class CsmDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_csm.py_docs.md)

### `CsmDepthDecoder`

Occurrences: 1

Context: ...s   @auto_docstring(     custom_intro="""     The CsmDepthDecoder Model transformer, with a [`CsmCodebooksHead`] on...

[View in documentation](modeling_csm.py_docs.md)

### `CsmDepthDecoderConfig`

Occurrences: 2

Context: ...toModel from .configuration_csm import CsmConfig, CsmDepthDecoderConfig from .generation_csm import CsmGenerationMixin   ...

[View in documentation](modeling_csm.py_docs.md)

### `CsmDepthDecoderForCausalLM`

Occurrences: 3

Context: ...es the first codebook head, etc.)     """ ) class CsmDepthDecoderForCausalLM(CsmPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_csm.py_docs.md)

### `CsmDepthDecoderModel`

Occurrences: 3

Context: ...config.initializer_range)   @auto_docstring class CsmDepthDecoderModel(CsmPreTrainedModel):     config: CsmDepthDecoderC...

[View in documentation](modeling_csm.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 4

Context: ...edicts the other codebook tokens.     """ ) class CsmForConditionalGeneration(CsmPreTrainedModel, CsmGenerationMixin):     _tie...

[View in documentation](modeling_csm.py_docs.md)

### `CsmGenerationMixin`

Occurrences: 2

Context: ...CsmDepthDecoderConfig from .generation_csm import CsmGenerationMixin   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_csm.py_docs.md)

### `CsmMLP`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class CsmMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_csm.py_docs.md)

### `CsmOutputWithPast`

Occurrences: 3

Context: ...the model autoregressive outputs.     """ ) class CsmOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_csm.py_docs.md)

### `CsmPreTrainedModel`

Occurrences: 6

Context: ...ific head on top.     """ ) @auto_docstring class CsmPreTrainedModel(PreTrainedModel):     config: CsmConfig     base_...

[View in documentation](modeling_csm.py_docs.md)

### `CsmProcessor`

Occurrences: 1

Context: ...repared using `output_labels=True` when calling [`CsmProcessor`].         logits_to_keep (`int` or `torch.Tensor...

[View in documentation](modeling_csm.py_docs.md)

### `CsmRMSNorm`

Occurrences: 6

Context: ...e   @use_kernel_forward_from_hub("RMSNorm") class CsmRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_csm.py_docs.md)

### `CsmRotaryEmbedding`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class CsmRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_csm.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_csm.py_docs.md)

### `FloatTensor`

Occurrences: 28

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_csm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_csm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨 # coding=utf-8 # Copyright 2025 Sesame and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_csm.py_docs.md)

### `LongTensor`

Occurrences: 27

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_csm.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_csm.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ig.backbone_hidden_size)         self.layers = nn.ModuleList(             [CsmDecoderLayer(config, layer_idx) ...

[View in documentation](modeling_csm.py_docs.md)

### `Optional`

Occurrences: 73

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_csm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_csm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_csm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_csm.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_csm.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_csm.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_csm.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_csm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_csm.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...b("RMSNorm") class CsmRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_csm.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...CsmAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_csm.py_docs.md)

### `_merge_input_ids_with_input_values`

Occurrences: 3

Context: ...super().save_pretrained(*args, **kwargs)      def _merge_input_ids_with_input_values(         self,         input_ids: Optional[torch....

[View in documentation](modeling_csm.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_csm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...        ...     )          >>> inputs = processor.apply_chat_template(         ...     conversation,         ...     to...

[View in documentation](modeling_csm.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_csm.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ...der_ignore_frames_idxs = (labels == -101).nonzero(as_tuple=True)                 labels_expanded[depth_decod...

[View in documentation](modeling_csm.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_csm.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_csm.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_csm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_csm.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_csm.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_csm.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_csm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_csm.py_docs.md)

### `audio_batch`

Occurrences: 2

Context: ...put_values_cutoffs[i + 1]                         audio_batch = batch_input_values[..., start_idx:end_idx]     ...

[View in documentation](modeling_csm.py_docs.md)

### `audio_codes`

Occurrences: 1

Context: ...                     codebook_ids = codec_outputs.audio_codes.transpose(1, -1)                         audio_to...

[View in documentation](modeling_csm.py_docs.md)

### `audio_codes_mask`

Occurrences: 3

Context: ...io_tokens_list]                 )                 audio_codes_mask = self.codec_model.get_audio_codes_mask(input_val...

[View in documentation](modeling_csm.py_docs.md)

### `audio_embeds`

Occurrences: 2

Context: ...n_mask = input_ids == audio_token_id              audio_embeds = self.backbone_model.embed_tokens(batched_audio_...

[View in documentation](modeling_csm.py_docs.md)

### `audio_eos_embeds`

Occurrences: 2

Context: ...g.codebook_eos_token_id             )             audio_eos_embeds = self.backbone_model.embed_tokens(audio_eos_fram...

[View in documentation](modeling_csm.py_docs.md)

### `audio_eos_frame_ids`

Occurrences: 3

Context: ...       # same for the audio eos token             audio_eos_frame_ids = (                 torch.ones((1, 1, self.config...

[View in documentation](modeling_csm.py_docs.md)

### `audio_eos_token_id`

Occurrences: 1

Context: ...  audio_eos_token_mask = input_ids == self.config.audio_eos_token_id             inputs_embeds[audio_eos_token_mask] =...

[View in documentation](modeling_csm.py_docs.md)

### `audio_eos_token_mask`

Occurrences: 4

Context: ...kens(audio_eos_frame_ids).squeeze(1)              audio_eos_token_mask = input_ids == self.config.audio_eos_token_id    ...

[View in documentation](modeling_csm.py_docs.md)

### `audio_lengths`

Occurrences: 6

Context: ...nal.pad(input_values_cutoffs, (1, 0))             audio_lengths = input_values_cutoffs[input_values_cutoffs >= 0]...

[View in documentation](modeling_csm.py_docs.md)

### `audio_sequence_length`

Occurrences: 1

Context: ... (`torch.Tensor` of shape `(batch_size, channels, audio_sequence_length)`):                 The audio input values to emb...

[View in documentation](modeling_csm.py_docs.md)

### `audio_token_id`

Occurrences: 5

Context: ...=====================================             audio_token_id = self.config.audio_token_id             audio_to...

[View in documentation](modeling_csm.py_docs.md)

### `audio_token_mask`

Occurrences: 3

Context: ...token_id = self.config.audio_token_id             audio_token_mask = input_ids == audio_token_id              audio_...

[View in documentation](modeling_csm.py_docs.md)

### `audio_tokens_list`

Occurrences: 4

Context: ...            with torch.no_grad():                 audio_tokens_list = []                 for batch_input_values, batc...

[View in documentation](modeling_csm.py_docs.md)

### `audio_tokens_offsets`

Occurrences: 2

Context: ..._size)         self.register_buffer(             "audio_tokens_offsets", torch.arange(config.num_codebooks) * config.voc...

[View in documentation](modeling_csm.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_hidden_size`

Occurrences: 4

Context: ...config.num_codebooks * config.vocab_size), config.backbone_hidden_size)         self.layers = nn.ModuleList(            ...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_hidden_states`

Occurrences: 3

Context: ...osition,             **kwargs,         )          backbone_hidden_states = backbone_outputs[0]         # Only compute nece...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_labels`

Occurrences: 2

Context: ...book as labels for the backbone model             backbone_labels = labels[:, :, 0]             backbone_loss = sel...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_last_hidden_state`

Occurrences: 12

Context: ...t_ids: Optional[torch.LongTensor] = None,         backbone_last_hidden_state: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_last_hidden_states`

Occurrences: 2

Context: ...s = train_mask.nonzero(as_tuple=True)             backbone_last_hidden_states = backbone_hidden_states[train_idxs[0], train_idx...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_logits`

Occurrences: 3

Context: ...(logits_to_keep, int) else logits_to_keep         backbone_logits = self.lm_head(backbone_hidden_states[:, slice_in...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_loss`

Occurrences: 7

Context: ..., sequence_length,         sequence_length)`.     backbone_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_model`

Occurrences: 7

Context: ...rationMixin):     _tied_weights_keys = {         "backbone_model.embed_tokens.embed_audio_tokens.weight": "depth_d...

[View in documentation](modeling_csm.py_docs.md)

### `backbone_outputs`

Occurrences: 5

Context: ...s["labels"]             input_ids = None          backbone_outputs = self.backbone_model(             input_ids=inpu...

[View in documentation](modeling_csm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: CsmConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modeling_csm.py_docs.md)

### `batch_input_values`

Occurrences: 2

Context: ...       audio_tokens_list = []                 for batch_input_values, batch_input_values_cutoffs in zip(input_values, ...

[View in documentation](modeling_csm.py_docs.md)

### `batch_input_values_cutoffs`

Occurrences: 7

Context: ...list = []                 for batch_input_values, batch_input_values_cutoffs in zip(input_values, input_values_cutoffs):      ...

[View in documentation](modeling_csm.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...tion).     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_csm.py_docs.md)

### `batched_audio_token_ids`

Occurrences: 3

Context: ...e[0] for el in audio_tokens_list)                 batched_audio_token_ids = torch.stack(                     [nn.functional...

[View in documentation](modeling_csm.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_csm.py_docs.md)

### `cache_position`

Occurrences: 43

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_csm.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_csm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_csm.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...> # ensure the audio is 24kHz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))          >>>...

[View in documentation](modeling_csm.py_docs.md)

### `causal_mask`

Occurrences: 6

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_csm.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ....nn as nn  from transformers.utils.generic import check_model_inputs  from ... import initialization as init from ...a...

[View in documentation](modeling_csm.py_docs.md)

### `codebook_eos_token_id`

Occurrences: 1

Context: ..., dtype=torch.long)                 * self.config.codebook_eos_token_id             )             audio_eos_embeds = self...

[View in documentation](modeling_csm.py_docs.md)

### `codebook_ids`

Occurrences: 2

Context: ...audio_batch.unsqueeze(0))                         codebook_ids = codec_outputs.audio_codes.transpose(1, -1)     ...

[View in documentation](modeling_csm.py_docs.md)

### `codebook_idx`

Occurrences: 3

Context: ...            nn.functional.linear(hidden_states[:, codebook_idx, :], codebook_weight[codebook_idx].T)            ...

[View in documentation](modeling_csm.py_docs.md)

### `codebook_idxs`

Occurrences: 4

Context: ...e)          if inputs_embeds is None:             codebook_idxs = torch.clamp(cache_position - 1, min=0)         ...

[View in documentation](modeling_csm.py_docs.md)

### `codebook_weight`

Occurrences: 4

Context: ...  seq_length = hidden_states.shape[1]             codebook_weight = self.weight[torch.arange(seq_length)]         e...

[View in documentation](modeling_csm.py_docs.md)

### `codebooks_head`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.codebooks_head = CsmCodebooksHead(config.hidden_size, config.num...

[View in documentation](modeling_csm.py_docs.md)

### `codec_config`

Occurrences: 1

Context: ...  self.codec_model = AutoModel.from_config(config.codec_config)         self.post_init()      def get_input_embe...

[View in documentation](modeling_csm.py_docs.md)

### `codec_model`

Occurrences: 4

Context: ..._config(config.depth_decoder_config)         self.codec_model = AutoModel.from_config(config.codec_config)     ...

[View in documentation](modeling_csm.py_docs.md)

### `codec_outputs`

Occurrences: 2

Context: ...s[..., start_idx:end_idx]                         codec_outputs = self.codec_model.encode(audio_batch.unsqueeze(0...

[View in documentation](modeling_csm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_csm.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_csm.py_docs.md)

### `configuration_csm`

Occurrences: 1

Context: ...tuple, logging from ..auto import AutoModel from .configuration_csm import CsmConfig, CsmDepthDecoderConfig from .gen...

[View in documentation](modeling_csm.py_docs.md)

### `create_causal_mask`

Occurrences: 3

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_csm.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for the model autoregressive o...

[View in documentation](modeling_csm.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_csm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_csm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...itionalGeneration, AutoProcessor         >>> from datasets import load_dataset, Audio          >>> model_id ...

[View in documentation](modeling_csm.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder`

Occurrences: 5

Context: ...e_model.embed_tokens.embed_audio_tokens.weight": "depth_decoder.model.embed_tokens.weight"     }      def __init_...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_`

Occurrences: 2

Context: ...depth decoder generation config         prefix = "depth_decoder_"         prefix_len = len(prefix)         depth_d...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_attentions`

Occurrences: 3

Context: ... plus the optional initial embedding outputs.     depth_decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_attrs`

Occurrences: 6

Context: ...ecoder_"         prefix_len = len(prefix)         depth_decoder_attrs = {             attr[prefix_len:]: value         ...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_config`

Occurrences: 1

Context: ... = CsmDepthDecoderForCausalLM._from_config(config.depth_decoder_config)         self.codec_model = AutoModel.from_config...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_hidden_states`

Occurrences: 3

Context: ...uggingface.co/docs/transformers/en/kv_cache).     depth_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_ignore_frames_idxs`

Occurrences: 3

Context: ...             # mask depth decoder                 depth_decoder_ignore_frames_idxs = (labels == -101).nonzero(as_tuple=True)        ...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_input_ids`

Occurrences: 4

Context: ...labels[:, :, 1:] == -100).all(dim=-1)             depth_decoder_input_ids = labels[train_mask][..., : self.config.num_codeb...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_labels`

Occurrences: 2

Context: ...[train_idxs[0], train_idxs[1] - 1, :]             depth_decoder_labels = labels[train_mask]              depth_decoder_o...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_logits`

Occurrences: 3

Context: ...token prediction) of the depth decoder model.     depth_decoder_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_loss`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     depth_decoder_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_outputs`

Occurrences: 11

Context: ... = None         depth_decoder_loss = None         depth_decoder_outputs = None         if labels is not None:            ...

[View in documentation](modeling_csm.py_docs.md)

### `depth_decoder_past_key_values`

Occurrences: 3

Context: ...es for each vocabulary token before SoftMax).     depth_decoder_past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_csm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map=torch_device)         >>> output = model(**inputs...

[View in documentation](modeling_csm.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_csm.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_csm.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_csm.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_csm.py_docs.md)

### `embed_audio_tokens`

Occurrences: 3

Context: ... config):         super().__init__()         self.embed_audio_tokens = nn.Embedding((config.num_codebooks * config.voc...

[View in documentation](modeling_csm.py_docs.md)

### `embed_text_tokens`

Occurrences: 2

Context: ...size, config.vocab_size, bias=False)         self.embed_text_tokens = nn.Embedding(config.text_vocab_size, config.hid...

[View in documentation](modeling_csm.py_docs.md)

### `embed_tokens`

Occurrences: 10

Context: ... self.vocab_size = config.vocab_size         self.embed_tokens = nn.Embedding((config.num_codebooks * config.voc...

[View in documentation](modeling_csm.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...h_input_values_cutoffs[i]                         end_idx = batch_input_values_cutoffs[i + 1]              ...

[View in documentation](modeling_csm.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_csm.py_docs.md)

### `forward`

Occurrences: 11

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_csm.py_docs.md)

### `from`

Occurrences: 30

Context: ...#           This file was automatically generated from src/transformers/models/csm/modular_csm.py. #    ...

[View in documentation](modeling_csm.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...oder_config)         self.codec_model = AutoModel.from_config(config.codec_config)         self.post_init()    ...

[View in documentation](modeling_csm.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...el.embed_tokens = value      @classmethod     def from_pretrained(cls, *args, **kwargs):         if kwargs.get("out...

[View in documentation](modeling_csm.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_csm.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...: value             for attr, value in vars(model.generation_config).items()             if attr.startswith(prefix)  ...

[View in documentation](modeling_csm.py_docs.md)

### `generation_csm`

Occurrences: 1

Context: ...csm import CsmConfig, CsmDepthDecoderConfig from .generation_csm import CsmGenerationMixin   logger = logging.get_...

[View in documentation](modeling_csm.py_docs.md)

### `get_audio_codes_mask`

Occurrences: 1

Context: ...              audio_codes_mask = self.codec_model.get_audio_codes_mask(input_values_mask)             # ================...

[View in documentation](modeling_csm.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...g.codec_config)         self.post_init()      def get_input_embeddings(self):         return self.backbone_model.embed_t...

[View in documentation](modeling_csm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._csm import CsmGenerationMixin   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_csm.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_csm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ... = CsmRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.inputs_embeds_projector = nn...

[View in documentation](modeling_csm.py_docs.md)

### `head_dim`

Occurrences: 17

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_csm.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_csm.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_csm.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...ch layer) of shape `(batch_size, sequence_length, hidden_size)`.          Hidden-states of the model at the out...

[View in documentation](modeling_csm.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_csm.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...hose are frames where the label is not uniformly `ignore_index` along the codebook dimension             train_m...

[View in documentation](modeling_csm.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...eneric import check_model_inputs  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_csm.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   @auto_docstring class CsmDepthDecoderModel(Csm...

[View in documentation](modeling_csm.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_csm.py_docs.md)

### `input_embeds`

Occurrences: 6

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_csm.py_docs.md)

### `input_ids`

Occurrences: 45

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         backb...

[View in documentation](modeling_csm.py_docs.md)

### `input_ids_are_first_codebook`

Occurrences: 2

Context: ...elf.embed_tokens(input_ids + offset)              input_ids_are_first_codebook = cache_position[0] == 0             if backbone_...

[View in documentation](modeling_csm.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...)          self.mlp = CsmMLP(config)         self.input_layernorm = CsmRMSNorm(config.hidden_size, eps=config.rms_n...

[View in documentation](modeling_csm.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: CsmConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_csm.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_csm.py_docs.md)

### `input_values`

Occurrences: 14

Context: ...the text prompt. Such input             requires `input_values` to be provided so that audio can be encoded in c...

[View in documentation](modeling_csm.py_docs.md)

### `input_values_cutoffs`

Occurrences: 14

Context: ...ut_values: Optional[torch.Tensor] = None,         input_values_cutoffs: Optional[torch.Tensor] = None,         labels: O...

[View in documentation](modeling_csm.py_docs.md)

### `input_values_mask`

Occurrences: 5

Context: ... if input_values is not None:             # infer input_values_mask             input_values_cutoffs = nn.functional....

[View in documentation](modeling_csm.py_docs.md)

### `inputs_embeds`

Occurrences: 47

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_csm.py_docs.md)

### `inputs_embeds_projector`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.inputs_embeds_projector = nn.Linear(config.backbone_hidden_size, config.h...

[View in documentation](modeling_csm.py_docs.md)

### `inputs_seq_length`

Occurrences: 2

Context: ...if past_key_values is not None else 0             inputs_seq_length = inputs_embeds.shape[1] if inputs_embeds is not ...

[View in documentation](modeling_csm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_csm.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ilon}"   class CsmRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_csm.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_csm.py_docs.md)

### `is_available`

Occurrences: 1

Context: ..."         >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu"          >>> processor = AutoProcess...

[View in documentation](modeling_csm.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_csm.py_docs.md)

### `is_compiling`

Occurrences: 2

Context: ...f position_ids is not None and not torch.compiler.is_compiling():             logger.warning_once(              ...

[View in documentation](modeling_csm.py_docs.md)

### `is_first_generation_step`

Occurrences: 2

Context: ...beds, cache_position, **kwargs         )          is_first_generation_step = model_inputs["cache_position"][0] == 0         ...

[View in documentation](modeling_csm.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_csm.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_csm.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_csm.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_csm.py_docs.md)

### `labels_expanded`

Occurrences: 5

Context: ...           if labels is not None:                 labels_expanded = labels.unsqueeze(-1).repeat(1, 1, self.config.n...

[View in documentation](modeling_csm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_csm.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...per"""      def __init__(self, config: CsmConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_csm.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modeling_csm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...n, AutoProcessor         >>> from datasets import load_dataset, Audio          >>> model_id = "sesame/csm-1b"   ...

[View in documentation](modeling_csm.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ..."output_loading_info", False):             model, loading_info = super().from_pretrained(*args, **kwargs)       ...

[View in documentation](modeling_csm.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_csm.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...els[..., 1:].contiguous()             loss = self.loss_function(                 logits=logits, labels=None, voca...

[View in documentation](modeling_csm.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_csm.py_docs.md)

### `max_audio_frames`

Occurrences: 2

Context: ...ens_list.append(codebook_ids[0])                  max_audio_frames = max(el.shape[0] for el in audio_tokens_list)   ...

[View in documentation](modeling_csm.py_docs.md)

### `max_num_audio`

Occurrences: 2

Context: ...es_cutoffs (`torch.Tensor` of shape `(batch_size, max_num_audio)`):                 The cutoffs of the audio inpu...

[View in documentation](modeling_csm.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_csm.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_csm.py_docs.md)

### `merged_inputs`

Occurrences: 6

Context: ..._inputs.get("inputs_embeds") is None:             merged_inputs = self._merge_input_ids_with_input_values(       ...

[View in documentation](modeling_csm.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_csm.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... datasets import load_dataset, Audio          >>> model_id = "sesame/csm-1b"         >>> torch_device = "cud...

[View in documentation](modeling_csm.py_docs.md)

### `model_inputs`

Occurrences: 9

Context: ...gTensor] = None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_csm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_csm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_csm.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_csm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_csm.py_docs.md)

### `modular_csm`

Occurrences: 2

Context: ...ically generated from src/transformers/models/csm/modular_csm.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_csm.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_csm.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_csm.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_csm.py_docs.md)

### `num_codebooks`

Occurrences: 19

Context: ...isinstance(module, CsmCodebooksHead):             num_codebooks = module.num_codebooks             for i in range...

[View in documentation](modeling_csm.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_csm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = CsmRMSNorm(config...

[View in documentation](modeling_csm.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_csm.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_csm.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_csm.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_csm.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_csm.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_csm.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_csm.py_docs.md)

### `output_labels`

Occurrences: 2

Context: ...)              Such labels can be prepared using `output_labels=True` when calling [`CsmProcessor`].         logi...

[View in documentation](modeling_csm.py_docs.md)

### `output_loading_info`

Occurrences: 2

Context: ...ned(cls, *args, **kwargs):         if kwargs.get("output_loading_info", False):             model, loading_info = super...

[View in documentation](modeling_csm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_csm.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_csm.py_docs.md)

### `past_key_values`

Occurrences: 48

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_csm.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_csm.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_csm.py_docs.md)

### `position_ids`

Occurrences: 44

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_csm.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_csm.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = CsmRMSNorm(config.hidden_size, eps=config.rms_n...

[View in documentation](modeling_csm.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_csm.py_docs.md)

### `prefix_len`

Occurrences: 2

Context: ... config         prefix = "depth_decoder_"         prefix_len = len(prefix)         depth_decoder_attrs = {    ...

[View in documentation](modeling_csm.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 4

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_csm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_csm.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_csm.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_csm.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_csm.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: CsmConfig, devic...

[View in documentation](modeling_csm.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_csm.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_csm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...n,         ...     tokenize=True,         ...     return_dict=True,         ...     output_labels=True,        ...

[View in documentation](modeling_csm.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...rnorm = CsmRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = CsmRMSNo...

[View in documentation](modeling_csm.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_csm.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_csm.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_csm.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_csm.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = CsmRotaryEmbedding(config=config)         self....

[View in documentation](modeling_csm.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...* self.up_proj(x))         return down_proj   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_csm.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...Hz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))          >>> conversation = []         >>...

[View in documentation](modeling_csm.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...o         else:             return model      def save_pretrained(self, *args, **kwargs):         # copy the depth ...

[View in documentation](modeling_csm.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = CsmAttention(config=config, layer_idx=layer_idx...

[View in documentation](modeling_csm.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_csm.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...):         if cache_position is None:             seq_length = hidden_states.shape[1]             codebook_wei...

[View in documentation](modeling_csm.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_csm.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ... return self.backbone_model.embed_tokens      def set_input_embeddings(self, value):         self.backbone_model.embed_t...

[View in documentation](modeling_csm.py_docs.md)

### `shift_labels`

Occurrences: 3

Context: ...= None         if labels is not None:             shift_labels = labels[..., 1:].contiguous()             loss =...

[View in documentation](modeling_csm.py_docs.md)

### `slice_indices`

Occurrences: 7

Context: ...enated backbone last hidden state                 slice_indices = slice(1, None)             else:               ...

[View in documentation](modeling_csm.py_docs.md)

### `speaker_id`

Occurrences: 3

Context: ... corresponding audio         >>> for text, audio, speaker_id in zip(ds[:4]["text"], ds[:4]["audio"], ds[:4]["s...

[View in documentation](modeling_csm.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...es_cutoffs.shape[0] - 1):                         start_idx = batch_input_values_cutoffs[i]                  ...

[View in documentation](modeling_csm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["CsmDecoderLayer"...

[View in documentation](modeling_csm.py_docs.md)

### `text_vocab_size`

Occurrences: 1

Context: ...     self.embed_text_tokens = nn.Embedding(config.text_vocab_size, config.hidden_size)         self.backbone_model ...

[View in documentation](modeling_csm.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...oder_attrs = self.depth_decoder.generation_config.to_diff_dict()         depth_decoder_attrs.pop("transformers_v...

[View in documentation](modeling_csm.py_docs.md)

### `torch`

Occurrences: 136

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modeling_csm.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from transformers.utils.generic import che...

[View in documentation](modeling_csm.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...       >>> model_id = "sesame/csm-1b"         >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu" ...

[View in documentation](modeling_csm.py_docs.md)

### `train_idxs`

Occurrences: 3

Context: ..._decoder_input_ids, (1, 0), value=0)              train_idxs = train_mask.nonzero(as_tuple=True)             b...

[View in documentation](modeling_csm.py_docs.md)

### `train_mask`

Occurrences: 4

Context: ...e_index` along the codebook dimension             train_mask = ~(labels[:, :, 1:] == -100).all(dim=-1)        ...

[View in documentation](modeling_csm.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/csm/modular_csm.py. #               Do NOT...

[View in documentation](modeling_csm.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ..., Union  import torch import torch.nn as nn  from transformers.utils.generic import check_model_inputs  from ... import initia...

[View in documentation](modeling_csm.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...g.to_diff_dict()         depth_decoder_attrs.pop("transformers_version", None)         for attr, value in depth_decoder_...

[View in documentation](modeling_csm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_csm.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_csm.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_csm.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_csm.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_csm.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_csm.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_csm.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_csm.py_docs.md)

### `vocab_size`

Occurrences: 24

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_csm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...torch.compiler.is_compiling():             logger.warning_once(                 "Custom `position_ids` were prov...

[View in documentation](modeling_csm.py_docs.md)

