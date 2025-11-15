# Keywords: modeling_voxtral.py

**File**: `src/transformers/models/voxtral/modeling_voxtral.py`
**Keywords extracted**: 177

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_voxtral.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_voxtral.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...rray into                 `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the mel features,...

[View in documentation](modeling_voxtral.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...eric import check_model_inputs from ..auto import AutoModel, AutoModelForCausalLM from .configuration_voxtral...

[View in documentation](modeling_voxtral.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...nsformers import VoxtralForConditionalGeneration, AutoProcessor         >>> import torch          >>> device = "c...

[View in documentation](modeling_voxtral.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast ...

[View in documentation](modeling_voxtral.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_utils im...

[View in documentation](modeling_voxtral.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_voxtral.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... math import warnings from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_voxtral.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_voxtral.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...cated. Please use `get_audio_features` instead.", FutureWarning         )         return self.get_audio_features(...

[View in documentation](modeling_voxtral.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_voxtral.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_voxtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_voxtral.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_voxtral.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...         Args:             input_features (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_le...

[View in documentation](modeling_voxtral.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...s.requires_grad_(False)          self.layers = nn.ModuleList([VoxtralEncoderLayer(config) for _ in range(confi...

[View in documentation](modeling_voxtral.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_voxtral.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_voxtral.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_voxtral.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_voxtral.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class VoxtralAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralConfig`

Occurrences: 5

Context: ...delForCausalLM from .configuration_voxtral import VoxtralConfig, VoxtralEncoderConfig   logger = logging.get_logg...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralEncoder`

Occurrences: 2

Context: ...oder, which is a Whisper encoder.     """ ) class VoxtralEncoder(VoxtralPreTrainedModel):     """     Transformer ...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralEncoderConfig`

Occurrences: 4

Context: ...from .configuration_voxtral import VoxtralConfig, VoxtralEncoderConfig   logger = logging.get_logger(__name__)   def eag...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralEncoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class VoxtralEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralForConditionalGeneration`

Occurrences: 4

Context: ...ector and a LLama language model.     """ ) class VoxtralForConditionalGeneration(VoxtralPreTrainedModel, GenerationMixin):     _ke...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralMultiModalProjector`

Occurrences: 2

