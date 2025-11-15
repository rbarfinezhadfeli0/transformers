# Keywords: processing_gemma3n.py

**File**: `src/transformers/models/gemma3n/processing_gemma3n.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_neste...

[View in documentation](processing_gemma3n.py_docs.md)

### `Gemma3nProcessor`

Occurrences: 2

Context: ... "text_kwargs": {"padding": False},     }   class Gemma3nProcessor(ProcessorMixin):     """     A processor for Gemm...

[View in documentation](processing_gemma3n.py_docs.md)

### `Gemma3nProcessorKwargs`

Occurrences: 3

Context: ..._base import PreTokenizedInput, TextInput   class Gemma3nProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_gemma3n.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 1

Context: ...ith a `pixel_values` feature.         tokenizer (`GemmaTokenizerFast`):             The text tokenizer for the model. ...

[View in documentation](processing_gemma3n.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](processing_gemma3n.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_ut...

[View in documentation](processing_gemma3n.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...limitations under the License. from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_gemma3n.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Gemma3nProcessorKwargs(Process...

[View in documentation](processing_gemma3n.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ed_list_of_images from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_gemma3n.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_gemma3n.py_docs.md)

### `SiglipImageProcessorFast`

Occurrences: 1

Context: ...eatures_mask` features.         image_processor (`SiglipImageProcessorFast`):             Image processor that prepares batc...

