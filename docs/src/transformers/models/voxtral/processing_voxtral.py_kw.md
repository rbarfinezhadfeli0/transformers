# Keywords: processing_voxtral.py

**File**: `src/transformers/models/voxtral/processing_voxtral.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AllKwargsForChatTemplate`

Occurrences: 4

Context: ...port BatchFeature from ...processing_utils import AllKwargsForChatTemplate, AudioKwargs, ProcessingKwargs, ProcessorMixin, U...

[View in documentation](processing_voxtral.py_docs.md)

### `AudioInput`

Occurrences: 2

Context: ... TranscriptionRequest  from ...audio_utils import AudioInput, load_audio_as, make_list_of_audio from ...featur...

[View in documentation](processing_voxtral.py_docs.md)

### `AudioKwargs`

Occurrences: 2

Context: ...processing_utils import AllKwargsForChatTemplate, AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_voxtral.py_docs.md)

### `BatchFeature`

Occurrences: 6

Context: ..._of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils import AllKwargsForChatT...

[View in documentation](processing_voxtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Sesame and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_voxtral.py_docs.md)

### `MistralCommonTokenizer`

Occurrences: 7

Context: ...which wraps [`WhisperFeatureExtractor`] and     [`MistralCommonTokenizer`] into a single processor that inherits both the ...

