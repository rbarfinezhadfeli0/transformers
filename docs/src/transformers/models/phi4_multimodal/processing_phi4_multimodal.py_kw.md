# Keywords: processing_phi4_multimodal.py

**File**: `src/transformers/models/phi4_multimodal/processing_phi4_multimodal.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...mport Optional, Union  from ...audio_utils import AudioInput from ...image_processing_utils import BatchFeatur...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ... AudioInput from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... Phi4Multimodal """  import re from typing import Optional, Union  from ...audio_utils import AudioInput fro...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `Phi4MultimodalProcessor`

Occurrences: 5

Context: ...        "device": "cpu",         },     }   class Phi4MultimodalProcessor(ProcessorMixin):     r"""     Constructs a Phi4Mu...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `Phi4MultimodalProcessorKwargs`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Phi4MultimodalProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `ProcessingKwargs`

Occurrences: 3

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Te...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._token) != len(num_img_tokens):             raise ValueError(                 "You should add as much image to...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...kenizer`]. See the     [`~Phi4MultimodalProcessor.__call__`] and [`~Phi4MultimodalProcessor.decode`] for mor...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class = "Phi4MultimodalFeatureExtractor"      def __init__(         self,         image_processor,         a...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...f token ids to be fed to a model.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_count_iter`

Occurrences: 2

Context: ...  image_count_iter = iter(num_img_tokens)         audio_count_iter = iter(audio_embed_sizes)         processed_text ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_embed_sizes`

Occurrences: 6

Context: ... embeddings to be fed to a model.             - **audio_embed_sizes** -- List of integers specifying the size of each...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_inputs`

Occurrences: 3

Context: ...age_kwargs) if images is not None else {}         audio_inputs = self.audio_processor(audio, **audio_kwargs) if ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "audio_kwargs": {             "device": "cpu",         },     }...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_processor`

Occurrences: 4

Context: ...   The image processor to use for images.         audio_processor (`Phi4MultimodalFeatureExtractor`):             T...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_processor_class`

Occurrences: 1

Context: ...       The fake audio token pattern.     """      audio_processor_class = "Phi4MultimodalFeatureExtractor"      def __ini...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_token`

Occurrences: 8

Context: ..._token_id = tokenizer.image_token_id         self.audio_token = tokenizer.audio_token         self.audio_token_...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ....audio_token = tokenizer.audio_token         self.audio_token_id = tokenizer.audio_token_id         super().__init...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...rt re from typing import Optional, Union  from ...audio_utils import AudioInput from ...image_processing_utils ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `concatenated_prompt`

Occurrences: 5

Context: ...hat the number of special tokens is sound         concatenated_prompt = "".join(text)         if concatenated_prompt.co...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `fake_audio_token_pattern`

Occurrences: 1

Context: ...            The fake image token pattern.         fake_audio_token_pattern (`str`, *optional*, defaults to `r"<\|audio_\d+\|...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `fake_image_token_pattern`

Occurrences: 1

Context: ...           The tokenizer to use for text.         fake_image_token_pattern (`str`, *optional*, defaults to `r"<\|image_\d+\|...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class Phi4MultimodalProcessorKwargs(P...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_attention_mask`

Occurrences: 1

Context: ...ch image in `input_image_embeds`.             - **image_attention_mask** -- List of attention masks for each image in `i...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_count_iter`

Occurrences: 2

Context: ...that the count of replacement is dynamic)         image_count_iter = iter(num_img_tokens)         audio_count_iter =...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ...o_kwargs = output_kwargs["audio_kwargs"]          image_inputs = self.image_processor(images, **image_kwargs) if...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_kwargs`

Occurrences: 2

Context: ...gs, self.tokenizer.init_kwargs, **kwargs)         image_kwargs = output_kwargs["images_kwargs"]         audio_kw...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...on  from ...audio_utils import AudioInput from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor (`Phi4MultimodalImageProcessorFast`):            ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...ixel values to be fed to a model.             - **image_sizes** -- List of tuples specifying the size of each i...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_token`

Occurrences: 8

Context: ... tokenizer,         **kwargs,     ):         self.image_token = tokenizer.image_token         self.image_token_...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ....image_token = tokenizer.image_token         self.image_token_id = tokenizer.image_token_id         self.audio_tok...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ..., **kwargs)         image_kwargs = output_kwargs["images_kwargs"]         audio_kwargs = output_kwargs["audio_kwa...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...rgs(Phi4MultimodalProcessorKwargs, self.tokenizer.init_kwargs, **kwargs)         image_kwargs = output_kwargs["...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `input_audio_embeds`

Occurrences: 2

Context: ...ch image in `input_image_embeds`.             - **input_audio_embeds** -- Audio embeddings to be fed to a model.      ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `input_image_embeds`

Occurrences: 3

Context: ...ould be attended to by the model.             - **input_image_embeds** -- Pixel values to be fed to a model.          ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._utils_base import TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `num_img_tokens`

Occurrences: 5

Context: ...here for images as we don't need it later         num_img_tokens = image_inputs.pop("num_img_tokens", [])         ...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...dio in `input_audio_embeds`.         """          output_kwargs = self._merge_kwargs(Phi4MultimodalProcessorKwarg...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `processed_text`

Occurrences: 5

Context: ...udio_count_iter = iter(audio_embed_sizes)         processed_text = [             re.sub(re.escape(image_token), la...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...r), t) for t in processed_text         ]          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...        }          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Phi4MultimodalProce...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ...text_kwargs"].pop("return_tensors", None)         text_inputs = self.tokenizer(processed_text, **output_kwargs[...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...       ]          return_tensors = output_kwargs["text_kwargs"].pop("return_tensors", None)         text_inputs...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import TextInput from ...utils import logging   l...

[View in documentation](processing_phi4_multimodal.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssor class for Phi4Multimodal """  import re from typing import Optional, Union  from ...audio_utils impor...

[View in documentation](processing_phi4_multimodal.py_docs.md)

