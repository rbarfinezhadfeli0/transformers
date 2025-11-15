# Keywords: modeling_audioflamingo3.py

**File**: `src/transformers/models/audioflamingo3/modeling_audioflamingo3.py`
**Keywords extracted**: 192

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, EncoderDecoderC...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3`

Occurrences: 3

Context: ...ng(     custom_intro="""     The audio model from AudioFlamingo3 without any head or projection on top.     """ ) ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3Attention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class AudioFlamingo3Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3Config`

Occurrences: 5

Context: ...ausalLM from .configuration_audioflamingo3 import AudioFlamingo3Config, AudioFlamingo3EncoderConfig   logger = logging.g...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3Encoder`

Occurrences: 3

Context: ...ut any head or projection on top.     """ ) class AudioFlamingo3Encoder(AudioFlamingo3PreTrainedModel):     """     Audio...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3EncoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class AudioFlamingo3EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3ForConditionalGeneration`

Occurrences: 4

Context: ...ector and a Qwen2 language model.     """ ) class AudioFlamingo3ForConditionalGeneration(AudioFlamingo3PreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3MultiModalProjector`

Occurrences: 2

Context: ...     return input_lengths, output_lengths   class AudioFlamingo3MultiModalProjector(nn.Module):     """     Audio adaptor (small MLP)...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3PreTrainedModel`

Occurrences: 4

Context: ...dden_states, attn_weights   @auto_docstring class AudioFlamingo3PreTrainedModel(PreTrainedModel):     config: AudioFlamingo3Confi...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AudioSkills`

Occurrences: 2

Context: ...  "path": "https://huggingface.co/datasets/nvidia/AudioSkills/resolve/main/assets/t_837b89f2-26aa-4ee2-bdf6-f73...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 1

Context: ...rray into                 `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the mel features,...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel, AutoModelForCausalLM from .configuration_audiofl...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...rs import AudioFlamingo3ForConditionalGeneration, AutoProcessor          >>> model_id = "nvidia/audio-flamingo-3-...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `AvgPool`

Occurrences: 1

Context: ...ayer(hidden_states, attention_mask)[0]          # AvgPool (time/2) + LayerNorm         hidden_states = hidd...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, CausalLMOutputWithPast from ...modeling_utils im...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `DynamicCache`

Occurrences: 1

Context: ...decoder model is being used. Otherwise we'll get `DynamicCache`         if past_key_values is not None and isins...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ion from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `FloatTensor`

Occurrences: 11

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import eager_mask, padding_...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes the output length ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...s.requires_grad_(False)          self.layers = nn.ModuleList([AudioFlamingo3EncoderLayer(config) for _ in rang...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 1

Context: ...into a tensor of type `torch.FloatTensor`. See [`~WhisperFeatureExtractor.__call__`]             input_features_mask (`torc...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(         self,         embed_dim: int,         nu...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `_freeze_parameters`

Occurrences: 1

Context: ...inal processing         self.post_init()      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 1

Context: ...dden_states,         )      # Ignore copy     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...s,         >>>     tokenize=True,         >>>     add_generation_prompt=True,         >>>     return_dict=True,         >...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... ],         >>> ]          >>> inputs = processor.apply_chat_template(         >>>     conversations,         >>>     t...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,         )         sel...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...tion": cache_position}                 )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...ne:         scaling = query.size(-1) ** -0.5      attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `audio_config`

Occurrences: 2

