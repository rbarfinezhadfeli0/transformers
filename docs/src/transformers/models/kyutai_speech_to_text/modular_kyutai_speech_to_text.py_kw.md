# Keywords: modular_kyutai_speech_to_text.py

**File**: `src/transformers/models/kyutai_speech_to_text/modular_kyutai_speech_to_text.py`
**Keywords extracted**: 165

---

## Keyword Index

### `AutoModel`

Occurrences: 2

Context: ...gStrategy, TensorType, logging from ..auto import AutoModel from ..encodec.feature_extraction_encodec import ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ort Cache from ...feature_extraction_utils import BatchFeature from ...generation import GenerationConfig, Gener...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...import torch.nn as nn  from ...cache_utils import Cache from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 2

Context: ... from ..encodec.feature_extraction_encodec import EncodecFeatureExtractor from ..llama.modeling_llama import LlamaForCausal...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...sor] = None,         input_values: Optional[torch.FloatTensor] = None,         padding_mask: Optional[torch.Ten...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ils import BatchFeature from ...generation import GenerationConfig, GenerationMixin from ...modeling_utils import Pr...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `GenerationMixin`

Occurrences: 10

Context: ...ature from ...generation import GenerationConfig, GenerationMixin from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Kyutai and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToText`

Occurrences: 1

Context: ...odecFeatureExtractor):     r"""     Constructs an KyutaiSpeechToText feature extractor.      This feature extractor in...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextConv1dPaddingCache`

Occurrences: 3

Context: ...inedModel(MoshiPreTrainedModel):     pass   class KyutaiSpeechToTextConv1dPaddingCache(MimiConv1dPaddingCache):     pass   class KyutaiS...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextEmbeddings`

Occurrences: 2

Context: ...ngCache(MimiConv1dPaddingCache):     pass   class KyutaiSpeechToTextEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextFeatureExtractor`

Occurrences: 2

Context: ...l   logger = logging.get_logger(__name__)   class KyutaiSpeechToTextFeatureExtractor(EncodecFeatureExtractor):     r"""     Constructs...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextForConditionalGeneration`

Occurrences: 4

Context: ...ns = KyutaiSpeechToTextEmbeddings(config)   class KyutaiSpeechToTextForConditionalGeneration(LlamaForCausalLM, GenerationMixin):     _keep_in_...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextModel`

Occurrences: 2

Context: ...s.sum(dim=2)         return inputs_embeds   class KyutaiSpeechToTextModel(MoshiModel):     def __init__(self, config):     ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextPreTrainedModel`

Occurrences: 2

Context: ...rn_tensors)          return padded_inputs   class KyutaiSpeechToTextPreTrainedModel(MoshiPreTrainedModel):     pass   class KyutaiSpe...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextProcessor`

Occurrences: 2

Context: ...taset, Audio         >>> from transformers import KyutaiSpeechToTextProcessor, KyutaiSpeechToTextForConditionalGeneration      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `LlamaForCausalLM`

Occurrences: 2

Context: ...atureExtractor from ..llama.modeling_llama import LlamaForCausalLM from ..mimi.modeling_mimi import MimiConv1dPaddin...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...uper_kwargs):         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `MethodType`

Occurrences: 2

Context: ...          setattr(self.codec_model, method, types.MethodType(getattr(self, method).__func__, self.codec_model)...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `MimiConv1dPaddingCache`

Occurrences: 2

Context: ...LlamaForCausalLM from ..mimi.modeling_mimi import MimiConv1dPaddingCache from ..moshi.modeling_moshi import MoshiModel, Mo...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `MoshiModel`

Occurrences: 2

Context: ...1dPaddingCache from ..moshi.modeling_moshi import MoshiModel, MoshiPreTrainedModel   logger = logging.get_logg...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `MoshiPreTrainedModel`

Occurrences: 2

Context: ...he from ..moshi.modeling_moshi import MoshiModel, MoshiPreTrainedModel   logger = logging.get_logger(__name__)   class K...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...der the License.  import types from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import PaddingStrategy, TensorType, logging from ..auto import AutoModel...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...ig, GenerationMixin from ...modeling_utils import PreTrainedModel from ...utils import PaddingStrategy, TensorType,...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 1

Context: ...nherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains     most of the main methods. Us...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...rainedModel from ...utils import PaddingStrategy, TensorType, logging from ..auto import AutoModel from ..enco...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...x_seconds = audio_silence_prefix_seconds      def __call__(         self,         raw_audio: Union[np.ndarra...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...before the audio (left padding).     """      def __init__(         self,         audio_delay_seconds: Optio...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `_prepare_generation_config`

Occurrences: 2

Context: ...         super().forward(**super_kwargs)      def _prepare_generation_config(self, *args, **kwargs):         generation_config...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `_prepare_model_inputs`

Occurrences: 2

Context: ...  return generation_config, model_kwargs      def _prepare_model_inputs(         self,         inputs: Optional[torch.Ten...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...added_inputs["padding_mask"] = padded_inputs.pop("attention_mask")          # now let's pad left and right        ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_bos_token_id`

Occurrences: 1

Context: ...o_tokens[:, cache_position == 0, :] = self.config.audio_bos_token_id              input_ids = model_inputs.pop("input_...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_codes`

Occurrences: 1

Context: ...            new_audio_tokens = codec_model_output.audio_codes.transpose(1, 2)                  audio_tokens.cop...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_delay_seconds`

Occurrences: 5

Context: ....0 - self.overlap) * self.chunk_length)`.         audio_delay_seconds (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_pad_token_id`

Occurrences: 1

Context: ...onfig.hidden_size,             padding_idx=config.audio_pad_token_id,         )         audio_tokens_offsets = torch.a...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_silence_prefix_seconds`

Occurrences: 5

Context: ...s to add after the audio (right padding).         audio_silence_prefix_seconds (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_tokens`

Occurrences: 4

Context: ...  # initialize audio tokens         model_kwargs["audio_tokens"] = torch.zeros(             (batch_size, audio_w...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_tokens_offsets`

Occurrences: 7

Context: ..._idx=config.audio_pad_token_id,         )         audio_tokens_offsets = torch.arange(config.num_codebooks) * config.cod...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `audio_window_size`

Occurrences: 13

Context: ...s for the input preparation         model_kwargs["audio_window_size"] = (             generation_config.audio_window_...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...el.generate(**inputs)         >>> print(processor.batch_decode(output_tokens, skip_special_tokens=True))        ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...   inputs: Optional[torch.Tensor] = None,         bos_token_id: Optional[torch.Tensor] = None,         model_kwa...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...    )          self.codec_model.generation_config.cache_implementation = "dynamic"         self.codec_model._prepare_cac...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `cache_methods`

Occurrences: 2

Context: ...thods from GenerationMixin to codec model         cache_methods = [             "_prepare_cache_for_generation", ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `cache_position`

Occurrences: 5

Context: ...         if input_values is not None:             cache_position = model_inputs["cache_position"]             star...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as np import torch import torch.nn as nn  from ...cache_utils import Cache from ...feature_extraction_utils imp...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...re in an edge case where for the codec_model self.can_generate is False, setting self.codec_model.generation_con...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...t="validation"         ... )          >>> ds = ds.cast_column("audio", Audio(sampling_rate=24000))         >>> ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `chunk_length`

Occurrences: 4

Context: ...      formulae : `int((1.0 - self.overlap) * self.chunk_length)`.         audio_delay_seconds (`float`, *optiona...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `chunk_length_s`

Occurrences: 2

Context: ... that is used to fill the padding values.         chunk_length_s (`float`, *optional*):             If defined the...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `chunk_stride`

Occurrences: 6

Context: ...ap between each chunk. It is used to compute the `chunk_stride` using the following             formulae : `int(...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `codebook_vocab_size`

Occurrences: 2

Context: ...onfig.vocab_size + (config.num_codebooks * config.codebook_vocab_size) + 1,             config.hidden_size,            ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `codec_config`

Occurrences: 4

Context: ...  self.codec_model = AutoModel.from_config(config.codec_config)          # we are in an edge case where for the ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `codec_model`

Occurrences: 25

Context: ...ationMixin):     _keep_in_fp32_modules_strict = ["codec_model"]     output_modalities = ["audio", "text"]      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `codec_model_attrs`

Occurrences: 6

Context: ..."codec_"         prefix_len = len(prefix)         codec_model_attrs = {             attr[prefix_len:]: value         ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `codec_model_output`

Occurrences: 2

Context: ...art_idx:input_values_end_idx]                     codec_model_output = self.codec_model.encode(                       ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `constant_values`

Occurrences: 2

Context: ...right)),             mode="constant",             constant_values=0.0,         )         if padding:             pa...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   c...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `current_audio_tokens`

Occurrences: 3

Context: ...he_position - start - 1).clamp(min=0)             current_audio_tokens = audio_tokens[:, current_audio_tokens_idxs, :]  ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `current_audio_tokens_idxs`

Occurrences: 2

Context: ...bos token, so we need to offset by -1             current_audio_tokens_idxs = (cache_position - start - 1).clamp(min=0)      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `current_input_values`

Occurrences: 2

Context: ...ize) * self.config.frame_size                     current_input_values = input_values[..., input_values_start_idx:input_...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `current_window`

Occurrences: 6

Context: ...dtype=torch.long,         )         model_kwargs["current_window"] = (             torch.tensor([0, 0], device=dev...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from datasets import load_dataset, Audio         >>> from trans...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map=torch_device)          >>> ds = load_dataset(    ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ... config):         super().__init__()         self.embed_tokens = nn.Embedding(             config.vocab_size + (...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `encoder_past_key_values`

Occurrences: 4

Context: ...temporary_model_kwargs:             model_kwargs["encoder_past_key_values"] = temporary_model_kwargs["past_key_values"]    ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `feature_extraction_encodec`

Occurrences: 1

Context: ...gging from ..auto import AutoModel from ..encodec.feature_extraction_encodec import EncodecFeatureExtractor from ..llama.model...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ...tor.      This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains     mos...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...n as nn  from ...cache_utils import Cache from ...feature_extraction_utils import BatchFeature from ...generation import Gen...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ...ation regarding those methods.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `forward`

Occurrences: 4

Context: ...ed to pass                 `sampling_rate` at the forward call to prevent silent errors.         """       ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `frame_size`

Occurrences: 3

Context: ...     input_values_start_idx = start * self.config.frame_size                     input_values_end_idx = (start...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...it__(config)         self.codec_model = AutoModel.from_config(config.codec_config)          # we are in an edge...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ....codec_model.generation_config = GenerationConfig.from_model_config(config.codec_config)      def forward(self, **sup...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...      >>> processor = KyutaiSpeechToTextProcessor.from_pretrained(model_id)         >>> model = KyutaiSpeechToTextF...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `generate`

Occurrences: 5

Context: ...(torch_device)          >>> output_tokens = model.generate(**inputs)         >>> print(processor.batch_decod...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `generation_config`

Occurrences: 14

Context: ...f.can_generate is False, setting self.codec_model.generation_config to None         # yet the codec_model needs a gen...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `generation_mode`

Occurrences: 1

Context: ... model_kwargs=temporary_model_kwargs,             generation_mode=None,             batch_size=batch_size,         ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `get_encoded_length`

Occurrences: 1

Context: ...             audio_window_size = self.codec_model.get_encoded_length(model_kwargs["input_values"].shape[-1]).item()   ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...shiModel, MoshiPreTrainedModel   logger = logging.get_logger(__name__)   class KyutaiSpeechToTextFeatureExtrac...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `get_submodule`

Occurrences: 3

Context: ...per_layer_padding.append(self.codec_model.encoder.get_submodule(layer_name).padding_total)             per_layer_...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...nfig.codebook_vocab_size) + 1,             config.hidden_size,             padding_idx=config.audio_pad_token_i...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...elf.codec_model.encoder.get_submodule(layer_name).in_channels)          # downsample layer         per_layer_pa...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...offsets, persistent=False)      def forward(self, input_ids):         input_ids = torch.where(             in...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `input_name`

Occurrences: 2

Context: ...l[str], dict[str, torch.Tensor]]:         inputs, input_name, model_kwargs = GenerationMixin._prepare_model_in...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `input_values`

Occurrences: 18

Context: ... channels")          padded_inputs = None         input_values = BatchFeature({"input_values": raw_audio})      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `input_values_end_idx`

Occurrences: 2

Context: ...tart * self.config.frame_size                     input_values_end_idx = (start + audio_window_size) * self.config.frame...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `input_values_start_idx`

Occurrences: 2

Context: ...        with torch.no_grad():                     input_values_start_idx = start * self.config.frame_size                 ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...ids + self.audio_tokens_offsets         )         inputs_embeds = self.embed_tokens(input_ids)         inputs_emb...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...          >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu"         >>> model_id = "kyutai/stt-2...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ...ad the inputs             padding = True          is_batched = bool(             isinstance(raw_audio, (list, ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `layer_name`

Occurrences: 4

Context: ...e, per_layer_in_channels = [], [], []         for layer_name in self.codec_model.encoder._mimiconv1d_layer_nam...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...oad_dataset(         ...     "hf-internal-testing/librispeech_asr_dummy", "clean", split="validation"         ... )      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...>>> import torch         >>> from datasets import load_dataset, Audio         >>> from transformers import Kyuta...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ..."output_loading_info", False):             model, loading_info = PreTrainedModel.from_pretrained(*args, **kwargs...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `max_audio_frames`

Occurrences: 5

Context: ...d to what's done in the original codebase         max_audio_frames = input_values.shape[-1] // self.config.codec_con...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `max_cache_length`

Occurrences: 1

Context: ...e,             batch_size=batch_size,             max_cache_length=self.config.codec_config.sliding_window,         ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `max_length`

Occurrences: 16

Context: ...      truncation: Optional[bool] = False,         max_length: Optional[int] = None,         return_tensors: Op...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ... method for more information.         """         max_new_tokens = kwargs.pop("max_new_tokens", None)         inpu...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... torch.cuda.is_available() else "cpu"         >>> model_id = "kyutai/stt-2.6b-en-trfs"          >>> processo...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ngCache] = None,         **kwargs,     ):         model_inputs = GenerationMixin.prepare_inputs_for_generation(s...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `model_kwargs`

Occurrences: 16

Context: ...elf, *args, **kwargs):         generation_config, model_kwargs = GenerationMixin._prepare_generation_config(self...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...codec import EncodecFeatureExtractor from ..llama.modeling_llama import LlamaForCausalLM from ..mimi.modeling_mimi...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `modeling_mimi`

Occurrences: 1

Context: ...odeling_llama import LlamaForCausalLM from ..mimi.modeling_mimi import MimiConv1dPaddingCache from ..moshi.modeli...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `modeling_moshi`

Occurrences: 1

Context: ...g_mimi import MimiConv1dPaddingCache from ..moshi.modeling_moshi import MoshiModel, MoshiPreTrainedModel   logger ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... import GenerationConfig, GenerationMixin from ...modeling_utils import PreTrainedModel from ...utils import Paddi...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `nb_step`

Occurrences: 4

Context: ....shape[0] for array in raw_audio)                 nb_step = int(np.floor(max_length / self.chunk_stride))  ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `new_audio_tokens`

Occurrences: 2

Context: ..._cache,                     )                     new_audio_tokens = codec_model_output.audio_codes.transpose(1, 2) ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...e the new audio tokens                 with torch.no_grad():                     input_values_start_idx = s...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `num_codebooks`

Occurrences: 3

Context: ...mbedding(             config.vocab_size + (config.num_codebooks * config.codebook_vocab_size) + 1,             co...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...KyutaiSpeechToTextConv1dPaddingCache(             num_layers=len(self.codec_model.encoder._mimiconv1d_layer_na...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...he numpy array must be of shape                 `(num_samples,)` for mono audio (`feature_size = 1`), or `(2, n...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `numpy`

Occurrences: 4

Context: ... types from typing import Optional, Union  import numpy as np import torch import torch.nn as nn  from .....

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `output_loading_info`

Occurrences: 2

Context: ...ned(cls, *args, **kwargs):         if kwargs.get("output_loading_info", False):             model, loading_info = PreTr...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...keep_in_fp32_modules_strict = ["codec_model"]     output_modalities = ["audio", "text"]      def __init__(self, confi...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ...         >>> inputs.to(torch_device)          >>> output_tokens = model.generate(**inputs)         >>> print(proc...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `pad_left`

Occurrences: 3

Context: ...)          # now let's pad left and right         pad_left = int(self.audio_silence_prefix_seconds * self.sa...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `pad_mode`

Occurrences: 2

Context: ...elf.codec_model.encoder.get_submodule(layer_name).pad_mode)             per_layer_in_channels.append(self.co...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `pad_right`

Occurrences: 3

Context: ...ence_prefix_seconds * self.sampling_rate)         pad_right = int((self.audio_delay_seconds + 1.0) * self.sam...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `padded_inputs`

Occurrences: 15

Context: ...ample has {example.shape[-1]} channels")          padded_inputs = None         input_values = BatchFeature({"inpu...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `padding_cache`

Occurrences: 4

Context: ...el.downsample.in_channels)          model_kwargs["padding_cache"] = KyutaiSpeechToTextConv1dPaddingCache(        ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ... + 1,             config.hidden_size,             padding_idx=config.audio_pad_token_id,         )         audi...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...       if padding:                 padded_inputs["padding_mask"] = padded_inputs.pop("attention_mask")          ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `padding_total`

Occurrences: 2

Context: ...elf.codec_model.encoder.get_submodule(layer_name).padding_total)             per_layer_padding_mode.append(self.c...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...dec_config.sliding_window,         )          if "past_key_values" in temporary_model_kwargs:             model_kwa...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `per_layer_in_channels`

Occurrences: 5

Context: ...       per_layer_padding, per_layer_padding_mode, per_layer_in_channels = [], [], []         for layer_name in self.codec...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `per_layer_padding`

Occurrences: 5

Context: ...ize the padding cache for the codec model         per_layer_padding, per_layer_padding_mode, per_layer_in_channels = ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `per_layer_padding_mode`

Occurrences: 5

Context: ...he for the codec model         per_layer_padding, per_layer_padding_mode, per_layer_in_channels = [], [], []         for l...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `prefix_len`

Occurrences: 2

Context: ...neration config         prefix = "codec_"         prefix_len = len(prefix)         codec_model_attrs = {      ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ... return inputs, input_name, model_kwargs      def prepare_inputs_for_generation(         self,         *args,         audio_token...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `raw_audio`

Occurrences: 19

Context: ..._seconds      def __call__(         self,         raw_audio: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...one 0 to the left for the text token         self.register_buffer("audio_tokens_offsets", audio_tokens_offsets, per...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...                 padding=padding,                 return_attention_mask=padding,             )              if padding:  ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        max_length: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 14

Context: ...d features. Use 1 for mono, 2 for stereo.         sampling_rate (`int`, *optional*, defaults to 24000):          ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ODO: @eustlb, this should be standardized     def save_pretrained(self, *args, **kwargs):         prefix = "codec_"...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...  >>> print(processor.batch_decode(output_tokens, skip_special_tokens=True))         ```"""         super().forward(**s...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...        max_cache_length=self.config.codec_config.sliding_window,         )          if "past_key_values" in tempo...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `super_kwargs`

Occurrences: 4

Context: ..._prefix_seconds: Optional[float] = 0.0,         **super_kwargs,     ):         super().__init__(**super_kwargs) ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `temporary_model_kwargs`

Occurrences: 4

Context: ... to prepare the cache for the codec model         temporary_model_kwargs = {}          # monkey patching the codec model w...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ..._model_attrs = self.codec_model.generation_config.to_diff_dict()         codec_model_attrs.pop("transformers_ver...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `torch`

Occurrences: 23

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn  from ...cache_utils import...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import numpy as np import torch import torch.nn as nn  from ...cache_utils import Cache from ...f...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...SpeechToTextForConditionalGeneration          >>> torch_device = "cuda" if torch.cuda.is_available() else "cpu" ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...asets import load_dataset, Audio         >>> from transformers import KyutaiSpeechToTextProcessor, KyutaiSpeechT...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...fig.to_diff_dict()         codec_model_attrs.pop("transformers_version", None)         for attr, value in codec_model_at...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `types`

Occurrences: 3

Context: ...ions and # limitations under the License.  import types from typing import Optional, Union  import numpy ...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...limitations under the License.  import types from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...f.embed_tokens = nn.Embedding(             config.vocab_size + (config.num_codebooks * config.codebook_vocab_s...

[View in documentation](modular_kyutai_speech_to_text.py_docs.md)

