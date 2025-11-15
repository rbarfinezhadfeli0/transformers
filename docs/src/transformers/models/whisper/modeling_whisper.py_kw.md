# Keywords: modeling_whisper.py

**File**: `src/transformers/models/whisper/modeling_whisper.py`
**Keywords extracted**: 294

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_whisper.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_whisper.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 5

Context: ...rray into                 `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the mel features,...

[View in documentation](modeling_whisper.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoProcessor, WhisperForConditionalGeneration         >>> from...

[View in documentation](modeling_whisper.py_docs.md)

### `BaseModelOutput`

Occurrences: 7

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_whisper.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seq2S...

[View in documentation](modeling_whisper.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_whisper.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_whisper.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_whisper.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_whisper.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_whisper.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """      def __init__(self, conf...

[View in documentation](modeling_whisper.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...om ...modeling_flash_attention_utils import (     FlashAttentionKwargs, ) from ...modeling_layers import GradientCheckpo...

[View in documentation](modeling_whisper.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_whisper.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_whisper.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...AttentionKwargs, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_whisper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 The OpenAI Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_whisper.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_whisper.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_whisper.py_docs.md)

### `LongTensor`

Occurrences: 32

Context: ...k_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:...

[View in documentation](modeling_whisper.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """          ...

[View in documentation](modeling_whisper.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...s.requires_grad_(False)          self.layers = nn.ModuleList([WhisperEncoderLayer(config) for _ in range(confi...

[View in documentation](modeling_whisper.py_docs.md)

### `Optional`

Occurrences: 66

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_whisper.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_whisper.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...can be obtained using [`WhisperTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_whisper.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Whisper model."""  import math from collections.a...

[View in documentation](modeling_whisper.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...     Seq2SeqLMOutput,     Seq2SeqModelOutput,     SequenceClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_whisper.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_whisper.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modeling_whisper.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...edding"""     if channels % 2 != 0:         raise ValueError(             f"Number of channels has to be divis...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class WhisperAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperConfig`

Occurrences: 11

Context: ...tring, logging from .configuration_whisper import WhisperConfig from .generation_whisper import WhisperGeneration...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperDecoder`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class WhisperDecoder(WhisperPreTrainedModel):     """     Transformer ...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperDecoderLayer`

Occurrences: 4

Context: ...       return hidden_states, attn_weights   class WhisperDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperDecoderWrapper`

Occurrences: 2

Context: ...ons=outputs.encoder_attentions,         )   class WhisperDecoderWrapper(WhisperPreTrainedModel):     """     This wrapper...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperEncoder`

Occurrences: 4

Context: ...nit_weights(module)         if isinstance(module, WhisperEncoder):             init.copy_(module.embed_positions.w...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperEncoderLayer`

Occurrences: 4

Context: ...erLayer with MBart->Whisper, MBART->WHISPER class WhisperEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 1

Context: ...into a tensor of type `torch.FloatTensor`. See [`~WhisperFeatureExtractor.__call__`]             attention_mask (`torch.Ten...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperForAudioClassification`

Occurrences: 5

Context: ...ns.weight.shape))         elif isinstance(module, WhisperForAudioClassification):             if self.config.use_weighted_layer_s...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperForCausalLM`

Occurrences: 4

Context: ...ts tied to the input embeddings).     """ ) class WhisperForCausalLM(WhisperPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 6

Context: ...for automatic speech recognition.     """ ) class WhisperForConditionalGeneration(WhisperGenerationMixin, WhisperPreTrainedModel): ...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperGenerationMixin`

Occurrences: 2

Context: ...ort WhisperConfig from .generation_whisper import WhisperGenerationMixin   logger = logging.get_logger(__name__)  _HIDDEN_...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class WhisperModel(WhisperPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperPositionalEmbedding`

Occurrences: 2

