# Keywords: modular_audioflamingo3.py

**File**: `src/transformers/models/audioflamingo3/modular_audioflamingo3.py`
**Keywords extracted**: 109

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...masking_...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3`

Occurrences: 3

Context: ...ng(     custom_intro="""     The audio model from AudioFlamingo3 without any head or projection on top.     """ ) ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3Config`

Occurrences: 2

Context: ...erLayer from .configuration_audioflamingo3 import AudioFlamingo3Config   logger = logging.get_logger(__name__)   class A...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3Encoder`

Occurrences: 3

Context: ...ut any head or projection on top.     """ ) class AudioFlamingo3Encoder(Qwen2AudioEncoder):     """     AudioFlamingo3 en...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3EncoderLayer`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class AudioFlamingo3EncoderLayer(WhisperEncoderLayer):     pass   class AudioFlami...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3ForConditionalGeneration`

Occurrences: 5

Context: ...ector and a Qwen2 language model.     """ ) class AudioFlamingo3ForConditionalGeneration(VoxtralForConditionalGeneration):     _tp_plan = ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3MultiModalProjector`

Occurrences: 1

Context: ...ast_hidden_state=hidden_states,         )   class AudioFlamingo3MultiModalProjector(VoxtralMultiModalProjector):     """     Audio ad...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioFlamingo3PreTrainedModel`

Occurrences: 2

Context: ...coderLayer(WhisperEncoderLayer):     pass   class AudioFlamingo3PreTrainedModel(Qwen2AudioPreTrainedModel):     pass   @auto_docs...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AudioSkills`

Occurrences: 2

Context: ...  "path": "https://huggingface.co/datasets/nvidia/AudioSkills/resolve/main/assets/t_837b89f2-26aa-4ee2-bdf6-f73...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 1

Context: ...rray into                 `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the mel features,...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...rs import AudioFlamingo3ForConditionalGeneration, AutoProcessor          >>> model_id = "nvidia/audio-flamingo-3-...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `AvgPool`

Occurrences: 1

Context: ...ayer(hidden_states, attention_mask)[0]          # AvgPool (time/2) + LayerNorm         hidden_states = hidd...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...ing_mask_function from ...modeling_outputs import BaseModelOutput, CausalLMOutputWithPast from ...processing_utils ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...masking_utils import eager_mask, padding_...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...         Args:             input_features (`torch.FloatTensor` of shape `(batch_size, feature_size, sequence_le...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...der: Whisper encoder, average pool (time/2), then LayerNorm.     """      @can_return_tuple     def forward( ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         input_features: Optional[torch.F...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...ds      def get_audio_embeds(self):         raise NotImplementedError("This method is not supported for AudioFlamingo3F...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...imitations under the License.  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_audioflamingo3.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_audioflamingo3.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...lLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `VoxtralForConditionalGeneration`

Occurrences: 2

Context: ...edModel, ) from ..voxtral.modeling_voxtral import VoxtralForConditionalGeneration, VoxtralMultiModalProjector from ..whisper.modeli...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `VoxtralMultiModalProjector`

Occurrences: 2

Context: ...g_voxtral import VoxtralForConditionalGeneration, VoxtralMultiModalProjector from ..whisper.modeling_whisper import WhisperEnc...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `WhisperEncoderLayer`

Occurrences: 2

Context: ...lProjector from ..whisper.modeling_whisper import WhisperEncoderLayer from .configuration_audioflamingo3 import AudioFl...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 1

Context: ...into a tensor of type `torch.FloatTensor`. See [`~WhisperFeatureExtractor.__call__`]             input_features_mask (`torc...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...ey can replace `<sound>` tokens.     """      def __init__(self, config: AudioFlamingo3Config):         supe...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...s,         >>>     tokenize=True,         >>>     add_generation_prompt=True,         >>>     return_dict=True,         >...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... ],         >>> ]          >>> inputs = processor.apply_chat_template(         >>>     conversations,         >>>     t...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...device) < input_features_lengths[:, None]         attention_mask = eager_mask(             batch_size=batch_size, ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `audio_config`

Occurrences: 1

Context: ...    self.linear_1 = nn.Linear(             config.audio_config.hidden_size, config.text_config.hidden_size, bias...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `audio_embeds`

Occurrences: 8

Context: ... input_features_mask=input_features_mask)         audio_embeds = self.multi_modal_projector(encoder_output.last_...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...     audio_token_mask = (input_ids == self.config.audio_token_id).unsqueeze(-1)             inputs_embeds = inputs...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `audio_token_mask`

Occurrences: 2

Context: ...en placeholders with audio embeddings             audio_token_mask = (input_ids == self.config.audio_token_id).unsqu...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `audio_tower`

Occurrences: 1

Context: ...     # Encode audio         encoder_output = self.audio_tower(input_features, input_features_mask=input_feature...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..qwen2_audio.mod...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `avg_pooler`

Occurrences: 1

Context: ...tes.permute(0, 2, 1)         hidden_states = self.avg_pooler(hidden_states).permute(0, 2, 1)         hidden_st...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=500)          >>> decoded_outputs = processor.batch_decode(         >>>     outputs[:, inputs["input_ids"].s...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...   input_features (`torch.FloatTensor` of shape `(batch_size, feature_size, sequence_length)`):               ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...k(             batch_size=batch_size,             cache_position=torch.arange(seq_len, device=input_features.devic...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...masking_utils import eager_m...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..qwen2_audio.modeling_qwen2_audio ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...PreTrainedModel):     pass   @auto_docstring(     custom_intro="""     The audio model from AudioFlamingo3 witho...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `decoded_outputs`

Occurrences: 2

Context: ...nerate(**inputs, max_new_tokens=500)          >>> decoded_outputs = processor.batch_decode(         >>>     outputs...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map="auto")          >>> conversations = [         >>...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `eager_mask`

Occurrences: 2

Context: ...e_utils import Cache from ...masking_utils import eager_mask, padding_mask_function from ...modeling_outputs i...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...pout         hidden_states = inputs_embeds + self.embed_positions.weight         hidden_states = nn.functional.drop...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...ings.         """          # Encode audio         encoder_output = self.audio_tower(input_features, input_features...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `feature_sequence_length`

Occurrences: 2

Context: ...tures_mask (`torch.Tensor` of shape `(batch_size, feature_sequence_length)`):                 Mask to avoid performing atte...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Log-Mel feat...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `forward`

Occurrences: 2

Context: ...LayerNorm.     """      @can_return_tuple     def forward(         self,         input_features: torch.Tens...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...mingo-3-hf"         >>> processor = AutoProcessor.from_pretrained(model_id)         >>> model = AudioFlamingo3ForCo...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `get_audio_embeds`

Occurrences: 1

Context: ...eds.device)]         return audio_embeds      def get_audio_embeds(self):         raise NotImplementedError("This me...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...onfig):         super().__init__(config)      def get_audio_features(         self, input_features: torch.FloatTensor,...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if input_features is not No...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...o3 import AudioFlamingo3Config   logger = logging.get_logger(__name__)   class AudioFlamingo3EncoderLayer(Whis...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ar_1 = nn.Linear(             config.audio_config.hidden_size, config.text_config.hidden_size, bias=config.proj...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `hidden_states`

Occurrences: 12

Context: ..., 2, 1)          # Add positions, dropout         hidden_states = inputs_embeds + self.embed_positions.weight    ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `input`

Occurrences: 3

Context: ... pad                 these features from waveform input.             input_features_mask (`torch.FloatTen...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `input_features`

Occurrences: 21

Context: ...turn_tuple     def forward(         self,         input_features: torch.Tensor,         input_features_mask: Optio...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `input_features_lengths`

Occurrences: 4

Context: ... 1) // 2 + 1  # After conv2 downsampling          input_features_lengths = input_features_mask.sum(-1)         input_featu...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `input_features_mask`

Occurrences: 18

Context: ...lf,         input_features: torch.Tensor,         input_features_mask: Optional[torch.Tensor] = None,     ):         r"...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...type,         )          # Conv front-end         inputs_embeds = nn.functional.gelu(self.conv1(input_features)) ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `kv_length`

Occurrences: 1

Context: ...q_len, device=input_features.device),             kv_length=seq_len,             mask_function=padding_mask_f...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...)          outputs: CausalLMOutputWithPast = self.language_model(             inputs_embeds=inputs_embeds,        ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,         )   class AudioFlamingo3Mu...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...es).permute(0, 2, 1)         hidden_states = self.layer_norm(hidden_states)          return BaseModelOutput(  ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `mask_function`

Occurrences: 1

Context: ...vice),             kv_length=seq_len,             mask_function=padding_mask_function(input_features_mask),      ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...eze(-1)             inputs_embeds = inputs_embeds.masked_scatter(                 audio_token_mask.to(inputs_embed...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...masking_utils import eager_mask, padding_mask_function from ......

[View in documentation](modular_audioflamingo3.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...)          >>> outputs = model.generate(**inputs, max_new_tokens=500)          >>> decoded_outputs = processor.bat...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...ConditionalGeneration, AutoProcessor          >>> model_id = "nvidia/audio-flamingo-3-hf"         >>> proces...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ..._position = kwargs.get("cache_position")          model_inputs = super().prepare_inputs_for_generation(*args, **...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ... import eager_mask, padding_mask_function from ...modeling_outputs import BaseModelOutput, CausalLMOutputWithPast fr...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `modeling_voxtral`

Occurrences: 1

Context: ...,     Qwen2AudioPreTrainedModel, ) from ..voxtral.modeling_voxtral import VoxtralForConditionalGeneration, VoxtralMu...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `modeling_whisper`

Occurrences: 1

Context: ...ration, VoxtralMultiModalProjector from ..whisper.modeling_whisper import WhisperEncoderLayer from .configuration_au...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...=input_features_mask)         audio_embeds = self.multi_modal_projector(encoder_output.last_hidden_state)          # Mask...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `padding_mask_function`

Occurrences: 2

Context: ...rt Cache from ...masking_utils import eager_mask, padding_mask_function from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `post_lengths`

Occurrences: 3

Context: ...pooling (which is after attention blocks)         post_lengths = (input_features_mask.sum(-1) - 2) // 2 + 1     ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...kwargs,         )         return outputs      def prepare_inputs_for_generation(self, *args, **kwargs):         # Overwritten -- ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t BaseModelOutput, CausalLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `projector_bias`

Occurrences: 2

Context: ...size, config.text_config.hidden_size, bias=config.projector_bias         )         self.act = ACT2FN[config.projec...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...r_bias         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...>     add_generation_prompt=True,         >>>     return_dict=True,         >>> ).to(model.device)          >>>...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...     batch_size = input_features.shape[0]         seq_len = (input_features.shape[-1] - 1) // 2 + 1  # Afte...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...FloatTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Log-Mel features extracted fr...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...>>     outputs[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True         >>> )         >>> print(decoded_outp...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...          config.audio_config.hidden_size, config.text_config.hidden_size, bias=config.projector_bias         )...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `torch`

Occurrences: 28

Context: ...ense.  from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AudioFlamingo3ForConditionalGeneration, Au...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `valid_mask`

Occurrences: 2

Context: ...input_features_mask.sum(-1) - 2) // 2 + 1         valid_mask = torch.arange(audio_embeds.shape[1], device=post...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_audioflamingo3.py_docs.md)

### `waveform`

Occurrences: 3

Context: ...mpute and pad                 these features from waveform input.             input_features_mask (`torch.Fl...

[View in documentation](modular_audioflamingo3.py_docs.md)

