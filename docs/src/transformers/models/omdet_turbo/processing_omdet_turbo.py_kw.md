# Keywords: processing_omdet_turbo.py

**File**: `src/transformers/models/omdet_turbo/processing_omdet_turbo.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...ch wraps a Deformable DETR image processor and an AutoTokenizer into a     single processor.      [`OmDetTurboPro...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_transforms import center_to_corners...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `DetrImageProcessor`

Occurrences: 4

Context: ...boProcessor`] offers all the functionalities of [`DetrImageProcessor`] and     [`AutoTokenizer`]. See the docstring of...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `DictWithDeprecationWarning`

Occurrences: 2

Context: ...           "task": None,         },     }   class DictWithDeprecationWarning(dict):     message = (         "The `classes` key...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ...classes":             warnings.warn(self.message, FutureWarning)             return super().__getitem__("text_lab...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...nter_to_corners_format from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `OmDet`

Occurrences: 2

Context: ...ations under the License. """ Processor class for OmDet-Turbo. """  import warnings from typing import TY...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `OmDetTurboForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`OmDetTurboForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `OmDetTurboObjectDetectionOutput`

Occurrences: 3

Context: ...E_CHECKING:     from .modeling_omdet_turbo import OmDetTurboObjectDetectionOutput   class OmDetTurboTextKwargs(TextKwargs, total=Fa...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `OmDetTurboProcessor`

Occurrences: 6

Context: ...= (         "The `classes` key is deprecated for `OmDetTurboProcessor.post_process_grounded_object_detection` "        ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `OmDetTurboProcessorKwargs`

Occurrences: 3

Context: ... torchvision.ops.boxes import batched_nms   class OmDetTurboProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `OmDetTurboTextKwargs`

Occurrences: 2

Context: ...bo import OmDetTurboObjectDetectionOutput   class OmDetTurboTextKwargs(TextKwargs, total=False):     task: Optional[Unio...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import (     TensorType,...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...r (`AutoTokenizer`):             An instance of ['PreTrainedTokenizer`]. The tokenizer is a required input.     """    ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_ba...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...et-Turbo. """  import warnings from typing import TYPE_CHECKING, Optional, Union  from ...feature_extraction_util...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...enizedInput, TextInput from ...utils import (     TensorType,     is_torch_available,     is_torchvision_avail...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import (     TensorType,     is_tor...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...ng_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...images is None or text is None:             raise ValueError("You have to specify both `images` and `text`")  ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...er`]. See the docstring of [`~OmDetTurboProcessor.__call__`] and [`~OmDetTurboProcessor.decode`]     for mor...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `__getitem__`

Occurrences: 3

Context: ...Please use `text_labels` instead."     )      def __getitem__(self, key):         if key == "classes":         ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `_get_default_image_size`

Occurrences: 2

Context: ...nput_names + image_processor_input_names      def _get_default_image_size(self) -> tuple[int, int]:         height = (     ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `_post_process_boxes_for_image`

Occurrences: 2

Context: ...1).flatten(0, 1)     return scores, classes   def _post_process_boxes_for_image(     boxes: "torch.Tensor",     scores: "torch.Te...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": "max_length",     ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ...old  # R x K     score_keep = filter_mask.nonzero(as_tuple=False).view(-1)     boxes_per_image = boxes_per_i...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batch_boxes`

Occurrences: 2

Context: ...    target_sizes = target_sizes.tolist()          batch_boxes = outputs.decoder_coord_logits         batch_logi...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... outputs.classes_structure          batch_scores, batch_labels = compute_score(batch_logits)          results = ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batch_logits`

Occurrences: 2

Context: ...atch_boxes = outputs.decoder_coord_logits         batch_logits = outputs.decoder_class_logits         batch_num_...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batch_num_classes`

Occurrences: 2

Context: ...tch_logits = outputs.decoder_class_logits         batch_num_classes = outputs.classes_structure          batch_scores...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._num_classes = outputs.classes_structure          batch_scores, batch_labels = compute_score(batch_logits)      ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `batched_nms`

Occurrences: 2

Context: ...vailable():     from torchvision.ops.boxes import batched_nms   class OmDetTurboProcessorKwargs(ProcessingKwarg...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `bottom_right_x`

Occurrences: 1

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format and get the associated te...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `bottom_right_y`

Occurrences: 1

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format and get the associated text class.       ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `box_size`

Occurrences: 3

Context: ...).get(key, *args, **kwargs)   def clip_boxes(box, box_size: tuple[int, int]):     """     Clip the boxes by ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `boxes_per_image`

Occurrences: 18

Context: ...)     labels_per_image = labels[topk_indices]     boxes_per_image = boxes.view(-1, 1, 4).repeat(1, scores.shape[1],...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...port BatchFeature from ...image_transforms import center_to_corners_format from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `class_batch`

Occurrences: 2

Context: ...ng)         classes_flattened = [class_single for class_batch in classes for class_single in class_batch]      ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `class_single`

Occurrences: 4

Context: ...xt          classes_structure = torch.tensor([len(class_single) for class_single in classes], dtype=torch.long) ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `classes_attention_mask`

Occurrences: 1

Context: ...es         tokenizer_input_names = [             "classes_attention_mask",             "tasks_attention_mask",            ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `classes_encoding`

Occurrences: 2

Context: ... classes for class_single in class_batch]         classes_encoding = self.tokenizer(text=classes_flattened, **output...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `classes_flattened`

Occurrences: 2

Context: ...ass_single in classes], dtype=torch.long)         classes_flattened = [class_single for class_batch in classes for cl...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `classes_input_ids`

Occurrences: 1

Context: ...ask",             "tasks_input_ids",             "classes_input_ids",             "classes_structure",         ]     ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `classes_keep`

Occurrences: 4

Context: ...s_mask = labels_per_image < image_num_classes     classes_keep = filter_classes_mask.nonzero(as_tuple=False).vie...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `classes_structure`

Occurrences: 5

Context: ...["text_kwargs"])          classes = text          classes_structure = torch.tensor([len(class_single) for class_singl...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `clip_boxes`

Occurrences: 2

Context: ...   return super().get(key, *args, **kwargs)   def clip_boxes(box, box_size: tuple[int, int]):     """     Clip...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `compute_score`

Occurrences: 2

Context: ...k((x1, y1, x2, y2), dim=-1)      return box   def compute_score(boxes):     """     Compute logit scores per clas...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `decoder_class_logits`

Occurrences: 1

Context: ...coder_coord_logits         batch_logits = outputs.decoder_class_logits         batch_num_classes = outputs.classes_struc...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `decoder_coord_logits`

Occurrences: 2

Context: ...el.         """          batch_size = len(outputs.decoder_coord_logits)          # Inputs consistency check for target s...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `encoding_image_processor`

Occurrences: 2

Context: ...list, tuple)):             task = [task]          encoding_image_processor = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ng import TYPE_CHECKING, Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_transforms impo...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `filter_classes_mask`

