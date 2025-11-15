# Keywords: processing_got_ocr2.py

**File**: `src/transformers/models/got_ocr2/processing_got_ocr2.py`
**Keywords extracted**: 84

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_got_ocr2.py_docs.md)

### `GotOcr2ImagesKwargs`

Occurrences: 2

Context: ... total=False):     format: Optional[bool]   class GotOcr2ImagesKwargs(ImagesKwargs, total=False):     crop_to_patches: ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `GotOcr2Processor`

Occurrences: 4

Context: ...[x1, y1, x2, y2].")      return list(box)   class GotOcr2Processor(ProcessorMixin):     r"""     Constructs a GotOcr...

[View in documentation](processing_got_ocr2.py_docs.md)

### `GotOcr2ProcessorKwargs`

Occurrences: 3

Context: ...um_image_tokens: int     multi_page: bool   class GotOcr2ProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `GotOcr2TextKwargs`

Occurrences: 2

Context: ...es  logger = logging.get_logger(__name__)   class GotOcr2TextKwargs(TextKwargs, total=False):     format: Optional[bo...

[View in documentation](processing_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_got_ocr2.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, Pro...

[View in documentation](processing_got_ocr2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Un...

[View in documentation](processing_got_ocr2.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_got_ocr2.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...mitations under the License.   from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](processing_got_ocr2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_vision_availab...

[View in documentation](processing_got_ocr2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):       ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](processing_got_ocr2.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...which wraps a [`GotOcr2ImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer into a single processor that inherits...

[View in documentation](processing_got_ocr2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...put from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_got_ocr2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...sing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_ba...

[View in documentation](processing_got_ocr2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_got_ocr2.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...`.              return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_got_ocr2.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_vision_available, logging...

[View in documentation](processing_got_ocr2.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...t ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_got_ocr2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...t(box[3] / height * 1000)     else:         raise ValueError("Box must be a list or tuple of lists in the form...

[View in documentation](processing_got_ocr2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...izer functionalities. See the [`~GotOcr2Processor.__call__`] and [`~GotOcr2Processor.decode`] for more infor...

[View in documentation](processing_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(self, image_processor=None, tokenizer=None, chat_...

[View in documentation](processing_got_ocr2.py_docs.md)

### `_make_list_of_inputs`

Occurrences: 2

Context: ...lly and explain your answers in detail."      def _make_list_of_inputs(self, images, text, box, color, multi_page):     ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_got_ocr2.py_docs.md)

### `box_single`

Occurrences: 6

Context: ...ges_per_batch)             for index, (num_pages, box_single, color_single) in enumerate(zip(num_pages_per_bat...

[View in documentation](processing_got_ocr2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `color_single`

Occurrences: 3

Context: ...h)             for index, (num_pages, box_single, color_single) in enumerate(zip(num_pages_per_batch, box, color...

[View in documentation](processing_got_ocr2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...ge_token`         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.system_query = "sy...

[View in documentation](processing_got_ocr2.py_docs.md)

### `crop_to_patches`

Occurrences: 9

Context: ...tOcr2ImagesKwargs(ImagesKwargs, total=False):     crop_to_patches: bool     min_patches: int     max_patches: int  ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `current_patch_index`

Occurrences: 3

Context: ...um_pages_per_batch, box, color)):                 current_patch_index = patch_indices[index - 1] if index > 0 else 0   ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `format_output`

Occurrences: 2

Context: ...t_kwargs,             **kwargs,         )         format_output = output_kwargs["text_kwargs"].pop("format")     ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....image_utils import load_images  logger = logging.get_logger(__name__)   class GotOcr2TextKwargs(TextKwargs, t...

[View in documentation](processing_got_ocr2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...<|im_start|>"         self.message_end_token = "<|im_end|>"         self.img_start_token = "<img>"        ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `im_start`

Occurrences: 1

Context: ..._template)          self.message_start_token = "<|im_start|>"         self.message_end_token = "<|im_end|>" ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_group`

Occurrences: 4

Context: ... per batch             num_pages_per_batch = [len(image_group) for image_group in images]             # flatten...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ..._sizes = [image.size for image in images]         image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ....decode`] for more information.     Args:         image_processor ([`GotOcr2ImageProcessor`], *optional*):         ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...reprocess_box_annotation(box: Union[list, tuple], image_size: tuple[int, int]) -> list:     """     Convert bo...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_sizes`

Occurrences: 2

Context: ...size         images = load_images(images)         image_sizes = [image.size for image in images]         image_...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...     self.img_pad_token = "<imgpad>"         self.image_token = "<imgpad>"  # keep the above for BC, but we nee...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...but we need to call it `image_token`         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_got_ocr2.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_got_ocr2.py_docs.md)

### `images_kwargs`

Occurrences: 8

Context: ...al=False):     text_kwargs: GotOcr2TextKwargs     images_kwargs: GotOcr2ImagesKwargs     _defaults = {         "t...

[View in documentation](processing_got_ocr2.py_docs.md)

### `img_end_token`

Occurrences: 2

Context: ...      self.img_start_token = "<img>"         self.img_end_token = "</img>"         self.img_pad_token = "<imgpad>...

[View in documentation](processing_got_ocr2.py_docs.md)

### `img_pad_token`

Occurrences: 2

Context: ...       self.img_end_token = "</img>"         self.img_pad_token = "<imgpad>"         self.image_token = "<imgpad>...

[View in documentation](processing_got_ocr2.py_docs.md)

### `img_start_token`

Occurrences: 2

Context: ...elf.message_end_token = "<|im_end|>"         self.img_start_token = "<img>"         self.img_end_token = "</img>"  ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         format_o...

[View in documentation](processing_got_ocr2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_got_ocr2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_vision_available, logging   if is_vision_available():     from ......

[View in documentation](processing_got_ocr2.py_docs.md)

### `load_images`

Occurrences: 2

Context: ...ision_available():     from ...image_utils import load_images  logger = logging.get_logger(__name__)   class Go...

[View in documentation](processing_got_ocr2.py_docs.md)

### `max_patches`

Occurrences: 3

Context: ...   crop_to_patches: bool     min_patches: int     max_patches: int     box: Optional[Union[list, tuple[float, f...

[View in documentation](processing_got_ocr2.py_docs.md)

### `message_end_token`

Occurrences: 3

Context: ...message_start_token = "<|im_start|>"         self.message_end_token = "<|im_end|>"         self.img_start_token = "<i...

[View in documentation](processing_got_ocr2.py_docs.md)

### `message_start_token`

Occurrences: 4

Context: ...nizer, chat_template=chat_template)          self.message_start_token = "<|im_start|>"         self.message_end_token =...

[View in documentation](processing_got_ocr2.py_docs.md)

### `min_patches`

Occurrences: 3

Context: ...args, total=False):     crop_to_patches: bool     min_patches: int     max_patches: int     box: Optional[Union...

[View in documentation](processing_got_ocr2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `multi_page`

Occurrences: 14

Context: ...olor: Optional[str]     num_image_tokens: int     multi_page: bool   class GotOcr2ProcessorKwargs(ProcessingKw...

[View in documentation](processing_got_ocr2.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ...oat, float, float]]]     color: Optional[str]     num_image_tokens: int     multi_page: bool   class GotOcr2Processo...

[View in documentation](processing_got_ocr2.py_docs.md)

### `num_pages`

Occurrences: 2

Context: ...msum(num_pages_per_batch)             for index, (num_pages, box_single, color_single) in enumerate(zip(num_p...

[View in documentation](processing_got_ocr2.py_docs.md)

### `num_pages_per_batch`

Occurrences: 4

Context: ... # save the number of pages per batch             num_pages_per_batch = [len(image_group) for image_group in images]   ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ..."])         num_patches_array = image_inputs.pop("num_patches")         if text is None:             text = [] ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `num_patches_array`

Occurrences: 2

Context: ...images, **output_kwargs["images_kwargs"])         num_patches_array = image_inputs.pop("num_patches")         if text...

[View in documentation](processing_got_ocr2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...nse.   from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_got_ocr2.py_docs.md)

### `output_kwargs`

Occurrences: 10

Context: ...when `images` is not `None`.         """          output_kwargs = self._merge_kwargs(             GotOcr2Processo...

[View in documentation](processing_got_ocr2.py_docs.md)

### `patch_indices`

Occurrences: 2

Context: ...f text is None:             text = []             patch_indices = np.cumsum(num_pages_per_batch)             for ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `preprocess_box_annotation`

Occurrences: 2

Context: ...        "max_patches": 12,         },     }   def preprocess_box_annotation(box: Union[list, tuple], image_size: tuple[int, i...

[View in documentation](processing_got_ocr2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorM...

[View in documentation](processing_got_ocr2.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...s` is set to                 `True`.              return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `system_query`

Occurrences: 2

Context: ...vert_tokens_to_ids(self.image_token)         self.system_query = "system\nYou should follow the instructions car...

[View in documentation](processing_got_ocr2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)   __all__ = ["GotOcr2Processor"] ...

[View in documentation](processing_got_ocr2.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ...text_kwargs"].pop("return_tensors", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_got_ocr2.py_docs.md)

### `text_kwargs`

Occurrences: 5

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: GotOcr2TextKwargs     images_kwargs: GotOcr2Imag...

[View in documentation](processing_got_ocr2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_got_ocr2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             GotOcr2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_got_ocr2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_got_ocr2.py_docs.md)

