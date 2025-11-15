# Keywords: modeling_granite_speech.py

**File**: `src/transformers/models/granite_speech/modeling_granite_speech.py`
**Keywords extracted**: 180

---

## Keyword Index

### `AutoModel`

Occurrences: 2

Context: ...ng, is_peft_available, logging from ..auto import AutoModel, AutoModelForCausalLM from .configuration_granite...

[View in documentation](modeling_granite_speech.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...initialization as init from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_granite_speech.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...   # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()             loss = loss_fct(                 sh...

[View in documentation](modeling_granite_speech.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechCTCEncoder`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class GraniteSpeechCTCEncoder(nn.Module):     def __init__(self, config: Granit...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class GraniteSpeechCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechConfig`

Occurrences: 4

Context: ...ausalLM from .configuration_granite_speech import GraniteSpeechConfig, GraniteSpeechEncoderConfig   logger = logging.ge...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechConformerAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class GraniteSpeechConformerAttention(nn.Module):     """Attention for conformer blocks...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechConformerBlock`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class GraniteSpeechConformerBlock(nn.Module):     """Conformer block, consisting la...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechConformerConvModule`

Occurrences: 2

Context: ...)         return self.conv(hidden_states)   class GraniteSpeechConformerConvModule(nn.Module):     """Conformer conv module consisti...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechConformerDepthWiseConv1d`

Occurrences: 2

Context: ...res, :])         return self.dropout(out)   class GraniteSpeechConformerDepthWiseConv1d(nn.Module):     """Wrapper for padded 1D pointwis...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechConformerFeedForward`

Occurrences: 3

Context: ...https://github.com/lucidrains/conformer.git class GraniteSpeechConformerFeedForward(nn.Module):     """Feedforward module for conform...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechEncoderConfig`

Occurrences: 6

Context: ...ration_granite_speech import GraniteSpeechConfig, GraniteSpeechEncoderConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechEncoderProjector`

Occurrences: 3

Context: ...[torch.FloatTensor]] = None   ### Projector class GraniteSpeechEncoderProjector(nn.Module):     def __init__(self, config: Granit...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechForConditionalGeneration`

Occurrences: 2

Context: ...r, projector, and language model.     """ ) class GraniteSpeechForConditionalGeneration(GraniteSpeechPreTrainedModel, GenerationMixin):  ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `GraniteSpeechPreTrainedModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class GraniteSpeechPreTrainedModel(PreTrainedModel):     config: GraniteSpeechConfig...

[View in documentation](modeling_granite_speech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_granite_speech.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...    super().__init__()         self.pre_norm = nn.LayerNorm(config.hidden_dim)         self.up_proj = nn.Line...

[View in documentation](modeling_granite_speech.py_docs.md)

### `LlavaNext`

Occurrences: 1

Context: ...ocstring(     custom_intro="""     Base class for LlavaNext causal language model (or autoregressive) outputs...

