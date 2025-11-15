# Keywords: modular_voxtral.py

**File**: `src/transformers/models/voxtral/modular_voxtral.py`
**Keywords extracted**: 109

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modular_voxtral.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...rray into                 `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the mel features,...

[View in documentation](modular_voxtral.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...eric import check_model_inputs from ..auto import AutoModel, AutoModelForCausalLM from ..qwen2_audio.modeling...

[View in documentation](modular_voxtral.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...nsformers import VoxtralForConditionalGeneration, AutoProcessor         >>> import torch          >>> device = "c...

[View in documentation](modular_voxtral.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast ...

[View in documentation](modular_voxtral.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast from ...processing_utils ...

[View in documentation](modular_voxtral.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modular_voxtral.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...      and conversion into a tensor of type `torch.FloatTensor`. See [`~WhisperFeatureExtractor.__call__`]      ...

[View in documentation](modular_voxtral.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...cated. Please use `get_audio_features` instead.", FutureWarning         )         return self.get_audio_features(...

[View in documentation](modular_voxtral.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_voxtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_voxtral.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...         Args:             input_features (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_le...

[View in documentation](modular_voxtral.py_docs.md)

### `Optional`

Occurrences: 10

Context: ... the License.  import warnings from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_voxtral.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modular_voxtral.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...lLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_voxtral.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ape[-1] != expected_seq_length:             raise ValueError(                 f"Voxtral expects the mel input ...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralAttention`

Occurrences: 2

Context: ...onfiguration_voxtral import VoxtralConfig   class VoxtralAttention(Qwen2AudioAttention):     pass   class VoxtralEnc...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralConfig`

Occurrences: 2

Context: ...rainedModel, ) from .configuration_voxtral import VoxtralConfig   class VoxtralAttention(Qwen2AudioAttention):   ...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralEncoder`

Occurrences: 2

Context: ...oder, which is a Whisper encoder.     """ ) class VoxtralEncoder(Qwen2AudioEncoder):     _can_record_outputs = {  ...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralEncoderLayer`

Occurrences: 2

Context: ...lAttention(Qwen2AudioAttention):     pass   class VoxtralEncoderLayer(Qwen2AudioEncoderLayer):     pass   class Voxtral...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralForConditionalGeneration`

Occurrences: 4

Context: ...ector and a LLama language model.     """ ) class VoxtralForConditionalGeneration(VoxtralPreTrainedModel, GenerationMixin):     _ke...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralMultiModalProjector`

Occurrences: 2

Context: ...ast_hidden_state=hidden_states,         )   class VoxtralMultiModalProjector(nn.Module):     def __init__(self, config: Voxtra...

[View in documentation](modular_voxtral.py_docs.md)

### `VoxtralPreTrainedModel`

Occurrences: 3

Context: ...erLayer(Qwen2AudioEncoderLayer):     pass   class VoxtralPreTrainedModel(Qwen2AudioPreTrainedModel):     _supports_flex_at...

[View in documentation](modular_voxtral.py_docs.md)

### `WhisperEncoder`

Occurrences: 1

Context: ...e   # TODO: @eustlb, I would really prefer to use WhisperEncoder but it's messing with modular @auto_docstring(   ...

[View in documentation](modular_voxtral.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...into a tensor of type `torch.FloatTensor`. See [`~WhisperFeatureExtractor.__call__`]             attention_mask (`torch.Ten...

