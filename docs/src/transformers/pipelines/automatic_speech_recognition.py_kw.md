# Keywords: automatic_speech_recognition.py

**File**: `src/transformers/pipelines/automatic_speech_recognition.py`
**Keywords extracted**: 133

---

## Keyword Index

### `AudioDecoder`

Occurrences: 1

Context: ...        if isinstance(inputs, torchcodec.decoders.AudioDecoder):                 _audio_samples = inputs.get_all...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `AutomaticSpeechRecognitionPipeline`

Occurrences: 5

Context: ...ce[index:])     return np.array(sequence)   class AutomaticSpeechRecognitionPipeline(ChunkPipeline):     """     Pipeline that aims at...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `BeamSearchDecoderCTC`

Occurrences: 4

Context: ...e   if TYPE_CHECKING:     from pyctcdecode import BeamSearchDecoderCTC      from ..feature_extraction_sequence_utils imp...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `ChunkPipeline`

Occurrences: 2

Context: ....audio_utils import ffmpeg_read from .base import ChunkPipeline   if TYPE_CHECKING:     from pyctcdecode import B...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ttpx import numpy as np  from ..generation import GenerationConfig from ..tokenization_utils import PreTrainedTokeni...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...F                 else:                     raise ImportError(                         "torchaudio is required ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `MODEL_FOR_SPEECH_SEQ_2_SEQ_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_SPEECH_SEQ_2_SEQ_MAPPING_NAMES   def rescale_stride(stride, ratio):     """     ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...FeatureExtractor     from ..modeling_utils import PreTrainedModel  logger = logging.get_logger(__name__)  if is_tor...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...GenerationConfig from ..tokenization_utils import PreTrainedTokenizer from ..utils import is_torch_available, is_torcha...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ...  from ..feature_extraction_sequence_utils import SequenceFeatureExtractor     from ..modeling_utils import PreTrainedModel ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...collections import defaultdict from typing import TYPE_CHECKING, Any, Union  import httpx import numpy as np  fro...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...s, (np.ndarray, torch.Tensor)):             raise TypeError(f"We expect a numpy ndarray or torch tensor as in...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ....type != "seq2seq_whisper":                 raise ValueError("Only Whisper can return language for now.")     ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `Whisper`

Occurrences: 8

Context: ...r pure CTC models (Wav2Vec2, HuBERT, etc) and the Whisper model. Not available for                 other se...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...ture_extractor, device=device, **kwargs)      def __call__(self, inputs: np.ndarray | bytes | str | dict, **...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ws openai's whisper implementation     )      def __init__(         self,         model: "PreTrainedModel", ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `_find_longest_common_sequence`

Occurrences: 2

Context: ...ssed}         if is_last:             break   def _find_longest_common_sequence(sequences, tokenizer):     # TODO  Use a faster a...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `_forward`

Occurrences: 1

