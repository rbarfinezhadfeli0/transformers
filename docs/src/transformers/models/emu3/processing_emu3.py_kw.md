# Keywords: processing_emu3.py

**File**: `src/transformers/models/emu3/processing_emu3.py`
**Keywords extracted**: 92

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_emu3.py_docs.md)

### `Emu3Processor`

Occurrences: 5

Context: ...   "image_area": 518400,         },     }   class Emu3Processor(ProcessorMixin):     r"""     Constructs a Emu3 p...

[View in documentation](processing_emu3.py_docs.md)

### `Emu3ProcessorKwargs`

Occurrences: 3

Context: ...e):     return_for_image_generation: bool   class Emu3ProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_emu3.py_docs.md)

### `Emu3TextKwargs`

Occurrences: 2

Context: ...image_processing_emu3 import smart_resize   class Emu3TextKwargs(TextKwargs, total=False):     return_for_image_ge...

[View in documentation](processing_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](processing_emu3.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import MultiModalData, P...

[View in documentation](processing_emu3.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, TextKwargs, Un...

[View in documentation](processing_emu3.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_emu3.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](processing_emu3.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_vision_availab...

[View in documentation](processing_emu3.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_emu3.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_ba...

[View in documentation](processing_emu3.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_emu3.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_emu3.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_vision_available   if is_...

[View in documentation](processing_emu3.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...MultiModalData, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_emu3.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_emu3.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...eration and images is not None:             raise ValueError("You should not provide `images` when `return_for...

[View in documentation](processing_emu3.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...GPT2TokenizerFast`].     See the [`~Emu3Processor.__call__`] and [`~Emu3Processor.decode`] for more informat...

[View in documentation](processing_emu3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor,         t...

[View in documentation](processing_emu3.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...e_features}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_emu3.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_emu3.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_emu3.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...ken_id         self.image_start_token = tokenizer.boi_token  # "<|image start|>" fixed tokens for start and e...

[View in documentation](processing_emu3.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...kenizer.eof_token  # "<|extra_201|>"         self.bos_token = tokenizer.bos_token         self.downsample_rat...

[View in documentation](processing_emu3.py_docs.md)

### `calculate_generate_size`

Occurrences: 2

Context: ...mage_generation:             height, width = self.calculate_generate_size(ratio, image_area, self.downsample_ratio)        ...

[View in documentation](processing_emu3.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_emu3.py_docs.md)

### `current_area`

Occurrences: 2

Context: ...idth, height = map(int, ratio.split(":"))         current_area = width * height         target_ratio = (image_ar...

[View in documentation](processing_emu3.py_docs.md)

### `downsample_ratio`

Occurrences: 6

Context: ...self.bos_token = tokenizer.bos_token         self.downsample_ratio = 8         super().__init__(image_processor, tok...

[View in documentation](processing_emu3.py_docs.md)

### `eof_token`

Occurrences: 3

Context: ...token|>"  every image starts with it         self.eof_token = tokenizer.eof_token  # "<|extra_201|>"         ...

[View in documentation](processing_emu3.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...of image         self.image_end_token = tokenizer.eoi_token  # "<|image end|>"         self.fake_token_around...

[View in documentation](processing_emu3.py_docs.md)

### `fake_token_around_image`

Occurrences: 3

Context: ...kenizer.eoi_token  # "<|image end|>"         self.fake_token_around_image = tokenizer.image_wrapper_token  # "<|image token...

[View in documentation](processing_emu3.py_docs.md)

### `image`

Occurrences: 19

Context: ...   Constructs a Emu3 processor which wraps a Emu3 image processor and a GPT2 tokenizer into a single     ...

[View in documentation](processing_emu3.py_docs.md)

### `image_area`

Occurrences: 6

Context: ...args": {             "ratio": "1:1",             "image_area": 518400,         },     }   class Emu3Processor(...

[View in documentation](processing_emu3.py_docs.md)

### `image_end_token`

Occurrences: 2

Context: ...ed tokens for start and end of image         self.image_end_token = tokenizer.eoi_token  # "<|image end|>"         ...

[View in documentation](processing_emu3.py_docs.md)

### `image_end_tokens`

Occurrences: 2

Context: ...tart_tokens = f"{self.image_start_token}"         image_end_tokens = f"{self.eof_token}{self.image_end_token}"      ...

[View in documentation](processing_emu3.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...en `return_for_image_generation=False`")          image_features = {}         image_start_tokens = f"{self.image_s...

[View in documentation](processing_emu3.py_docs.md)

### `image_placeholder`

Occurrences: 2

Context: ...ting to BPE in modeling code                      image_placeholder = f"{image_start_tokens}{height}*{width}{self.fak...

[View in documentation](processing_emu3.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_emu3.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...decode`] for more information.      Args:         image_processor ([`Emu3ImageProcessor`]):             The image p...

[View in documentation](processing_emu3.py_docs.md)

### `image_prompt`

Occurrences: 2

Context: ...o, image_area, self.downsample_ratio)             image_prompt = f"{image_start_tokens}{height}*{width}{self.fak...

[View in documentation](processing_emu3.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...idth // self.downsample_ratio                     image_seq_length = height * (width + 1)  # +1 for extra row when c...

[View in documentation](processing_emu3.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...e self.image_token in sample:                     image_size = next(image_sizes)                     height, w...

[View in documentation](processing_emu3.py_docs.md)

### `image_sizes`

Occurrences: 9

Context: ...es, **output_kwargs["images_kwargs"])             image_sizes = iter(image_features.image_sizes)              p...

[View in documentation](processing_emu3.py_docs.md)

### `image_start_token`

Occurrences: 2

Context: ..._token_id = tokenizer.image_token_id         self.image_start_token = tokenizer.boi_token  # "<|image start|>" fixed ...

[View in documentation](processing_emu3.py_docs.md)

### `image_start_tokens`

Occurrences: 3

Context: ...ion=False`")          image_features = {}         image_start_tokens = f"{self.image_start_token}"         image_end_t...

[View in documentation](processing_emu3.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...plate=None,         **kwargs,     ):         self.image_token = tokenizer.image_token  # image_token as placeho...

[View in documentation](processing_emu3.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...lder to be replaced by vq-vae tokens         self.image_token_id = tokenizer.image_token_id         self.image_sta...

[View in documentation](processing_emu3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_emu3.py_docs.md)

### `image_wrapper_token`

Occurrences: 1

Context: ...         self.fake_token_around_image = tokenizer.image_wrapper_token  # "<|image token|>"  every image starts with it ...

[View in documentation](processing_emu3.py_docs.md)

### `images_kwargs`

Occurrences: 4

Context: ...rn_mm_token_type_ids": False,         },         "images_kwargs": {             "ratio": "1:1",             "imag...

[View in documentation](processing_emu3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         return_f...

[View in documentation](processing_emu3.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_emu3.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_emu3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_vision_available   if is_vision_available():     from .image_proce...

[View in documentation](processing_emu3.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ..._pixels,                     self.image_processor.max_pixels,                 )                 height = heigh...

[View in documentation](processing_emu3.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ..._factor,                     self.image_processor.min_pixels,                     self.image_processor.max_pix...

[View in documentation](processing_emu3.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_emu3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_emu3.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...mage_tokens.append(image_seq_length)              num_image_patches = [1] * len(image_sizes)             vision_data....

[View in documentation](processing_emu3.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...}         if image_sizes is not None:             num_image_tokens = []             for height, width in image_sizes...

[View in documentation](processing_emu3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ense.  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_emu3.py_docs.md)

### `output_kwargs`

Occurrences: 8

Context: ...provide a string, or a list of strings")          output_kwargs = self._merge_kwargs(             Emu3ProcessorKw...

[View in documentation](processing_emu3.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_emu3.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...        return token_height, token_width      def postprocess(self, images: ImageInput, **kwargs):         retu...

[View in documentation](processing_emu3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_emu3.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...s = iter(image_features.image_sizes)              prompt_strings = []             for sample in text:             ...

[View in documentation](processing_emu3.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_emu3.py_docs.md)

### `return_for_image_generation`

Occurrences: 10

Context: ...lass Emu3TextKwargs(TextKwargs, total=False):     return_for_image_generation: bool   class Emu3ProcessorKwargs(ProcessingKwarg...

[View in documentation](processing_emu3.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...return_for_image_generation": False,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_emu3.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_emu3.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...ailable():     from .image_processing_emu3 import smart_resize   class Emu3TextKwargs(TextKwargs, total=False): ...

[View in documentation](processing_emu3.py_docs.md)

### `spatial_factor`

Occurrences: 4

Context: ...  width,                     self.image_processor.spatial_factor,                     self.image_processor.min_pix...

[View in documentation](processing_emu3.py_docs.md)

### `target_ratio`

Occurrences: 3

Context: ..."))         current_area = width * height         target_ratio = (image_area / current_area) ** 0.5          tok...

[View in documentation](processing_emu3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...chFeature(data={**text_inputs, **image_features}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_emu3.py_docs.md)

### `text`

Occurrences: 28

Context: ...     images: Optional[ImageInput] = None,         text: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](processing_emu3.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_emu3.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: Emu3TextKwargs     _defaults = {         "text_k...

[View in documentation](processing_emu3.py_docs.md)

### `token_height`

Occurrences: 2

Context: ...tio = (image_area / current_area) ** 0.5          token_height = int(round(height * target_ratio / spatial_facto...

[View in documentation](processing_emu3.py_docs.md)

### `token_width`

Occurrences: 2

Context: ...(height * target_ratio / spatial_factor))         token_width = int(round(width * target_ratio / spatial_factor...

[View in documentation](processing_emu3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_emu3.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             Emu3ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_emu3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_emu3.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_emu3.py_docs.md)

### `where`

Occurrences: 1

Context: ... text input, so we add begin-of-image tokens from where image generation starts         elif return_for_i...

[View in documentation](processing_emu3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_emu3.py_docs.md)

