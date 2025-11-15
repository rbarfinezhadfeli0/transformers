# Keywords: processing_colpali.py

**File**: `src/transformers/models/colpali/processing_colpali.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_colpali.py_docs.md)

### `BatchFeature`

Occurrences: 11

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_flat_...

[View in documentation](processing_colpali.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ...cessor(ProcessorMixin):     r"""     Constructs a ColPali processor which wraps a PaliGemmaProcessor and sp...

[View in documentation](processing_colpali.py_docs.md)

### `ColPaliProcessor`

Occurrences: 7

Context: ...q_len * num_images}{bos_token}{prompt}\n"   class ColPaliProcessor(ProcessorMixin):     r"""     Constructs a ColPal...

[View in documentation](processing_colpali.py_docs.md)

### `ColPaliProcessorKwargs`

Occurrences: 5

Context: ...if is_torch_available():     import torch   class ColPaliProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_colpali.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_colpali.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...processing_util...

[View in documentation](processing_colpali.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 3

Context: ...ocessor is a required input.         tokenizer ([`LlamaTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](processing_colpali.py_docs.md)

### `MaxSim`

Occurrences: 1

Context: ...         """         Compute the late-interaction/MaxSim score (ColBERT-like) for the given multi-vector  ...

[View in documentation](processing_colpali.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...at_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_colpali.py_docs.md)

### `NumPy`

Occurrences: 7

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case ...

[View in documentation](processing_colpali.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...mitations under the License.   from typing import Optional, Union  from ...feature_extraction_utils import B...

[View in documentation](processing_colpali.py_docs.md)

### `PaliGemmaProcessor`

Occurrences: 5

Context: ...     Constructs a ColPali processor which wraps a PaliGemmaProcessor and special methods to process images and queries...

[View in documentation](processing_colpali.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...rom ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_colpali.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...s from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_colpali.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ad...

[View in documentation](processing_colpali.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case of a NumPy array/...

[View in documentation](processing_colpali.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 3

Context: ...nformation.      Args:         image_processor ([`SiglipImageProcessor`], *optional*):             The image processor i...

[View in documentation](processing_colpali.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_colpali.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ..._utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_t...

[View in documentation](processing_colpali.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...processor, "image_seq_length"):             raise ValueError("Image processor is missing an `image_seq_length`...

[View in documentation](processing_colpali.py_docs.md)

### `__call__`

Occurrences: 11

Context: ...liGemmaProcessor`]. See the [`~PaliGemmaProcessor.__call__`]     for more information.      Args:         im...

[View in documentation](processing_colpali.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...prefix to be used for the query.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_colpali.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...       )              return batch_query      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_colpali.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...enizer.add_tokens(EXTRA_TOKENS)         tokenizer.add_bos_token = False         tokenizer.add_eos_token = False  ...

[View in documentation](processing_colpali.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ...tokenizer.add_bos_token = False         tokenizer.add_eos_token = False          super().__init__(image_processor...

[View in documentation](processing_colpali.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ial_tokens": [image_token]}             tokenizer.add_special_tokens(tokens_to_add)             self.image_token_id = ...

[View in documentation](processing_colpali.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ..._token = tokenizer.image_token          tokenizer.add_tokens(EXTRA_TOKENS)         tokenizer.add_bos_token = F...

[View in documentation](processing_colpali.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...alse, special=True)             tokens_to_add = {"additional_special_tokens": [image_token]}             tokenizer.add_specia...

[View in documentation](processing_colpali.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...f token ids to be fed to a model.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_colpali.py_docs.md)

### `batch_first`

Occurrences: 2

Context: ...            query_embeddings[i : i + batch_size], batch_first=True, padding_value=0             )             f...

[View in documentation](processing_colpali.py_docs.md)

### `batch_passages`

Occurrences: 2

Context: ...passage_embeddings), batch_size):                 batch_passages = torch.nn.utils.rnn.pad_sequence(               ...

[View in documentation](processing_colpali.py_docs.md)

### `batch_queries`

Occurrences: 2

Context: ...batch_scores: list[torch.Tensor] = []             batch_queries = torch.nn.utils.rnn.pad_sequence(               ...

[View in documentation](processing_colpali.py_docs.md)

### `batch_query`

Occurrences: 2

Context: ..."text_kwargs"].get("max_length", 50)              batch_query = self.tokenizer(                 texts_query,   ...

[View in documentation](processing_colpali.py_docs.md)

### `batch_scores`

Occurrences: 3

Context: ..., len(query_embeddings), batch_size):             batch_scores: list[torch.Tensor] = []             batch_querie...

[View in documentation](processing_colpali.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...on["torch.Tensor", list["torch.Tensor"]],         batch_size: int = 128,         output_dtype: Optional["torch...

[View in documentation](processing_colpali.py_docs.md)

### `bos_token`

Occurrences: 7

Context: ...range(128)]   def build_string_from_input(prompt, bos_token, image_seq_len, image_token, num_images):     """...