[View in documentation](processing_voxtral.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...or` objects.                     - `'np'`: Return NumPy `np.ndarray` objects.         Returns:           ...

[View in documentation](processing_voxtral.py_docs.md)

### `Optional`

Occurrences: 6

Context: ... under the License.  import io from typing import Optional, Union  from ...utils import is_mistral_common_av...

[View in documentation](processing_voxtral.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   logger = logging.get_logger(__name__...

[View in documentation](processing_voxtral.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ils import AllKwargsForChatTemplate, AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_voxtral.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...gsForChatTemplate, AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_voxtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... values are:                     - `'pt'`: Return PyTorch `torch.Tensor` objects.                     - `'n...

[View in documentation](processing_voxtral.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_voxtral.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   logger = logging.get_logger(__name__)   class V...

[View in documentation](processing_voxtral.py_docs.md)

### `TranscriptionRequest`

Occurrences: 2

Context: ...tral_common.protocol.transcription.request import TranscriptionRequest  from ...audio_utils import AudioInput, load_audi...

[View in documentation](processing_voxtral.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...generation_prompt", False):                 raise ValueError(                     "continue_final_message and ...

[View in documentation](processing_voxtral.py_docs.md)

### `VoxtralAudioKwargs`

Occurrences: 1

Context: ...t   logger = logging.get_logger(__name__)   class VoxtralAudioKwargs(AudioKwargs, total=False):     max_source_positio...

[View in documentation](processing_voxtral.py_docs.md)

### `VoxtralProcessor`

Occurrences: 9

Context: ...       "tokenize": True,         },     }   class VoxtralProcessor(ProcessorMixin):     r"""     Constructs a Voxtra...

[View in documentation](processing_voxtral.py_docs.md)

### `VoxtralProcessorKwargs`

Occurrences: 7

Context: ...:     max_source_positions: Optional[int]   class VoxtralProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_voxtral.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 5

Context: ...     Constructs a Voxtral processor which wraps [`WhisperFeatureExtractor`] and     [`MistralCommonTokenizer`] into a singl...

[View in documentation](processing_voxtral.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...ureExtractor's         [`~WhisperFeatureExtractor.__call__`] to prepare input features to the model.        ...

[View in documentation](processing_voxtral.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(         self,         feature_extractor,        ...

[View in documentation](processing_voxtral.py_docs.md)

### `_retrieve_input_features`

Occurrences: 3

Context: ...).__init__(feature_extractor, tokenizer)      def _retrieve_input_features(self, audio, max_source_positions, **kwargs):    ...

[View in documentation](processing_voxtral.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...inal_message", False):             if kwargs.get("add_generation_prompt", False):                 raise ValueError(      ...

[View in documentation](processing_voxtral.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...                   input_ids,                     add_special_tokens=False,                     **text_kwargs,        ...

[View in documentation](processing_voxtral.py_docs.md)

### `apply_chat_template`

Occurrences: 7

Context: ...   return torch.cat(input_features_list)      def apply_chat_template(         self,         conversation: Union[list[d...

[View in documentation](processing_voxtral.py_docs.md)

### `apply_transcription_request`

Occurrences: 5

Context: ...ocessor.apply_chat_template`] method.         2. `apply_transcription_request` [`~VoxtralProcessor.apply_transcription_request`...

[View in documentation](processing_voxtral.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...urned when `audio` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_array`

Occurrences: 3

Context: ... """         input_features_list = []         for audio_array in audio:             audio_inputs = self.feature...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_arrays`

Occurrences: 3

Context: ...        input_ids = []         texts = []         audio_arrays = []         for audio_el, language_el in zip(aud...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_buffers`

Occurrences: 3

Context: ...at ({len(format)})"                 )             audio_buffers = []             for array, f in zip(audio, forma...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_el`

Occurrences: 2

Context: ... texts = []         audio_arrays = []         for audio_el, language_el in zip(audio, language):            ...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_inputs`

Occurrences: 2

Context: ... []         for audio_array in audio:             audio_inputs = self.feature_extractor(audio_array, **kwargs)  ...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_kwargs`

Occurrences: 18

Context: ...             "padding": True,         },         "audio_kwargs": {             "sampling_rate": 16000,          ...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_path`

Occurrences: 3

Context: ...dio-samples/resolve/main/bcn_weather.mp3"         audio_path = hf_hub_download(repo_id="hf-internal-testing/du...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_token`

Occurrences: 3

Context: ... ):         self.audio_token_id = 24         self.audio_token = tokenizer.convert_ids_to_tokens(self.audio_toke...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ...extractor,         tokenizer,     ):         self.audio_token_id = 24         self.audio_token = tokenizer.convert...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_url`

Occurrences: 2

Context: ...formers.audio_utils import load_audio_as          audio_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](processing_voxtral.py_docs.md)

### `audio_utils`

Occurrences: 2

Context: ...tion.request import TranscriptionRequest  from ...audio_utils import AudioInput, load_audio_as, make_list_of_au...

[View in documentation](processing_voxtral.py_docs.md)

### `bcn_weather`

Occurrences: 2

Context: ...internal-testing/dummy-audio-samples/resolve/main/bcn_weather.mp3"         audio_path = hf_hub_download(repo_id...

[View in documentation](processing_voxtral.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ..."max_source_positions": 3000,         },         "common_kwargs": {             "return_tensors": "pt",          ...

[View in documentation](processing_voxtral.py_docs.md)

### `continue_final_message`

Occurrences: 4

Context: ...ion to format.         """         if kwargs.get("continue_final_message", False):             if kwargs.get("add_generati...

[View in documentation](processing_voxtral.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...oken_id = 24         self.audio_token = tokenizer.convert_ids_to_tokens(self.audio_token_id)          super().__init__(fe...

[View in documentation](processing_voxtral.py_docs.md)

### `default_value`

Occurrences: 2

Context: ...plate.__annotations__[kwarg_type]                 default_value = getattr(kwarg_type_defaults, key, None)        ...

[View in documentation](processing_voxtral.py_docs.md)

### `encode_transcription`

Occurrences: 1

Context: ..._transcription_request = self.tokenizer.tokenizer.encode_transcription(transcription_request)              input_ids.app...

[View in documentation](processing_voxtral.py_docs.md)

### `encoded_instruct_inputs`

Occurrences: 5

Context: ...okenizer_kwargs.pop("return_dict", True)          encoded_instruct_inputs = self.tokenizer.apply_chat_template(            ...

[View in documentation](processing_voxtral.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...oInput, load_audio_as, make_list_of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_voxtral.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...    tokenizer functionalities.      Args:         feature_extractor ([`WhisperFeatureExtractor`]):             The fe...

[View in documentation](processing_voxtral.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...].reshape(                 self.feature_extractor.feature_size, -1, max_source_positions             )          ...

[View in documentation](processing_voxtral.py_docs.md)

### `force_mono`

Occurrences: 3

Context: ...load_audio_as(audio_path, return_format="base64", force_mono=True)          # audio + text         conversatio...

[View in documentation](processing_voxtral.py_docs.md)

### `from_openai`

Occurrences: 1

Context: ...     transcription_request = TranscriptionRequest.from_openai(openai_transcription_request)             tokeniz...

[View in documentation](processing_voxtral.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...,         ]          processor = VoxtralProcessor.from_pretrained("mistralai/Voxtral-Mini-3B-2507")         inputs ...

[View in documentation](processing_voxtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t PreTokenizedInput, TextInput   logger = logging.get_logger(__name__)   class VoxtralAudioKwargs(AudioKwargs,...

[View in documentation](processing_voxtral.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...    ```python         from huggingface_hub import hf_hub_download         from transformers.audio_utils import load...

