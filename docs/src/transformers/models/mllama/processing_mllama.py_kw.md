# Keywords: processing_mllama.py

**File**: `src/transformers/models/mllama/processing_mllama.py`
**Keywords extracted**: 100

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_neste...

[View in documentation](processing_mllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_mllama.py_docs.md)

### `Image`

Occurrences: 5

Context: ...rs import MllamaProcessor         from PIL import Image          processor = MllamaProcessor.from_pretrai...

[View in documentation](processing_mllama.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_ut...

[View in documentation](processing_mllama.py_docs.md)

### `MllamaImageProcessor`

Occurrences: 4

Context: ..."     Constructs a Mllama processor which wraps [`MllamaImageProcessor`] and     [`PretrainedTokenizerFast`] into a sing...

[View in documentation](processing_mllama.py_docs.md)

### `MllamaProcessor`

Occurrences: 5

Context: ...mage_tokens_on_start}{bos_token}{prompt}"   class MllamaProcessor(ProcessorMixin):     r"""     Constructs a Mllama...

[View in documentation](processing_mllama.py_docs.md)

### `MllamaProcessorKwargs`

Occurrences: 3

Context: ..._base import PreTokenizedInput, TextInput   class MllamaProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_mllama.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_mllama.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...rocessor class for Mllama."""  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_mllama.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class MllamaProcessorKwargs(Processi...

[View in documentation](processing_mllama.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`]):             The to...

[View in documentation](processing_mllama.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`]):             The tokenizer is a required input...

[View in documentation](processing_mllama.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...or which wraps [`MllamaImageProcessor`] and     [`PretrainedTokenizerFast`] into a single processor that inherits both the ...

[View in documentation](processing_mllama.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ed_list_of_images from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_mllama.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_mllama.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_mllama.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_mllama.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class MllamaProcessorKwargs(ProcessingKwargs, t...

[View in documentation](processing_mllama.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ext is None and images is None:             raise ValueError("You must specify either text or images.")       ...

[View in documentation](processing_mllama.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...nizer functionalities. See the [`~MllamaProcessor.__call__`] and [`~OwlViTProcessor.decode`] for more     in...

[View in documentation](processing_mllama.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...chat into a tokenizable string.      """      def __init__(self, image_processor, tokenizer, chat_template=N...

[View in documentation](processing_mllama.py_docs.md)

### `add_message`

Occurrences: 4

Context: ...rompt")                 else:                     add_message = ""                     if sum(n_images_in_image...

[View in documentation](processing_mllama.py_docs.md)

### `aspect_ratio_ids`

Occurrences: 1

Context: ...hen `images` is not `None`.             TODO: add aspect_ratio_ids and aspect_ratio_mask and cross_attention_mask   ...

[View in documentation](processing_mllama.py_docs.md)

### `aspect_ratio_mask`

Occurrences: 1

Context: ...None`.             TODO: add aspect_ratio_ids and aspect_ratio_mask and cross_attention_mask         """         if t...

[View in documentation](processing_mllama.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_mllama.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...n the output. Argument passed to the tokenizer's `batch_decode` method.             clean_up_tokenization_spaces...

[View in documentation](processing_mllama.py_docs.md)

### `batch_img`

Occurrences: 4

Context: ...          if text is not None:             if any(batch_img == 0 for batch_img in n_images_in_text) and not a...

[View in documentation](processing_mllama.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...s:         np.ndarray: A 4D numpy array of shape (batch_size, length, max_num_images, max_num_tiles)          ...

[View in documentation](processing_mllama.py_docs.md)

### `begin_of_text`

Occurrences: 7

Context: ...     >>> build_string_from_input("Hello world", "<begin_of_text>", "<|image|>")         '<begin_of_text>Hello wor...

[View in documentation](processing_mllama.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...n_mask   def build_string_from_input(prompt: str, bos_token: str, image_token: str) -> str:     """     Build...

[View in documentation](processing_mllama.py_docs.md)

### `build_string_from_input`

Occurrences: 5

Context: ..._tiles] = 1     return cross_attention_mask   def build_string_from_input(prompt: str, bos_token: str, image_token: str) ->...

[View in documentation](processing_mllama.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_mllama.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...elf, generated_outputs, skip_special_tokens=True, clean_up_tokenization_spaces=False, **kwargs     ):         """         Post-p...

[View in documentation](processing_mllama.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...  text_kwargs = {"padding": "right"},             common_kwargs = {"return_tensors": "pt"},         )         ```...

[View in documentation](processing_mllama.py_docs.md)

### `convert_sparse_cross_attention_mask_to_dense`

Occurrences: 2

Context: ...d = vision_mask[1]      return vision_masks   def convert_sparse_cross_attention_mask_to_dense(     cross_attention_token_mask: list[list[list[i...

[View in documentation](processing_mllama.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...ge|>"             self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         else:             self....

[View in documentation](processing_mllama.py_docs.md)

### `cross_attention_mask`

Occurrences: 8

Context: ...ks) for masks in cross_attention_token_mask)      cross_attention_mask = np.zeros(         shape=(batch_size, length, ma...

[View in documentation](processing_mllama.py_docs.md)

### `cross_attention_token_mask`

Occurrences: 7

Context: ...convert_sparse_cross_attention_mask_to_dense(     cross_attention_token_mask: list[list[list[int]]],     num_tiles: list[list[...

[View in documentation](processing_mllama.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_mllama.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_nested_list_of_...

[View in documentation](processing_mllama.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...import Image          processor = MllamaProcessor.from_pretrained("meta-llama/Llama-3.2-11B-Vision")          proce...

[View in documentation](processing_mllama.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...ef post_process_image_text_to_text(         self, generated_outputs, skip_special_tokens=True, clean_up_tokenization_...

[View in documentation](processing_mllama.py_docs.md)

### `get_cross_attention_token_mask`

Occurrences: 2

Context: ...     "max_image_tiles": 4,         },     }   def get_cross_attention_token_mask(input_ids: list[int], image_token_id: int) -> lis...

[View in documentation](processing_mllama.py_docs.md)

### `image_features`

Occurrences: 3

Context: ...    )          if images is not None:             image_features = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_mllama.py_docs.md)

### `image_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "image_kwargs": {             "max_image_tiles": 4,         }, ...

[View in documentation](processing_mllama.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...: "pt"},         )         ```      Args:         image_processor ([`MllamaImageProcessor`]):             The image...

[View in documentation](processing_mllama.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_mllama.py_docs.md)

### `image_token`

Occurrences: 12

Context: ...ld_string_from_input(prompt: str, bos_token: str, image_token: str) -> str:     """     Builds a string from th...

[View in documentation](processing_mllama.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ..._cross_attention_token_mask(input_ids: list[int], image_token_id: int) -> list[list[int]]:     """     Generate a ...

[View in documentation](processing_mllama.py_docs.md)

### `image_token_locations`

Occurrences: 7

Context: ...d to all subsequent tokens together.     """      image_token_locations = [i for i, token in enumerate(input_ids) if toke...

[View in documentation](processing_mllama.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images fro...

[View in documentation](processing_mllama.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ... had to write a haiku for this one"],             images_kwargs = {"size": {"height": 448, "width": 448}},       ...

[View in documentation](processing_mllama.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         return_t...

[View in documentation](processing_mllama.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...    },     }   def get_cross_attention_token_mask(input_ids: list[int], image_token_id: int) -> list[list[int...

[View in documentation](processing_mllama.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_mllama.py_docs.md)

### `last_mask_end`

Occurrences: 3

Context: ...l attend to all subsequent     # text present     last_mask_end = vision_masks[-1][1]     for vision_mask in visi...

[View in documentation](processing_mllama.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_mllama.py_docs.md)

### `mask_idx`

Occurrences: 2

Context: ...ss_attention_token_mask, num_tiles)):         for mask_idx, (locations, mask_num_tiles) in enumerate(zip(sam...

[View in documentation](processing_mllama.py_docs.md)

### `mask_num_tiles`

Occurrences: 2

Context: ...k, num_tiles)):         for mask_idx, (locations, mask_num_tiles) in enumerate(zip(sample_masks, sample_num_tiles)...

[View in documentation](processing_mllama.py_docs.md)

### `max_image_tiles`

Occurrences: 2

Context: ...faults = {         "image_kwargs": {             "max_image_tiles": 4,         },     }   def get_cross_attention_t...

[View in documentation](processing_mllama.py_docs.md)

### `max_length`

Occurrences: 2

Context: ... add_message = "If you activated truncation with `max_length`, increase the `max_length` so image tokens aren'...

[View in documentation](processing_mllama.py_docs.md)

### `max_num_images`

Occurrences: 3

Context: ...y: A 4D numpy array of shape (batch_size, length, max_num_images, max_num_tiles)             The array contains `1...

[View in documentation](processing_mllama.py_docs.md)

### `max_num_tiles`

Occurrences: 5

Context: ...[list[int]]],     num_tiles: list[list[int]],     max_num_tiles: int,     length: int, ) -> np.ndarray:     """  ...

[View in documentation](processing_mllama.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_mllama.py_docs.md)

### `n_images_in_ids`

Occurrences: 3

Context: ...text, encoding, modalities=["image"])             n_images_in_ids = [token_ids.count(self.image_token_id) for token...

[View in documentation](processing_mllama.py_docs.md)

### `n_images_in_images`

Occurrences: 8

Context: ...ids"]]             data.update(encoding)          n_images_in_images = [0]         if images is not None:             ...

[View in documentation](processing_mllama.py_docs.md)

### `n_images_in_text`

Occurrences: 8

Context: ...vide a string, or a list of strings")             n_images_in_text = [t.count(self.image_token) for t in text]      ...

[View in documentation](processing_mllama.py_docs.md)

### `num_image_tokens_on_start`

Occurrences: 3

Context: ...f bos_token in prompt:         return prompt      num_image_tokens_on_start = 0     while prompt.startswith(image_token):    ...

[View in documentation](processing_mllama.py_docs.md)

### `num_tiles`

Occurrences: 9

Context: ..._attention_token_mask: list[list[list[int]]],     num_tiles: list[list[int]],     max_num_tiles: int,     len...

[View in documentation](processing_mllama.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...a."""  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_mllama.py_docs.md)

### `output_kwargs`

Occurrences: 4

Context: ...ou must specify either text or images.")          output_kwargs = self._merge_kwargs(             MllamaProcessor...

[View in documentation](processing_mllama.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_mllama.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_image_text_to_text(         self, generated_outputs, skip_special_to...

[View in documentation](processing_mllama.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, make_nested_list_of_images from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_mllama.py_docs.md)

### `python_tag`

Occurrences: 1

Context: ...er.image_token_id          self.python_token = "<|python_tag|>"         self.python_token_id = tokenizer.conve...

[View in documentation](processing_mllama.py_docs.md)

### `python_token`

Occurrences: 2

Context: ...token_id = tokenizer.image_token_id          self.python_token = "<|python_tag|>"         self.python_token_id =...

[View in documentation](processing_mllama.py_docs.md)

### `python_token_id`

Occurrences: 1

Context: ...self.python_token = "<|python_tag|>"         self.python_token_id = tokenizer.convert_tokens_to_ids(self.python_tok...

[View in documentation](processing_mllama.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_mllama.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...padding": "right"},             common_kwargs = {"return_tensors": "pt"},         )         ```      Args:        ...

[View in documentation](processing_mllama.py_docs.md)

### `sample_idx`

Occurrences: 2

Context: ...um_tiles),         dtype=np.int64,     )      for sample_idx, (sample_masks, sample_num_tiles) in enumerate(zi...

[View in documentation](processing_mllama.py_docs.md)

### `sample_masks`

Occurrences: 2

Context: ...      dtype=np.int64,     )      for sample_idx, (sample_masks, sample_num_tiles) in enumerate(zip(cross_attenti...

[View in documentation](processing_mllama.py_docs.md)

### `sample_num_tiles`

Occurrences: 2

Context: ....int64,     )      for sample_idx, (sample_masks, sample_num_tiles) in enumerate(zip(cross_attention_token_mask, num...

[View in documentation](processing_mllama.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_length,)`.       ...

[View in documentation](processing_mllama.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ge_text_to_text(         self, generated_outputs, skip_special_tokens=True, clean_up_tokenization_spaces=False, **kwarg...

[View in documentation](processing_mllama.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_mask          return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_image_text_...

[View in documentation](processing_mllama.py_docs.md)

### `text_item`

Occurrences: 2

Context: ...text]             text = [build_string_from_input(text_item, self.bos_token, self.image_token) for text_item ...

[View in documentation](processing_mllama.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...ize": {"height": 448, "width": 448}},             text_kwargs = {"padding": "right"},             common_kwargs...

[View in documentation](processing_mllama.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...alities=["image"])             n_images_in_ids = [token_ids.count(self.image_token_id) for token_ids in encod...

[View in documentation](processing_mllama.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Mllam...

[View in documentation](processing_mllama.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...s(             MllamaProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_mllama.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_mllama.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...age example below.         ```python         from transformers import MllamaProcessor         from PIL import Im...

[View in documentation](processing_mllama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License.  """Processor class for Mllama."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_mllama.py_docs.md)

### `vision_mask`

Occurrences: 5

Context: ...t     last_mask_end = vision_masks[-1][1]     for vision_mask in vision_masks[::-1]:         if vision_mask[0] ...

[View in documentation](processing_mllama.py_docs.md)

### `vision_masks`

Occurrences: 5

Context: ...     return [[image_token_locations[0], -1]]      vision_masks = [[loc1, loc2] for loc1, loc2 in zip(image_token...

[View in documentation](processing_mllama.py_docs.md)

### `your_pil_image`

Occurrences: 1

Context: ...B-Vision")          processor(             images=your_pil_image,             text=["<|image|>If I had to write a ...

[View in documentation](processing_mllama.py_docs.md)