Context: ...sk_idxs, 1, -1)      return spec_aug_mask   class WhisperPositionalEmbedding(nn.Embedding):     def __init__(self, num_positio...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperPreTrainedModel`

Occurrences: 9

Context: ...)          return outputs   @auto_docstring class WhisperPreTrainedModel(PreTrainedModel):     config: WhisperConfig     b...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperProcessor`

Occurrences: 2

Context: ...sperForCausalLM, WhisperForConditionalGeneration, WhisperProcessor         >>> import torch         >>> from dataset...

[View in documentation](modeling_whisper.py_docs.md)

### `WhisperTokenizer`

Occurrences: 3

Context: ...                  Indices can be obtained using [`WhisperTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_whisper.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...WhisperPositionalEmbedding(nn.Embedding):     def __init__(self, num_positions: int, embedding_dim: int, pad...

[View in documentation](modeling_whisper.py_docs.md)

### `_compute_mask_indices`

Occurrences: 4

Context: ...om transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices def _compute_mask_indices(     shape: tuple[int, ...

[View in documentation](modeling_whisper.py_docs.md)

### `_freeze_parameters`

Occurrences: 4

Context: ...inal processing         self.post_init()      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_whisper.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 1

Context: ...0 / (self.config.num_hidden_layers + 1))      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_whisper.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...le_fullgraph = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_whisper.py_docs.md)

### `_mask_input_features`

Occurrences: 2

Context: ...       self.encoder._freeze_parameters()      def _mask_input_features(         self,         input_features: torch.Floa...

[View in documentation](modeling_whisper.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_whisper.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_whisper.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_whisper.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_whisper.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_whisper.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...se_cache = False         # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_whisper.py_docs.md)

### `all_positions`

Occurrences: 2

Context: ...s_embeds = inputs_embeds.permute(0, 2, 1)         all_positions = torch.arange(self.embed_positions.num_embedding...

[View in documentation](modeling_whisper.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_whisper.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_whisper.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...retrained("openai/whisper-large-v2")          >>> assistant_model = WhisperForCausalLM.from_pretrained("distil-whis...

[View in documentation](modeling_whisper.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,         )         sel...

[View in documentation](modeling_whisper.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...tion": cache_position}                 )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_whisper.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ...,     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks...

[View in documentation](modeling_whisper.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_whisper.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...ne:         scaling = query.size(-1) ** -0.5      attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_whisper.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from .configuration_whisper import Whisp...

[View in documentation](modeling_whisper.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...l(PreTrainedModel):     config: WhisperConfig     base_model_prefix = "model"     main_input_name = "input_features" ...

[View in documentation](modeling_whisper.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..._features)          >>> transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_whisper.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...                each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:...

[View in documentation](modeling_whisper.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_whisper.py_docs.md)

### `cache`

Occurrences: 4

Context: ...can subsequently re-use all key/value_states from cache                 past_key_values.is_updated[self.l...

[View in documentation](modeling_whisper.py_docs.md)

### `cache_position`

Occurrences: 28

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_whisper.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_whisper.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ... p=self.dropout, training=self.training)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modeling_whisper.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_whisper.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_whisper.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...e. """PyTorch Whisper model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_whisper.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_whisper.py_docs.md)

### `configuration_whisper`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_whisper import WhisperConfig from .generation_whisper imp...

[View in documentation](modeling_whisper.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import (  ...

[View in documentation](modeling_whisper.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.cross_attention_cache             else:                 past_key_values...

[View in documentation](modeling_whisper.py_docs.md)

### `cross_attentions`

Occurrences: 8

Context: ...y_values and is_updated:             # reuse k,v, cross_attentions             key_states = past_key_values.layers[s...

[View in documentation](modeling_whisper.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_whisper.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...# use key_value_states if cross attention         current_states = key_value_states if key_value_states is not Non...

[View in documentation](modeling_whisper.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The Whisper Model with a language modelin...

[View in documentation](modeling_whisper.py_docs.md)

### `d_model`

Occurrences: 9

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = WhisperAttention(      ...

[View in documentation](modeling_whisper.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...oFeatureExtractor, WhisperModel          >>> from datasets import load_dataset           >>> model = Whisper...

[View in documentation](modeling_whisper.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_whisper.py_docs.md)

### `dec_features`

Occurrences: 2

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_whisper.py_docs.md)

### `dec_hidden`

Occurrences: 2

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_input_ids`

Occurrences: 22

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 8

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`WhisperDecoderLayer`] ...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_position_ids`

Occurrences: 7

Context: ...ptional[tuple[torch.FloatTensor]] = None,         decoder_position_ids: Optional[tuple[torch.LongTensor]] = None,       ...

[View in documentation](modeling_whisper.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_whisper.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_whisper.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_whisper.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...           return self.weight[position_ids]   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_whisper.py_docs.md)

### `embed_dim`

Occurrences: 41

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_whisper.py_docs.md)

### `embed_positions`

Occurrences: 9

Context: ...e, WhisperEncoder):             init.copy_(module.embed_positions.weight, sinusoids(*module.embed_positions.weight....

[View in documentation](modeling_whisper.py_docs.md)

### `embed_scale`

Occurrences: 2

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_whisper.py_docs.md)

### `embed_tokens`

Occurrences: 8

Context: ... if config.scale_embedding else 1.0          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model,...

[View in documentation](modeling_whisper.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...ding):     def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):        ...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = WhisperAttention(             self.embed_dim,  ...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...            config=config,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Whi...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_outputs`

Occurrences: 34

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_whisper.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ... p=self.dropout, training=self.training)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_whisper.py_docs.md)