Context: ...    self.linear_1 = nn.Linear(             config.audio_config.hidden_size, config.text_config.hidden_size, bias...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `audio_embeds`

Occurrences: 8

Context: ... input_features_mask=input_features_mask)         audio_embeds = self.multi_modal_projector(encoder_output.last_...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `audio_features`

Occurrences: 2

Context: ...g.projector_bias         )      def forward(self, audio_features):         hidden_states = self.linear_1(audio_fea...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...     audio_token_mask = (input_ids == self.config.audio_token_id).unsqueeze(-1)             inputs_embeds = inputs...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `audio_token_mask`

Occurrences: 2

Context: ...en placeholders with audio embeddings             audio_token_mask = (input_ids == self.config.audio_token_id).unsqu...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `audio_tower`

Occurrences: 2

Context: ...size = config.text_config.vocab_size         self.audio_tower = AutoModel.from_config(config.audio_config)     ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `avg_pooler`

Occurrences: 2

Context: ...onfig.d_model)         # Ignore copy         self.avg_pooler = nn.AvgPool1d(2, stride=2)          self.gradien...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: AudioFlamingo3Config     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=500)          >>> decoded_outputs = processor.batch_decode(         >>>     outputs[:, inputs["input_ids"].s...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...   input_features (`torch.FloatTensor` of shape `(batch_size, feature_size, sequence_length)`):               ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                 past_key_values.is_updated[self.l...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, EncoderDecoderCache from ...generat...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel, AutoModelF...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.cross_attention_cache             else:                 past_key_values...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...y_values and is_updated:             # reuse k,v, cross_attentions             key_states = past_key_values.layers[s...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...# use key_value_states if cross attention         current_states = key_value_states if key_value_states is not Non...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...     _supports_sdpa = True   @auto_docstring(     custom_intro="""     The audio model from AudioFlamingo3 witho...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = AudioFlamingo3Attention...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `decoded_outputs`

Occurrences: 2

Context: ...nerate(**inputs, max_new_tokens=500)          >>> decoded_outputs = processor.batch_decode(         >>>     outputs...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map="auto")          >>> conversations = [         >>...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `eager_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import eager_mask, padding_mask_function from ...modeling_flash_att...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `embed_positions`

Occurrences: 3

Context: ...kernel_size=3, stride=2, padding=1)          self.embed_positions = nn.Embedding(self.max_source_positions, embed_d...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...amingo3EncoderLayer(config) for _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config....

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...ings.         """          # Encode audio         encoder_output = self.audio_tower(input_features, input_features...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `feature_sequence_length`

Occurrences: 2

Context: ...tures_mask (`torch.Tensor` of shape `(batch_size, feature_sequence_length)`):                 Mask to avoid performing atte...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Log-Mel feat...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `forward`

Occurrences: 6

Context: ... and "                 "will to errors during the forward call, if caching is used. Please make sure to pro...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...g.vocab_size         self.audio_tower = AutoModel.from_config(config.audio_config)         self.language_model ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...mingo-3-hf"         >>> processor = AutoProcessor.from_pretrained(model_id)         >>> model = AudioFlamingo3ForCo...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...return self.language_model.get_decoder()      def get_audio_features(         self, input_features: torch.FloatTensor,...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self.language_model.set_decoder(decoder)      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...alse         self._requires_grad = False      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g, AudioFlamingo3EncoderConfig   logger = logging.get_logger(__name__)   def eager_attention_forward(     modu...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_output_embeddings(self):         return self.language_model.get_out...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ..._pooler = nn.AvgPool1d(2, stride=2)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ar_1 = nn.Linear(             config.audio_config.hidden_size, config.text_config.hidden_size, bias=config.proj...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `hidden_states`

Occurrences: 52

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input`

Occurrences: 5

Context: ...key_value_states is not None          # determine input shapes         bsz, tgt_len = hidden_states.shape...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input_features`

Occurrences: 22

Context: ...udioFlamingo3EncoderConfig     main_input_name = "input_features"     input_modalities = "audio"     _no_split_mod...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input_features_lengths`

Occurrences: 4

Context: ... 1) // 2 + 1  # After conv2 downsampling          input_features_lengths = input_features_mask.sum(-1)         input_featu...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input_features_mask`

Occurrences: 18

Context: ...lf,         input_features: torch.Tensor,         input_features_mask: Optional[torch.Tensor] = None,     ):         r"...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input_lengths`

Occurrences: 5

Context: ...py     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...amingo3Config     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...type,         )          # Conv front-end         inputs_embeds = nn.functional.gelu(self.conv1(input_features)) ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         layer_idx: Optional[int] =...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `is_cross_attention`

Occurrences: 4

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ast_key_values, EncoderDecoderCache):             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=False)    ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...f.conv1 = nn.Conv1d(self.num_mel_bins, embed_dim, kernel_size=3, padding=1)         self.conv2 = nn.Conv1d(embe...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = past_key_values.layers[self.layer_idx].keys    ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `kv_length`

Occurrences: 1

Context: ...q_len, device=input_features.device),             kv_length=seq_len,             mask_function=padding_mask_f...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...del.from_config(config.audio_config)         self.language_model = AutoModelForCausalLM.from_config(config.text_co...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,         )      # Ignore copy     d...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ... = True,         is_causal: bool = False,         layer_idx: Optional[int] = None,         config: Optional[A...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ... _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)         # Ignore c...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... copy     config: AudioFlamingo3EncoderConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `mask_function`