Context: ... {"is_last": True, **processed, **extra}      def _forward(self, model_inputs, return_timestamps=False, **ge...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def _sanitize_parameters(         self,         chunk_length_s=None,      ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `align_to`

Occurrences: 7

Context: ...r `seq2seq` so             # it's ok.             align_to = getattr(self.model.config, "inputs_to_logits_ra...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `all_special_ids`

Occurrences: 2

Context: ...quences[0][0].tolist() if tok_id not in tokenizer.all_special_ids]     for new_seq in sequences[1:]:         new_se...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `asr_dummy`

Occurrences: 1

Context: ...anscriber("https://huggingface.co/datasets/Narsil/asr_dummy/resolve/main/1.flac")     {'text': ' He hoped the...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...pdate(generate_kwargs)          if getattr(self, "assistant_model", None) is not None:             forward_params["...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ... = self.assistant_model         if getattr(self, "assistant_tokenizer", None) is not None:             forward_params["...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...urn_timestamps=False, **generate_kwargs):         attention_mask = model_inputs.pop("attention_mask", None)       ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `audio`

Occurrences: 14

Context: ...tio):     """     Rescales the stride values from audio space to tokens/logits space.      (160_000, 16_0...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...available, is_torchcodec_available, logging from .audio_utils import ffmpeg_read from .base import ChunkPipelin...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `char_offsets`

Occurrences: 1

Context: ...kens, output_char_offsets=True                 )["char_offsets"]                 if return_timestamps == "word":...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_end_idx`

Occurrences: 3

Context: ..._start_idx in range(0, inputs_len, step):         chunk_end_idx = chunk_start_idx + chunk_len         chunk = inp...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_iter`

Occurrences: 2

Context: ....append(new_stride)      return new_strides   def chunk_iter(inputs, feature_extractor, chunk_len, stride_left...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_len`

Occurrences: 11

Context: ...rides   def chunk_iter(inputs, feature_extractor, chunk_len, stride_left, stride_right, dtype=None):     inpu...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_length`

Occurrences: 1

Context: ...          time_precision = self.feature_extractor.chunk_length / self.model.config.max_source_positions         ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_length_s`

Occurrences: 14

Context: ...c2ProcessorWithLM`] for more information.         chunk_length_s (`float`, *optional*, defaults to 0):            ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_offset`

Occurrences: 2

Context: ...        # pre-existing code later                 chunk_offset = beams[0][2]                 offsets = []       ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `chunk_start_idx`

Occurrences: 4

Context: ... = chunk_len - stride_left - stride_right     for chunk_start_idx in range(0, inputs_len, step):         chunk_end_...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `collections`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections import defaultdict from typing import TYPE_CHECKI...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `ctc_with_lm`

Occurrences: 6

Context: ...  self.decoder = decoder             self.type = "ctc_with_lm"         else:             self.type = "ctc"     ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `decode_beams`

Occurrences: 1

Context: ...oder_kwargs = {}             beams = self.decoder.decode_beams(items, **decoder_kwargs)             text = beams...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `decoder_kwargs`

Occurrences: 8

Context: ...ngth_s=None,         ignore_warning=None,         decoder_kwargs=None,         return_timestamps=None,         ret...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...ations under the License. from collections import defaultdict from typing import TYPE_CHECKING, Any, Union  imp...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `end_offset`

Occurrences: 4

Context: ...ets = []                 for word, (start_offset, end_offset) in chunk_offset:                     offsets.app...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ...ctcdecode import BeamSearchDecoderCTC      from ..feature_extraction_sequence_utils import SequenceFeatureExtractor     from ..modeli...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `feature_extractor`

Occurrences: 28

Context: ...      return new_strides   def chunk_iter(inputs, feature_extractor, chunk_len, stride_left, stride_right, dtype=None...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `ffmpeg_read`

Occurrences: 2

Context: ...codec_available, logging from .audio_utils import ffmpeg_read from .base import ChunkPipeline   if TYPE_CHECKIN...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `final_items`

Occurrences: 4

Context: ...ional return types         optional = {}          final_items = []         key = "logits" if self.type == "ctc_...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...co.png                 inputs = httpx.get(inputs, follow_redirects=True).content             else:                 w...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `forward_params`

Occurrences: 8

Context: ...gs,     ):         preprocess_params = {}         forward_params = {}         postprocess_params = {}          # P...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   inputs = F.resample(                     torch.from_numpy(inputs) if isinstance(inputs, np.ndarray) else in...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ble():                     from torchaudio import functional as F                 else:                     ra...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `generate_config`

Occurrences: 1

Context: ...     The dictionary of ad-hoc parametrization of `generate_config` to be used for the generation call. For a       ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `generate_kwargs`

Occurrences: 17

Context: ... words as with word-level timestamps.             generate_kwargs (`dict`, *optional*):                 The diction...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `generation_config`

Occurrences: 9

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `get_all_samples`

Occurrences: 1

Context: ...Decoder):                 _audio_samples = inputs.get_all_samples()                  # torchcodec always returns (n...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ng_utils import PreTrainedModel  logger = logging.get_logger(__name__)  if is_torch_available():     import to...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `http_huggingface_co`

Occurrences: 1

Context: ...ssible to use a local file                 # like http_huggingface_co.png                 inputs = httpx.get(inputs, fo...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...m typing import TYPE_CHECKING, Any, Union  import httpx import numpy as np  from ..generation import Gene...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `ignore_warning`

Occurrences: 3

Context: ...gth_s=None,         stride_length_s=None,         ignore_warning=None,         decoder_kwargs=None,         return...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `in_sampling_rate`

Occurrences: 4

Context: ...  _inputs = inputs.pop("array", None)             in_sampling_rate = inputs.pop("sampling_rate")             extra =...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...tant for `partial` in microphone)             if "input_features" in model_inputs:                 inputs = model_...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `input_n`

Occurrences: 4

Context: ... SEQ, V] for logits      new_strides = []     for input_n, left, right in stride:         token_n = int(rou...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `input_values`

Occurrences: 3

Context: ...el_inputs.pop("input_features")             elif "input_values" in model_inputs:                 inputs = model_...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `inputs_len`

Occurrences: 3

Context: ..._len, stride_left, stride_right, dtype=None):     inputs_len = inputs.shape[0]     step = chunk_len - stride_l...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 4

Context: ...           align_to = getattr(self.model.config, "inputs_to_logits_ratio", 1)             chunk_len = int(round(chunk_leng...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `is_last`

Occurrences: 11

Context: ... if chunk_start_idx == 0 else stride_left         is_last = chunk_end_idx >= inputs_len         _stride_rig...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ls import PreTrainedTokenizer from ..utils import is_torch_available, is_torchaudio_available, is_torchcodec_available...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...Tokenizer from ..utils import is_torch_available, is_torchaudio_available, is_torchcodec_available, logging from .audio_uti...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ...port is_torch_available, is_torchaudio_available, is_torchcodec_available, logging from .audio_utils import ffmpeg_read fro...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/main_classes/text_generation).          Return:             `D...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `main_input_name`

Occurrences: 6

Context: ...on_config"] = self.generation_config              main_input_name = self.model.main_input_name if hasattr(self.mode...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ... the following default values will be used:     - max_new_tokens: 256     - num_beams: 5      Example:      ```pyt...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...eature_extractor.chunk_length / self.model.config.max_source_positions             # Send the chunking back to seconds, ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `model_inputs`

Occurrences: 12

Context: ...ue, **processed, **extra}      def _forward(self, model_inputs, return_timestamps=False, **generate_kwargs):    ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ...out, **extra}      def postprocess(         self, model_outputs, decoder_kwargs: dict | None = None, return_times...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ost-processing parameters         if model.config.model_type == "whisper":             self.type = "seq2seq_wh...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_SPEECH_SEQ_2_SEQ_MAPPING_NAMES  ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._utils import SequenceFeatureExtractor     from ..modeling_utils import PreTrainedModel  logger = logging.get_logg...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `n_samples`

Occurrences: 1

Context: ...per" and inputs.shape[0] > self.feature_extractor.n_samples:                 processed = self.feature_extract...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `new_seq`

Occurrences: 2

Context: ... tok_id not in tokenizer.all_special_ids]     for new_seq in sequences[1:]:         new_sequence = [tok_id ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `new_sequence`

Occurrences: 4

Context: ...al_ids]     for new_seq in sequences[1:]:         new_sequence = [tok_id for tok_id in new_seq[0].tolist() if to...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `new_stride`

Occurrences: 2

Context: ...t = int(round(right / input_n * token_n))         new_stride = (token_n, left, right)         new_strides.appe...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `new_strides`

Occurrences: 3

Context: ...SEQ] for tokens     # [B, SEQ, V] for logits      new_strides = []     for input_n, left, right in stride:     ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ues will be used:     - max_new_tokens: 256     - num_beams: 5      Example:      ```python     >>> from tran...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...s()                  # torchcodec always returns (num_channels, num_samples)                 # while before (dat...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...                     )                     extra["num_frames"] = processed.pop("num_frames")                 e...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...       # torchcodec always returns (num_channels, num_samples)                 # while before (datasets < 4.0) ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...rt TYPE_CHECKING, Any, Union  import httpx import numpy as np  from ..generation import GenerationConfig ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `output_char_offsets`

Occurrences: 1

Context: ...  items, skip_special_tokens=skip_special_tokens, output_char_offsets=True                 )["char_offsets"]           ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `pipeline`

Occurrences: 16

Context: ...:      ```python     >>> from transformers import pipeline      >>> transcriber = pipeline(model="openai/whi...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      Arguments:         model ([`PreTrainedModel...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...de is not None:                 # Send stride to `postprocess`.                 # it needs to be handled there ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `postprocess_params`

Occurrences: 5

Context: ...s_params = {}         forward_params = {}         postprocess_params = {}          # Preprocess params         if chun...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...rams, forward_params, postprocess_params      def preprocess(self, inputs, chunk_length_s=0, stride_length_s=N...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...e=None,         **generate_kwargs,     ):         preprocess_params = {}         forward_params = {}         postproc...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `pyctcdecode`

Occurrences: 5

Context: ...import ChunkPipeline   if TYPE_CHECKING:     from pyctcdecode import BeamSearchDecoderCTC      from ..feature_e...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `replace_word_delimiter_char`

Occurrences: 1

Context: ...kenizer._get_word_offsets(offsets, self.tokenizer.replace_word_delimiter_char)          if return_timestamps and self.type not ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `rescale_stride`

Occurrences: 3

Context: ...rt MODEL_FOR_SPEECH_SEQ_2_SEQ_MAPPING_NAMES   def rescale_stride(stride, ratio):     """     Rescales the stride v...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...ate,             return_tensors="pt",             return_attention_mask=True,         )         if dtype is not None:    ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `return_language`