### `expected_seq_length`

Occurrences: 4

Context: ...`] instead of a plain tuple.         """          expected_seq_length = self.config.max_source_positions * self.conv1.s...

[View in documentation](modeling_whisper.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...om_pretrained("openai/whisper-base")          >>> feature_extractor = AutoFeatureExtractor.from_pretrained("openai/wh...

[View in documentation](modeling_whisper.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...atures (`torch.LongTensor` of shape `(batch_size, feature_size, sequence_length)`):                 Float values...

[View in documentation](modeling_whisper.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_whisper.py_docs.md)

### `forward`

Occurrences: 12

Context: ...).__init__(num_positions, embedding_dim)      def forward(self, input_ids, past_key_values_length=0, positi...

[View in documentation](modeling_whisper.py_docs.md)

### `freeze_encoder`

Occurrences: 3

Context: ...coder(self):         return self.encoder      def freeze_encoder(self):         """         Calling this function ...

[View in documentation](modeling_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...t load_dataset           >>> model = WhisperModel.from_pretrained("openai/whisper-base")          >>> feature_extra...

[View in documentation](modeling_whisper.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...put_features = inputs.input_features          >>> generated_ids = model.generate(inputs=input_features)          ...

[View in documentation](modeling_whisper.py_docs.md)

### `generation_whisper`

Occurrences: 1

Context: ....configuration_whisper import WhisperConfig from .generation_whisper import WhisperGenerationMixin   logger = logging....

[View in documentation](modeling_whisper.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_whisper.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...       self.decoder.embed_tokens = value      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_whisper.py_docs.md)

### `get_input_embeddings`

Occurrences: 9

Context: ...alse         self._requires_grad = False      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modeling_whisper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... import WhisperGenerationMixin   logger = logging.get_logger(__name__)  _HIDDEN_STATES_START_POSITION = 1   de...

[View in documentation](modeling_whisper.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...         return self.model.get_decoder()      def get_output_embeddings(self):         return self.proj_out      def set_...

[View in documentation](modeling_whisper.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length()          if cache_position is None:            ...

[View in documentation](modeling_whisper.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_whisper.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_whisper.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequence of hidde...

[View in documentation](modeling_whisper.py_docs.md)

### `hidden_states`

Occurrences: 112

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_whisper.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_whisper.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_whisper.py_docs.md)

### `input_features`

Occurrences: 36

Context: ...ase_model_prefix = "model"     main_input_name = "input_features"     input_modalities = ["audio", "text"]     sup...

[View in documentation](modeling_whisper.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...ng_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_whisper.py_docs.md)

### `input_length`

Occurrences: 9

Context: ...m.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, compute how many...

[View in documentation](modeling_whisper.py_docs.md)

### `input_lengths`

Occurrences: 6

Context: ...    # compute number of masked spans in batch     input_lengths = (         attention_mask.detach().sum(-1).tolis...

[View in documentation](modeling_whisper.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...model"     main_input_name = "input_features"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_whisper.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_whisper.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ...not None else self.config.use_return_dict         inputs_embeds = nn.functional.gelu(self.conv1(input_features)) ...

[View in documentation](modeling_whisper.py_docs.md)

### `inv_timescales`

Occurrences: 2

Context: ...math.log(max_timescale) / (channels // 2 - 1)     inv_timescales = torch.exp(-log_timescale_increment * torch.aran...

[View in documentation](modeling_whisper.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         layer_idx: Optional[int] =...

[View in documentation](modeling_whisper.py_docs.md)

### `is_cross_attention`

Occurrences: 4

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_whisper.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_whisper.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_whisper.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ast_key_values, EncoderDecoderCache):             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_whisper.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=False)    ...

[View in documentation](modeling_whisper.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...f.conv1 = nn.Conv1d(self.num_mel_bins, embed_dim, kernel_size=3, padding=1)         self.conv2 = nn.Conv1d(embe...

[View in documentation](modeling_whisper.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = past_key_values.layers[self.layer_idx].keys    ...

[View in documentation](modeling_whisper.py_docs.md)

### `key_value_states`

Occurrences: 7

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_whisper.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  If `past_key_values` are used,...

[View in documentation](modeling_whisper.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_whisper.py_docs.md)

### `layer_idx`

Occurrences: 18

Context: ... = True,         is_causal: bool = False,         layer_idx: Optional[int] = None,         config: Optional[W...

[View in documentation](modeling_whisper.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ... _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_whisper.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_whisper.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_whisper.py_docs.md)

### `layer_weights`

Occurrences: 3

Context: ..._layer_sum:                 init.constant_(module.layer_weights, 1.0 / (self.config.num_hidden_layers + 1))      ...

[View in documentation](modeling_whisper.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 3

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")          >>> input...

[View in documentation](modeling_whisper.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ... cache_position=cache_position,         )         lm_logits = self.proj_out(outputs[0])          loss = None ...

[View in documentation](modeling_whisper.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...r, WhisperModel          >>> from datasets import load_dataset           >>> model = WhisperModel.from_pretraine...

[View in documentation](modeling_whisper.py_docs.md)

### `log_timescale_increment`

Occurrences: 2

Context: ...beddings, got {channels} channels."         )     log_timescale_increment = math.log(max_timescale) / (channels // 2 - 1)  ...

[View in documentation](modeling_whisper.py_docs.md)

### `loss_fct`

Occurrences: 6

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             # move labels to...

[View in documentation](modeling_whisper.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...WhisperConfig     base_model_prefix = "model"     main_input_name = "input_features"     input_modalities = ["audio...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_feature_indices`