[View in documentation](processing_gemma3n.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class Gemma3nProcessorKwargs(ProcessingKwargs, ...

[View in documentation](processing_gemma3n.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_gemma3n.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ages is None and audio is None:             raise ValueError("Provide at least one of `text`, `images`, or `au...

[View in documentation](processing_gemma3n.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...emplate,             **kwargs,         )      def __call__(         self,         images: Optional[ImageInpu...

[View in documentation](processing_gemma3n.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t tokens that should be added to     """      def __init__(         self,         feature_extractor,        ...

[View in documentation](processing_gemma3n.py_docs.md)

### `array_ids`

Occurrences: 4

Context: ...r can't do arbitrary position token types         array_ids = text_inputs["input_ids"]         token_type_ids...

[View in documentation](processing_gemma3n.py_docs.md)

### `audio_inputs`

Occurrences: 3

Context: ...ings")          if audio is not None:             audio_inputs = self.feature_extractor(audio, **output_kwargs["...

[View in documentation](processing_gemma3n.py_docs.md)

### `audio_kwargs`

Occurrences: 1

Context: ... = self.feature_extractor(audio, **output_kwargs["audio_kwargs"])              if not text:                 text...

[View in documentation](processing_gemma3n.py_docs.md)

### `audio_seq_length`

Occurrences: 5

Context: ...ting text prompts from a set of messages.         audio_seq_length (int, *optional*, defaults to 188):             T...

[View in documentation](processing_gemma3n.py_docs.md)

### `audio_token`

Occurrences: 5

Context: ...self.boa_token = tokenizer.boa_token         self.audio_token = tokenizer.audio_token         audio_tokens_expa...

[View in documentation](processing_gemma3n.py_docs.md)

### `audio_token_id`

Occurrences: 3

Context: ....audio_seq_length = audio_seq_length         self.audio_token_id = tokenizer.audio_token_id         self.boa_token...

[View in documentation](processing_gemma3n.py_docs.md)

### `audio_tokens_expanded`

Occurrences: 2

Context: ... self.audio_token = tokenizer.audio_token         audio_tokens_expanded = "".join([tokenizer.audio_token] * audio_seq_len...

[View in documentation](processing_gemma3n.py_docs.md)

### `batched_images`

Occurrences: 5

Context: ....image_processor.fetch_images(images)             batched_images = make_nested_list_of_images(images)             ...

[View in documentation](processing_gemma3n.py_docs.md)

### `boa_token`

Occurrences: 3

Context: ..._token_id = tokenizer.audio_token_id         self.boa_token = tokenizer.boa_token         self.audio_token = ...

[View in documentation](processing_gemma3n.py_docs.md)

### `boi_token`

Occurrences: 3

Context: ..._token_id = tokenizer.image_token_id         self.boi_token = tokenizer.boi_token         self.image_token = ...

[View in documentation](processing_gemma3n.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...        The text tokenizer for the model.         chat_template (`string`, *optional*):             A Jinja templ...

[View in documentation](processing_gemma3n.py_docs.md)

### `eoa_token`

Occurrences: 1

Context: ...nizer.boa_token}{audio_tokens_expanded}{tokenizer.eoa_token}\n\n"          self.image_seq_length = image_seq_...

[View in documentation](processing_gemma3n.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...nizer.boi_token}{image_tokens_expanded}{tokenizer.eoi_token}\n\n"          super().__init__(             feat...

[View in documentation](processing_gemma3n.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_gemma3n.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...r     into a single processor.      Args:         feature_extractor (`Gemma3nAudioFeatureExtractor`):             Fea...

[View in documentation](processing_gemma3n.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             batched_images = make_nested_...

[View in documentation](processing_gemma3n.py_docs.md)

### `full_audio_sequence`

Occurrences: 2

Context: ...zer.audio_token] * audio_seq_length)         self.full_audio_sequence = f"\n\n{tokenizer.boa_token}{audio_tokens_expand...

[View in documentation](processing_gemma3n.py_docs.md)

### `full_image_sequence`

Occurrences: 2

Context: ...zer.image_token] * image_seq_length)         self.full_image_sequence = f"\n\n{tokenizer.boi_token}{image_tokens_expand...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ... = make_nested_list_of_images(images)             image_inputs = self.image_processor(batched_images, **output_k...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...ures` and `input_features_mask` features.         image_processor (`SiglipImageProcessorFast`):             Image p...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_seq_length`

Occurrences: 5

Context: ...ens that will be added to the text prompt         image_seq_length (int, *optional*, defaults to 256):             T...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_token`

Occurrences: 5

Context: ...self.boi_token = tokenizer.boi_token         self.image_token = tokenizer.image_token         image_tokens_expa...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ....image_seq_length = image_seq_length         self.image_token_id = tokenizer.image_token_id         self.boi_token...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_tokens_expanded`

Occurrences: 2

Context: ... self.image_token = tokenizer.image_token         image_tokens_expanded = "".join([tokenizer.image_token] * image_seq_len...

[View in documentation](processing_gemma3n.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images fro...

[View in documentation](processing_gemma3n.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ....image_processor(batched_images, **output_kwargs["images_kwargs"])              # Create empty text to be replace...

[View in documentation](processing_gemma3n.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_gemma3n.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...             should return a `BatchFeature` with `input_features` and `input_features_mask` features.         imag...

[View in documentation](processing_gemma3n.py_docs.md)

### `input_features_mask`

Occurrences: 1

Context: ...eturn a `BatchFeature` with `input_features` and `input_features_mask` features.         image_processor (`SiglipImageP...

[View in documentation](processing_gemma3n.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...tion token types         array_ids = text_inputs["input_ids"]         token_type_ids = np.zeros_like(array_id...

[View in documentation](processing_gemma3n.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_gemma3n.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...cense. from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_gemma3n.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...t one of `text`, `images`, or `audio`.")          output_kwargs = self._merge_kwargs(             Gemma3nProcesso...

[View in documentation](processing_gemma3n.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...hould return a `BatchFeature`             with a `pixel_values` feature.         tokenizer (`GemmaTokenizerFast`...

[View in documentation](processing_gemma3n.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, make_nested_list_of_images from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_gemma3n.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...     else:             image_inputs = {}          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_gemma3n.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...={**text_inputs, **image_inputs, **audio_inputs}, tensor_type=return_tensors)   __all__ = ["Gemma3nProcessor"] ...

[View in documentation](processing_gemma3n.py_docs.md)

### `text_inputs`

Occurrences: 7

Context: ...text_kwargs"].pop("return_tensors", None)         text_inputs = self.tokenizer(text=text, **output_kwargs["text...

[View in documentation](processing_gemma3n.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {"padding": False},     }   class Gemma3nProces...

[View in documentation](processing_gemma3n.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...     array_ids = text_inputs["input_ids"]         token_type_ids = np.zeros_like(array_ids)         token_type_ids...

[View in documentation](processing_gemma3n.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Gemma...

[View in documentation](processing_gemma3n.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             Gemma3nProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_gemma3n.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_gemma3n.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...t_inputs["input_ids"]         token_type_ids = np.zeros_like(array_ids)         token_type_ids[array_ids == se...

[View in documentation](processing_gemma3n.py_docs.md)