[View in documentation](modular_voxtral.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...ss VoxtralMultiModalProjector(nn.Module):     def __init__(self, config: VoxtralConfig):         super().__i...

[View in documentation](modular_voxtral.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...      }         ]          >>> inputs = processor.apply_chat_template(conversation)         >>> inputs = inputs.to(devi...

[View in documentation](modular_voxtral.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...rd(         self,         input_features,         attention_mask=None,         **kwargs: Unpack[TransformersKwargs...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_config`

Occurrences: 3

Context: ...init__()         self.linear_1 = nn.Linear(config.audio_config.intermediate_size, config.text_config.hidden_size...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_embeds`

Occurrences: 4

Context: ...lf.config.audio_config.intermediate_size)         audio_embeds = self.multi_modal_projector(audio_hidden_states)...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_features`

Occurrences: 2

Context: ...g.hidden_size, bias=False)      def forward(self, audio_features):         hidden_states = self.linear_1(audio_fea...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_hidden_states`

Occurrences: 4

Context: ...utputs = self.audio_tower(input_features)         audio_hidden_states = audio_outputs.last_hidden_state         audio_h...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ...        The audio embeddings.         """         audio_outputs = self.audio_tower(input_features)         audio_...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...     audio_token_mask = (input_ids == self.config.audio_token_id).unsqueeze(-1)             inputs_embeds = inputs...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_token_mask`

Occurrences: 2

Context: ...en placeholders with audio embeddings             audio_token_mask = (input_ids == self.config.audio_token_id).unsqu...

[View in documentation](modular_voxtral.py_docs.md)

### `audio_tower`

Occurrences: 2

Context: ...size = config.text_config.vocab_size         self.audio_tower = AutoModel.from_config(config.audio_config)     ...

[View in documentation](modular_voxtral.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modular_voxtral.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=30)         >>> processor.batch_decode(outputs[:, inputs.input_ids.shape[1]:], skip_spec...

[View in documentation](modular_voxtral.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...    input_features (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_length)`):               ...

[View in documentation](modular_voxtral.py_docs.md)

### `cache_position`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modular_voxtral.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modular_voxtral.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modular_voxtral.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from ..auto import AutoModel, AutoModelForCausalL...

[View in documentation](modular_voxtral.py_docs.md)

### `configuration_voxtral`

Occurrences: 1

Context: ...oderLayer,     Qwen2AudioPreTrainedModel, ) from .configuration_voxtral import VoxtralConfig   class VoxtralAttention(Qwe...

[View in documentation](modular_voxtral.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ut it's messing with modular @auto_docstring(     custom_intro="""     The Voxtral encoder, which is a Whisper e...

[View in documentation](modular_voxtral.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...on.from_pretrained(repo_id, dtype=torch.bfloat16, device_map=device)          >>> conversation = [            ...

[View in documentation](modular_voxtral.py_docs.md)

### `dude_where_is_my_car`

Occurrences: 1

Context: ...internal-testing/dummy-audio-samples/resolve/main/dude_where_is_my_car.wav",                     },                     ...

[View in documentation](modular_voxtral.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ..._embeds = inputs_embeds.permute(0, 2, 1)          embed_pos = self.embed_positions.weight         hidden_stat...

[View in documentation](modular_voxtral.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...embeds.permute(0, 2, 1)          embed_pos = self.embed_positions.weight         hidden_states = (inputs_embeds + e...

[View in documentation](modular_voxtral.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...ropout, training=self.training)          for idx, encoder_layer in enumerate(self.layers):             layer_outp...

[View in documentation](modular_voxtral.py_docs.md)

### `expected_seq_length`

Occurrences: 4

Context: ... mel spectrogram are ignored.         """         expected_seq_length = self.config.max_source_positions * self.conv1.s...

[View in documentation](modular_voxtral.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...atures (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Float values...

[View in documentation](modular_voxtral.py_docs.md)

### `forward`

Occurrences: 3

Context: ...erLayer,     }      @check_model_inputs()     def forward(         self,         input_features,         at...

[View in documentation](modular_voxtral.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...g.vocab_size         self.audio_tower = AutoModel.from_config(config.audio_config)         self.language_model ...

[View in documentation](modular_voxtral.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...i-3B-2507"          >>> processor = AutoProcessor.from_pretrained(repo_id)         >>> model = VoxtralForConditiona...

[View in documentation](modular_voxtral.py_docs.md)

### `get_audio_embeds`

Occurrences: 2

Context: ...dden_states)         return audio_embeds      def get_audio_embeds(self, input_features: torch.FloatTensor):        ...

[View in documentation](modular_voxtral.py_docs.md)

### `get_audio_features`

Occurrences: 4

Context: ...return self.language_model.get_decoder()      def get_audio_features(self, input_features: torch.FloatTensor):        ...

[View in documentation](modular_voxtral.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self.language_model.set_decoder(decoder)      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modular_voxtral.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modular_voxtral.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_output_embeddings(self):         return self.language_model.get_out...

[View in documentation](modular_voxtral.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...udio_config.intermediate_size, config.text_config.hidden_size, bias=False)         self.act = ACT2FN[config.pro...

[View in documentation](modular_voxtral.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...         "attentions": VoxtralAttention,         "hidden_states": VoxtralEncoderLayer,     }      @check_model_in...

[View in documentation](modular_voxtral.py_docs.md)

### `input`

Occurrences: 4

Context: ...but it is not used. By default the silence in the input log mel spectrogram are ignored.         """     ...

[View in documentation](modular_voxtral.py_docs.md)

### `input_features`

Occurrences: 24

Context: ...l_inputs()     def forward(         self,         input_features,         attention_mask=None,         **kwargs: U...

[View in documentation](modular_voxtral.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_voxtral.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ...t.dtype, device=self.conv1.weight.device)         inputs_embeds = nn.functional.gelu(self.conv1(input_features)) ...

[View in documentation](modular_voxtral.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...    self.linear_1 = nn.Linear(config.audio_config.intermediate_size, config.text_config.hidden_size, bias=False)     ...

[View in documentation](modular_voxtral.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... torch          >>> device = "cuda" if torch.cuda.is_available() else "cpu"         >>> repo_id = "mistralai/Vox...

[View in documentation](modular_voxtral.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...del.from_config(config.audio_config)         self.language_model = AutoModelForCausalLM.from_config(config.text_co...

[View in documentation](modular_voxtral.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,         )   class VoxtralMultiModa...

[View in documentation](modular_voxtral.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ... = layer_outputs[0]          hidden_states = self.layer_norm(hidden_states)          return BaseModelOutput(  ...

[View in documentation](modular_voxtral.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...oder_layer in enumerate(self.layers):             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modular_voxtral.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_voxtral.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...eze(-1)             inputs_embeds = inputs_embeds.masked_scatter(                 audio_token_mask.to(inputs_embed...

[View in documentation](modular_voxtral.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...)          >>> outputs = model.generate(**inputs, max_new_tokens=30)         >>> processor.batch_decode(outputs[:,...

[View in documentation](modular_voxtral.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...    """         expected_seq_length = self.config.max_source_positions * self.conv1.stride[0] * self.conv2.stride[0]    ...

[View in documentation](modular_voxtral.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ..._position = kwargs.get("cache_position")          model_inputs = super().prepare_inputs_for_generation(*args, **...

[View in documentation](modular_voxtral.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, ...

[View in documentation](modular_voxtral.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...alLM.from_config(config.text_config)         self.multi_modal_projector = VoxtralMultiModalProjector(config)          # I...

[View in documentation](modular_voxtral.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modular_voxtral.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_voxtral.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_voxtral.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_voxtral.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...kwargs,         )         return outputs      def prepare_inputs_for_generation(self, *args, **kwargs):         # Overwritten -- ...

[View in documentation](modular_voxtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_voxtral.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...ize, bias=False)         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(config.text_co...

[View in documentation](modular_voxtral.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ... torch.cuda.is_available() else "cpu"         >>> repo_id = "mistralai/Voxtral-Mini-3B-2507"          >>> p...

[View in documentation](modular_voxtral.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ....LongTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Float values of mel features ...

[View in documentation](modular_voxtral.py_docs.md)

### `set_decoder`

Occurrences: 2

Context: ...el.set_output_embeddings(new_embeddings)      def set_decoder(self, decoder):         self.language_model.set_d...

[View in documentation](modular_voxtral.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modular_voxtral.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...f.language_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modular_voxtral.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ch_decode(outputs[:, inputs.input_ids.shape[1]:], skip_special_tokens=True)         ["This audio is a humorous conversa...

[View in documentation](modular_voxtral.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...ear(config.audio_config.intermediate_size, config.text_config.hidden_size, bias=False)         self.act = ACT2F...

[View in documentation](modular_voxtral.py_docs.md)

### `torch`

Occurrences: 22

Context: ...rnings from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_voxtral.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import VoxtralForConditionalGeneration, AutoProce...

[View in documentation](modular_voxtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...itations under the License.  import warnings from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_voxtral.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_voxtral.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.vocab_size = config.text_config.vocab_size         self.audi...

[View in documentation](modular_voxtral.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ions and # limitations under the License.  import warnings from typing import Optional, Union  import torch ...

[View in documentation](modular_voxtral.py_docs.md)