[View in documentation](modeling_granite_speech.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         input_features: Optional[torch.F...

[View in documentation](modeling_granite_speech.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_granite_speech.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...g.hidden_dim, bias=True)         self.layers = nn.ModuleList([GraniteSpeechConformerBlock(config) for _ in ran...

[View in documentation](modeling_granite_speech.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_granite_speech.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_peft_avai...

[View in documentation](modeling_granite_speech.py_docs.md)

### `PrefixTuning`

Occurrences: 1

Context: ... attn mask in case it is longer, which happens in PrefixTuning with peft                 shift_attention_mask = ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_granite_speech.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ontext_size > self.max_pos_emb:             raise ValueError("Context size is either less than 0 or exceeds th...

[View in documentation](modeling_granite_speech.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...GraniteSpeechEncoderProjector(nn.Module):     def __init__(self, config: GraniteSpeechConfig):         super...

[View in documentation](modeling_granite_speech.py_docs.md)

### `_fix_state_dict_key_on_save`

Occurrences: 2

Context: ...nfig_loaded = prev_val      @staticmethod     def _fix_state_dict_key_on_save(key) -> tuple[str, bool]:         # save the mode...

[View in documentation](modeling_granite_speech.py_docs.md)

### `_fix_state_dict_keys_on_save`

Occurrences: 1

Context: ...rn key.replace(".base_layer", ""), False      def _fix_state_dict_keys_on_save(self, state_dict):         if is_peft_available a...

[View in documentation](modeling_granite_speech.py_docs.md)

### `_get_adapter_name`

Occurrences: 2

Context: ...ft_config_loaded:             adapter_name = self._get_adapter_name()             self.peft_config[adapter_name].base...

[View in documentation](modeling_granite_speech.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_granite_speech.py_docs.md)

### `adapter_config`

Occurrences: 1

Context: ...         # to make sure this does not pick up the adapter_config if in the future we use         # from_pretrained...

[View in documentation](modeling_granite_speech.py_docs.md)

### `adapter_name`

Occurrences: 2

Context: ...able and self._hf_peft_config_loaded:             adapter_name = self._get_adapter_name()             self.peft_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `attention_dists`

Occurrences: 10

Context: ...   def forward(self, hidden_states: torch.Tensor, attention_dists: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_granite_speech.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...ures_mask: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...          query_states, key_states, value_states, attn_mask=pos_attn, scale=self.scale             )         ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `audio_embeds`

Occurrences: 2

Context: ...features from the encoder / projector             audio_embeds = self.get_audio_features(input_features)        ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `audio_features`

Occurrences: 8

Context: ...             input_ids=input_ids,                 audio_features=audio_embeds,                 input_features_mask...

[View in documentation](modeling_granite_speech.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ...          is_audio_idx = input_ids == self.config.audio_token_id             llm_input_ids = input_ids.clone()    ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_peft_available, logging from ..auto import Au...

[View in documentation](modeling_granite_speech.py_docs.md)

### `base_layer`

Occurrences: 1

Context: ...ginal weights format         return key.replace(".base_layer", ""), False      def _fix_state_dict_keys_on_sav...

[View in documentation](modeling_granite_speech.py_docs.md)

### `base_model_name_or_path`

Occurrences: 1

Context: ...name()             self.peft_config[adapter_name].base_model_name_or_path = save_directory             super().save_pretrai...

[View in documentation](modeling_granite_speech.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...     )         self.silu = nn.SiLU()         self.batch_norm = nn.BatchNorm1d(inner_dim)         self.down_con...

[View in documentation](modeling_granite_speech.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...tion).     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_granite_speech.py_docs.md)

### `cache_position`

Occurrences: 7

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modeling_granite_speech.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...n  from ... import initialization as init from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_granite_speech.py_docs.md)

### `chan_in`

Occurrences: 3

Context: ...pointwise convolution."""      def __init__(self, chan_in: int, chan_out: int, kernel_size: int):         s...

[View in documentation](modeling_granite_speech.py_docs.md)

### `chan_out`

Occurrences: 2

Context: ...olution."""      def __init__(self, chan_in: int, chan_out: int, kernel_size: int):         super().__init__...

[View in documentation](modeling_granite_speech.py_docs.md)

### `config`

Occurrences: 79

Context: ...atTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the l...

[View in documentation](modeling_granite_speech.py_docs.md)

### `configuration_granite_speech`

Occurrences: 1

Context: ...auto import AutoModel, AutoModelForCausalLM from .configuration_granite_speech import GraniteSpeechConfig, GraniteSpeechEncoderC...

[View in documentation](modeling_granite_speech.py_docs.md)

### `context_size`

Occurrences: 15

Context: ...elf.max_pos_emb = config.max_pos_emb         self.context_size = config.context_size         self.num_heads = co...

[View in documentation](modeling_granite_speech.py_docs.md)

### `conv_expansion_factor`

Occurrences: 1

Context: ...()         inner_dim = config.hidden_dim * config.conv_expansion_factor          self.norm = nn.LayerNorm(config.hidden_d...

[View in documentation](modeling_granite_speech.py_docs.md)

### `conv_kernel_size`

Occurrences: 1

Context: ...        inner_dim,             kernel_size=config.conv_kernel_size,         )         self.silu = nn.SiLU()         ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for LlavaNext causal language ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...the License.  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... limitations under the License.  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_granite_speech.py_docs.md)

### `depth_conv`

Occurrences: 2

Context: ... 1)         self.glu = nn.GLU(dim=1)         self.depth_conv = GraniteSpeechConformerDepthWiseConv1d(         ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `dim_head`

Occurrences: 5

Context: ...   super().__init__()          inner_dim = config.dim_head * config.num_heads         self.max_pos_emb = con...

[View in documentation](modeling_granite_speech.py_docs.md)

### `disable_adapters`

Occurrences: 1

Context: ...adapters()             else:                 self.disable_adapters()         return super().generate(*args, input_fe...

[View in documentation](modeling_granite_speech.py_docs.md)

### `down_conv`

Occurrences: 2

Context: ...tch_norm = nn.BatchNorm1d(inner_dim)         self.down_conv = nn.Conv1d(inner_dim, config.hidden_dim, 1)     ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...dropout = nn.Dropout(config.dropout)         self.down_proj = nn.Linear(config.hidden_dim * config.feedforwar...

[View in documentation](modeling_granite_speech.py_docs.md)

### `downsample_rate`

Occurrences: 4

Context: ... config.projector_config.hidden_size         self.downsample_rate = config.downsample_rate         self.window_size...

[View in documentation](modeling_granite_speech.py_docs.md)

### `enable_adapters`

Occurrences: 1

Context: ... input_features is not None:                 self.enable_adapters()             else:                 self.disable_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ... encoder_hidden_states=hidden_states,             encoder_attention_mask=None,             return_dict=True,         )    ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `encoder_config`

Occurrences: 1

Context: ...    self.encoder = GraniteSpeechCTCEncoder(config.encoder_config)         self.projector = GraniteSpeechEncoderPro...

[View in documentation](modeling_granite_speech.py_docs.md)

### `encoder_embeds`

Occurrences: 2

Context: ...merged into the multimodal embeddings."""         encoder_embeds = self.encoder(input_features)         projected_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...             query_embeds=self.query,             encoder_hidden_states=hidden_states,             encoder_attention_mask...

[View in documentation](modeling_granite_speech.py_docs.md)

### `feedforward_mult`

Occurrences: 2

Context: ...ear(config.hidden_dim, config.hidden_dim * config.feedforward_mult)         self.silu = nn.SiLU()         self.dropo...

[View in documentation](modeling_granite_speech.py_docs.md)

### `forward`

Occurrences: 9

Context: ...en_size, config.text_config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_granite_speech.py_docs.md)

### `from`

Occurrences: 14

Context: ...and # limitations under the License.  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_granite_speech.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...2_qformer config         self.qformer = AutoModel.from_config(config.projector_config)         self.linear = nn...

[View in documentation](modeling_granite_speech.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... adapter_config if in the future we use         # from_pretrained or something similar, since that should be set by...

[View in documentation](modeling_granite_speech.py_docs.md)

### `generate`

Occurrences: 3

Context: ...,         )         return inputs_embeds      def generate(self, *args, **kwargs) -> torch.LongTensor:      ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...f.language_model.get_output_embeddings()      def get_audio_features(self, input_features: torch.Tensor) -> torch.Tens...

[View in documentation](modeling_granite_speech.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...el.set_output_embeddings(new_embeddings)      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_granite_speech.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ig, GraniteSpeechEncoderConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_granite_speech.py_docs.md)

### `get_merged_audio_embeddings`

Occurrences: 2

Context: ...e LLM embeddings             inputs_embeds = self.get_merged_audio_embeddings(                 input_ids=input_ids,            ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...lf.language_model.get_input_embeddings()      def get_output_embeddings(self):         return self.language_model.get_out...

[View in documentation](modeling_granite_speech.py_docs.md)

### `has_lora_adapter`

Occurrences: 1

Context: ...SpeechEncoderProjector(config)          if config.has_lora_adapter and not is_peft_available():             logger.w...

[View in documentation](modeling_granite_speech.py_docs.md)

### `hidden_dim`

Occurrences: 17

Context: ...t__()         self.pre_norm = nn.LayerNorm(config.hidden_dim)         self.up_proj = nn.Linear(config.hidden_d...

[View in documentation](modeling_granite_speech.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...hConfig):         super().__init__()         self.hidden_size = config.projector_config.hidden_size         sel...

[View in documentation](modeling_granite_speech.py_docs.md)

### `hidden_states`

Occurrences: 76

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_granite_speech.py_docs.md)

### `hidden_states_mid`

Occurrences: 4

Context: ...  if idx == self.num_layers // 2:                 hidden_states_mid = hidden_states.clone()                 hidden_st...

[View in documentation](modeling_granite_speech.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modeling_granite_speech.py_docs.md)

### `inner_dim`

Occurrences: 10

Context: ...coderConfig):         super().__init__()          inner_dim = config.dim_head * config.num_heads         self...

[View in documentation](modeling_granite_speech.py_docs.md)

### `input_dim`

Occurrences: 1

Context: ...lse)         self.input_linear = nn.Linear(config.input_dim, config.hidden_dim, bias=True)         self.layer...

[View in documentation](modeling_granite_speech.py_docs.md)

### `input_features`

Occurrences: 19

Context: ...ut_embeddings()      def get_audio_features(self, input_features: torch.Tensor) -> torch.Tensor:         """Get th...

[View in documentation](modeling_granite_speech.py_docs.md)

### `input_features_mask`

Occurrences: 9

Context: ...ures: Optional[torch.FloatTensor] = None,         input_features_mask: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_granite_speech.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_granite_speech.py_docs.md)

### `input_linear`

Occurrences: 2

Context: ..., attention_dists, persistent=False)         self.input_linear = nn.Linear(config.input_dim, config.hidden_dim, ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...rainedModel):     config: GraniteSpeechConfig     input_modalities = ["audio", "text"]      _supports_flash_attn = F...

[View in documentation](modeling_granite_speech.py_docs.md)

### `inputs_embeds`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_granite_speech.py_docs.md)

### `is_audio_idx`

Occurrences: 3

Context: ...             # Audio features will be masked into is_audio_idx indices later.             is_audio_idx = input_i...

[View in documentation](modeling_granite_speech.py_docs.md)

### `is_audio_index`

Occurrences: 4

Context: ...into the language embeddings.         """         is_audio_index = input_ids == self.config.audio_token_id        ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `is_peft_available`

Occurrences: 5

Context: ...TrainedModel from ...utils import auto_docstring, is_peft_available, logging from ..auto import AutoModel, AutoModelF...

[View in documentation](modeling_granite_speech.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...  def __init__(self, chan_in: int, chan_out: int, kernel_size: int):         super().__init__()         # Paddi...

[View in documentation](modeling_granite_speech.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...  query_states = self.to_q(hidden_states)         key_states, value_states = self.to_kv(hidden_states).chunk(2...

[View in documentation](modeling_granite_speech.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_granite_speech.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...del; don't need to consider it twice         self.language_model = AutoModelForCausalLM.from_config(config.text_co...

[View in documentation](modeling_granite_speech.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...uery_proj = self.linear(             query_output.last_hidden_state.view(batch_size, nblocks * self.window_size // se...

[View in documentation](modeling_granite_speech.py_docs.md)

### `llm_input_ids`

Occurrences: 5

Context: ...put_ids == self.config.audio_token_id             llm_input_ids = input_ids.clone()             llm_input_ids[is_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `lm_kwargs`

Occurrences: 2

Context: ..._to_keep: Union[int, torch.Tensor] = 0,         **lm_kwargs,     ) -> Union[tuple[torch.Tensor], GraniteSpeec...

[View in documentation](modeling_granite_speech.py_docs.md)

### `logits_to_keep`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modeling_granite_speech.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()             loss = loss_f...

[View in documentation](modeling_granite_speech.py_docs.md)

### `mask_value`

Occurrences: 2

Context: ...     mask[:remainder, :remainder] = 0             mask_value = -torch.finfo(pos_attn.dtype).max             po...

[View in documentation](modeling_granite_speech.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_attn.dtype).max             pos_attn[:, -1, :].masked_fill_(mask, mask_value)          with torch.nn.attentio...

[View in documentation](modeling_granite_speech.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...ures_mask]          inputs_embeds = inputs_embeds.masked_scatter(             special_audio_mask,             audi...

[View in documentation](modeling_granite_speech.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_granite_speech.py_docs.md)

### `max_pos_emb`

Occurrences: 6

Context: ...= config.dim_head * config.num_heads         self.max_pos_emb = config.max_pos_emb         self.context_size = ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward audio inputs to the model          model_inputs = self.language_model.prepare_inputs_for_generati...

[View in documentation](modeling_granite_speech.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...dings(value)      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modeling_granite_speech.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ow for this     _supports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_granite_speech.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...z, num_features, _ = hidden_states.shape          num_blocks = math.ceil(num_features / self.context_size)    ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `num_features`

Occurrences: 4

Context: ...tates = self.pre_norm(hidden_states)         bsz, num_features, _ = hidden_states.shape          num_blocks = ma...

[View in documentation](modeling_granite_speech.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ..._()          inner_dim = config.dim_head * config.num_heads         self.max_pos_emb = config.max_pos_emb    ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...peechConformerBlock(config) for _ in range(config.num_layers)])          self.out = nn.Linear(config.hidden_di...

[View in documentation](modeling_granite_speech.py_docs.md)

### `num_queries`

Occurrences: 2

Context: ...elf.window_size = config.window_size         self.num_queries = config.window_size // config.downsample_rate   ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `out_mid`

Occurrences: 2

Context: ...n_dim, config.output_dim, bias=True)         self.out_mid = nn.Linear(config.output_dim, config.hidden_dim,...

[View in documentation](modeling_granite_speech.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_granite_speech.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...   self.out = nn.Linear(config.hidden_dim, config.output_dim, bias=True)         self.out_mid = nn.Linear(conf...

[View in documentation](modeling_granite_speech.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_granite_speech.py_docs.md)

### `pad_offset`

Occurrences: 2

Context: ...t by one).         pad = kernel_size // 2         pad_offset = (kernel_size + 1) % 2         self.padding = (p...

[View in documentation](modeling_granite_speech.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_granite_speech.py_docs.md)

### `peft_config`

Occurrences: 2

Context: ..._name = self._get_adapter_name()             self.peft_config[adapter_name].base_model_name_or_path = save_dire...

[View in documentation](modeling_granite_speech.py_docs.md)

### `pos_attn`

Occurrences: 7

Context: ...tion_dists)         # alternative computation of `pos_attn` - for readability         # rel_pos_emb_expanded...

[View in documentation](modeling_granite_speech.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...nd reload the model!"             )          self.post_init()      def set_input_embeddings(self, value):    ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `post_norm`

Occurrences: 2

Context: ...teSpeechConformerFeedForward(config)         self.post_norm = nn.LayerNorm(config.hidden_dim)      def forwar...

[View in documentation](modeling_granite_speech.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ...rConfig):         super().__init__()         self.pre_norm = nn.LayerNorm(config.hidden_dim)         self.up...

[View in documentation](modeling_granite_speech.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_granite_speech.py_docs.md)

### `prev_val`

Occurrences: 2

Context: ...    # Then save the base model afterwards         prev_val = self._hf_peft_config_loaded         self._hf_pe...

[View in documentation](modeling_granite_speech.py_docs.md)

### `projected_embeds`

Occurrences: 2

Context: ...der_embeds = self.encoder(input_features)         projected_embeds = self.projector(encoder_embeds)         return p...

[View in documentation](modeling_granite_speech.py_docs.md)

### `projector_config`

Occurrences: 4

Context: ...er().__init__()         self.hidden_size = config.projector_config.hidden_size         self.downsample_rate = config...

[View in documentation](modeling_granite_speech.py_docs.md)

### `query_embeds`

Occurrences: 1

Context: ...         query_output = self.qformer(             query_embeds=self.query,             encoder_hidden_states=hid...

[View in documentation](modeling_granite_speech.py_docs.md)

### `query_output`

Occurrences: 2

Context: ...h_size * nblocks, self.window_size, dim)          query_output = self.qformer(             query_embeds=self.que...

[View in documentation](modeling_granite_speech.py_docs.md)

### `query_proj`

Occurrences: 2

Context: ...,             return_dict=True,         )         query_proj = self.linear(             query_output.last_hidd...

[View in documentation](modeling_granite_speech.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...0, 0, 0, self.context_size - remainder))          query_states = self.to_q(hidden_states)         key_states, va...

[View in documentation](modeling_granite_speech.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...g.context_size) + config.max_pos_emb         self.register_buffer("attention_dists", attention_dists, persistent=Fa...

[View in documentation](modeling_granite_speech.py_docs.md)

### `rel_pos_emb`

Occurrences: 6

Context: ...Linear(inner_dim, config.hidden_dim)         self.rel_pos_emb = nn.Embedding(2 * self.max_pos_emb + 1, self.dim...

[View in documentation](modeling_granite_speech.py_docs.md)

### `rel_pos_emb_expanded`

Occurrences: 2

Context: ...utation of `pos_attn` - for readability         # rel_pos_emb_expanded = rel_pos_emb.view([1, 1, 1] + list(rel_pos_emb.s...

[View in documentation](modeling_granite_speech.py_docs.md)

### `relpos_dist`

Occurrences: 2

Context: ...  seq = torch.arange(config.context_size)         relpos_dist = seq.view(-1, 1) - seq.view(1, -1)         atten...

[View in documentation](modeling_granite_speech.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...         encoder_attention_mask=None,             return_dict=True,         )         query_proj = self.linear(...

[View in documentation](modeling_granite_speech.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...eatures, **kwargs)      def save_pretrained(self, save_directory, *args, **kwargs):         # overwrite save_pretr...

[View in documentation](modeling_granite_speech.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...input_features=input_features, **kwargs)      def save_pretrained(self, save_directory, *args, **kwargs):         #...

[View in documentation](modeling_granite_speech.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...n.attention.SDPBackend.MATH):             out = F.scaled_dot_product_attention(                 query_states, key_states, value_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `sdpa_kernel`

Occurrences: 1

Context: ...ask, mask_value)          with torch.nn.attention.sdpa_kernel(torch.nn.attention.SDPBackend.MATH):             ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, seq_len, dim = hidden_states.size()         nblocks = mat...

[View in documentation](modeling_granite_speech.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...             )          self.post_init()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_granite_speech.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modeling_granite_speech.py_docs.md)

### `shift_attention_mask`

Occurrences: 3

Context: ...happens in PrefixTuning with peft                 shift_attention_mask = attention_mask[:, -(logits.shape[1] - 1) :].to(...

[View in documentation](modeling_granite_speech.py_docs.md)

### `shift_labels`

Occurrences: 3

Context: ...logits.device) != 0].contiguous()                 shift_labels = labels[..., 1:][shift_attention_mask.to(labels....

[View in documentation](modeling_granite_speech.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ...hape[1] - 1) :].to(logits.device)                 shift_logits = logits[..., :-1, :][shift_attention_mask.to(log...

[View in documentation](modeling_granite_speech.py_docs.md)

### `special_audio_mask`

Occurrences: 2

Context: ...e audio features into the text embeddings         special_audio_mask = is_audio_index.unsqueeze(-1)         audio_feat...

[View in documentation](modeling_granite_speech.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...False      def _fix_state_dict_keys_on_save(self, state_dict):         if is_peft_available and self._hf_peft_...

[View in documentation](modeling_granite_speech.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...inear(config.projector_config.hidden_size, config.text_config.hidden_size)      def forward(self, hidden_states...

[View in documentation](modeling_granite_speech.py_docs.md)

### `to_kv`

Occurrences: 2

Context: ...g.hidden_dim, inner_dim, bias=False)         self.to_kv = nn.Linear(config.hidden_dim, inner_dim * 2, bia...

[View in documentation](modeling_granite_speech.py_docs.md)

### `to_out`

Occurrences: 2

Context: ...dden_dim, inner_dim * 2, bias=False)         self.to_out = nn.Linear(inner_dim, config.hidden_dim)        ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `to_q`

Occurrences: 2

Context: ...rm = nn.LayerNorm(config.hidden_dim)         self.to_q = nn.Linear(config.hidden_dim, inner_dim, bias=Fa...

[View in documentation](modeling_granite_speech.py_docs.md)

### `torch`

Occurrences: 59

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_granite_speech.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_granite_speech.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_granite_speech.py_docs.md)

### `up_conv`

Occurrences: 2

Context: ...rm = nn.LayerNorm(config.hidden_dim)         self.up_conv = nn.Conv1d(config.hidden_dim, inner_dim * 2, 1) ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rm = nn.LayerNorm(config.hidden_dim)         self.up_proj = nn.Linear(config.hidden_dim, config.hidden_dim ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_granite_speech.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...es = self.to_q(hidden_states)         key_states, value_states = self.to_kv(hidden_states).chunk(2, dim=-1)     ...

[View in documentation](modeling_granite_speech.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_granite_speech.py_docs.md)

### `window_size`

Occurrences: 7

Context: ...sample_rate = config.downsample_rate         self.window_size = config.window_size         self.num_queries = c...

[View in documentation](modeling_granite_speech.py_docs.md)

