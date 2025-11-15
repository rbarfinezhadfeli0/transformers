# Keywords: processing_grounding_dino.py

**File**: `src/transformers/models/grounding_dino/processing_grounding_dino.py`
**Keywords extracted**: 88

---

## Keyword Index

### `AnnotationType`

Occurrences: 1

Context: ..._dino import GroundingDinoObjectDetectionOutput   AnnotationType = dict[str, Union[int, str, list[dict]]]   def ge...

[View in documentation](processing_grounding_dino.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ties of [`GroundingDinoImageProcessor`] and     [`AutoTokenizer`]. See the docstring of [`~GroundingDinoProcessor...

[View in documentation](processing_grounding_dino.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_grounding_dino.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ... to prepare image(s) for the model, and         [`BertTokenizerFast.__call__`] to prepare text for the model.        ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...and input_ids.      Args:         posmaps (`torch.BoolTensor` of shape `(num_boxes, hidden_size)`):           ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `DictWithDeprecationWarning`

Occurrences: 2

Context: ...t at the end     return merged_labels_str   class DictWithDeprecationWarning(dict):     message = (         "The key `labels` ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ..."labels":             warnings.warn(self.message, FutureWarning)         return super().__getitem__(key)      def...

[View in documentation](processing_grounding_dino.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`GroundingDinoForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](processing_grounding_dino.py_docs.md)

### `GroundingDinoImageProcessor`

Occurrences: 4

Context: ...noProcessor`] offers all the functionalities of [`GroundingDinoImageProcessor`] and     [`AutoTokenizer`]. See the docstring of...

[View in documentation](processing_grounding_dino.py_docs.md)

### `GroundingDinoObjectDetectionOutput`

Occurrences: 3

Context: ...HECKING:     from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput   AnnotationType = dict[str, Union[int, str, list...

[View in documentation](processing_grounding_dino.py_docs.md)

### `GroundingDinoProcessor`

Occurrences: 6

Context: ... "The key `labels` is will return integer ids in `GroundingDinoProcessor.post_process_grounded_object_detection` "        ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `GroundingDinoProcessorKwargs`

Occurrences: 3

Context: ... return super().get(key, *args, **kwargs)   class GroundingDinoProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_grounding_dino.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...nter_to_corners_format from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_grounding_dino.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...etected bounding boxes.         input_ids (`torch.LongTensor`) of shape `(sequence_length, )`):             A ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ... ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import TensorType, is_to...

[View in documentation](processing_grounding_dino.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...r (`AutoTokenizer`):             An instance of ['PreTrainedTokenizer`]. The tokenizer is a required input.     """    ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_grounding_dino.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ba...

[View in documentation](processing_grounding_dino.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ing DINO. """  import warnings from typing import TYPE_CHECKING, Optional, Union  from ...image_transforms import...

[View in documentation](processing_grounding_dino.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...PreTokenizedInput, TextInput from ...utils import TensorType, is_torch_available   if is_torch_available():   ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...ils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import TensorType, is_torch_availab...

[View in documentation](processing_grounding_dino.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...et_sizes) != len(batch_logits):             raise ValueError("Make sure that you pass in as many target sizes ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...]. See the docstring of [`~GroundingDinoProcessor.__call__`] and [`~GroundingDinoProcessor.decode`]     for ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `__getitem__`

Occurrences: 2

Context: ... to retrieve string object names."     )      def __getitem__(self, key):         if key == "labels":          ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...or_kwargs = GroundingDinoProcessorKwargs      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_grounding_dino.py_docs.md)

### `_is_list_of_candidate_labels`

Occurrences: 3

Context: ...r i in non_zero_idx])      return token_ids   def _is_list_of_candidate_labels(text) -> bool:     """Check that text is list/tup...

[View in documentation](processing_grounding_dino.py_docs.md)

### `_merge_candidate_labels_text`

Occurrences: 3

Context: ...." not in t for t in text)     return False   def _merge_candidate_labels_text(text: list[str]) -> str:     """     Merge candid...

