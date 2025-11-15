# Keywords: modeling_qwen2_audio.py

**File**: `src/transformers/models/qwen2_audio/modeling_qwen2_audio.py`
**Keywords extracted**: 238

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...Output, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import auto_docstr...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...import auto_docstring, logging from ..auto import AutoModel, AutoModelForCausalLM from .configuration_qwen2_a...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...port librosa         >>> from transformers import AutoProcessor, Qwen2AudioForConditionalGeneration          >>> ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_AT...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `BytesIO`

Occurrences: 4

Context: ...256.mp3"                 audio1, _ = librosa.load(BytesIO(urlopen(url1).read()), sr=processor.feature_extra...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...   # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()             loss = loss_fct(                 sh...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `FloatTensor`

Occurrences: 12

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...bidirectional_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes the output length ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...s.requires_grad_(False)          self.layers = nn.ModuleList([Qwen2AudioEncoderLayer(config) for _ in range(co...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen2Audio model."""  import math from collection...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2Audio`

Occurrences: 9

Context: ...s and # limitations under the License. """PyTorch Qwen2Audio model."""  import math from collections.abc impor...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Qwen2AudioAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Qwen2AudioCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioConfig`

Occurrences: 6

Context: ...orCausalLM from .configuration_qwen2_audio import Qwen2AudioConfig, Qwen2AudioEncoderConfig   logger = logging.get_l...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioEncoder`

Occurrences: 3

Context: ...per.WhisperEncoder with Whisper->Qwen2Audio class Qwen2AudioEncoder(Qwen2AudioPreTrainedModel):     """     Transform...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioEncoderLayer`

Occurrences: 4

Context: ...th Whisper->Qwen2Audio, WHISPER->QWEN2AUDIO class Qwen2AudioEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioForConditionalGeneration`

Occurrences: 4

Context: ...io backbone and a language model.     """ ) class Qwen2AudioForConditionalGeneration(Qwen2AudioPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioMultiModalProjector`

Occurrences: 2

Context: ...     return input_lengths, output_lengths   class Qwen2AudioMultiModalProjector(nn.Module):     def __init__(self, config: Qwen2A...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioPreTrainedModel`

Occurrences: 4

Context: ...dden_states, attn_weights   @auto_docstring class Qwen2AudioPreTrainedModel(PreTrainedModel):     config: Qwen2AudioConfig   ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `WhisperAttention`

Occurrences: 1

Context: ...from transformers.models.whisper.modeling_whisper.WhisperAttention.__init__ with Whisper->Qwen2Audio     def __init_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `WhisperEncoder`

Occurrences: 1

Context: ...from transformers.models.whisper.modeling_whisper.WhisperEncoder with Whisper->Qwen2Audio class Qwen2AudioEncoder(...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `WhisperEncoderLayer`

Occurrences: 1

Context: ...from transformers.models.whisper.modeling_whisper.WhisperEncoderLayer with Whisper->Qwen2Audio, WHISPER->QWEN2AUDIO cla...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `__init__`

Occurrences: 11

Context: ....models.whisper.modeling_whisper.WhisperAttention.__init__ with Whisper->Qwen2Audio     def __init__(       ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `_freeze_parameters`

Occurrences: 1

Context: ...inal processing         self.post_init()      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...l_attentions         )      # Ignore copy     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `_merge_input_ids_with_audio_features`

Occurrences: 2

Context: ...return self.language_model.get_decoder()      def _merge_input_ids_with_audio_features(         self, audio_features, num_audio_tokens, ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `_shape`

Occurrences: 4

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,         )         sel...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ape(self.v_proj(hidden_states), -1, bsz)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...ds` of shape `(batch_size, sequence_length)`.     attention_mask (`torch.FloatTensor`, *optional*):         Attent...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...ne:         scaling = query.size(-1) ** -0.5      attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_attention_mask`

Occurrences: 2

Context: ...embeds.device,                 )                  audio_attention_mask = create_bidirectional_mask(                     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_bos`

Occurrences: 1

Context: ...d("Qwen/Qwen2-Audio-7B")          >>> prompt = "<|audio_bos|><|AUDIO|><|audio_eos|>Generate the caption in En...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_config`

Occurrences: 2

Context: ...__init__()         self.linear = nn.Linear(config.audio_config.d_model, config.text_config.hidden_size, bias=Tru...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_eos`

Occurrences: 1

Context: ...")          >>> prompt = "<|audio_bos|><|AUDIO|><|audio_eos|>Generate the caption in English:"         >>> ur...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_feat_lengths`

Occurrences: 6

Context: ...dio tokens. Each audio token will be replaced by `audio_feat_lengths - 1` text tokens.         # `torch.cumsum` comput...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_features`

Occurrences: 17

Context: ...ig.hidden_size, bias=True)      def forward(self, audio_features):         hidden_states = self.linear(audio_featu...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_features_mask`

Occurrences: 6

Context: ..._tokens, embed_dim = audio_features.shape         audio_features_mask = torch.arange(max_audio_tokens).expand(num_audio...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_output_lengths`

Occurrences: 4

Context: ...hape[1] != 1:                 audio_feat_lengths, audio_output_lengths = self.audio_tower._get_feat_extract_output_lengt...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ...ntion_mask_2d,                 )                  audio_outputs = self.audio_tower(input_features, attention_mask...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_to_overwrite`

Occurrences: 6

Context: ...nything that is still zeros needs filling         audio_to_overwrite = torch.full(             (batch_size, max_token_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_token_id`

Occurrences: 5

Context: ...ecial_audio_token_mask = input_ids == self.config.audio_token_id         num_special_audio_tokens = torch.sum(spec...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_tokens`

Occurrences: 3

Context: ... expanded input_ids in processing                 audio_tokens = input_ids == self.config.audio_token_id        ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `audio_tower`

Occurrences: 5

Context: ...g):         super().__init__(config)         self.audio_tower = AutoModel.from_config(config.audio_config)  # U...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...N_FUNCTIONS, PreTrainedModel from ...utils import auto_docstring, logging from ..auto import AutoModel, AutoModelF...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `avg_pooler`

Occurrences: 2

Context: ...onfig.d_model)         # Ignore copy         self.avg_pooler = nn.AvgPool1d(2, stride=2)          self.gradien...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: Qwen2AudioConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...te(**inputs, max_length=30)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `batch_indices`

Occurrences: 13

Context: ...kens = num_audio_tokens.to(target_device)         batch_indices, non_audio_indices = torch.where(             (in...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...tion).     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `cache_position`

Occurrences: 7

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Generate the caption in Englis...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."""PyTorch Qwen2Audio model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Qwen2Audio causal language...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = Qwen2AudioAttention(   ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `dummy_embeds`

Occurrences: 2

Context: ...evice=audio_feat_lengths.device)                  dummy_embeds = torch.zeros(                     (batch_size, m...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...from transformers.models.whisper.modeling_whisper.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `embed_dim`

Occurrences: 37

Context: ...wen2Audio     def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...s_embeds = inputs_embeds.permute(0, 2, 1)         embed_pos = self.embed_positions.weight          hidden_sta...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `embed_positions`

Occurrences: 3

Context: ...kernel_size=3, stride=2, padding=1)          self.embed_positions = nn.Embedding(self.max_source_positions, embed_d...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Qwe...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ... p=self.dropout, training=self.training)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_audio_mask = special_audio_mask.unsqueeze(-1).expand_as(inputs_embeds)                     audio_features...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `expected_seq_length`

Occurrences: 4

Context: ...`] instead of a plain tuple.         """          expected_seq_length = self.config.max_source_positions * self.conv1.s...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `feature_attention_mask`

Occurrences: 5

Context: ...tion_mask: Optional[torch.Tensor] = None,         feature_attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ....load(BytesIO(urlopen(url1).read()), sr=processor.feature_extractor.sampling_rate)                 url2 = "https://qi...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `feature_sequence_length`

Occurrences: 1

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, feature_sequence_length)`):             Mask to avoid performing attentio...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `final_attention_mask`

Occurrences: 8

Context: ...ed)         Returns:             final_embedding, final_attention_mask, final_labels, position_ids, final_input_ids     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `final_embedding`

Occurrences: 5

Context: ...aining (if provided)         Returns:             final_embedding, final_attention_mask, final_labels, position_ids...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `final_input_ids`

Occurrences: 4

Context: ...final_attention_mask, final_labels, position_ids, final_input_ids          Explanation:             each audio has ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `final_labels`

Occurrences: 5

Context: ...           final_embedding, final_attention_mask, final_labels, position_ids, final_input_ids          Explanati...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `forward`

Occurrences: 6

Context: ... and "                 "will to errors during the forward call, if caching is used. Please make sure to pro...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `from`

Occurrences: 24

Context: ...nse. """PyTorch Qwen2Audio model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...it__(config)         self.audio_tower = AutoModel.from_config(config.audio_config)  # Usually a `Qwen2AudioEnco...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   >>> model = Qwen2AudioForConditionalGeneration.from_pretrained("Qwen/Qwen2-Audio-7B")         >>> processor = Au...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...o(target_device)             final_labels = torch.full_like(final_attention_mask, self.config.ignore_index).t...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_length=30)        ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self.language_model.set_decoder(decoder)      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...alse         self._requires_grad = False      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onfig, Qwen2AudioEncoderConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_output_embeddings(self):         return self.language_model.get_out...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ..._pooler = nn.AvgPool1d(2, stride=2)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...r(config.audio_config.d_model, config.text_config.hidden_size, bias=True)      def forward(self, audio_features...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `hidden_states`

Occurrences: 59

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...torch.full_like(final_attention_mask, self.config.ignore_index).to(torch.long)             final_labels[batch_in...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...nfig=self.audio_tower.config,                     input_embeds=dummy_embeds,                     attention_mask=...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `input_features`

Occurrences: 21

Context: ...g: Qwen2AudioEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"     _no_split_mod...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...sed, the user can optionally input only the last `input_ids` (those         that don't have their past key va...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `input_lengths`

Occurrences: 5

Context: ...py     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...n2AudioConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `inputs_embeds`

Occurrences: 30

Context: ....dtype, device=self.conv1.weight.device)          inputs_embeds = nn.functional.gelu(self.conv1(input_features)) ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         layer_idx: Optional[int] =...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=False)    ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...f.conv1 = nn.Conv1d(self.num_mel_bins, embed_dim, kernel_size=3, padding=1)         self.conv2 = nn.Conv1d(embe...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...den_states) * self.scaling, tgt_len, bsz)         key_states = self._shape(self.k_proj(hidden_states), -1, bsz...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...size = config.text_config.vocab_size         self.language_model = AutoModelForCausalLM.from_config(config.text_co...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ... = True,         is_causal: bool = False,         layer_idx: Optional[int] = None,         config: Optional[Q...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ... _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)         # Ignore c...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...nore copy             if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `left_padding`

Occurrences: 6

Context: ... = torch.any(attention_mask[:, -1] == 0)          left_padding = True         if batch_size > 1:             if ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `legacy_processing`

Occurrences: 2

Context: ...ids == self.config.audio_token_id                 legacy_processing = (audio_tokens[:, :-1] & audio_tokens[:, 1:]).su...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `lengths_expand`

Occurrences: 2

Context: ...e, max_seq_len)                 )                 lengths_expand = audio_feat_lengths.unsqueeze(1).expand(batch_si...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `librosa`

Occurrences: 4

Context: ...-breaking-151256.mp3"                 audio1, _ = librosa.load(BytesIO(urlopen(url1).read()), sr=processor....

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()             loss = loss_f...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nore copy     config: Qwen2AudioEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `masked_audio_features`

Occurrences: 2

Context: ...        ) < num_audio_tokens.unsqueeze(1)         masked_audio_features = audio_features[audio_features_mask].view(-1, em...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ition_ids = (final_attention_mask.cumsum(-1) - 1).masked_fill_((final_attention_mask == 0), 1)          return f...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...                    inputs_embeds = inputs_embeds.masked_scatter(special_audio_mask, audio_features)          outp...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `math`

Occurrences: 2

Context: ... License. """PyTorch Qwen2Audio model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `max_audio_tokens`

Occurrences: 6

Context: ...o_features (`torch.Tensor` of shape `(num_audios, max_audio_tokens, embed_dim)`):                 All audio vectors ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_length=30)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `max_mel_seq_len`

Occurrences: 2

Context: ...                 )                 batch_size, _, max_mel_seq_len = input_features.shape                 max_seq_le...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `max_seq_len`

