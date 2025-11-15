# Keywords: modular_csm.py

**File**: `src/transformers/models/csm/modular_csm.py`
**Keywords extracted**: 216

---

## Keyword Index

### `AutoModel`

Occurrences: 2

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_csm.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ... transformers import CsmForConditionalGeneration, AutoProcessor         >>> from datasets import load_dataset, Au...

[View in documentation](modular_csm.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ers.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modular_csm.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_utils im...

[View in documentation](modular_csm.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_csm.py_docs.md)

### `CsmAttention`

Occurrences: 2

Context: ...  pass   class CsmMLP(LlamaMLP):     pass   class CsmAttention(LlamaAttention):     pass   class CsmDecoderLayer...

[View in documentation](modular_csm.py_docs.md)

### `CsmBackboneModel`

Occurrences: 3

Context: ...      return input_embeds   @auto_docstring class CsmBackboneModel(LlamaModel):     def __init__(self, config):     ...

[View in documentation](modular_csm.py_docs.md)

### `CsmBackboneModelEmbeddings`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class CsmBackboneModelEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_csm.py_docs.md)

### `CsmCodebooksHead`

Occurrences: 4

Context: ...nit_weights(module)         if isinstance(module, CsmCodebooksHead):             num_codebooks = module.num_codebook...

[View in documentation](modular_csm.py_docs.md)

### `CsmConfig`

Occurrences: 2

Context: ...nsformersKwargs, ) from .configuration_csm import CsmConfig, CsmDepthDecoderConfig from .generation_csm impor...

[View in documentation](modular_csm.py_docs.md)

### `CsmDecoderLayer`

Occurrences: 3

Context: ...ss CsmAttention(LlamaAttention):     pass   class CsmDecoderLayer(LlamaDecoderLayer):     pass   @auto_docstring(  ...

[View in documentation](modular_csm.py_docs.md)

### `CsmDepthDecoder`

Occurrences: 1

Context: ...s   @auto_docstring(     custom_intro="""     The CsmDepthDecoder Model transformer, with a [`CsmCodebooksHead`] on...

[View in documentation](modular_csm.py_docs.md)

### `CsmDepthDecoderConfig`

Occurrences: 2

Context: ...args, ) from .configuration_csm import CsmConfig, CsmDepthDecoderConfig from .generation_csm import CsmGenerationMixin   ...

[View in documentation](modular_csm.py_docs.md)

### `CsmDepthDecoderForCausalLM`

Occurrences: 3

Context: ...es the first codebook head, etc.)     """ ) class CsmDepthDecoderForCausalLM(LlamaForCausalLM, GenerationMixin):     _tied_wei...

[View in documentation](modular_csm.py_docs.md)

### `CsmDepthDecoderModel`

Occurrences: 3

Context: ...config.initializer_range)   @auto_docstring class CsmDepthDecoderModel(LlamaModel, CsmPreTrainedModel):     config: CsmD...

[View in documentation](modular_csm.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 4

Context: ...edicts the other codebook tokens.     """ ) class CsmForConditionalGeneration(CsmPreTrainedModel, CsmGenerationMixin):     _tie...

[View in documentation](modular_csm.py_docs.md)

### `CsmGenerationMixin`

Occurrences: 2

Context: ...CsmDepthDecoderConfig from .generation_csm import CsmGenerationMixin   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modular_csm.py_docs.md)

### `CsmMLP`

Occurrences: 1

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class CsmMLP(LlamaMLP):     pass   class CsmAttention(LlamaAtt...

[View in documentation](modular_csm.py_docs.md)

### `CsmOutputWithPast`

Occurrences: 3

Context: ...the model autoregressive outputs.     """ ) class CsmOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modular_csm.py_docs.md)

### `CsmPreTrainedModel`

Occurrences: 4

