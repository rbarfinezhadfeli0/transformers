# Keywords: processing_colqwen2.py

**File**: `src/transformers/models/colqwen2/processing_colqwen2.py`
**Keywords extracted**: 110

---

## Keyword Index

### `BatchFeature`

Occurrences: 11

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_i...

[View in documentation](processing_colqwen2.py_docs.md)

### `ColQwen`

Occurrences: 1

Context: ...self.image_processor.model_input_names          # ColQwen doesn't process videos. Make a copy of list when ...

[View in documentation](processing_colqwen2.py_docs.md)

### `ColQwen2Processor`

Occurrences: 7

Context: ..._kwargs": {"return_tensors": "pt"},     }   class ColQwen2Processor(ProcessorMixin):     r"""     Constructs a ColQwe...

[View in documentation](processing_colqwen2.py_docs.md)

### `ColQwen2ProcessorKwargs`

Occurrences: 6

Context: ...if is_torch_available():     import torch   class ColQwen2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_colqwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_colqwen2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import M...

[View in documentation](processing_colqwen2.py_docs.md)

### `MaxSim`

Occurrences: 1

Context: ...         """         Compute the late-interaction/MaxSim score (ColBERT-like) for the given multi-vector  ...

[View in documentation](processing_colqwen2.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...t, is_valid_image from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_colqwen2.py_docs.md)

### `NumPy`

Occurrences: 7

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case ...

[View in documentation](processing_colqwen2.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...imitations under the License.  from typing import Optional, Union  from ...feature_extraction_utils import B...

[View in documentation](processing_colqwen2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_colqwen2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...e from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_colqwen2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_colqwen2.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case of a NumPy array/...

[View in documentation](processing_colqwen2.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_colqwen2.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_t...

[View in documentation](processing_colqwen2.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...ext is None and images is None:             raise ValueError("Either text or images must be provided")        ...

[View in documentation](processing_colqwen2.py_docs.md)

### `__call__`

Occurrences: 11

Context: ...[`Qwen2VLProcessor`]. See the [`~Qwen2VLProcessor.__call__`]     for more information.      Args:         im...

[View in documentation](processing_colqwen2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...prefix to be used for the query.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_colqwen2.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...       )              return batch_query      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_colqwen2.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...f token ids to be fed to a model.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_colqwen2.py_docs.md)

### `augmented_query`

Occurrences: 2

Context: ...]              for query in text:                 augmented_query = self.query_prefix + query + suffix             ...

[View in documentation](processing_colqwen2.py_docs.md)

### `batch_first`

Occurrences: 3

Context: ...s.rnn.pad_sequence(                 pixel_values, batch_first=True             )  # (batch_size, max_num_patche...

[View in documentation](processing_colqwen2.py_docs.md)

### `batch_passages`

Occurrences: 2

Context: ...passage_embeddings), batch_size):                 batch_passages = torch.nn.utils.rnn.pad_sequence(               ...

[View in documentation](processing_colqwen2.py_docs.md)

### `batch_queries`

Occurrences: 2

Context: ...batch_scores: list[torch.Tensor] = []             batch_queries = torch.nn.utils.rnn.pad_sequence(               ...

[View in documentation](processing_colqwen2.py_docs.md)

### `batch_query`

Occurrences: 2

Context: ... texts_query.append(augmented_query)              batch_query = self.tokenizer(                 texts_query,   ...

[View in documentation](processing_colqwen2.py_docs.md)

### `batch_scores`

Occurrences: 3

Context: ..., len(query_embeddings), batch_size):             batch_scores: list[torch.Tensor] = []             batch_querie...

[View in documentation](processing_colqwen2.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...][:, 1] * return_data["image_grid_thw"][:, 2]  # (batch_size,)              # Split the pixel_values tensor in...

[View in documentation](processing_colqwen2.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...   "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb": True,         }, ...

[View in documentation](processing_colqwen2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_colqwen2.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "do_convert_rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ColQwen...

[View in documentation](processing_colqwen2.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb":...

[View in documentation](processing_colqwen2.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    "data_format": "channels_first",             "do_convert_rgb": True,         },         "common_kwargs": {"ret...

[View in documentation](processing_colqwen2.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...e the i-th tensor is of shape (sequence_length_i, embedding_dim)         (2) a single tensor of shape (n_passages...

[View in documentation](processing_colqwen2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nse.  from typing import Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_colqwen2.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...y of list when removing         # otherwise `self.feature_extractor.model_input_names` is also modified         image...

[View in documentation](processing_colqwen2.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_colqwen2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...|><|image_pad|><|vision_end|>Describe the image.<|im_end|><|endoftext|>"         self.visual_prompt_prefix...

[View in documentation](processing_colqwen2.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...ix is None:             visual_prompt_prefix = "<|im_start|>user\n<|vision_start|><|image_pad|><|vision_end|...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_grid_thw`

Occurrences: 6

Context: ...es, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["image_grid_thw"]              if ...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ....visual_prompt_prefix] * len(images)              image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_pad`

Occurrences: 2

Context: ...late=chat_template)         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "image_token") else ...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...__`]     for more information.      Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...h_query      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...enizer, chat_template=chat_template)         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "imag...

[View in documentation](processing_colqwen2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...process...

[View in documentation](processing_colqwen2.py_docs.md)

### `images_kwargs`

Occurrences: 7

Context: ...        "padding": "longest",         },         "images_kwargs": {             "data_format": "channels_first", ...

[View in documentation](processing_colqwen2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         suffix =...

[View in documentation](processing_colqwen2.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](processing_colqwen2.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_colqwen2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_torch_available():     import torch   cla...

[View in documentation](processing_colqwen2.py_docs.md)

### `is_valid_image`

Occurrences: 4

Context: ...tchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import MultiModalData, P...

[View in documentation](processing_colqwen2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...                labels = return_data["input_ids"].masked_fill(return_data["token_type_ids"] == 0, -100)        ...

[View in documentation](processing_colqwen2.py_docs.md)

### `max_num_patches`

Occurrences: 1

Context: ...s, batch_first=True             )  # (batch_size, max_num_patches, pixel_values)              if return_token_type_...

[View in documentation](processing_colqwen2.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...        (2) a single tensor of shape (n_passages, max_sequence_length, embedding_dim) -> usually             obtained b...

[View in documentation](processing_colqwen2.py_docs.md)

### `merge_length`

Occurrences: 2

Context: ...   if image_grid_thw is not None:                 merge_length = self.image_processor.merge_size**2             ...

[View in documentation](processing_colqwen2.py_docs.md)

### `merge_size`

Occurrences: 5

Context: ...              merge_length = self.image_processor.merge_size**2                 index = 0                 for ...

[View in documentation](processing_colqwen2.py_docs.md)

### `model_input_names`

Occurrences: 7

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_colqwen2.py_docs.md)

### `n_passages`

Occurrences: 2

Context: ...edding_dim)         (2) a single tensor of shape (n_passages, max_sequence_length, embedding_dim) -> usually  ...

[View in documentation](processing_colqwen2.py_docs.md)

### `n_queries`

Occurrences: 1

Context: ...:             `torch.Tensor`: A tensor of shape `(n_queries, n_passages)` containing the scores. The score   ...

[View in documentation](processing_colqwen2.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...) or self.image_processor.merge_size              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_colqwen2.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...age_size in image_sizes             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches...

[View in documentation](processing_colqwen2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...es             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches in num_image_pa...

[View in documentation](processing_colqwen2.py_docs.md)

### `num_patches_image_n`

Occurrences: 1

Context: ... )  # [(num_patches_image_0, pixel_values), ..., (num_patches_image_n, pixel_values)]              # Pad the list of pi...

[View in documentation](processing_colqwen2.py_docs.md)

### `output_device`

Occurrences: 3

Context: ...ut_dtype: Optional["torch.dtype"] = None,         output_device: Union["torch.device", str] = "cpu",     ) -> "to...

[View in documentation](processing_colqwen2.py_docs.md)

### `output_dtype`

Occurrences: 5

Context: ...Tensor"]],         batch_size: int = 128,         output_dtype: Optional["torch.dtype"] = None,         output_d...

[View in documentation](processing_colqwen2.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             ColQwen2Process...

[View in documentation](processing_colqwen2.py_docs.md)

### `pad_sequence`

Occurrences: 3

Context: ... return_data["pixel_values"] = torch.nn.utils.rnn.pad_sequence(                 pixel_values, batch_first=True  ...

[View in documentation](processing_colqwen2.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...erence.         """         return self.tokenizer.pad_token      def process_images(         self,         im...

[View in documentation](processing_colqwen2.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...embeddings[i : i + batch_size], batch_first=True, padding_value=0             )             for j in range(0, len...

[View in documentation](processing_colqwen2.py_docs.md)

### `passage_embeddings`

Occurrences: 7

Context: ...on["torch.Tensor", list["torch.Tensor"]],         passage_embeddings: Union["torch.Tensor", list["torch.Tensor"]],    ...

[View in documentation](processing_colqwen2.py_docs.md)

### `pixel_value`

Occurrences: 1

Context: ..._n, pixel_values)]              # Pad the list of pixel_value tensors to the same length along the sequence dim...