[View in documentation](processing_colpali.py_docs.md)

### `build_string_from_input`

Occurrences: 3

Context: ...4)] + [f"<seg{i:0>3}>" for i in range(128)]   def build_string_from_input(prompt, bos_token, image_seq_len, image_token, nu...

[View in documentation](processing_colpali.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...   "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb": True,         }, ...

[View in documentation](processing_colpali.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_colpali.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "do_convert_rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   IMAGE_TOKEN =...

[View in documentation](processing_colpali.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..._add)             self.image_token_id = tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)             self.image_token = IMAGE...

[View in documentation](processing_colpali.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb":...

[View in documentation](processing_colpali.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    "data_format": "channels_first",             "do_convert_rgb": True,         },         "common_kwargs": {"ret...

[View in documentation](processing_colpali.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...e the i-th tensor is of shape (sequence_length_i, embedding_dim)         (2) a single tensor of shape (n_passages...

[View in documentation](processing_colpali.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...se.   from typing import Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_colpali.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](processing_colpali.py_docs.md)

### `image_list`

Occurrences: 3

Context: ...n=IMAGE_TOKEN,                     num_images=len(image_list) if isinstance(image_list, list) else 1,         ...

[View in documentation](processing_colpali.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...__`]     for more information.      Args:         image_processor ([`SiglipImageProcessor`], *optional*):          ...

[View in documentation](processing_colpali.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...nput_names + ["token_type_ids", "labels"]         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_colpali.py_docs.md)

### `image_seq_len`

Occurrences: 5

Context: ...   def build_string_from_input(prompt, bos_token, image_seq_len, image_token, num_images):     """     Builds a s...

[View in documentation](processing_colpali.py_docs.md)

### `image_seq_length`

Occurrences: 7

Context: ...y_prefix         if not hasattr(image_processor, "image_seq_length"):             raise ValueError("Image processor ...

[View in documentation](processing_colpali.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...h_query      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_colpali.py_docs.md)

### `image_token`

Occurrences: 11

Context: ...ring_from_input(prompt, bos_token, image_seq_len, image_token, num_images):     """     Builds a string from th...

[View in documentation](processing_colpali.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...dd_special_tokens(tokens_to_add)             self.image_token_id = tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)   ...

[View in documentation](processing_colpali.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...

[View in documentation](processing_colpali.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...        "padding": "longest",         },         "images_kwargs": {             "data_format": "channels_first", ...

[View in documentation](processing_colpali.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         suffix =...

[View in documentation](processing_colpali.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](processing_colpali.py_docs.md)

### `input_strings`

Occurrences: 2

Context: ....convert("RGB") for image in images]              input_strings = [                 build_string_from_input(     ...

[View in documentation](processing_colpali.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_colpali.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_torch_available():     import torch   cla...

[View in documentation](processing_colpali.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...processing_utils import MultiModalData, P...

[View in documentation](processing_colpali.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ids:                 labels = inputs["input_ids"].masked_fill(inputs["token_type_ids"] == 0, -100)             ...

[View in documentation](processing_colpali.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...["images_kwargs"])["pixel_values"]              # max_length has to account for the image tokens             i...

[View in documentation](processing_colpali.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...        (2) a single tensor of shape (n_passages, max_sequence_length, embedding_dim) -> usually             obtained b...

[View in documentation](processing_colpali.py_docs.md)

### `model_input_names`

Occurrences: 6

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_colpali.py_docs.md)

### `modular_colpali`

Occurrences: 2

Context: ...ly generated from src/transformers/models/colpali/modular_colpali.py. #               Do NOT edit this file manuall...

[View in documentation](processing_colpali.py_docs.md)

### `n_passages`

Occurrences: 2

Context: ...edding_dim)         (2) a single tensor of shape (n_passages, max_sequence_length, embedding_dim) -> usually  ...

[View in documentation](processing_colpali.py_docs.md)

### `n_queries`

Occurrences: 1

Context: ...:             `torch.Tensor`: A tensor of shape `(n_queries, n_passages)` containing the scores. The score   ...

[View in documentation](processing_colpali.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ....image_seq_length] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)             vision_data....

[View in documentation](processing_colpali.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...}         if image_sizes is not None:             num_image_tokens = [self.image_seq_length] * len(image_sizes)     ...

[View in documentation](processing_colpali.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...ut(prompt, bos_token, image_seq_len, image_token, num_images):     """     Builds a string from the input prom...

[View in documentation](processing_colpali.py_docs.md)

### `output_device`

Occurrences: 3

Context: ...ut_dtype: Optional["torch.dtype"] = None,         output_device: Union["torch.device", str] = "cpu",     ) -> "to...

[View in documentation](processing_colpali.py_docs.md)

### `output_dtype`

Occurrences: 5

Context: ...Tensor"]],         batch_size: int = 128,         output_dtype: Optional["torch.dtype"] = None,         output_d...

[View in documentation](processing_colpali.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             ColPaliProcesso...

[View in documentation](processing_colpali.py_docs.md)

### `pad_sequence`

Occurrences: 2

Context: ...[]             batch_queries = torch.nn.utils.rnn.pad_sequence(                 query_embeddings[i : i + batch_s...

[View in documentation](processing_colpali.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...erence.         """         return self.tokenizer.pad_token      def process_images(         self,         im...

[View in documentation](processing_colpali.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...embeddings[i : i + batch_size], batch_first=True, padding_value=0             )             for j in range(0, len...

[View in documentation](processing_colpali.py_docs.md)

### `passage_embeddings`

Occurrences: 7

Context: ...on["torch.Tensor", list["torch.Tensor"]],         passage_embeddings: Union["torch.Tensor", list["torch.Tensor"]],    ...

[View in documentation](processing_colpali.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_colpali.py_docs.md)

### `process_images`

Occurrences: 1

Context: ...         return self.tokenizer.pad_token      def process_images(         self,         images: Optional[ImageInpu...

[View in documentation](processing_colpali.py_docs.md)

### `process_queries`

Occurrences: 1

Context: ...n self.__call__(images=images, **kwargs)      def process_queries(         self,         text: Union[TextInput, lis...

[View in documentation](processing_colpali.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...port ImageInput, make_flat_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_colpali.py_docs.md)

### `query_augmentation_token`

Occurrences: 2

Context: ... if suffix is None:                 suffix = self.query_augmentation_token * 10              texts_query: list[str] = []    ...

[View in documentation](processing_colpali.py_docs.md)

### `query_embeddings`

Occurrences: 8

Context: ...)      def score_retrieval(         self,         query_embeddings: Union["torch.Tensor", list["torch.Tensor"]],    ...

[View in documentation](processing_colpali.py_docs.md)

### `query_prefix`

Occurrences: 5

Context: ...enized and prepended to the image tokens.         query_prefix (`str`, *optional*, defaults to `"Question: "`): ...

[View in documentation](processing_colpali.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_colpali.py_docs.md)

### `return_data`

Occurrences: 3

Context: ...kwargs["text_kwargs"],             )              return_data = {**inputs, "pixel_values": pixel_values}       ...

[View in documentation](processing_colpali.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   IMAGE_TOKEN = "<image>" EXTRA_TO...

[View in documentation](processing_colpali.py_docs.md)

### `return_token_type_ids`

Occurrences: 6

Context: ...wargs["text_kwargs"].pop("suffix", None)          return_token_type_ids = True          if text is None and images is Non...

[View in documentation](processing_colpali.py_docs.md)

### `score_retrieval`

Occurrences: 1

Context: ...eturn self.__call__(text=text, **kwargs)      def score_retrieval(         self,         query_embeddings: Union["t...

[View in documentation](processing_colpali.py_docs.md)

### `sequence_length_i`

Occurrences: 1

Context: ...st of tensors, where the i-th tensor is of shape (sequence_length_i, embedding_dim)         (2) a single tensor of sh...

[View in documentation](processing_colpali.py_docs.md)

### `text_kwargs`

Occurrences: 8

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": "longest",         }, ...

[View in documentation](processing_colpali.py_docs.md)

### `texts_doc`

Occurrences: 2

Context: ...es = make_flat_list_of_images(images)             texts_doc = [self.visual_prompt_prefix] * len(images)      ...

[View in documentation](processing_colpali.py_docs.md)

### `texts_query`

Occurrences: 3

Context: ...= self.query_augmentation_token * 10              texts_query: list[str] = []             for query in text:   ...

[View in documentation](processing_colpali.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ... labels = inputs["input_ids"].masked_fill(inputs["token_type_ids"] == 0, -100)                 return_data.update(...

[View in documentation](processing_colpali.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput f...

[View in documentation](processing_colpali.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             ColPaliProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_colpali.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names + ["token_type...

[View in documentation](processing_colpali.py_docs.md)

### `tokens_to_add`

Occurrences: 2

Context: ...OKEN, normalized=False, special=True)             tokens_to_add = {"additional_special_tokens": [image_token]}   ...

[View in documentation](processing_colpali.py_docs.md)

### `torch`

Occurrences: 30

Context: ...h_available   if is_torch_available():     import torch   class ColPaliProcessorKwargs(ProcessingKwargs, ...

[View in documentation](processing_colpali.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  from ...feature_extractio...

[View in documentation](processing_colpali.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...along with other useful data.         """         vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_colpali.py_docs.md)

### `visual_prompt_prefix`

Occurrences: 5

Context: ...     in a chat into a tokenizable string.         visual_prompt_prefix (`str`, *optional*, defaults to `"Describe the im...

[View in documentation](processing_colpali.py_docs.md)