Occurrences: 2

Context: ...e we did not overflow to non existing classes     filter_classes_mask = labels_per_image < image_num_classes     classe...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `filter_mask`

Occurrences: 2

Context: ....device)      # Filtering by confidence score     filter_mask = scores_per_image > threshold  # R x K     score...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_num_classes`

Occurrences: 6

Context: ...: "torch.Tensor",     labels: "torch.Tensor",     image_num_classes: int,     image_size: tuple[int, int],     thresh...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_processor`

Occurrences: 11

Context: ...de`]     for more information.      Args:         image_processor (`DetrImageProcessor`):             An instance o...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...: "torch.Tensor",     image_num_classes: int,     image_size: tuple[int, int],     threshold: float,     nms_t...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_text_labels`

Occurrences: 2

Context: ... text_labels is not None:             for result, image_text_labels in zip(results, text_labels):                 res...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_transforms import center_to_corners_format from ...image_uti...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ransforms import center_to_corners_format from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...r = self.image_processor(images, **output_kwargs["images_kwargs"])         tasks_encoding = self.tokenizer(text=t...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...le,     is_torchvision_available, ) from ...utils.import_utils import requires   if TYPE_CHECKING:     from .mod...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `indices`

Occurrences: 2

Context: ...ass for each box (proposal) and an array of class indices     corresponding to each proposal, flattened acr...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...tInput from ...utils import (     TensorType,     is_torch_available,     is_torchvision_available, ) from ...utils.im...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...ort (     TensorType,     is_torch_available,     is_torchvision_available, ) from ...utils.import_utils import requires   i...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `labels_per_image`

Occurrences: 10

Context: ...latten(0, 1).topk(proposal_num, sorted=False)     labels_per_image = labels[topk_indices]     boxes_per_image = boxe...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ....size             else self.image_processor.size["longest_edge"]         )         return height, width      def...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...dd_special_tokens": True,             "padding": "max_length",             "truncation": True,             "ma...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `max_num_classes_in_batch`

Occurrences: 3

Context: ...es for the image.             Shape (num_queries, max_num_classes_in_batch * 4) if doing class-specific regression,         ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `max_num_det`

Occurrences: 8

Context: ...  threshold: float,     nms_threshold: float,     max_num_det: Optional[int] = None, ) -> tuple["torch.Tensor",...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...)          return encoding      @property     def model_input_names(self):         image_processor_input_names = self...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `modeling_omdet_turbo`

Occurrences: 1

Context: ...ils import requires   if TYPE_CHECKING:     from .modeling_omdet_turbo import OmDetTurboObjectDetectionOutput   class Om...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `names`

Occurrences: 2

Context: ...ch the predicted classes     with the input class names.     """     num_classes = boxes.shape[2]     pro...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `nms_threshold`

Occurrences: 7

Context: ..._size: tuple[int, int],     threshold: float,     nms_threshold: float,     max_num_det: Optional[int] = None, ) ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...asses     with the input class names.     """     num_classes = boxes.shape[2]     proposal_num = boxes.shape[1...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `num_filtered_objects`

Occurrences: 2

Context: ...             "boxes" (Tensor): A tensor of shape (num_filtered_objects, 4), containing the predicted boxes in (x1, y1, x...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...-agnostic boxes for the image.             Shape (num_queries, max_num_classes_in_batch * 4) if doing class-spe...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...ve to specify both `images` and `text`")          output_kwargs = self._merge_kwargs(             OmDetTurboProce...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 2

Context: ...asses` key is deprecated for `OmDetTurboProcessor.post_process_grounded_object_detection` "         "output dict and will be removed in a ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mat from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwar...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `proposal_num`