Occurrences: 6

Context: ...el_seq_len = input_features.shape                 max_seq_len = (max_mel_seq_len - 2) // 2 + 1                 ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_source_positions         self.embed_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `max_token_num`

Occurrences: 11

Context: ...rch.cumsum(token_placeholder_num, -1) - 1         max_token_num = token_placeholder_num.sum(-1).max()         nb_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `model`

Occurrences: 15

Context: ...itations under the License. """PyTorch Qwen2Audio model."""  import math from collections.abc import Call...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ..._position = kwargs.get("cache_position")          model_inputs = super().prepare_inputs_for_generation(*args, **...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `modeling_whisper`

Occurrences: 4

Context: ... None   # Copied from transformers.models.whisper.modeling_whisper.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...ally a `Qwen2AudioEncoder` instance          self.multi_modal_projector = Qwen2AudioMultiModalProjector(config)         s...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `n_audio_features`

Occurrences: 3

Context: ....audio_token_id).sum().item()                     n_audio_features = audio_features.shape[0]                      if...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `n_audio_tokens`

Occurrences: 3

Context: ...eatures[audio_features_mask]                      n_audio_tokens = (input_ids == self.config.audio_token_id).sum()...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `nb_audio_pad`

Occurrences: 2

Context: ...num = token_placeholder_num.sum(-1).max()         nb_audio_pad = max_token_num - 1 - new_token_positions[:, -1] ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `new_token_positions`

