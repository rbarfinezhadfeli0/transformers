# Keywords: processing_qwen2_audio.py

**File**: `src/transformers/models/qwen2_audio/processing_qwen2_audio.py`
**Keywords extracted**: 65

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...tch of audios to be prepared. Each audio can be a NumPy array.         """         if text is None:      ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Qwen2AudioProcessorKwargs(Proc...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `Qwen2AudioProcessor`

Occurrences: 5

Context: ...     },         "audio_kwargs": {},     }   class Qwen2AudioProcessor(ProcessorMixin):     r"""     Constructs a Qwen2A...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `Qwen2AudioProcessorKwargs`

Occurrences: 3

Context: ..._base import PreTokenizedInput, TextInput   class Qwen2AudioProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class Qwen2AudioProcessorKwargs(ProcessingKwarg...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `Union`

Occurrences: 3

Context: ...sor class for Qwen2Audio. """  from typing import Union  import numpy as np  from ...feature_extraction_u...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...   """         if text is None:             raise ValueError("You need to specify `text` input to process.")  ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 4

Context: ...ioProcessor`] offers all the functionalities of [`WhisperFeatureExtractor`] and [`Qwen2TokenizerFast`]. See the     [`~Qwen...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...kenizerFast`]. See the     [`~Qwen2AudioProcessor.__call__`] and [`~Qwen2AudioProcessor.decode`] for more in...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ken to use for audio eos tokens.     """      def __init__(         self,         feature_extractor=None,   ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...      result = template.render(messages=messages, add_generation_prompt=True)         ```         """         # fmt: off ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...put_kwargs["audio_kwargs"])              # rename attention_mask to prevent conflicts later on             audio_i...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_bos`

Occurrences: 3

Context: ...dio_bos_token (`str`, *optional*, defaults to `"<|audio_bos|>"`):             The token to use for audio bos ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_bos_token`

Occurrences: 9

Context: ...       The token to use for audio tokens.         audio_bos_token (`str`, *optional*, defaults to `"<|audio_bos|>"`...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_count`

Occurrences: 4

Context: ...  # fmt: off         return (             "{% set audio_count = namespace(value=0) %}"             "{% for mess...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_eos`

Occurrences: 3

Context: ...dio_eos_token (`str`, *optional*, defaults to `"<|audio_eos|>"`):             The token to use for audio eos ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_eos_token`

Occurrences: 9

Context: ...   The token to use for audio bos tokens.         audio_eos_token (`str`, *optional*, defaults to `"<|audio_eos|>"`...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_inputs`

Occurrences: 5

Context: ...io_kwargs"]["padding"] = "max_length"             audio_inputs = self.feature_extractor(audio, **output_kwargs["...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_kwargs`

Occurrences: 4

Context: ...            "padding": False,         },         "audio_kwargs": {},     }   class Qwen2AudioProcessor(Processor...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_length`

Occurrences: 2

Context: ...e self.audio_token in sample:                     audio_length = audio_lengths.pop(0)                     input_...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_lengths`

Occurrences: 2

Context: ...ask")              expanded_text = []             audio_lengths = audio_inputs["feature_attention_mask"].sum(-1)....

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_token`

Occurrences: 14

Context: ...lt chat template                 is used.         audio_token (`str`, *optional*, defaults to `"<|AUDIO|>"`):  ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_token_end_idx`

Occurrences: 3

Context: ...sample.find(self.audio_token)                     audio_token_end_idx = audio_token_start_idx + len(self.audio_token)  ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...zer, "audio_token") else audio_token         self.audio_token_id = tokenizer.convert_tokens_to_ids(self.audio_toke...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_token_start_idx`

Occurrences: 4

Context: ...dio_token * num_audio_tokens                      audio_token_start_idx = sample.find(self.audio_token)                  ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `audio_url`

Occurrences: 3

Context: ..., "content": [                 {"type": "audio", "audio_url": "https://qianwen-res.oss-cn-beijing.aliyuncs.co...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `chat_template`

Occurrences: 6

Context: ...       The tokenizer is a required input.         chat_template (`Optional[str]`, *optional*):                 Th...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...dio_token         self.audio_token_id = tokenizer.convert_tokens_to_ids(self.audio_token)         self.audio_bos_token = ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `default_chat_template`

Occurrences: 2

Context: ...emplate is None:             chat_template = self.default_chat_template         self.audio_token = tokenizer.audio_token ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `expanded_audio_token`

Occurrences: 4

Context: ... (input_length - 2) // 2 + 1                      expanded_audio_token = self.audio_token * num_audio_tokens            ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `expanded_text`

Occurrences: 3

Context: ...= audio_inputs.pop("attention_mask")              expanded_text = []             audio_lengths = audio_inputs["fe...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `feature_attention_mask`

Occurrences: 3

Context: ...vent conflicts later on             audio_inputs["feature_attention_mask"] = audio_inputs.pop("attention_mask")           ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ... typing import Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         feature_extractor ([`WhisperFeatureExtractor`], *optional*):       ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `has_bos`

Occurrences: 2

Context: ..._idx + len(self.audio_token)                      has_bos = (                         sample[audio_token_st...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `has_eos`

Occurrences: 2

Context: ...s_token                     )                     has_eos = (                         sample[audio_token_en...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `im_end`

Occurrences: 3

Context: ...<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"                 "{% endif %}"               ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `im_start`

Occurrences: 3

Context: ...ge['role'] != 'system' %}"                     "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if audi...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...length = audio_lengths.pop(0)                     input_length = (audio_length - 1) // 2 + 1                    ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      output_kwargs["audio_kwargs"]["padding"] = "max_length"             audio_inputs = self.feature_extracto...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...ensor_type=return_tensors)      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `num_audio_tokens`

Occurrences: 6

Context: ...e have as much audios as audio tokens             num_audio_tokens = sum(sample.count(self.audio_token) for sample i...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `num_audios`

Occurrences: 4

Context: ...self.audio_token) for sample in text)             num_audios = 1 if type(audio) is np.ndarray else len(audio) ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...Qwen2Audio. """  from typing import Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...provide a string, or a list of strings")          output_kwargs = self._merge_kwargs(             Qwen2AudioProce...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `replace_str`

Occurrences: 3

Context: ...              for sample in text:                 replace_str = []                 while self.audio_token in sa...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... below             output_kwargs["audio_kwargs"]["return_attention_mask"] = True             output_kwargs["audio_kwargs"...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...sample)             text = expanded_text          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ts)          return BatchFeature(data={**inputs}, tensor_type=return_tensors)      @property     def model_inpu...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,         },     ...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Qwen2...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...           Qwen2AudioProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         featur...

[View in documentation](processing_qwen2_audio.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """ Processor class for Qwen2Audio. """  from typing import Union  import numpy as np  from ...feature...

[View in documentation](processing_qwen2_audio.py_docs.md)