[View in documentation](processing_voxtral.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ee example below.          ```python         from huggingface_hub import hf_hub_download         from transformers....

[View in documentation](processing_voxtral.py_docs.md)

### `input_features`

Occurrences: 6

Context: ...then stack them along batch dimension             input_features = audio_inputs["input_features"].reshape(        ...

[View in documentation](processing_voxtral.py_docs.md)

### `input_features_list`

Occurrences: 3

Context: ...unks of max_source_positions.         """         input_features_list = []         for audio_array in audio:           ...

[View in documentation](processing_voxtral.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_voxtral.py_docs.md)

### `is_batched`

Occurrences: 3

Context: ...onversation[0], "content")         ):             is_batched = True             conversations = conversation  ...

[View in documentation](processing_voxtral.py_docs.md)

### `is_list_of_audio`

Occurrences: 2

Context: ... all(isinstance(el, str) for el in audio)         is_list_of_audio = not (is_str or is_list_of_str)          if is_l...

[View in documentation](processing_voxtral.py_docs.md)

### `is_list_of_str`

Occurrences: 3

Context: ...          is_str = isinstance(audio, str)         is_list_of_str = all(isinstance(el, str) for el in audio)       ...

[View in documentation](processing_voxtral.py_docs.md)

### `is_mistral_common_available`

Occurrences: 2

Context: ...ping import Optional, Union  from ...utils import is_mistral_common_available, is_soundfile_available, is_torch_available, logg...

[View in documentation](processing_voxtral.py_docs.md)

### `is_soundfile_available`

Occurrences: 2

Context: ...from ...utils import is_mistral_common_available, is_soundfile_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](processing_voxtral.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_voxtral.py_docs.md)

### `is_str`

Occurrences: 3

Context: ...o_kwargs = output_kwargs["audio_kwargs"]          is_str = isinstance(audio, str)         is_list_of_str =...

[View in documentation](processing_voxtral.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mistral_common_available, is_soundfile_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](processing_voxtral.py_docs.md)

### `kwarg_type`

Occurrences: 4

Context: ...    "template_kwargs": {},         }          for kwarg_type in processed_kwargs:             for key in AllKw...

[View in documentation](processing_voxtral.py_docs.md)

### `kwarg_type_defaults`

Occurrences: 2

Context: ...ns__[kwarg_type].__annotations__:                 kwarg_type_defaults = AllKwargsForChatTemplate.__annotations__[kwarg_...

[View in documentation](processing_voxtral.py_docs.md)

### `language_el`

Occurrences: 2

Context: ...]         audio_arrays = []         for audio_el, language_el in zip(audio, language):             openai_trans...

[View in documentation](processing_voxtral.py_docs.md)

### `load_audio_as`

Occurrences: 5

Context: ...onRequest  from ...audio_utils import AudioInput, load_audio_as, make_list_of_audio from ...feature_extraction_ut...

[View in documentation](processing_voxtral.py_docs.md)

### `make_list_of_audio`

Occurrences: 2

Context: ... ...audio_utils import AudioInput, load_audio_as, make_list_of_audio from ...feature_extraction_utils import BatchFeat...

[View in documentation](processing_voxtral.py_docs.md)

### `max_source_positions`

Occurrences: 12

Context: ...VoxtralAudioKwargs(AudioKwargs, total=False):     max_source_positions: Optional[int]   class VoxtralProcessorKwargs(Pro...

[View in documentation](processing_voxtral.py_docs.md)

### `mistral_common`

Occurrences: 3

Context: ...as sf  if is_mistral_common_available():     from mistral_common.protocol.transcription.request import Transcripti...

[View in documentation](processing_voxtral.py_docs.md)

### `mistral_common.protocol.transcription.request`

Occurrences: 1

Context: ...as sf  if is_mistral_common_available():     from mistral_common.protocol.transcription.request import TranscriptionRequest  from ...audio_utils ...

[View in documentation](processing_voxtral.py_docs.md)

### `mm_load_kwargs`

Occurrences: 6

Context: ...emplate         processed_kwargs = {             "mm_load_kwargs": {},             "template_kwargs": {},         ...

[View in documentation](processing_voxtral.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...audio: Union[str, list[str], AudioInput],         model_id: str,         language: Optional[Union[str, list[...

[View in documentation](processing_voxtral.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_voxtral.py_docs.md)

### `n_audio`

Occurrences: 5

Context: ...uffers          # validate language input         n_audio = len(audio)         if isinstance(language, str)...

[View in documentation](processing_voxtral.py_docs.md)

### `openai_transcription_request`

Occurrences: 2

Context: ... language_el in zip(audio, language):             openai_transcription_request = {                 "model": model_id,           ...

[View in documentation](processing_voxtral.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ...se 'It'} will be ignored."             )          output_kwargs = self._merge_kwargs(             VoxtralProcesso...

[View in documentation](processing_voxtral.py_docs.md)

### `overlapping_keys`

Occurrences: 8

Context: ...in kwargs for key in mm_load_kwargs):             overlapping_keys = [key for key in mm_load_kwargs if key in kwargs...

[View in documentation](processing_voxtral.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...ue,             "truncation": False,             "pad_to_multiple_of": 480000,             "max_source_positions": 300...

[View in documentation](processing_voxtral.py_docs.md)

### `processed_kwargs`

Occurrences: 6

Context: ...ld be used by different parts of template         processed_kwargs = {             "mm_load_kwargs": {},            ...

[View in documentation](processing_voxtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import AllKwargsForChatTemplate, AudioKwargs, Pro...

[View in documentation](processing_voxtral.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...weather.mp3"         audio_path = hf_hub_download(repo_id="hf-internal-testing/dummy-audio-samples", filena...

[View in documentation](processing_voxtral.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...dummy-audio-samples", filename="bcn_weather.mp3", repo_type="dataset")         audio_base64 = load_audio_as(a...

[View in documentation](processing_voxtral.py_docs.md)

### `return_assistant_tokens_mask`

Occurrences: 2

Context: ...ad."                 )             if kwargs.get("return_assistant_tokens_mask", False):                 raise ValueError("conti...

[View in documentation](processing_voxtral.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_voxtral.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...             "return_tensors": "pt",             "return_dict": True,             "tokenize": True,         }, ...

[View in documentation](processing_voxtral.py_docs.md)

### `return_format`

Occurrences: 3

Context: ...         audio_base64 = load_audio_as(audio_path, return_format="base64", force_mono=True)          # audio + tex...

[View in documentation](processing_voxtral.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...       },         "common_kwargs": {             "return_tensors": "pt",             "return_dict": True,         ...

[View in documentation](processing_voxtral.py_docs.md)

### `sampling_rate`

Occurrences: 16

Context: ...        },         "audio_kwargs": {             "sampling_rate": 16000,             "padding": True,            ...

[View in documentation](processing_voxtral.py_docs.md)

### `soundfile`

Occurrences: 1

Context: ...rt torch  if is_soundfile_available():     import soundfile as sf  if is_mistral_common_available():     from...

[View in documentation](processing_voxtral.py_docs.md)

### `template_kwargs`

Occurrences: 3

Context: ... {             "mm_load_kwargs": {},             "template_kwargs": {},         }          for kwarg_type in proces...

[View in documentation](processing_voxtral.py_docs.md)

### `tensor_type`

Occurrences: 3

Context: ...)                  return BatchFeature(data=data, tensor_type=return_tensors)          if not is_batched:      ...

[View in documentation](processing_voxtral.py_docs.md)

### `text_kwargs`

Occurrences: 14

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": True,         },      ...

[View in documentation](processing_voxtral.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   logger = lo...

[View in documentation](processing_voxtral.py_docs.md)

### `tokenized_transcription_request`

Occurrences: 4

Context: ..._openai(openai_transcription_request)             tokenized_transcription_request = self.tokenizer.tokenizer.encode_transcription(t...

[View in documentation](processing_voxtral.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 5

Context: ...} only supports `return_tensors='pt'`.")          tokenizer_kwargs = {**processed_kwargs["template_kwargs"], **text_...

[View in documentation](processing_voxtral.py_docs.md)

### `torch`

Occurrences: 9

Context: ...le, logging   if is_torch_available():     import torch  if is_soundfile_available():     import soundfil...

[View in documentation](processing_voxtral.py_docs.md)

### `transcription_request`

Occurrences: 2

Context: ...anguage": language_el,             }              transcription_request = TranscriptionRequest.from_openai(openai_transcr...

[View in documentation](processing_voxtral.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ggingface_hub import hf_hub_download         from transformers.audio_utils import load_audio_as          audio_u...

[View in documentation](processing_voxtral.py_docs.md)

### `transformers.audio_utils`

Occurrences: 1

Context: ...ggingface_hub import hf_hub_download         from transformers.audio_utils import load_audio_as          audio_url = "https:...

[View in documentation](processing_voxtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ... # limitations under the License.  import io from typing import Optional, Union  from ...utils import is_m...

[View in documentation](processing_voxtral.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... if sampling_rate is None:                 logger.warning_once(                     f"You've provided audio with...

[View in documentation](processing_voxtral.py_docs.md)