Occurrences: 1

Context: ...vice),             kv_length=seq_len,             mask_function=padding_mask_function(input_features_mask),      ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...eze(-1)             inputs_embeds = inputs_embeds.masked_scatter(                 audio_token_mask.to(inputs_embed...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import eager_mask, padding_mask_function from ......

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...)          >>> outputs = model.generate(**inputs, max_new_tokens=500)          >>> decoded_outputs = processor.bat...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `max_source_positions`

Occurrences: 3

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_source_positions         self.embed_...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `model`

Occurrences: 10

Context: ...lead to different results (this is dependent from model         # to model, e.g. audioflamingo3 is one su...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...ConditionalGeneration, AutoProcessor          >>> model_id = "nvidia/audio-flamingo-3-hf"         >>> proces...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ..._position = kwargs.get("cache_position")          model_inputs = super().prepare_inputs_for_generation(*args, **...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ... import eager_mask, padding_mask_function from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, CausalLMOutputWithPast fr...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t BaseModelOutput, CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...alLM.from_config(config.text_config)         self.multi_modal_projector = AudioFlamingo3MultiModalProjector(config)      ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...          embed_dim = config.d_model         self.num_mel_bins = config.num_mel_bins         self.padding_idx = ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...ut_lengths = (input_lengths - 1) // 2 + 1         output_lengths = (input_lengths - 2) // 2 + 1         return inp...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ig.num_mel_bins         self.padding_idx = config.pad_token_id         self.max_source_positions = config.max_so...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...f.num_mel_bins = config.num_mel_bins         self.padding_idx = config.pad_token_id         self.max_source_pos...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `padding_mask_function`

Occurrences: 2

Context: ...ionMixin from ...masking_utils import eager_mask, padding_mask_function from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `past_key_values`

Occurrences: 18

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def _freeze_parameters(self):         for ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `post_lengths`

Occurrences: 3

Context: ...pooling (which is after attention blocks)         post_lengths = (input_features_mask.sum(-1) - 2) // 2 + 1     ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...kwargs,         )         return outputs      def prepare_inputs_for_generation(self, *args, **kwargs):         # Overwritten -- ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `projector_bias`

Occurrences: 2

Context: ...size, config.text_config.hidden_size, bias=config.projector_bias         )         self.act = ACT2FN[config.projec...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...r_bias         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         q_input_shape = (bsz, tgt_len, -1, self.head_dim)          # Sc...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...caling (1.0) in the attention call below.         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...ositions, embed_dim)         self.embed_positions.requires_grad_(False)          self.layers = nn.ModuleList([Audi...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...>     add_generation_prompt=True,         >>>     return_dict=True,         >>> ).to(model.device)          >>>...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.conv1 = nn.Conv1d(self.num...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.self_attention_cache          # use key_value_states if cross attentio...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    self.embed_dim = config.d_model          self.self_attn = AudioFlamingo3Attention(             embed_dim=...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...            config=config,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...FloatTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Log-Mel features extracted fr...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `set_decoder`

Occurrences: 2

Context: ...el.set_output_embeddings(new_embeddings)      def set_decoder(self, decoder):         self.language_model.set_d...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...f.language_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...>>     outputs[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True         >>> )         >>> print(decoded_outp...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["AudioFlamingo3At...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...          config.audio_config.hidden_size, config.text_config.hidden_size, bias=config.projector_bias         )...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         q_input_shape ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `torch`

Occurrences: 50

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/audioflamingo3/modular_audioflamingo3.py. ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ar(embed_dim, embed_dim, bias=False)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `valid_mask`

Occurrences: 2

Context: ...input_features_mask.sum(-1) - 2) // 2 + 1         valid_mask = torch.arange(audio_embeds.shape[1], device=post...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 past_key_values.is_upd...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.vocab_size = config.text_config.vocab_size         self.audi...

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...er_idx is None and is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_audioflamingo3.py_docs.md)

### `waveform`

Occurrences: 3

Context: ...mpute and pad                 these features from waveform input.             input_features_mask (`torch.Fl...

[View in documentation](modeling_audioflamingo3.py_docs.md)