Occurrences: 5

Context: ...responding to each proposal, flattened across the proposal_num.     The indices in `classes` will later be used ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `requires`

Occurrences: 2

Context: ...on_available, ) from ...utils.import_utils import requires   if TYPE_CHECKING:     from .modeling_omdet_turb...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...     "return_token_type_ids": False,             "return_length": False,             "verbose": True,            ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ength": 77,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "return_length": False,     ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `score_keep`

Occurrences: 4

Context: ..._mask = scores_per_image > threshold  # R x K     score_keep = filter_mask.nonzero(as_tuple=False).view(-1)   ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `scores`

Occurrences: 17

Context: ...f compute_score(boxes):     """     Compute logit scores per class for each box (proposal) and an array of...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `scores_per_image`

Occurrences: 10

Context: ...oxes) if max_num_det is None else max_num_det     scores_per_image, topk_indices = scores.flatten(0, 1).topk(proposa...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ....size             else self.image_processor.size["shortest_edge"]         )         width = (             self.im...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `target_sizes`

Occurrences: 12

Context: ... 0.3,         nms_threshold: float = 0.5,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `tasks_attention_mask`

Occurrences: 1

Context: ...           "classes_attention_mask",             "tasks_attention_mask",             "tasks_input_ids",             "cla...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `tasks_encoding`

Occurrences: 2

Context: ...images, **output_kwargs["images_kwargs"])         tasks_encoding = self.tokenizer(text=task, **output_kwargs["text...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `tasks_input_ids`

Occurrences: 1

Context: ...             "tasks_attention_mask",             "tasks_input_ids",             "classes_input_ids",             "c...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `text_kwargs`

Occurrences: 5

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: OmDetTurboTextKwargs     _defaults = {         "...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `text_labels`

Occurrences: 16

Context: ... will be removed in a 4.51.0 version. Please use `text_labels` instead."     )      def __getitem__(self, key):...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `text_single`

Occurrences: 2

Context: ...            task = ["Detect {}.".format(", ".join(text_single)) for text_single in text]         elif not isins...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...           OmDetTurboProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         tokenizer_input_names = [             "classes_attention_mask",        ...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `top_left_x`

Occurrences: 1

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `top_left_y`

Occurrences: 1

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format a...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `topk_indices`

Occurrences: 3

Context: ...et is None else max_num_det     scores_per_image, topk_indices = scores.flatten(0, 1).topk(proposal_num, sorted=...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `torch`

Occurrences: 19

Context: ...izedInput]]   if is_torch_available():     import torch   if is_torchvision_available():     from torchvi...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `torchvision.ops.boxes`

Occurrences: 1

Context: ...t torch   if is_torchvision_available():     from torchvision.ops.boxes import batched_nms   class OmDetTurboProcessorKwa...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `typing`

Occurrences: 1

Context: ... class for OmDet-Turbo. """  import warnings from typing import TYPE_CHECKING, Optional, Union  from ...fe...

[View in documentation](processing_omdet_turbo.py_docs.md)

### `warnings`

Occurrences: 3

Context: ... """ Processor class for OmDet-Turbo. """  import warnings from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](processing_omdet_turbo.py_docs.md)

