# Keywords: text_to_audio.py

**File**: `src/transformers/pipelines/text_to_audio.py`
**Keywords extracted**: 68

---

## Keyword Index

### `AutoModelForTextToSpectrogram`

Occurrences: 1

Context: ...peline using any `AutoModelForTextToWaveform` or `AutoModelForTextToSpectrogram`. This     pipeline generates an audio file from ...

[View in documentation](text_to_audio.py_docs.md)

### `AutoModelForTextToWaveform`

Occurrences: 1

Context: ...     Text-to-audio generation pipeline using any `AutoModelForTextToWaveform` or `AutoModelForTextToSpectrogram`. This     pip...

[View in documentation](text_to_audio.py_docs.md)

### `BarkProcessor`

Occurrences: 1

Context: ...ark":             # bark Tokenizer is called with BarkProcessor which uses those kwargs             new_kwargs = ...

[View in documentation](text_to_audio.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ng import Any, overload  from ..generation import GenerationConfig from ..utils import is_torch_available from .base...

[View in documentation](text_to_audio.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](text_to_audio.py_docs.md)

### `List`

Occurrences: 1

Context: ... limitations under the License.from typing import List, Union from typing import Any, overload  from ..g...

[View in documentation](text_to_audio.py_docs.md)

### `MODEL_FOR_TEXT_TO_SPECTROGRAM_MAPPING`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_TEXT_TO_SPECTROGRAM_MAPPING     from ..models.speecht5.modeling_speecht5 impo...

[View in documentation](text_to_audio.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...utils import is_torch_available from .base import Pipeline   if is_torch_available():     import torch      ...

[View in documentation](text_to_audio.py_docs.md)

### `SpeechT5HifiGan`

Occurrences: 2

Context: ...  from ..models.speecht5.modeling_speecht5 import SpeechT5HifiGan  DEFAULT_VOCODER_ID = "microsoft/speecht5_hifigan...

[View in documentation](text_to_audio.py_docs.md)

### `TextToAudioPipeline`

Occurrences: 5

Context: ...VOCODER_ID = "microsoft/speecht5_hifigan"   class TextToAudioPipeline(Pipeline):     """     Text-to-audio generation p...

[View in documentation](text_to_audio.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   if len(generate_kwargs):                 raise ValueError(                     "You're using the `TextToAud...

[View in documentation](text_to_audio.py_docs.md)

### `__call__`

Occurrences: 6

Context: ...assed to the model by using [`TextToAudioPipeline.__call__.forward_params`] or     [`TextToAudioPipeline.__c...

[View in documentation](text_to_audio.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig(         max_new_tokens=256,     )      def __init__(self, *args, vocoder=None, sampling_rate=None, no...

[View in documentation](text_to_audio.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...urn_tensors="pt")          return output      def _forward(self, model_inputs, **kwargs):         # we expec...

[View in documentation](text_to_audio.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ....__call__(text_inputs, **forward_params)      def _sanitize_parameters(         self,         preprocess_params=None,   ...

[View in documentation](text_to_audio.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ax_input_semantic_length", 256),                 "add_special_tokens": False,                 "return_attention_mask":...

[View in documentation](text_to_audio.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...ate_kwargs=None,     ):         if getattr(self, "assistant_model", None) is not None:             generate_kwargs[...

[View in documentation](text_to_audio.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ... = self.assistant_model         if getattr(self, "assistant_tokenizer", None) is not None:             generate_kwargs[...

[View in documentation](text_to_audio.py_docs.md)

### `audio_length`

Occurrences: 1

Context: ...- **audio** (`np.ndarray` of shape `(nb_channels, audio_length)`) -- The generated audio waveform.             -...

[View in documentation](text_to_audio.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ... kwargs["generate_kwargs"]          if self.model.can_generate():             # we expect some kwargs to be addi...

[View in documentation](text_to_audio.py_docs.md)

### `codec_config`

Occurrences: 2

Context: ...mpling_rate                 elif getattr(config, "codec_config", None) is not None:                     sampling...

[View in documentation](text_to_audio.py_docs.md)

### `config`

Occurrences: 12

Context: ... docstring is updated when the default generation config is changed     _default_generation_config = Gener...

[View in documentation](text_to_audio.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...c length     >>> generate_kwargs = {     ...     "do_sample": True,     ...     "temperature": 0.7,     ...  ...

[View in documentation](text_to_audio.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...ot self.no_processor and hasattr(self.processor, "feature_extractor"):             self.sampling_rate = self.processo...

[View in documentation](text_to_audio.py_docs.md)

### `forward_params`

Occurrences: 18

Context: ...the model by using [`TextToAudioPipeline.__call__.forward_params`] or     [`TextToAudioPipeline.__call__.generate_...

[View in documentation](text_to_audio.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... self.vocoder = (                 SpeechT5HifiGan.from_pretrained(DEFAULT_VOCODER_ID).to(self.model.device)        ...

[View in documentation](text_to_audio.py_docs.md)

### `gen_config`

Occurrences: 3

Context: ...           config = self.model.config             gen_config = self.model.__dict__.get("generation_config", No...

[View in documentation](text_to_audio.py_docs.md)

### `generate_config`

Occurrences: 1

Context: ...     The dictionary of ad-hoc parametrization of `generate_config` to be used for the generation call. For a       ...

[View in documentation](text_to_audio.py_docs.md)

### `generate_kwargs`

Occurrences: 26

Context: ...rd_params`] or     [`TextToAudioPipeline.__call__.generate_kwargs`].      Example:      ```python     >>> from tran...

[View in documentation](text_to_audio.py_docs.md)

### `generation_config`

Occurrences: 7

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](text_to_audio.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ation import GenerationConfig from ..utils import is_torch_available from .base import Pipeline   if is_torch_availabl...

[View in documentation](text_to_audio.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/main_classes/text_generation). `generate_kwargs` are          ...

[View in documentation](text_to_audio.py_docs.md)

### `max_input_semantic_length`

Occurrences: 1

Context: ...gth": self.generation_config.semantic_config.get("max_input_semantic_length", 256),                 "add_special_tokens": Fal...

[View in documentation](text_to_audio.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...wargs             new_kwargs = {                 "max_length": self.generation_config.semantic_config.get("max...

[View in documentation](text_to_audio.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ... the following default values will be used:     - max_new_tokens: 256      Example:      ```python     >>> from tr...

[View in documentation](text_to_audio.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...")          return output      def _forward(self, model_inputs, **kwargs):         # we expect some kwargs to be...

[View in documentation](text_to_audio.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...      text = [text]          if self.model.config.model_type == "bark":             # bark Tokenizer is called...

[View in documentation](text_to_audio.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_TEXT_TO_SPECTROGRAM_MAPPING     ...

[View in documentation](text_to_audio.py_docs.md)

### `music_generator`

Occurrences: 2

Context: ...   >>> from transformers import pipeline      >>> music_generator = pipeline(task="text-to-audio", model="facebook/...

[View in documentation](text_to_audio.py_docs.md)

### `nb_channels`

Occurrences: 1

Context: ...             - **audio** (`np.ndarray` of shape `(nb_channels, audio_length)`) -- The generated audio waveform....

[View in documentation](text_to_audio.py_docs.md)

### `new_kwargs`

Occurrences: 3

Context: ...BarkProcessor which uses those kwargs             new_kwargs = {                 "max_length": self.generation...

[View in documentation](text_to_audio.py_docs.md)

### `no_processor`

Occurrences: 6

Context: ...__(self, *args, vocoder=None, sampling_rate=None, no_processor=True, **kwargs):         super().__init__(*args, ...

[View in documentation](text_to_audio.py_docs.md)

### `output_dict`

Occurrences: 5

Context: ...params      def postprocess(self, audio):         output_dict = {}          if self.model.config.model_type == ...

[View in documentation](text_to_audio.py_docs.md)

### `pipeline`

Occurrences: 11

Context: ...e(Pipeline):     """     Text-to-audio generation pipeline using any `AutoModelForTextToWaveform` or `AutoMo...

[View in documentation](text_to_audio.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      <Tip>      You can specify parameters passe...

[View in documentation](text_to_audio.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...ocess_params, params, postprocess_params      def postprocess(self, audio):         output_dict = {}          i...

[View in documentation](text_to_audio.py_docs.md)

### `postprocess_params`

Occurrences: 2

Context: ... None:             preprocess_params = {}         postprocess_params = {}          return preprocess_params, params, p...

[View in documentation](text_to_audio.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...rocessor.feature_extractor.sampling_rate      def preprocess(self, text, **kwargs):         if isinstance(text...

[View in documentation](text_to_audio.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...  def _sanitize_parameters(         self,         preprocess_params=None,         forward_params=None,         genera...

[View in documentation](text_to_audio.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...    "add_special_tokens": False,                 "return_attention_mask": True,                 "return_token_type_ids": ...

[View in documentation](text_to_audio.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...sor         output = preprocessor(text, **kwargs, return_tensors="pt")          return output      def _forward(se...

[View in documentation](text_to_audio.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...  "return_attention_mask": True,                 "return_token_type_ids": False,                 "padding": "max_length",...

[View in documentation](text_to_audio.py_docs.md)

### `sample_rate`

Occurrences: 1

Context: ..._dict())              for sampling_rate_name in ["sample_rate", "sampling_rate"]:                 sampling_rate...

[View in documentation](text_to_audio.py_docs.md)

### `sampling_rate`

Occurrences: 24

Context: ...phone!")      >>> audio = output["audio"]     >>> sampling_rate = output["sampling_rate"]     ```      Learn more...

[View in documentation](text_to_audio.py_docs.md)

### `sampling_rate_name`

Occurrences: 3

Context: ...fig.update(gen_config.to_dict())              for sampling_rate_name in ["sample_rate", "sampling_rate"]:             ...

[View in documentation](text_to_audio.py_docs.md)

### `semantic_config`

Occurrences: 1

Context: ...             "max_length": self.generation_config.semantic_config.get("max_input_semantic_length", 256),           ...

[View in documentation](text_to_audio.py_docs.md)

### `text_generation`

Occurrences: 1

Context: .../huggingface.co/docs/transformers/en/main_classes/text_generation). `generate_kwargs` are                 only pass...

[View in documentation](text_to_audio.py_docs.md)

### `text_inputs`

Occurrences: 5

Context: ...turn output      @overload     def __call__(self, text_inputs: str, **forward_params: Any) -> dict[str, Any]: ....

[View in documentation](text_to_audio.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ot None:                 config.update(gen_config.to_dict())              for sampling_rate_name in ["sampl...

[View in documentation](text_to_audio.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rt Pipeline   if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](text_to_audio.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ns: 256      Example:      ```python     >>> from transformers import pipeline      >>> pipe = pipeline(model="s...

[View in documentation](text_to_audio.py_docs.md)

### `typing`

Occurrences: 2

Context: ...missions and # limitations under the License.from typing import List, Union from typing import Any, overlo...

[View in documentation](text_to_audio.py_docs.md)

### `waveform_key`

Occurrences: 3

Context: ...elf.model.config.model_type == "csm":             waveform_key = "audio"         else:             waveform_key ...

[View in documentation](text_to_audio.py_docs.md)