Context: ...ific head on top.     """ ) @auto_docstring class CsmPreTrainedModel(PreTrainedModel):     config: CsmConfig     base_...

[View in documentation](modular_csm.py_docs.md)

### `CsmProcessor`

Occurrences: 1

Context: ...repared using `output_labels=True` when calling [`CsmProcessor`].         logits_to_keep (`int` or `torch.Tensor...

[View in documentation](modular_csm.py_docs.md)

### `CsmRMSNorm`

Occurrences: 1

Context: ...correct naming when converting from modular class CsmRMSNorm(LlamaRMSNorm):     pass   class CsmRotaryEmbeddin...

[View in documentation](modular_csm.py_docs.md)

### `CsmRotaryEmbedding`

Occurrences: 1

Context: ... class CsmRMSNorm(LlamaRMSNorm):     pass   class CsmRotaryEmbedding(LlamaRotaryEmbedding):     pass   class CsmMLP(Ll...

[View in documentation](modular_csm.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_csm.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modular_csm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modular_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Sesame and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_csm.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...utoModel from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_csm.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaMLP,     LlamaMod...

[View in documentation](modular_csm.py_docs.md)

### `LlamaModel`

Occurrences: 3

Context: ...derLayer,     LlamaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_csm.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...  LlamaMLP,     LlamaModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     TransformersKwargs, ) from .configuration_cs...

[View in documentation](modular_csm.py_docs.md)

### `LongTensor`

Occurrences: 21

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         backbone_last_hidden_state: Opti...

[View in documentation](modular_csm.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_csm.py_docs.md)

### `Optional`

Occurrences: 52

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_csm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_csm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modular_csm.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modular_csm.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     TransformersKwargs, ) from .configuration_csm import CsmConfig, CsmD...

[View in documentation](modular_csm.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modular_csm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_csm.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...odel):     config: CsmDepthDecoderConfig      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_csm.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...CsmAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_csm.py_docs.md)

### `_merge_input_ids_with_input_values`

Occurrences: 3

Context: ...super().save_pretrained(*args, **kwargs)      def _merge_input_ids_with_input_values(         self,         input_ids: Optional[torch....

[View in documentation](modular_csm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...        ...     )          >>> inputs = processor.apply_chat_template(         ...     conversation,         ...     to...

[View in documentation](modular_csm.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ...der_ignore_frames_idxs = (labels == -101).nonzero(as_tuple=True)                 labels_expanded[depth_decod...

[View in documentation](modular_csm.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...tate: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_csm.py_docs.md)

### `audio_batch`

Occurrences: 2

Context: ...put_values_cutoffs[i + 1]                         audio_batch = batch_input_values[..., start_idx:end_idx]     ...

[View in documentation](modular_csm.py_docs.md)

### `audio_codes`

Occurrences: 1

Context: ...                     codebook_ids = codec_outputs.audio_codes.transpose(1, -1)                         audio_to...

[View in documentation](modular_csm.py_docs.md)

### `audio_codes_mask`

Occurrences: 3

Context: ...io_tokens_list]                 )                 audio_codes_mask = self.codec_model.get_audio_codes_mask(input_val...

[View in documentation](modular_csm.py_docs.md)

### `audio_embeds`

Occurrences: 2

Context: ...n_mask = input_ids == audio_token_id              audio_embeds = self.backbone_model.embed_tokens(batched_audio_...

[View in documentation](modular_csm.py_docs.md)

### `audio_eos_embeds`

Occurrences: 2

Context: ...g.codebook_eos_token_id             )             audio_eos_embeds = self.backbone_model.embed_tokens(audio_eos_fram...

[View in documentation](modular_csm.py_docs.md)

### `audio_eos_frame_ids`

Occurrences: 3

Context: ...       # same for the audio eos token             audio_eos_frame_ids = (                 torch.ones((1, 1, self.config...

[View in documentation](modular_csm.py_docs.md)

### `audio_eos_token_id`

Occurrences: 1

Context: ...  audio_eos_token_mask = input_ids == self.config.audio_eos_token_id             inputs_embeds[audio_eos_token_mask] =...

[View in documentation](modular_csm.py_docs.md)

### `audio_eos_token_mask`

Occurrences: 4

Context: ...kens(audio_eos_frame_ids).squeeze(1)              audio_eos_token_mask = input_ids == self.config.audio_eos_token_id    ...

[View in documentation](modular_csm.py_docs.md)

### `audio_lengths`

Occurrences: 6

Context: ...nal.pad(input_values_cutoffs, (1, 0))             audio_lengths = input_values_cutoffs[input_values_cutoffs >= 0]...

[View in documentation](modular_csm.py_docs.md)

### `audio_sequence_length`

Occurrences: 1

Context: ... (`torch.Tensor` of shape `(batch_size, channels, audio_sequence_length)`):                 The audio input values to emb...

[View in documentation](modular_csm.py_docs.md)

### `audio_token_id`

Occurrences: 5

Context: ...=====================================             audio_token_id = self.config.audio_token_id             audio_to...

[View in documentation](modular_csm.py_docs.md)

### `audio_token_mask`

Occurrences: 3

Context: ...token_id = self.config.audio_token_id             audio_token_mask = input_ids == audio_token_id              audio_...

[View in documentation](modular_csm.py_docs.md)

### `audio_tokens_list`

Occurrences: 4

Context: ...            with torch.no_grad():                 audio_tokens_list = []                 for batch_input_values, batc...

[View in documentation](modular_csm.py_docs.md)

### `audio_tokens_offsets`

Occurrences: 2

Context: ..._size)         self.register_buffer(             "audio_tokens_offsets", torch.arange(config.num_codebooks) * config.voc...

[View in documentation](modular_csm.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...s import Unpack from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modular_csm.py_docs.md)

### `backbone_hidden_size`

Occurrences: 4

Context: ...config.num_codebooks * config.vocab_size), config.backbone_hidden_size)         self.inputs_embeds_projector = nn.Linear...

[View in documentation](modular_csm.py_docs.md)

### `backbone_hidden_states`

Occurrences: 3

Context: ...osition,             **kwargs,         )          backbone_hidden_states = backbone_outputs[0]         # Only compute nece...

[View in documentation](modular_csm.py_docs.md)

### `backbone_labels`

Occurrences: 2

Context: ...book as labels for the backbone model             backbone_labels = labels[:, :, 0]             backbone_loss = sel...

[View in documentation](modular_csm.py_docs.md)

### `backbone_last_hidden_state`

Occurrences: 12

Context: ...t_ids: Optional[torch.LongTensor] = None,         backbone_last_hidden_state: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modular_csm.py_docs.md)

### `backbone_last_hidden_states`

Occurrences: 2

Context: ...s = train_mask.nonzero(as_tuple=True)             backbone_last_hidden_states = backbone_hidden_states[train_idxs[0], train_idx...

[View in documentation](modular_csm.py_docs.md)

### `backbone_logits`

Occurrences: 3

Context: ...(logits_to_keep, int) else logits_to_keep         backbone_logits = self.lm_head(backbone_hidden_states[:, slice_in...

[View in documentation](modular_csm.py_docs.md)

### `backbone_loss`

Occurrences: 7

Context: ..., sequence_length,         sequence_length)`.     backbone_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modular_csm.py_docs.md)

### `backbone_model`

Occurrences: 7

Context: ...rationMixin):     _tied_weights_keys = {         "backbone_model.embed_tokens.embed_audio_tokens.weight": "depth_d...

[View in documentation](modular_csm.py_docs.md)

### `backbone_outputs`

Occurrences: 5

Context: ...s["labels"]             input_ids = None          backbone_outputs = self.backbone_model(             input_ids=inpu...

[View in documentation](modular_csm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: CsmConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modular_csm.py_docs.md)

### `batch_input_values`

Occurrences: 2

Context: ...       audio_tokens_list = []                 for batch_input_values, batch_input_values_cutoffs in zip(input_values, ...

[View in documentation](modular_csm.py_docs.md)

### `batch_input_values_cutoffs`

Occurrences: 7

Context: ...list = []                 for batch_input_values, batch_input_values_cutoffs in zip(input_values, input_values_cutoffs):      ...

[View in documentation](modular_csm.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...tion).     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modular_csm.py_docs.md)

### `batched_audio_token_ids`

Occurrences: 3

Context: ...e[0] for el in audio_tokens_list)                 batched_audio_token_ids = torch.stack(                     [nn.functional...

[View in documentation](modular_csm.py_docs.md)

### `cache_position`

Occurrences: 28

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_csm.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...s  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_csm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from ..llam...

[View in documentation](modular_csm.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...> # ensure the audio is 24kHz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))          >>>...

[View in documentation](modular_csm.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...f.inputs_embeds_projector(inputs_embeds)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_csm.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ....nn as nn  from transformers.utils.generic import check_model_inputs  from ... import initialization as init from ...c...

[View in documentation](modular_csm.py_docs.md)

### `codebook_eos_token_id`

Occurrences: 1

Context: ..., dtype=torch.long)                 * self.config.codebook_eos_token_id             )             audio_eos_embeds = self...

[View in documentation](modular_csm.py_docs.md)

### `codebook_ids`

Occurrences: 2

Context: ...audio_batch.unsqueeze(0))                         codebook_ids = codec_outputs.audio_codes.transpose(1, -1)     ...

[View in documentation](modular_csm.py_docs.md)

### `codebook_idx`

Occurrences: 3

Context: ...            nn.functional.linear(hidden_states[:, codebook_idx, :], codebook_weight[codebook_idx].T)            ...

[View in documentation](modular_csm.py_docs.md)

### `codebook_idxs`

Occurrences: 4

Context: ...e)          if inputs_embeds is None:             codebook_idxs = torch.clamp(cache_position - 1, min=0)         ...

[View in documentation](modular_csm.py_docs.md)

### `codebook_weight`

Occurrences: 4

Context: ...  seq_length = hidden_states.shape[1]             codebook_weight = self.weight[torch.arange(seq_length)]         e...

[View in documentation](modular_csm.py_docs.md)

### `codebooks_head`

Occurrences: 2

Context: ...t__(config)         del self.lm_head         self.codebooks_head = CsmCodebooksHead(config.hidden_size, config.num...

[View in documentation](modular_csm.py_docs.md)

### `codec_config`

Occurrences: 1

Context: ...  self.codec_model = AutoModel.from_config(config.codec_config)         self.post_init()      def get_input_embe...

[View in documentation](modular_csm.py_docs.md)

### `codec_model`

Occurrences: 4

Context: ..._config(config.depth_decoder_config)         self.codec_model = AutoModel.from_config(config.codec_config)     ...

[View in documentation](modular_csm.py_docs.md)

### `codec_outputs`

Occurrences: 2

Context: ...s[..., start_idx:end_idx]                         codec_outputs = self.codec_model.encode(audio_batch.unsqueeze(0...

[View in documentation](modular_csm.py_docs.md)

### `configuration_csm`

Occurrences: 1

Context: ...aRotaryEmbedding,     TransformersKwargs, ) from .configuration_csm import CsmConfig, CsmDepthDecoderConfig from .gen...

[View in documentation](modular_csm.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_csm.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for the model autoregressive o...

[View in documentation](modular_csm.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_csm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_csm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...itionalGeneration, AutoProcessor         >>> from datasets import load_dataset, Audio          >>> model_id ...

[View in documentation](modular_csm.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder`

Occurrences: 5

Context: ...e_model.embed_tokens.embed_audio_tokens.weight": "depth_decoder.model.embed_tokens.weight"     }      def __init_...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_`

Occurrences: 2

Context: ...depth decoder generation config         prefix = "depth_decoder_"         prefix_len = len(prefix)         depth_d...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_attentions`

Occurrences: 3

Context: ... plus the optional initial embedding outputs.     depth_decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_attrs`

Occurrences: 6

Context: ...ecoder_"         prefix_len = len(prefix)         depth_decoder_attrs = {             attr[prefix_len:]: value         ...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_config`

Occurrences: 1

Context: ... = CsmDepthDecoderForCausalLM._from_config(config.depth_decoder_config)         self.codec_model = AutoModel.from_config...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_hidden_states`

Occurrences: 3

Context: ...uggingface.co/docs/transformers/en/kv_cache).     depth_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_ignore_frames_idxs`

Occurrences: 3

Context: ...             # mask depth decoder                 depth_decoder_ignore_frames_idxs = (labels == -101).nonzero(as_tuple=True)        ...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_input_ids`

Occurrences: 4

Context: ...labels[:, :, 1:] == -100).all(dim=-1)             depth_decoder_input_ids = labels[train_mask][..., : self.config.num_codeb...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_labels`

Occurrences: 2

Context: ...[train_idxs[0], train_idxs[1] - 1, :]             depth_decoder_labels = labels[train_mask]              depth_decoder_o...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_logits`

Occurrences: 3

Context: ...token prediction) of the depth decoder model.     depth_decoder_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_loss`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     depth_decoder_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_outputs`

Occurrences: 11

Context: ... = None         depth_decoder_loss = None         depth_decoder_outputs = None         if labels is not None:            ...

[View in documentation](modular_csm.py_docs.md)

### `depth_decoder_past_key_values`

Occurrences: 3

Context: ...es for each vocabulary token before SoftMax).     depth_decoder_past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modular_csm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map=torch_device)         >>> output = model(**inputs...

[View in documentation](modular_csm.py_docs.md)

### `embed_audio_tokens`

Occurrences: 3

Context: ... config):         super().__init__()         self.embed_audio_tokens = nn.Embedding((config.num_codebooks * config.voc...

[View in documentation](modular_csm.py_docs.md)

### `embed_text_tokens`

Occurrences: 2

Context: ...size, config.vocab_size, bias=False)         self.embed_text_tokens = nn.Embedding(config.text_vocab_size, config.hid...

[View in documentation](modular_csm.py_docs.md)

### `embed_tokens`

Occurrences: 9

Context: ...g):         super().__init__(config)         self.embed_tokens = nn.Embedding((config.num_codebooks * config.voc...

[View in documentation](modular_csm.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...h_input_values_cutoffs[i]                         end_idx = batch_input_values_cutoffs[i + 1]              ...

[View in documentation](modular_csm.py_docs.md)

### `forward`

Occurrences: 7

Context: ...@check_model_inputs()     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_csm.py_docs.md)

### `from`

Occurrences: 23

Context: ...permissions and # limitations under the License.  from dataclasses import dataclass from typing import O...

[View in documentation](modular_csm.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...oder_config)         self.codec_model = AutoModel.from_config(config.codec_config)         self.post_init()    ...

[View in documentation](modular_csm.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...el.embed_tokens = value      @classmethod     def from_pretrained(cls, *args, **kwargs):         if kwargs.get("out...

[View in documentation](modular_csm.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...: value             for attr, value in vars(model.generation_config).items()             if attr.startswith(prefix)  ...

[View in documentation](modular_csm.py_docs.md)

### `generation_csm`

Occurrences: 1

Context: ...csm import CsmConfig, CsmDepthDecoderConfig from .generation_csm import CsmGenerationMixin   logger = logging.get_...

[View in documentation](modular_csm.py_docs.md)

### `get_audio_codes_mask`

Occurrences: 1

Context: ...              audio_codes_mask = self.codec_model.get_audio_codes_mask(input_values_mask)             # ================...

[View in documentation](modular_csm.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...g.codec_config)         self.post_init()      def get_input_embeddings(self):         return self.backbone_model.embed_t...

[View in documentation](modular_csm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._csm import CsmGenerationMixin   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modular_csm.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_csm.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ch layer) of shape `(batch_size, sequence_length, hidden_size)`.          Hidden-states of the model at the out...

[View in documentation](modular_csm.py_docs.md)

### `hidden_states`

Occurrences: 23

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modular_csm.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...hose are frames where the label is not uniformly `ignore_index` along the codebook dimension             train_m...

[View in documentation](modular_csm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...eneric import check_model_inputs  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_csm.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   @auto_docstring class CsmDepthDecoderModel(Lla...

[View in documentation](modular_csm.py_docs.md)

### `input_embeds`

Occurrences: 5

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_csm.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         backb...

[View in documentation](modular_csm.py_docs.md)

### `input_ids_are_first_codebook`

Occurrences: 2

Context: ...elf.embed_tokens(input_ids + offset)              input_ids_are_first_codebook = cache_position[0] == 0             if backbone_...

[View in documentation](modular_csm.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: CsmConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modular_csm.py_docs.md)

### `input_values`

Occurrences: 14

Context: ...the text prompt. Such input             requires `input_values` to be provided so that audio can be encoded in c...

[View in documentation](modular_csm.py_docs.md)

### `input_values_cutoffs`

Occurrences: 14

Context: ...ut_values: Optional[torch.Tensor] = None,         input_values_cutoffs: Optional[torch.Tensor] = None,         labels: O...

[View in documentation](modular_csm.py_docs.md)

### `input_values_mask`

Occurrences: 5

Context: ... if input_values is not None:             # infer input_values_mask             input_values_cutoffs = nn.functional....

[View in documentation](modular_csm.py_docs.md)

### `inputs_embeds`

Occurrences: 38

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_csm.py_docs.md)

### `inputs_embeds_projector`

Occurrences: 2

Context: ..._size), config.backbone_hidden_size)         self.inputs_embeds_projector = nn.Linear(config.backbone_hidden_size, config.h...

[View in documentation](modular_csm.py_docs.md)

### `inputs_seq_length`

Occurrences: 2

Context: ...if past_key_values is not None else 0             inputs_seq_length = inputs_embeds.shape[1] if inputs_embeds is not ...

[View in documentation](modular_csm.py_docs.md)

### `is_available`

Occurrences: 1

Context: ..."         >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu"          >>> processor = AutoProcess...

[View in documentation](modular_csm.py_docs.md)

### `is_compiling`

Occurrences: 2

Context: ...f position_ids is not None and not torch.compiler.is_compiling():             logger.warning_once(              ...

[View in documentation](modular_csm.py_docs.md)

### `is_first_generation_step`

Occurrences: 2

Context: ...beds, cache_position, **kwargs         )          is_first_generation_step = model_inputs["cache_position"][0] == 0         ...

[View in documentation](modular_csm.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modular_csm.py_docs.md)

### `labels_expanded`

Occurrences: 5

Context: ...           if labels is not None:                 labels_expanded = labels.unsqueeze(-1).repeat(1, 1, self.config.n...

[View in documentation](modular_csm.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_csm.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...        super().__init__(config)         del self.lm_head         self.codebooks_head = CsmCodebooksHead(co...

[View in documentation](modular_csm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...n, AutoProcessor         >>> from datasets import load_dataset, Audio          >>> model_id = "sesame/csm-1b"   ...

[View in documentation](modular_csm.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ..."output_loading_info", False):             model, loading_info = super().from_pretrained(*args, **kwargs)       ...

[View in documentation](modular_csm.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_csm.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...els[..., 1:].contiguous()             loss = self.loss_function(                 logits=logits, labels=None, voca...

[View in documentation](modular_csm.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_csm.py_docs.md)

### `max_audio_frames`

Occurrences: 2

Context: ...ens_list.append(codebook_ids[0])                  max_audio_frames = max(el.shape[0] for el in audio_tokens_list)   ...

[View in documentation](modular_csm.py_docs.md)

### `max_num_audio`

Occurrences: 2

Context: ...es_cutoffs (`torch.Tensor` of shape `(batch_size, max_num_audio)`):                 The cutoffs of the audio inpu...

[View in documentation](modular_csm.py_docs.md)

### `merged_inputs`

Occurrences: 6

Context: ..._inputs.get("inputs_embeds") is None:             merged_inputs = self._merge_input_ids_with_input_values(       ...

[View in documentation](modular_csm.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... datasets import load_dataset, Audio          >>> model_id = "sesame/csm-1b"         >>> torch_device = "cud...

[View in documentation](modular_csm.py_docs.md)

### `model_inputs`

Occurrences: 9

Context: ...gTensor] = None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_csm.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...logging from ..auto import AutoModel from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_csm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_csm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_csm.py_docs.md)

### `modular`

Occurrences: 1

Context: ...ify names for correct naming when converting from modular class CsmRMSNorm(LlamaRMSNorm):     pass   class ...

[View in documentation](modular_csm.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    "attentions": CsmAttention,     }      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_csm.py_docs.md)

### `num_codebooks`

Occurrences: 19

Context: ...isinstance(module, CsmCodebooksHead):             num_codebooks = module.num_codebooks             for i in range...

[View in documentation](modular_csm.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modular_csm.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   for decoder_layer in self.layers[: self.config.num_hidden_layers]:             hidden_states = decoder_layer(     ...

[View in documentation](modular_csm.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modular_csm.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modular_csm.py_docs.md)

### `output_labels`

Occurrences: 2

Context: ...)              Such labels can be prepared using `output_labels=True` when calling [`CsmProcessor`].         logi...

[View in documentation](modular_csm.py_docs.md)

### `output_loading_info`

Occurrences: 2

Context: ...ned(cls, *args, **kwargs):         if kwargs.get("output_loading_info", False):             model, loading_info = super...

[View in documentation](modular_csm.py_docs.md)

### `past_key_values`

Occurrences: 31

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modular_csm.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_csm.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...osition_ids = cache_position.unsqueeze(0)         position_embeddings = self.rotary_emb(hidden_states, position_ids=pos...

[View in documentation](modular_csm.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_csm.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...del.from_config(config.codec_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_csm.py_docs.md)

### `prefix_len`

Occurrences: 2

Context: ... config         prefix = "depth_decoder_"         prefix_len = len(prefix)         depth_decoder_attrs = {    ...

[View in documentation](modular_csm.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 4

Context: ...elf.model = CsmDepthDecoderModel(config)      def prepare_inputs_for_generation(         self,         input_ids: torch.LongTenso...

[View in documentation](modular_csm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, a...

[View in documentation](modular_csm.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...fig.vocab_size), config.hidden_size)         self.register_buffer(             "audio_tokens_offsets", torch.arange...

[View in documentation](modular_csm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...n,         ...     tokenize=True,         ...     return_dict=True,         ...     output_labels=True,        ...

[View in documentation](modular_csm.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...n.unsqueeze(0)         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_csm.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...Hz         >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))          >>> conversation = []         >>...

[View in documentation](modular_csm.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...o         else:             return model      def save_pretrained(self, *args, **kwargs):         # copy the depth ...

[View in documentation](modular_csm.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...):         if cache_position is None:             seq_length = hidden_states.shape[1]             codebook_wei...

[View in documentation](modular_csm.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modular_csm.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ... return self.backbone_model.embed_tokens      def set_input_embeddings(self, value):         self.backbone_model.embed_t...

[View in documentation](modular_csm.py_docs.md)

### `shift_labels`

Occurrences: 3

Context: ...= None         if labels is not None:             shift_labels = labels[..., 1:].contiguous()             loss =...

[View in documentation](modular_csm.py_docs.md)

### `slice_indices`

Occurrences: 7

Context: ...enated backbone last hidden state                 slice_indices = slice(1, None)             else:               ...

[View in documentation](modular_csm.py_docs.md)

### `speaker_id`

Occurrences: 3

Context: ... corresponding audio         >>> for text, audio, speaker_id in zip(ds[:4]["text"], ds[:4]["audio"], ds[:4]["s...

[View in documentation](modular_csm.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...es_cutoffs.shape[0] - 1):                         start_idx = batch_input_values_cutoffs[i]                  ...

[View in documentation](modular_csm.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...uts()     @auto_docstring     def forward(self, **super_kwargs):         r"""         input_ids (`torch.LongTens...

[View in documentation](modular_csm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["CsmDecoderLayer"...

[View in documentation](modular_csm.py_docs.md)

### `text_vocab_size`

Occurrences: 1

Context: ...     self.embed_text_tokens = nn.Embedding(config.text_vocab_size, config.hidden_size)         self.backbone_model ...

[View in documentation](modular_csm.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...oder_attrs = self.depth_decoder.generation_config.to_diff_dict()         depth_decoder_attrs.pop("transformers_v...

[View in documentation](modular_csm.py_docs.md)

### `torch`

Occurrences: 83

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modular_csm.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from transformers.utils.generic import che...

[View in documentation](modular_csm.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...       >>> model_id = "sesame/csm-1b"         >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu" ...

[View in documentation](modular_csm.py_docs.md)

### `train_idxs`

Occurrences: 3

Context: ..._decoder_input_ids, (1, 0), value=0)              train_idxs = train_mask.nonzero(as_tuple=True)             b...

[View in documentation](modular_csm.py_docs.md)

### `train_mask`

Occurrences: 4

Context: ...e_index` along the codebook dimension             train_mask = ~(labels[:, :, 1:] == -100).all(dim=-1)        ...

[View in documentation](modular_csm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ..., Union  import torch import torch.nn as nn  from transformers.utils.generic import check_model_inputs  from ......

[View in documentation](modular_csm.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ..., Union  import torch import torch.nn as nn  from transformers.utils.generic import check_model_inputs  from ... import initia...

[View in documentation](modular_csm.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...g.to_diff_dict()         depth_decoder_attrs.pop("transformers_version", None)         for attr, value in depth_decoder_...

[View in documentation](modular_csm.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modular_csm.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modular_csm.py_docs.md)

### `vocab_size`

Occurrences: 18

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modular_csm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...torch.compiler.is_compiling():             logger.warning_once(                 "Custom `position_ids` were prov...

[View in documentation](modular_csm.py_docs.md)