Occurrences: 7

Context: ...rgs=None,         return_timestamps=None,         return_language=None,         **generate_kwargs,     ):         p...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `return_segments`

Occurrences: 1

Context: ...mps"] = True                     generate_kwargs["return_segments"] = True              # User-defined `generation_...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rate=feature_extractor.sampling_rate,             return_tensors="pt",             return_attention_mask=True,    ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `return_timestamps`

Occurrences: 41

Context: ...). Only use `stride` with CTC models.             return_timestamps (*optional*, `str` or `bool`):                 On...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `return_token_timestamps`

Occurrences: 2

Context: ...     return_tensors="pt",                         return_token_timestamps=True,                         return_attention_ma...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `right_n`

Occurrences: 2

Context: ...g (which doesn't exist right now)                 right_n = total_n - right                 items = items[:...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `sample_rate`

Occurrences: 1

Context: ...{"array": _array, "sampling_rate": _audio_samples.sample_rate}          if isinstance(inputs, dict):           ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `sampling_rate`

Occurrences: 29

Context: ...feature_extractor(             chunk,             sampling_rate=feature_extractor.sampling_rate,             retu...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `segment_list`

Occurrences: 2

Context: ...h.cat([segment["token_timestamps"] for segment in segment_list])                         for segment_list in tok...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ... elif self.type != "seq2seq_whisper":             skip_special_tokens = self.type != "ctc"             text = self.toke...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `start_offset`

Occurrences: 4

Context: ...          offsets = []                 for word, (start_offset, end_offset) in chunk_offset:                    ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `stride_left`

Occurrences: 9

Context: ... chunk_iter(inputs, feature_extractor, chunk_len, stride_left, stride_right, dtype=None):     inputs_len = inpu...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `stride_length_s`

Occurrences: 15

Context: .../blog/asr-chunking).              </Tip>          stride_length_s (`float`, *optional*, defaults to `chunk_length_s...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `stride_right`

Occurrences: 9

Context: ...nputs, feature_extractor, chunk_len, stride_left, stride_right, dtype=None):     inputs_len = inputs.shape[0]   ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `text_generation`

Occurrences: 1

Context: .../huggingface.co/docs/transformers/en/main_classes/text_generation).          Return:             `Dict`: A dictiona...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `time_precision`

Occurrences: 3

Context: ... elif self.type == "seq2seq_whisper":             time_precision = self.feature_extractor.chunk_length / self.mode...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `tok_id`

Occurrences: 6

Context: ...hould be more tolerant to errors.     sequence = [tok_id for tok_id in sequences[0][0].tolist() if tok_id ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `token_n`

Occurrences: 4

Context: ...]     for input_n, left, right in stride:         token_n = int(round(input_n * ratio))         left = int(...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `token_timestamps`

Occurrences: 7

Context: ...           out = {"tokens": tokens["sequences"], "token_timestamps": tokens["token_timestamps"]}                 els...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... from ..generation import GenerationConfig from ..tokenization_utils import PreTrainedTokenizer from ..utils import is...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `torch`

Occurrences: 13

Context: ...er(__name__)  if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `torchaudio`

Occurrences: 4

Context: ..._torchaudio_available():                     from torchaudio import functional as F                 else:     ...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `torchcodec`

Occurrences: 3

Context: ... if is_torchcodec_available():             import torchcodec              if isinstance(inputs, torchcodec.dec...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `total_n`

Occurrences: 2

Context: ...f.type in {"ctc", "ctc_with_lm"}:                 total_n, left, right = stride                 # Total_n m...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...eams: 5      Example:      ```python     >>> from transformers import pipeline      >>> transcriber = pipeline(m...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `type_warning`

Occurrences: 3

Context: ...whisper"] and not ignore_warning:                 type_warning = (                     "Using `chunk_length_s` i...

[View in documentation](automatic_speech_recognition.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. from collections import defaultdict from typing import TYPE_CHECKING, Any, Union  import httpx im...

[View in documentation](automatic_speech_recognition.py_docs.md)