Occurrences: 4

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_feature_prob`

Occurrences: 2

Context: ...es[mask_time_indices] = 0          if self.config.mask_feature_prob > 0 and self.training:             # generate ind...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_time_indices`

Occurrences: 6

Context: ...s & apply SpecAugment along time axis             mask_time_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_whisper.py_docs.md)

### `mask_time_prob`

Occurrences: 2

Context: ...h = input_features.size()          if self.config.mask_time_prob > 0 and self.training:             # generate ind...

[View in documentation](modeling_whisper.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_whisper.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_whisper.py_docs.md)

### `math`

Occurrences: 4

Context: ...the License. """PyTorch Whisper model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_whisper.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_whisper.py_docs.md)

### `max_source_positions`

Occurrences: 6

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_source_positions         self.embed_...

[View in documentation](modeling_whisper.py_docs.md)

### `max_target_positions`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_target_positions         self.max_so...

[View in documentation](modeling_whisper.py_docs.md)

### `max_timescale`

Occurrences: 2

Context: ...N = 1   def sinusoids(length: int, channels: int, max_timescale: float = 10000) -> torch.Tensor:     """Returns s...

[View in documentation](modeling_whisper.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_whisper.py_docs.md)

### `model`

Occurrences: 35

Context: ...limitations under the License. """PyTorch Whisper model."""  import math from collections.abc import Call...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ..., dim=1)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import (     FlashAttentionKwargs, ) from ...mode...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tils import (     FlashAttentionKwargs, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_mbart`

Occurrences: 1

Context: ...weights   # Copied from transformers.models.mbart.modeling_mbart.MBartEncoderLayer with MBart->Whisper, MBART->WHI...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...elOutput,     SequenceClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_whisper.py_docs.md)

### `modeling_whisper`

Occurrences: 2

Context: ...e padding behavior, you should read             [`modeling_whisper._prepare_decoder_attention_mask`] and modify to y...

[View in documentation](modeling_whisper.py_docs.md)

### `n_positions`

Occurrences: 2

Context: ...gs. Selected in the range `[0,             config.n_positions - 1]`.              [What are position IDs?](../g...

[View in documentation](modeling_whisper.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...elf.proj_out      def set_output_embeddings(self, new_embeddings):         self.proj_out = new_embeddings      def...

[View in documentation](modeling_whisper.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_whisper.py_docs.md)

### `next_cache`

Occurrences: 3

Context: ...   all_hidden_states += (hidden_states,)          next_cache = past_key_values if use_cache else None         ...

[View in documentation](modeling_whisper.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ue      _can_compile_fullgraph = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_whisper.py_docs.md)

### `norm_weights`

Occurrences: 2

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_whisper.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...all_positions = torch.arange(self.embed_positions.num_embeddings, device=inputs_embeds.device)          hidden_sta...

[View in documentation](modeling_whisper.py_docs.md)

### `num_heads`

Occurrences: 12

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_whisper.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...onstant_(module.layer_weights, 1.0 / (self.config.num_hidden_layers + 1))      def _get_feat_extract_output_lengths(s...

[View in documentation](modeling_whisper.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_whisper.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...    self.encoder = WhisperEncoder(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_whisper.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_whisper.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_whisper.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...          embed_dim = config.d_model         self.num_mel_bins = config.num_mel_bins         self.padding_idx = ...

[View in documentation](modeling_whisper.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...alEmbedding(nn.Embedding):     def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_whisper.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...llable from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_whisper.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_whisper.py_docs.md)

### `output_attentions`

Occurrences: 61

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_whisper.py_docs.md)

### `output_hidden_states`

Occurrences: 48

Context: ...ask=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_whisper.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_whisper.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_whisper.py_docs.md)

### `past_key_values`

Occurrences: 53

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_whisper.py_docs.md)

### `past_key_values_length`

Occurrences: 12

Context: ... embedding_dim)      def forward(self, input_ids, past_key_values_length=0, position_ids=None):         if position_ids is...

[View in documentation](modeling_whisper.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ...en_states = self.projector(hidden_states)         pooled_output = hidden_states.mean(dim=1)          logits = sel...

[View in documentation](modeling_whisper.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...orward(self, input_ids, past_key_values_length=0, position_ids=None):         if position_ids is None:          ...

[View in documentation](modeling_whisper.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def _freeze_parameters(self):         for ...

[View in documentation](modeling_whisper.py_docs.md)

### `predicted_class_ids`

Occurrences: 2

Context: ...ogits = model(input_features).logits          >>> predicted_class_ids = torch.argmax(logits).item()         >>> predict...

[View in documentation](modeling_whisper.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...rs="pt"         ... ).input_features          >>> predicted_ids = model.generate(input_features, assistant_model=...

[View in documentation](modeling_whisper.py_docs.md)

### `predicted_label`

Occurrences: 2

Context: ...ass_ids = torch.argmax(logits).item()         >>> predicted_label = model.config.id2label[predicted_class_ids]     ...

[View in documentation](modeling_whisper.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_whisper.py_docs.md)

### `proj_out`

Occurrences: 10

Context: ...model_prefix = "model"     _tied_weights_keys = {"proj_out.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_whisper.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_whisper.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         q_input_shape = (bsz, tgt_len, -1, self.head_dim)          # Sc...

[View in documentation](modeling_whisper.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_whisper.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...caling (1.0) in the attention call below.         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_whisper.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_whisper.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...ositions, embed_dim)         self.embed_positions.requires_grad_(False)          self.layers = nn.ModuleList([Whis...

[View in documentation](modeling_whisper.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_whisper.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...puts = feature_extractor(ds[0]["audio"]["array"], return_tensors="pt")          >>> input_features = inputs.input_...

[View in documentation](modeling_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...res = processor(         ...     sample["array"], sampling_rate=sample["sampling_rate"], return_tensors="pt"     ...

[View in documentation](modeling_whisper.py_docs.md)

### `scale_embedding`

Occurrences: 2

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.conv1 = nn.Conv1d(self.num...

[View in documentation](modeling_whisper.py_docs.md)

### `scaled_time`

Occurrences: 3

Context: ...cale_increment * torch.arange(channels // 2))     scaled_time = torch.arange(length).view(-1, 1) * inv_timescal...

[View in documentation](modeling_whisper.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                past_key_values = past_key_values.self_attention_cache          # use key_value_states if cross attentio...

[View in documentation](modeling_whisper.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...    self.embed_dim = config.d_model          self.self_attn = WhisperAttention(             embed_dim=self.em...

[View in documentation](modeling_whisper.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...            config=config,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_whisper.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_whisper.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_whisper.py_docs.md)

### `sequence_length`

Occurrences: 31

Context: ...    each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:         raise Va...

[View in documentation](modeling_whisper.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_whisper.py_docs.md)

### `set_input_embeddings`

Occurrences: 7

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modeling_whisper.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...ings(self):         return self.proj_out      def set_output_embeddings(self, new_embeddings):         self.proj_out = ne...

[View in documentation](modeling_whisper.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_whisper.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_whisper.py_docs.md)

### `sinusoids`

Occurrences: 3

Context: ..._name__)  _HIDDEN_STATES_START_POSITION = 1   def sinusoids(length: int, channels: int, max_timescale: float ...

[View in documentation](modeling_whisper.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...scription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> transcription         ' Mr. ...

[View in documentation](modeling_whisper.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_whisper.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_whisper.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_whisper.py_docs.md)

### `src_len`

Occurrences: 3

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_whisper.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...res"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["WhisperEncoderLa...

[View in documentation](modeling_whisper.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_whisper.py_docs.md)

### `tgt_len`

Occurrences: 6

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         q_input_shape ...

[View in documentation](modeling_whisper.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_whisper.py_docs.md)

### `torch`

Occurrences: 111

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_whisper.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_whisper.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...sin(), scaled_time.cos()], dim=1)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def ...

[View in documentation](modeling_whisper.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...sin(), scaled_time.cos()], dim=1)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_whisper.py_docs.md)

### `transformers.models.mbart.modeling_mbart.MBartEncoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.mbart.modeling_mbart.MBartEncoderLayer with MBart->Whisper, MBART->WHISPER class Whisper...

[View in documentation](modeling_whisper.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices`

Occurrences: 1

Context: ...id)      return shifted_input_ids   # Copied from transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices def _compute_mask_indices(     shape: tuple[int, ...

[View in documentation](modeling_whisper.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_whisper.py_docs.md)

### `use_cache`

Occurrences: 28

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_whisper.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict         inputs_embeds = nn.functional.gelu(self.c...

[View in documentation](modeling_whisper.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 4

Context: ...rAudioClassification):             if self.config.use_weighted_layer_sum:                 init.constant_(module.layer_weig...

[View in documentation](modeling_whisper.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ar(embed_dim, embed_dim, bias=False)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_whisper.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 past_key_values.is_upd...

[View in documentation](modeling_whisper.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model, self.padding_idx)         self.e...

[View in documentation](modeling_whisper.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...er_idx is None and is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_whisper.py_docs.md)

