# Keywords: processing_owlv2.py

**File**: `src/transformers/models/owlv2/processing_owlv2.py`
**Keywords extracted**: 74

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_owlv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_owlv2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import (     ImagesKwarg...

[View in documentation](processing_owlv2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ... ImageInput from ...processing_utils import (     ImagesKwargs,     ProcessingKwargs,     ProcessorMixin,     Un...

[View in documentation](processing_owlv2.py_docs.md)

### `NumPy`

Occurrences: 4

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_owlv2.py_docs.md)

### `Owlv2ImageGuidedObjectDetectionOutput`

Occurrences: 3

Context: ...if TYPE_CHECKING:     from .modeling_owlv2 import Owlv2ImageGuidedObjectDetectionOutput, Owlv2ObjectDetectionOutput   class Owlv2ImagesKw...

[View in documentation](processing_owlv2.py_docs.md)

### `Owlv2ImagesKwargs`

Occurrences: 2

Context: ...tectionOutput, Owlv2ObjectDetectionOutput   class Owlv2ImagesKwargs(ImagesKwargs, total=False):     query_images: Opt...

[View in documentation](processing_owlv2.py_docs.md)

### `Owlv2Processor`

Occurrences: 2

Context: ... "return_tensors": "np",         },     }   class Owlv2Processor(ProcessorMixin):     r"""     Constructs an Owlv2...

[View in documentation](processing_owlv2.py_docs.md)

### `Owlv2ProcessorKwargs`

Occurrences: 3

Context: ...):     query_images: Optional[ImageInput]   class Owlv2ProcessorKwargs(ProcessingKwargs, total=False):     images_kwargs...

[View in documentation](processing_owlv2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import TensorType, is_to...

[View in documentation](processing_owlv2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: .....processing_utils import (     ImagesKwargs,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokeni...

[View in documentation](processing_owlv2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ort (     ImagesKwargs,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_owlv2.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_owlv2.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...processor class for OWLv2 """  from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...ima...