Occurrences: 4

Context: ...aceholder_num = token_placeholder_num + 1         new_token_positions = torch.cumsum(token_placeholder_num, -1) - 1    ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `non_audio_indices`

Occurrences: 8

Context: ...o_tokens.to(target_device)         batch_indices, non_audio_indices = torch.where(             (input_ids != self.con...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `num_audio_tokens`

Occurrences: 9

Context: ...ith_audio_features(         self, audio_features, num_audio_tokens, inputs_embeds, input_ids, attention_mask, labels...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `num_audios`

Occurrences: 6

Context: ...        audio_features (`torch.Tensor` of shape `(num_audios, max_audio_tokens, embed_dim)`):                 ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...          embed_dim = config.d_model         self.num_mel_bins = config.num_mel_bins         self.padding_idx = ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `num_special_audio_tokens`

Occurrences: 2

Context: ...= input_ids == self.config.audio_token_id         num_special_audio_tokens = torch.sum(special_audio_token_mask, dim=-1)    ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `output_attentions`

Occurrences: 24

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         **kwargs,     ) -> tuple[t...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...ask=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...ut_lengths = (input_lengths - 1) // 2 + 1         output_lengths = (input_lengths - 2) // 2 + 1         return inp...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...ig.num_mel_bins         self.padding_idx = config.pad_token_id         self.max_source_positions = config.max_so...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...f.num_mel_bins = config.num_mel_bins         self.padding_idx = config.pad_token_id         self.max_source_pos...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...en)                 # Create mask                 padding_mask = seq_range >= lengths_expand                 aud...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `padding_side`

Occurrences: 8

Context: ...s         self.post_init()      @property     def padding_side(self):         return self._padding_side      @pa...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `padding_sides`

Occurrences: 1

Context: ...to left by default, user can use setter to change padding_sides         self.post_init()      @property     def p...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...ttentions mask, used to update attention mask and position_ids.     """      loss: Optional[torch.FloatTensor] =...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def _freeze_parameters(self):         for ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attention_mask=attention_mask,         )      def prepare_inputs_for_generation(self, *args, **kwargs):         # Overwritten -- ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...caling (1.0) in the attention call below.         query_states = self._shape(self.q_proj(hidden_states) * self.s...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...ositions, embed_dim)         self.embed_positions.requires_grad_(False)          self.layers = nn.ModuleList([Qwen...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...= processor(text=prompts, audio=[audio1, audio2], return_tensors='pt', padding=True).to("cuda")                   ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...pen(url1).read()), sr=processor.feature_extractor.sampling_rate)                 url2 = "https://qianwen-res.oss-...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.conv1 = nn.Conv1d(self.num...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `selected_audio_feature`

Occurrences: 2

Context: ...ention_mask=audio_attention_mask)                 selected_audio_feature = audio_outputs.last_hidden_state                ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    self.embed_dim = config.d_model          self.self_attn = Qwen2AudioAttention(             embed_dim=self...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...            config=config,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `seq_indices`

Occurrences: 5

Context: ...batch_indices, text_to_overwrite] = False         seq_indices = torch.arange(max_token_num).unsqueeze(0).to(tar...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `seq_range`

Occurrences: 2

Context: ...f shape (batch_size, max_seq_len)                 seq_range = (                     torch.arange(0, max_seq_l...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `set_decoder`

Occurrences: 2

Context: ...el.set_output_embeddings(new_embeddings)      def set_decoder(self, decoder):         self.language_model.set_d...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...f.language_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `shift_attention_mask`

Occurrences: 3

Context: ...   if attention_mask is not None:                 shift_attention_mask = attention_mask[..., 1:]                 shift_l...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `shift_labels`

Occurrences: 3

Context: ...logits.device) != 0].contiguous()                 shift_labels = labels[..., 1:][shift_attention_mask.to(labels....

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ...on_mask = attention_mask[..., 1:]                 shift_logits = logits[..., :-1, :][shift_attention_mask.to(log...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `special_audio_mask`

Occurrences: 4

Context: ...s}"                         )                     special_audio_mask = (input_ids == self.config.audio_token_id).to(in...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `special_audio_token_mask`

Occurrences: 4

Context: ...sk to know where special audio tokens are         special_audio_token_mask = input_ids == self.config.audio_token_id        ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Qwen2AudioAttent...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `target_device`

Occurrences: 14

Context: ...tensors into their correct target device.         target_device = inputs_embeds.device         attention_mask = a...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...r = nn.Linear(config.audio_config.d_model, config.text_config.hidden_size, bias=True)      def forward(self, au...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `text_to_overwrite`

Occurrences: 8

Context: ...o_pad[:, None]  # offset for left padding         text_to_overwrite = new_token_positions[batch_indices, non_audio_in...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ut shape: Batch x Time x Channel"""          bsz, tgt_len, _ = hidden_states.size()          # Scaling is s...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `token_placeholder_num`

Occurrences: 8

Context: ...n shifts subsequent text token positions.         token_placeholder_num = torch.zeros_like(input_ids)         token_place...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `torch`

Occurrences: 69

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.whisper.modeling_whisper.eager_attention_f...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `transformers.models.whisper.modeling_whisper.WhisperAttention.__init__`

Occurrences: 1

Context: ...tion Is All You Need' paper"""      # Copied from transformers.models.whisper.modeling_whisper.WhisperAttention.__init__ with Whisper->Qwen2Audio     def __init__(       ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `transformers.models.whisper.modeling_whisper.WhisperEncoder`

Occurrences: 1

Context: ...ead or projection on top.     """ ) # Copied from transformers.models.whisper.modeling_whisper.WhisperEncoder with Whisper->Qwen2Audio class Qwen2AudioEncoder(...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `transformers.models.whisper.modeling_whisper.WhisperEncoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.whisper.modeling_whisper.WhisperEncoderLayer with Whisper->Qwen2Audio, WHISPER->QWEN2AUDIO cla...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `transformers.models.whisper.modeling_whisper.eager_attention_forward`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.whisper.modeling_whisper.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `urllib.request`

Occurrences: 1

Context: ...      >>> from io import BytesIO         >>> from urllib.request import urlopen         >>> import librosa        ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `urlopen`

Occurrences: 4

Context: ...                 audio1, _ = librosa.load(BytesIO(urlopen(url1).read()), sr=processor.feature_extractor.sam...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # Ignore copy         input_features = i...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ar(embed_dim, embed_dim, bias=False)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...hape(self.k_proj(hidden_states), -1, bsz)         value_states = self._shape(self.v_proj(hidden_states), -1, bsz...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...er_idx is None and is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_qwen2_audio.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... positions.         token_placeholder_num = torch.zeros_like(input_ids)         token_placeholder_num[special_...

[View in documentation](modeling_qwen2_audio.py_docs.md)

