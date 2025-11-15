# Keywords: modular_colpali.py

**File**: `src/transformers/models/colpali/modular_colpali.py`
**Keywords extracted**: 95

---

## Keyword Index

### `BatchFeature`

Occurrences: 11

Context: ...om_input  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_flat_...

[View in documentation](modular_colpali.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ...or(PaliGemmaProcessor):     r"""     Constructs a ColPali processor which wraps a PaliGemmaProcessor and sp...

[View in documentation](modular_colpali.py_docs.md)

### `ColPaliProcessor`

Occurrences: 7

Context: ..._kwargs": {"return_tensors": "pt"},     }   class ColPaliProcessor(PaliGemmaProcessor):     r"""     Constructs a Co...

[View in documentation](modular_colpali.py_docs.md)

### `ColPaliProcessorKwargs`

Occurrences: 5

Context: ...ch  logger = logging.get_logger(__name__)   class ColPaliProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](modular_colpali.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_colpali.py_docs.md)

### `IMAGE_TOKEN`

Occurrences: 2

Context: ...mers.models.paligemma.processing_paligemma import IMAGE_TOKEN, PaliGemmaProcessor, build_string_from_input  fro...

[View in documentation](modular_colpali.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...processing_util...

[View in documentation](modular_colpali.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 3

Context: ...ocessor is a required input.         tokenizer ([`LlamaTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](modular_colpali.py_docs.md)

### `MaxSim`

Occurrences: 1

Context: ...         """         Compute the late-interaction/MaxSim score (ColBERT-like) for the given multi-vector  ...

[View in documentation](modular_colpali.py_docs.md)

### `NumPy`

Occurrences: 7

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case ...

[View in documentation](modular_colpali.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...mitations under the License.   from typing import Optional, Union  from transformers.models.paligemma.proces...

[View in documentation](modular_colpali.py_docs.md)

### `PaliGemmaProcessor`

Occurrences: 7

Context: ...aligemma.processing_paligemma import IMAGE_TOKEN, PaliGemmaProcessor, build_string_from_input  from ...feature_extract...

[View in documentation](modular_colpali.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](modular_colpali.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...at_list_of_images from ...processing_utils import ProcessingKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](modular_colpali.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case of a NumPy array/...

[View in documentation](modular_colpali.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 3

Context: ...nformation.      Args:         image_processor ([`SiglipImageProcessor`], *optional*):             The image processor i...

[View in documentation](modular_colpali.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_colpali.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_available, logging ...

[View in documentation](modular_colpali.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...ext is None and images is None:             raise ValueError("Either text or images must be provided")        ...

[View in documentation](modular_colpali.py_docs.md)

### `__call__`

Occurrences: 11

Context: ...liGemmaProcessor`]. See the [`~PaliGemmaProcessor.__call__`]     for more information.      Args:         im...

[View in documentation](modular_colpali.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...prefix to be used for the query.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](modular_colpali.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...f token ids to be fed to a model.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](modular_colpali.py_docs.md)

### `batch_first`

Occurrences: 2

Context: ...            query_embeddings[i : i + batch_size], batch_first=True, padding_value=0             )             f...

[View in documentation](modular_colpali.py_docs.md)

### `batch_passages`

Occurrences: 2

Context: ...passage_embeddings), batch_size):                 batch_passages = torch.nn.utils.rnn.pad_sequence(               ...

[View in documentation](modular_colpali.py_docs.md)

### `batch_queries`

Occurrences: 2

Context: ...batch_scores: list[torch.Tensor] = []             batch_queries = torch.nn.utils.rnn.pad_sequence(               ...

[View in documentation](modular_colpali.py_docs.md)

### `batch_query`

Occurrences: 2

Context: ..."text_kwargs"].get("max_length", 50)              batch_query = self.tokenizer(                 texts_query,   ...

[View in documentation](modular_colpali.py_docs.md)

### `batch_scores`

Occurrences: 3

Context: ..., len(query_embeddings), batch_size):             batch_scores: list[torch.Tensor] = []             batch_querie...

[View in documentation](modular_colpali.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...on["torch.Tensor", list["torch.Tensor"]],         batch_size: int = 128,         output_dtype: Optional["torch...

[View in documentation](modular_colpali.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...               prompt=prompt,                     bos_token=self.tokenizer.bos_token,                     ima...

[View in documentation](modular_colpali.py_docs.md)

### `build_string_from_input`

Occurrences: 2

Context: ...paligemma import IMAGE_TOKEN, PaliGemmaProcessor, build_string_from_input  from ...feature_extraction_utils import BatchFea...

[View in documentation](modular_colpali.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...   "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb": True,         }, ...

[View in documentation](modular_colpali.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](modular_colpali.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "do_convert_rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ColPali...

[View in documentation](modular_colpali.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb":...

[View in documentation](modular_colpali.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    "data_format": "channels_first",             "do_convert_rgb": True,         },         "common_kwargs": {"ret...

[View in documentation](modular_colpali.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...e the i-th tensor is of shape (sequence_length_i, embedding_dim)         (2) a single tensor of shape (n_passages...

[View in documentation](modular_colpali.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...iGemmaProcessor, build_string_from_input  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_colpali.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](modular_colpali.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class ColPaliProcessorKwargs(Processi...

[View in documentation](modular_colpali.py_docs.md)

### `image_list`

Occurrences: 3

Context: ...n=IMAGE_TOKEN,                     num_images=len(image_list) if isinstance(image_list, list) else 1,         ...

[View in documentation](modular_colpali.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...__`]     for more information.      Args:         image_processor ([`SiglipImageProcessor`], *optional*):          ...

[View in documentation](modular_colpali.py_docs.md)

### `image_seq_len`

Occurrences: 1

Context: ...ken=self.tokenizer.bos_token,                     image_seq_len=self.image_seq_length,                     image_...

[View in documentation](modular_colpali.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...bos_token,                     image_seq_len=self.image_seq_length,                     image_token=IMAGE_TOKEN,    ...

[View in documentation](modular_colpali.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...eq_len=self.image_seq_length,                     image_token=IMAGE_TOKEN,                     num_images=len(i...

[View in documentation](modular_colpali.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...

[View in documentation](modular_colpali.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...        "padding": "longest",         },         "images_kwargs": {             "data_format": "channels_first", ...

[View in documentation](modular_colpali.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         suffix =...

[View in documentation](modular_colpali.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](modular_colpali.py_docs.md)

### `input_strings`

Occurrences: 2

Context: ....convert("RGB") for image in images]              input_strings = [                 build_string_from_input(     ...

[View in documentation](modular_colpali.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_colpali.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](modular_colpali.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...processing_utils import ProcessingKwargs,...

[View in documentation](modular_colpali.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ids:                 labels = inputs["input_ids"].masked_fill(inputs["token_type_ids"] == 0, -100)             ...

[View in documentation](modular_colpali.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...["images_kwargs"])["pixel_values"]              # max_length has to account for the image tokens             i...

[View in documentation](modular_colpali.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...        (2) a single tensor of shape (n_passages, max_sequence_length, embedding_dim) -> usually             obtained b...

[View in documentation](modular_colpali.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](modular_colpali.py_docs.md)

### `n_passages`

Occurrences: 2

Context: ...edding_dim)         (2) a single tensor of shape (n_passages, max_sequence_length, embedding_dim) -> usually  ...

[View in documentation](modular_colpali.py_docs.md)

### `n_queries`

Occurrences: 1

Context: ...:             `torch.Tensor`: A tensor of shape `(n_queries, n_passages)` containing the scores. The score   ...

[View in documentation](modular_colpali.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...     image_token=IMAGE_TOKEN,                     num_images=len(image_list) if isinstance(image_list, list) e...

[View in documentation](modular_colpali.py_docs.md)

### `output_device`

Occurrences: 3

Context: ...ut_dtype: Optional["torch.dtype"] = None,         output_device: Union["torch.device", str] = "cpu",     ) -> "to...

[View in documentation](modular_colpali.py_docs.md)

### `output_dtype`

Occurrences: 5

Context: ...Tensor"]],         batch_size: int = 128,         output_dtype: Optional["torch.dtype"] = None,         output_d...

[View in documentation](modular_colpali.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             ColPaliProcesso...

[View in documentation](modular_colpali.py_docs.md)

### `pad_sequence`

Occurrences: 2

Context: ...[]             batch_queries = torch.nn.utils.rnn.pad_sequence(                 query_embeddings[i : i + batch_s...

[View in documentation](modular_colpali.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...erence.         """         return self.tokenizer.pad_token      def __call__(         self,         images: ...

[View in documentation](modular_colpali.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...embeddings[i : i + batch_size], batch_first=True, padding_value=0             )             for j in range(0, len...

[View in documentation](modular_colpali.py_docs.md)

### `passage_embeddings`

Occurrences: 7

Context: ...on["torch.Tensor", list["torch.Tensor"]],         passage_embeddings: Union["torch.Tensor", list["torch.Tensor"]],    ...

[View in documentation](modular_colpali.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](modular_colpali.py_docs.md)

### `process_images`

Occurrences: 1

Context: ...       )              return batch_query      def process_images(         self,         images: Optional[ImageInpu...

[View in documentation](modular_colpali.py_docs.md)

### `process_queries`

Occurrences: 1

Context: ...n self.__call__(images=images, **kwargs)      def process_queries(         self,         text: Union[TextInput, lis...

[View in documentation](modular_colpali.py_docs.md)

### `processing_paligemma`

Occurrences: 1

Context: ...tional, Union  from transformers.models.paligemma.processing_paligemma import IMAGE_TOKEN, PaliGemmaProcessor, build_str...

[View in documentation](modular_colpali.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...port ImageInput, make_flat_list_of_images from ...processing_utils import ProcessingKwargs, Unpack from ...tokenizat...

[View in documentation](modular_colpali.py_docs.md)

### `query_augmentation_token`

Occurrences: 2

Context: ...at_template=chat_template)      @property     def query_augmentation_token(self) -> str:         """         Return the quer...

[View in documentation](modular_colpali.py_docs.md)

### `query_embeddings`

Occurrences: 8

Context: ...)      def score_retrieval(         self,         query_embeddings: Union["torch.Tensor", list["torch.Tensor"]],    ...

[View in documentation](modular_colpali.py_docs.md)

### `query_prefix`

Occurrences: 5

Context: ...enized and prepended to the image tokens.         query_prefix (`str`, *optional*, defaults to `"Question: "`): ...

[View in documentation](modular_colpali.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_colpali.py_docs.md)

### `return_data`

Occurrences: 3

Context: ...kwargs["text_kwargs"],             )              return_data = {**inputs, "pixel_values": pixel_values}       ...

[View in documentation](modular_colpali.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ColPaliProcessor(PaliGemma...

[View in documentation](modular_colpali.py_docs.md)

### `return_token_type_ids`

Occurrences: 6

Context: ...wargs["text_kwargs"].pop("suffix", None)          return_token_type_ids = True          if text is None and images is Non...

[View in documentation](modular_colpali.py_docs.md)

### `score_retrieval`

Occurrences: 1

Context: ...eturn self.__call__(text=text, **kwargs)      def score_retrieval(         self,         query_embeddings: Union["t...

[View in documentation](modular_colpali.py_docs.md)

### `sequence_length_i`

Occurrences: 1

Context: ...st of tensors, where the i-th tensor is of shape (sequence_length_i, embedding_dim)         (2) a single tensor of sh...

[View in documentation](modular_colpali.py_docs.md)

### `text_kwargs`

Occurrences: 8

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": "longest",         }, ...

[View in documentation](modular_colpali.py_docs.md)

### `texts_doc`

Occurrences: 2

Context: ...es = make_flat_list_of_images(images)             texts_doc = [self.visual_prompt_prefix] * len(images)      ...

[View in documentation](modular_colpali.py_docs.md)

### `texts_query`

Occurrences: 3

Context: ...= self.query_augmentation_token * 10              texts_query: list[str] = []             for query in text:   ...

[View in documentation](modular_colpali.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ... labels = inputs["input_ids"].masked_fill(inputs["token_type_ids"] == 0, -100)                 return_data.update(...

[View in documentation](modular_colpali.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ing_utils import ProcessingKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_colpali.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             ColPaliProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_colpali.py_docs.md)

### `torch`

Occurrences: 30

Context: ...le, logging   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Co...

[View in documentation](modular_colpali.py_docs.md)

### `transformers.models.paligemma.processing_paligemma`

Occurrences: 1

Context: ...cense.   from typing import Optional, Union  from transformers.models.paligemma.processing_paligemma import IMAGE_TOKEN, PaliGemmaProcessor, build_str...

[View in documentation](modular_colpali.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  from transformers.models....

[View in documentation](modular_colpali.py_docs.md)

### `visual_prompt_prefix`

Occurrences: 5

Context: ...     in a chat into a tokenizable string.         visual_prompt_prefix (`str`, *optional*, defaults to `"Describe the im...

[View in documentation](modular_colpali.py_docs.md)