[View in documentation](processing_owlv2.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...PreTokenizedInput, TextInput from ...utils import TensorType, is_torch_available   if TYPE_CHECKING:     from ...

[View in documentation](processing_owlv2.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import TensorType, is_torch_availab...

[View in documentation](processing_owlv2.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...encoding)             else:                 raise TypeError("Input text should be a string, a list of strings...

[View in documentation](processing_owlv2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ges is None and images is None:             raise ValueError(                 "You have to specify at least on...

[View in documentation](processing_owlv2.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...r functionalities. See the     [`~OwlViTProcessor.__call__`] and [`~OwlViTProcessor.decode`] for more inform...

[View in documentation](processing_owlv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer, **kwargs):     ...

[View in documentation](processing_owlv2.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_owlv2.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](processing_owlv2.py_docs.md)

### `bottom_right_x`

Occurrences: 3

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](processing_owlv2.py_docs.md)

### `bottom_right_y`

Occurrences: 3

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Ow...

[View in documentation](processing_owlv2.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...     "padding": "max_length",         },         "common_kwargs": {             "return_tensors": "np",         }...

[View in documentation](processing_owlv2.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...lues}          if images is not None:             image_features = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_owlv2.py_docs.md)

### `image_guided_detection`

Occurrences: 1

Context: ... Converts the output of [`Owlv2ForObjectDetection.image_guided_detection`] into the format expected by the COCO         ap...

[View in documentation](processing_owlv2.py_docs.md)

### `image_output`

Occurrences: 5

Context: ...      if text_labels is not None:             for image_output, image_text_labels in zip(output, text_labels):  ...

[View in documentation](processing_owlv2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_owlv2.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...decode`] for more information.      Args:         image_processor ([`Owlv2ImageProcessor`, `Owlv2ImageProcessorFast...

[View in documentation](processing_owlv2.py_docs.md)

### `image_text_labels`

Occurrences: 2

Context: ...labels is not None:             for image_output, image_text_labels in zip(output, text_labels):                 obje...

[View in documentation](processing_owlv2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_owlv2.py_docs.md)

### `images_kwargs`

Occurrences: 4

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     images_kwargs: Owlv2ImagesKwargs     _defaults = {         "tex...

[View in documentation](processing_owlv2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         query_im...

[View in documentation](processing_owlv2.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...ture`] with the following fields:             - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_owlv2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_owlv2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...Input, TextInput from ...utils import TensorType, is_torch_available   if TYPE_CHECKING:     from .modeling_owlv2 impo...

[View in documentation](processing_owlv2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...         "text_kwargs": {             "padding": "max_length",         },         "common_kwargs": {          ...

[View in documentation](processing_owlv2.py_docs.md)

### `max_num_queries`

Occurrences: 3

Context: ...um number of queries across batch                 max_num_queries = max(len(text_single) for text_single in text)  ...

[View in documentation](processing_owlv2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_owlv2.py_docs.md)

### `nms_threshold`

Occurrences: 4

Context: ...nOutput",         threshold: float = 0.0,         nms_threshold: float = 0.3,         target_sizes: Optional[Unio...

[View in documentation](processing_owlv2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_owlv2.py_docs.md)

### `object_text_labels`

Occurrences: 2

Context: ...bels in zip(output, text_labels):                 object_text_labels = [image_text_labels[i] for i in image_output["la...

[View in documentation](processing_owlv2.py_docs.md)

### `output_kwargs`

Occurrences: 7

Context: ...`query_images` is not `None`.         """         output_kwargs = self._merge_kwargs(             Owlv2ProcessorK...

[View in documentation](processing_owlv2.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_owlv2.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 2

Context: ...s.models.owlvit.processing_owlvit.OwlViTProcessor.post_process_grounded_object_detection with OwlViT->Owlv2     def post_process_grounded_...

[View in documentation](processing_owlv2.py_docs.md)

### `post_process_image_guided_detection`

Occurrences: 3

Context: ...s.models.owlvit.processing_owlvit.OwlViTProcessor.post_process_image_guided_detection with OwlViT->Owlv2     def post_process_image_gui...

[View in documentation](processing_owlv2.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...        """         output = self.image_processor.post_process_object_detection(             outputs=outputs, threshold=threshold...

[View in documentation](processing_owlv2.py_docs.md)

### `processing_owlvit`

Occurrences: 3

Context: ...er)      # Copied from transformers.models.owlvit.processing_owlvit.OwlViTProcessor.__call__ with OwlViT->Owlv2     d...

[View in documentation](processing_owlv2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import (     ImagesKwargs,     ProcessingKwargs, ...

[View in documentation](processing_owlv2.py_docs.md)

### `query_images`

Occurrences: 8

Context: ...Owlv2ImagesKwargs(ImagesKwargs, total=False):     query_images: Optional[ImageInput]   class Owlv2ProcessorKwarg...

[View in documentation](processing_owlv2.py_docs.md)

### `query_pixel_values`

Occurrences: 4

Context: ...rned when `images` is not `None`.             - **query_pixel_values** -- Pixel values of the query images to be fed t...

[View in documentation](processing_owlv2.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_owlv2.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...       },         "common_kwargs": {             "return_tensors": "np",         },     }   class Owlv2Processor(P...

[View in documentation](processing_owlv2.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...nOutput",         threshold: float = 0.1,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](processing_owlv2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...el_values          return BatchFeature(data=data, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](processing_owlv2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...rgs: Owlv2ImagesKwargs     _defaults = {         "text_kwargs": {             "padding": "max_length",         ...

[View in documentation](processing_owlv2.py_docs.md)

### `text_labels`

Occurrences: 10

Context: ...l[Union[TensorType, list[tuple]]] = None,         text_labels: Optional[list[list[str]]] = None,     ):        ...

[View in documentation](processing_owlv2.py_docs.md)

### `text_single`

Occurrences: 8

Context: ...s batch                 max_num_queries = max(len(text_single) for text_single in text)                  # Pad ...

[View in documentation](processing_owlv2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Kwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_owlv2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             Owlv2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_owlv2.py_docs.md)

### `top_left_x`

Occurrences: 3

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](processing_owlv2.py_docs.md)

### `top_left_y`

Occurrences: 3

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](processing_owlv2.py_docs.md)

### `torch`

Occurrences: 10

Context: ...        images (`PIL.Image.Image`, `np.ndarray`, `torch.Tensor`, `list[PIL.Image.Image]`, `list[np.ndarra...

[View in documentation](processing_owlv2.py_docs.md)

### `transformers.models.owlvit.processing_owlvit.OwlViTProcessor.__call__`

Occurrences: 1

Context: ...__(image_processor, tokenizer)      # Copied from transformers.models.owlvit.processing_owlvit.OwlViTProcessor.__call__ with OwlViT->Owlv2     def __call__(         self...

[View in documentation](processing_owlv2.py_docs.md)

### `transformers.models.owlvit.processing_owlvit.OwlViTProcessor.post_process_grounded_object_detection`

Occurrences: 1

Context: ...a, tensor_type=return_tensors)      # Copied from transformers.models.owlvit.processing_owlvit.OwlViTProcessor.post_process_grounded_object_detection with OwlViT->Owlv2     def post_process_grounded_...

[View in documentation](processing_owlv2.py_docs.md)

### `transformers.models.owlvit.processing_owlvit.OwlViTProcessor.post_process_image_guided_detection`

Occurrences: 1

Context: ... = None          return output      # Copied from transformers.models.owlvit.processing_owlvit.OwlViTProcessor.post_process_image_guided_detection with OwlViT->Owlv2     def post_process_image_gui...

[View in documentation](processing_owlv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."" Image/Text processor class for OWLv2 """  from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](processing_owlv2.py_docs.md)