[View in documentation](processing_grounding_dino.py_docs.md)

### `_preprocess_input_text`

Occurrences: 2

Context: ...     if text is not None:             text = self._preprocess_input_text(text)         return super().__call__(images=imag...

[View in documentation](processing_grounding_dino.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...in posmaps:         non_zero_idx = posmap.nonzero(as_tuple=True)[0].tolist()         token_ids.append([input...

[View in documentation](processing_grounding_dino.py_docs.md)

### `batch_boxes`

Occurrences: 7

Context: ...etected objects         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         inpu...

[View in documentation](processing_grounding_dino.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._ids[idx])             objects_text_labels = self.batch_decode(label_ids)              result = DictWithDeprecat...

[View in documentation](processing_grounding_dino.py_docs.md)

### `batch_logits`

Occurrences: 3

Context: ...t labels for detected objects         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](processing_grounding_dino.py_docs.md)

### `batch_probs`

Occurrences: 3

Context: ...s as the batch dimension of the logits")          batch_probs = torch.sigmoid(batch_logits)  # (batch_size, num...

[View in documentation](processing_grounding_dino.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ...logits)  # (batch_size, num_queries, 256)         batch_scores = torch.max(batch_probs, dim=-1)[0]  # (batch_siz...

[View in documentation](processing_grounding_dino.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):                 ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `bottom_right_x`

Occurrences: 1

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format and get the associated te...

[View in documentation](processing_grounding_dino.py_docs.md)

### `bottom_right_y`

Occurrences: 1

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format and get the associated text label.       ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ... Optional, Union  from ...image_transforms import center_to_corners_format from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_grounding_dino.py_docs.md)

### `get_phrases_from_posmap`

Occurrences: 2

Context: ...pe = dict[str, Union[int, str, list[dict]]]   def get_phrases_from_posmap(posmaps, input_ids):     """Get token ids of phra...

[View in documentation](processing_grounding_dino.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...posmaps (`torch.BoolTensor` of shape `(num_boxes, hidden_size)`):             A boolean tensor of text-threshol...

[View in documentation](processing_grounding_dino.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...de`]     for more information.      Args:         image_processor (`GroundingDinoImageProcessor`):             An i...

[View in documentation](processing_grounding_dino.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ng import TYPE_CHECKING, Optional, Union  from ...image_transforms import center_to_corners_format from ...image_uti...

[View in documentation](processing_grounding_dino.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ransforms import center_to_corners_format from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_grounding_dino.py_docs.md)

### `img_h`

Occurrences: 4

Context: ...f isinstance(target_sizes, list):                 img_h = torch.Tensor([i[0] for i in target_sizes])     ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `img_w`

Occurrences: 4

Context: ...sor([i[0] for i in target_sizes])                 img_w = torch.Tensor([i[1] for i in target_sizes])     ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...st[dict]]]   def get_phrases_from_posmap(posmaps, input_ids):     """Get token ids of phrases from posmaps an...

[View in documentation](processing_grounding_dino.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...Input, TextInput from ...utils import TensorType, is_torch_available   if is_torch_available():     import torch  if T...

[View in documentation](processing_grounding_dino.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...labels             prob = probs[keep]             label_ids = get_phrases_from_posmap(prob > text_threshold, ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `left_idx`

Occurrences: 2

Context: ...):             A tensor of token ids.     """     left_idx = 0     right_idx = posmaps.shape[-1] - 1      # ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `merged_labels_str`

Occurrences: 2

Context: ...().lower() for t in text]  # ensure lowercase     merged_labels_str = ". ".join(labels) + "."  # join with dot and ad...

[View in documentation](processing_grounding_dino.py_docs.md)

### `modeling_grounding_dino`

Occurrences: 1

Context: ...():     import torch  if TYPE_CHECKING:     from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput   Annot...

[View in documentation](processing_grounding_dino.py_docs.md)

### `non_zero_idx`

Occurrences: 2

Context: ...token_ids = []     for posmap in posmaps:         non_zero_idx = posmap.nonzero(as_tuple=True)[0].tolist()      ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...s:         posmaps (`torch.BoolTensor` of shape `(num_boxes, hidden_size)`):             A boolean tensor of ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 2

Context: ...obs = torch.sigmoid(batch_logits)  # (batch_size, num_queries, 256)         batch_scores = torch.max(batch_prob...

[View in documentation](processing_grounding_dino.py_docs.md)

### `objects_text_labels`

Occurrences: 3

Context: ...rob > text_threshold, input_ids[idx])             objects_text_labels = self.batch_decode(label_ids)              resul...

[View in documentation](processing_grounding_dino.py_docs.md)

### `posmaps`

Occurrences: 9

Context: ..., str, list[dict]]]   def get_phrases_from_posmap(posmaps, input_ids):     """Get token ids of phrases from...

[View in documentation](processing_grounding_dino.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 2

Context: ...ill return integer ids in `GroundingDinoProcessor.post_process_grounded_object_detection` "         "output since v4.51.0. Use `text_label...

[View in documentation](processing_grounding_dino.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         input_ids = input_ids if input_ids is not...

[View in documentation](processing_grounding_dino.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mat from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_grounding_dino.py_docs.md)

### `relative`

Occurrences: 1

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...      "return_token_type_ids": True,             "return_length": False,             "verbose": True,         }  ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Tru...

[View in documentation](processing_grounding_dino.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_grounding_dino.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_grounding_dino.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": True,             "return_length": False,      ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `right_idx`

Occurrences: 2

Context: ...tensor of token ids.     """     left_idx = 0     right_idx = posmaps.shape[-1] - 1      # Avoiding altering ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `scale_fct`

Occurrences: 2

Context: ...mg_h, img_w = target_sizes.unbind(1)              scale_fct = torch.stack([img_w, img_h, img_w, img_h], dim=1...

[View in documentation](processing_grounding_dino.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...        input_ids (`torch.LongTensor`) of shape `(sequence_length, )`):             A tensor of token ids.     """ ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ...25,         text_threshold: float = 0.25,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](processing_grounding_dino.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `text_labels`

Occurrences: 5

Context: ..._detection` "         "output since v4.51.0. Use `text_labels` instead to retrieve string object names."     ) ...

[View in documentation](processing_grounding_dino.py_docs.md)

### `text_threshold`

Occurrences: 3

Context: ... = None,         threshold: float = 0.25,         text_threshold: float = 0.25,         target_sizes: Optional[Uni...

[View in documentation](processing_grounding_dino.py_docs.md)

### `token_ids`

Occurrences: 3

Context: ...] = False     posmaps[:, right_idx:] = False      token_ids = []     for posmap in posmaps:         non_zero_...

[View in documentation](processing_grounding_dino.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInpu...

[View in documentation](processing_grounding_dino.py_docs.md)

### `top_left_x`

Occurrences: 1

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](processing_grounding_dino.py_docs.md)

### `top_left_y`

Occurrences: 1

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format a...

[View in documentation](processing_grounding_dino.py_docs.md)

### `torch`

Occurrences: 11

Context: ...h_available   if is_torch_available():     import torch  if TYPE_CHECKING:     from .modeling_grounding_d...

[View in documentation](processing_grounding_dino.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ass for Grounding DINO. """  import warnings from typing import TYPE_CHECKING, Optional, Union  from ...im...

[View in documentation](processing_grounding_dino.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: .... The tokenizer is a required input.     """      valid_processor_kwargs = GroundingDinoProcessorKwargs      def __init__(...

[View in documentation](processing_grounding_dino.py_docs.md)

### `warnings`

Occurrences: 3

Context: ..." Processor class for Grounding DINO. """  import warnings from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](processing_grounding_dino.py_docs.md)