[View in documentation](processing_colqwen2.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_colqwen2.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...e in image_processor_input_names if name not in ["pixel_values_videos", "video_grid_thw"]         ]         return toke...

[View in documentation](processing_colqwen2.py_docs.md)

### `process_images`

Occurrences: 1

Context: ...         return self.tokenizer.pad_token      def process_images(         self,         images: Optional[ImageInpu...

[View in documentation](processing_colqwen2.py_docs.md)

### `process_queries`

Occurrences: 1

Context: ...n self.__call__(images=images, **kwargs)      def process_queries(         self,         text: Union[TextInput, lis...

[View in documentation](processing_colqwen2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...e_utils import ImageInput, is_valid_image from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_colqwen2.py_docs.md)

### `query_augmentation_token`

Occurrences: 2

Context: ... if suffix is None:                 suffix = self.query_augmentation_token * 10              texts_query: list[str] = []    ...

[View in documentation](processing_colqwen2.py_docs.md)

### `query_embeddings`

Occurrences: 8

Context: ...)      def score_retrieval(         self,         query_embeddings: Union["torch.Tensor", list["torch.Tensor"]],    ...

[View in documentation](processing_colqwen2.py_docs.md)

### `query_prefix`

Occurrences: 7

Context: ...enized and prepended to the image tokens.         query_prefix (`str`, *optional*): A prefix to be used for the ...

[View in documentation](processing_colqwen2.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_colqwen2.py_docs.md)

### `return_data`

Occurrences: 9

Context: ...kwargs["text_kwargs"],             )              return_data = BatchFeature(data={**text_inputs, **image_input...

[View in documentation](processing_colqwen2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ColQwen2Processor(Processo...

[View in documentation](processing_colqwen2.py_docs.md)

### `return_token_type_ids`

Occurrences: 4

Context: ...wargs["text_kwargs"].pop("suffix", None)          return_token_type_ids = suffix is not None          if text is None and...

[View in documentation](processing_colqwen2.py_docs.md)

### `score_retrieval`

Occurrences: 1

Context: ...eturn self.__call__(text=text, **kwargs)      def score_retrieval(         self,         query_embeddings: Union["t...

[View in documentation](processing_colqwen2.py_docs.md)

### `sequence_length_i`

Occurrences: 1

Context: ...st of tensors, where the i-th tensor is of shape (sequence_length_i, embedding_dim)         (2) a single tensor of sh...

[View in documentation](processing_colqwen2.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ..."<|placeholder|>", self.image_token)              text_inputs = self.tokenizer(                 texts_doc,     ...

[View in documentation](processing_colqwen2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": "longest",         }, ...

[View in documentation](processing_colqwen2.py_docs.md)

### `texts_doc`

Occurrences: 8

Context: ...f images or list of list of images")              texts_doc = [self.visual_prompt_prefix] * len(images)      ...

[View in documentation](processing_colqwen2.py_docs.md)

### `texts_query`

Occurrences: 3

Context: ...= self.query_augmentation_token * 10              texts_query: list[str] = []              for query in text:  ...

[View in documentation](processing_colqwen2.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...return_data["input_ids"].masked_fill(return_data["token_type_ids"] == 0, -100)                 return_data.update(...

[View in documentation](processing_colqwen2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_colqwen2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             ColQwen2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_colqwen2.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_colqwen2.py_docs.md)

### `torch`

Occurrences: 32

Context: ...h_available   if is_torch_available():     import torch   class ColQwen2ProcessorKwargs(ProcessingKwargs,...

[View in documentation](processing_colqwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  from ...feature_extractio...

[View in documentation](processing_colqwen2.py_docs.md)

### `video_grid_thw`

Occurrences: 1

Context: ...put_names if name not in ["pixel_values_videos", "video_grid_thw"]         ]         return tokenizer_input_names ...

[View in documentation](processing_colqwen2.py_docs.md)

### `video_pad`

Occurrences: 1

Context: ...kenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "video_token") else ...

[View in documentation](processing_colqwen2.py_docs.md)

### `video_token`

Occurrences: 3

Context: ...e_token") else tokenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "vide...

[View in documentation](processing_colqwen2.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_colqwen2.py_docs.md)

### `vision_end`

Occurrences: 1

Context: ..."<|im_start|>user\n<|vision_start|><|image_pad|><|vision_end|>Describe the image.<|im_end|><|endoftext|>"     ...

[View in documentation](processing_colqwen2.py_docs.md)

### `vision_start`

Occurrences: 1

Context: ...      visual_prompt_prefix = "<|im_start|>user\n<|vision_start|><|image_pad|><|vision_end|>Describe the image.<|...

[View in documentation](processing_colqwen2.py_docs.md)

### `visual_prompt_prefix`

Occurrences: 7

Context: ...     in a chat into a tokenizable string.         visual_prompt_prefix (`str`, *optional*): A string that gets tokenized...

[View in documentation](processing_colqwen2.py_docs.md)