Context: ...     return input_lengths, output_lengths   class VoxtralMultiModalProjector(nn.Module):     def __init__(self, config: Voxtra...

[View in documentation](modeling_voxtral.py_docs.md)

### `VoxtralPreTrainedModel`

Occurrences: 4

Context: ...dden_states, attn_weights   @auto_docstring class VoxtralPreTrainedModel(PreTrainedModel):     config: VoxtralConfig     b...

[View in documentation](modeling_voxtral.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...into a tensor of type `torch.FloatTensor`. See [`~WhisperFeatureExtractor.__call__`]             attention_mask (`torch.Ten...

[View in documentation](modeling_voxtral.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(         self,         embed_dim: int,         nu...

[View in documentation](modeling_voxtral.py_docs.md)

### `_freeze_parameters`

Occurrences: 1

Context: ...inal processing         self.post_init()      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_voxtral.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 1

Context: ...dden_states,         )      # Ignore copy     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_voxtral.py_docs.md)

### `_shape`

Occurrences: 4

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_voxtral.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_voxtral.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_voxtral.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_voxtral.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...      }         ]          >>> inputs = processor.apply_chat_template(conversation)         >>> inputs = inputs.to(devi...

[View in documentation](modeling_voxtral.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,         )         sel...

[View in documentation](modeling_voxtral.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ape(self.v_proj(hidden_states), -1, bsz)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_voxtral.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_voxtral.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_voxtral.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...ne:         scaling = query.size(-1) ** -0.5      attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_config`

Occurrences: 3

Context: ...init__()         self.linear_1 = nn.Linear(config.audio_config.intermediate_size, config.text_config.hidden_size...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_embeds`

Occurrences: 4

Context: ...lf.config.audio_config.intermediate_size)         audio_embeds = self.multi_modal_projector(audio_hidden_states)...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_features`

Occurrences: 2

Context: ...g.hidden_size, bias=False)      def forward(self, audio_features):         hidden_states = self.linear_1(audio_fea...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_hidden_states`

Occurrences: 4

Context: ...utputs = self.audio_tower(input_features)         audio_hidden_states = audio_outputs.last_hidden_state         audio_h...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ...        The audio embeddings.         """         audio_outputs = self.audio_tower(input_features)         audio_...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...     audio_token_mask = (input_ids == self.config.audio_token_id).unsqueeze(-1)             inputs_embeds = inputs...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_token_mask`

Occurrences: 2

Context: ...en placeholders with audio embeddings             audio_token_mask = (input_ids == self.config.audio_token_id).unsqu...

[View in documentation](modeling_voxtral.py_docs.md)

### `audio_tower`

Occurrences: 2

Context: ...size = config.text_config.vocab_size         self.audio_tower = AutoModel.from_config(config.audio_config)     ...

[View in documentation](modeling_voxtral.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_voxtral.py_docs.md)

### `avg_pooler`

Occurrences: 1

Context: ...onfig.d_model)         # Ignore copy         self.avg_pooler = nn.AvgPool1d(2, stride=2)          self.gradien...

[View in documentation](modeling_voxtral.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: VoxtralConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modeling_voxtral.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=30)         >>> processor.batch_decode(outputs[:, inputs.input_ids.shape[1]:], skip_spec...

[View in documentation](modeling_voxtral.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...    input_features (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_length)`):               ...

[View in documentation](modeling_voxtral.py_docs.md)

### `cache_position`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modeling_voxtral.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_voxtral.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_voxtral.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from ..auto import AutoModel, AutoModelForCausalL...

[View in documentation](modeling_voxtral.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_voxtral.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...er the License.  import math import warnings from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_voxtral.py_docs.md)

### `configuration_voxtral`

Occurrences: 1

Context: ...auto import AutoModel, AutoModelForCausalLM from .configuration_voxtral import VoxtralConfig, VoxtralEncoderConfig   logg...

[View in documentation](modeling_voxtral.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...n_compile_fullgraph = True   @auto_docstring(     custom_intro="""     The Voxtral encoder, which is a Whisper e...

[View in documentation](modeling_voxtral.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = VoxtralAttention(      ...

[View in documentation](modeling_voxtral.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...on.from_pretrained(repo_id, dtype=torch.bfloat16, device_map=device)          >>> conversation = [            ...

[View in documentation](modeling_voxtral.py_docs.md)

### `dude_where_is_my_car`

Occurrences: 1

Context: ...internal-testing/dummy-audio-samples/resolve/main/dude_where_is_my_car.wav",                     },                     ...

[View in documentation](modeling_voxtral.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_voxtral.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_voxtral.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ..._embeds = inputs_embeds.permute(0, 2, 1)          embed_pos = self.embed_positions.weight         hidden_stat...

[View in documentation](modeling_voxtral.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...kernel_size=3, stride=2, padding=1)          self.embed_positions = nn.Embedding(self.max_source_positions, embed_d...

[View in documentation](modeling_voxtral.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_voxtral.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_voxtral.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_voxtral.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...ropout, training=self.training)          for idx, encoder_layer in enumerate(self.layers):             layer_outp...

[View in documentation](modeling_voxtral.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_voxtral.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Vox...

[View in documentation](modeling_voxtral.py_docs.md)

### `expected_seq_length`

Occurrences: 4

Context: ... mel spectrogram are ignored.         """         expected_seq_length = self.config.max_source_positions * self.conv1.s...

[View in documentation](modeling_voxtral.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...atures (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Float values...

[View in documentation](modeling_voxtral.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_voxtral.py_docs.md)

### `forward`

Occurrences: 6

Context: ... and "                 "will to errors during the forward call, if caching is used. Please make sure to pro...

[View in documentation](modeling_voxtral.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...g.vocab_size         self.audio_tower = AutoModel.from_config(config.audio_config)         self.language_model ...

[View in documentation](modeling_voxtral.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...i-3B-2507"          >>> processor = AutoProcessor.from_pretrained(repo_id)         >>> model = VoxtralForConditiona...

[View in documentation](modeling_voxtral.py_docs.md)

### `get_audio_embeds`

Occurrences: 2

Context: ...dden_states)         return audio_embeds      def get_audio_embeds(self, input_features: torch.FloatTensor):        ...

[View in documentation](modeling_voxtral.py_docs.md)

### `get_audio_features`

Occurrences: 4

Context: ...return self.language_model.get_decoder()      def get_audio_features(self, input_features: torch.FloatTensor):        ...

[View in documentation](modeling_voxtral.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self.language_model.set_decoder(decoder)      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modeling_voxtral.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...alse         self._requires_grad = False      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modeling_voxtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...alConfig, VoxtralEncoderConfig   logger = logging.get_logger(__name__)   def eager_attention_forward(     modu...

[View in documentation](modeling_voxtral.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_output_embeddings(self):         return self.language_model.get_out...

[View in documentation](modeling_voxtral.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ..._pooler = nn.AvgPool1d(2, stride=2)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_voxtral.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_voxtral.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...udio_config.intermediate_size, config.text_config.hidden_size, bias=False)         self.act = ACT2FN[config.pro...

[View in documentation](modeling_voxtral.py_docs.md)

### `hidden_states`

Occurrences: 50

Context: ...tiguous()      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_voxtral.py_docs.md)

### `input`

Occurrences: 5

Context: ...             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, embed_dim...

[View in documentation](modeling_voxtral.py_docs.md)

### `input_features`

Occurrences: 25

Context: ...nfig: VoxtralEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"     _no_split_mod...

[View in documentation](modeling_voxtral.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_voxtral.py_docs.md)

### `input_lengths`

Occurrences: 5

Context: ...py     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modeling_voxtral.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...VoxtralConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_voxtral.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ...t.dtype, device=self.conv1.weight.device)         inputs_embeds = nn.functional.gelu(self.conv1(input_features)) ...

[View in documentation](modeling_voxtral.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...    self.linear_1 = nn.Linear(config.audio_config.intermediate_size, config.text_config.hidden_size, bias=False)     ...

[View in documentation](modeling_voxtral.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... torch          >>> device = "cuda" if torch.cuda.is_available() else "cpu"         >>> repo_id = "mistralai/Vox...

[View in documentation](modeling_voxtral.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         layer_idx: Optional[int] =...

[View in documentation](modeling_voxtral.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_voxtral.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=False)    ...

[View in documentation](modeling_voxtral.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...f.conv1 = nn.Conv1d(self.num_mel_bins, embed_dim, kernel_size=3, padding=1)         self.conv2 = nn.Conv1d(embe...

[View in documentation](modeling_voxtral.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...den_states) * self.scaling, tgt_len, bsz)         key_states = self._shape(self.k_proj(hidden_states), -1, bsz...

[View in documentation](modeling_voxtral.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...del.from_config(config.audio_config)         self.language_model = AutoModelForCausalLM.from_config(config.text_co...

[View in documentation](modeling_voxtral.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,         )      # Ignore copy     d...

[View in documentation](modeling_voxtral.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ... = True,         is_causal: bool = False,         layer_idx: Optional[int] = None,         config: Optional[V...

[View in documentation](modeling_voxtral.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ... _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)         # Ignore c...

[View in documentation](modeling_voxtral.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...oder_layer in enumerate(self.layers):             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_voxtral.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_voxtral.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... Ignore copy     config: VoxtralEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_voxtral.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...eze(-1)             inputs_embeds = inputs_embeds.masked_scatter(                 audio_token_mask.to(inputs_embed...

[View in documentation](modeling_voxtral.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math import warnings from collections.abc import Calla...

[View in documentation](modeling_voxtral.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...)          >>> outputs = model.generate(**inputs, max_new_tokens=30)         >>> processor.batch_decode(outputs[:,...

[View in documentation](modeling_voxtral.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_source_positions         self.embed_...

[View in documentation](modeling_voxtral.py_docs.md)

### `model`

Occurrences: 7

Context: ...lead to different results (this is dependent from model         # to model, e.g. whisper is one such case...

[View in documentation](modeling_voxtral.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ..._position = kwargs.get("cache_position")          model_inputs = super().prepare_inputs_for_generation(*args, **...

[View in documentation](modeling_voxtral.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_voxtral.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, ...

[View in documentation](modeling_voxtral.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_voxtral.py_docs.md)

### `modular_voxtral`

Occurrences: 2

Context: ...ly generated from src/transformers/models/voxtral/modular_voxtral.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_voxtral.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...alLM.from_config(config.text_config)         self.multi_modal_projector = VoxtralMultiModalProjector(config)          # I...

[View in documentation](modeling_voxtral.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modeling_voxtral.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_voxtral.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...          embed_dim = config.d_model         self.num_mel_bins = config.num_mel_bins         self.padding_idx = ...

[View in documentation](modeling_voxtral.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_voxtral.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         **kwargs,     ) -> tuple[t...

[View in documentation](modeling_voxtral.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...ut_lengths = (input_lengths - 1) // 2 + 1         output_lengths = (input_lengths - 2) // 2 + 1         return inp...

[View in documentation](modeling_voxtral.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ig.num_mel_bins         self.padding_idx = config.pad_token_id         self.max_source_positions = config.max_so...

[View in documentation](modeling_voxtral.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...f.num_mel_bins = config.num_mel_bins         self.padding_idx = config.pad_token_id         self.max_source_pos...

[View in documentation](modeling_voxtral.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...modules = None     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modeling_voxtral.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_voxtral.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def _freeze_parameters(self):         for ...

[View in documentation](modeling_voxtral.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...kwargs,         )         return outputs      def prepare_inputs_for_generation(self, *args, **kwargs):         # Overwritten -- ...

[View in documentation](modeling_voxtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_voxtral.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...ize, bias=False)         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(config.text_co...

[View in documentation](modeling_voxtral.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_voxtral.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...caling (1.0) in the attention call below.         query_states = self._shape(self.q_proj(hidden_states) * self.s...

[View in documentation](modeling_voxtral.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ... torch.cuda.is_available() else "cpu"         >>> repo_id = "mistralai/Voxtral-Mini-3B-2507"          >>> p...

[View in documentation](modeling_voxtral.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_voxtral.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...ositions, embed_dim)         self.embed_positions.requires_grad_(False)          self.layers = nn.ModuleList([Voxt...

[View in documentation](modeling_voxtral.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.conv1 = nn.Conv1d(self.num...

[View in documentation](modeling_voxtral.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    self.embed_dim = config.d_model          self.self_attn = VoxtralAttention(             embed_dim=self.em...

[View in documentation](modeling_voxtral.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...            config=config,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_voxtral.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modeling_voxtral.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ....LongTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Float values of mel features ...

[View in documentation](modeling_voxtral.py_docs.md)

### `set_decoder`

Occurrences: 2

Context: ...el.set_output_embeddings(new_embeddings)      def set_decoder(self, decoder):         self.language_model.set_d...

[View in documentation](modeling_voxtral.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modeling_voxtral.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...f.language_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modeling_voxtral.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ch_decode(outputs[:, inputs.input_ids.shape[1]:], skip_special_tokens=True)         ["This audio is a humorous conversa...

[View in documentation](modeling_voxtral.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_voxtral.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = None     _skip_key...

[View in documentation](modeling_voxtral.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...ear(config.audio_config.intermediate_size, config.text_config.hidden_size, bias=False)         self.act = ACT2F...

[View in documentation](modeling_voxtral.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ut shape: Batch x Time x Channel"""          bsz, tgt_len, _ = hidden_states.size()          # Scaling is s...

[View in documentation](modeling_voxtral.py_docs.md)

### `torch`

Occurrences: 43

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_voxtral.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/voxtral/modular_voxtral.py. #             ...

[View in documentation](modeling_voxtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_voxtral.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_voxtral.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ar(embed_dim, embed_dim, bias=False)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_voxtral.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...hape(self.k_proj(hidden_states), -1, bsz)         value_states = self._shape(self.v_proj(hidden_states), -1, bsz...

[View in documentation](modeling_voxtral.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.vocab_size = config.text_config.vocab_size         self.audi...

[View in documentation](modeling_voxtral.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...er_idx is None and is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_voxtral.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...imitations under the License.  import math import warnings from collections.abc import Callable from typing ...

[View in documentation](modeling_voxtral.py_docs.md)

