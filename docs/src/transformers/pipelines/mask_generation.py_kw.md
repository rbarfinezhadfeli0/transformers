# Keywords: mask_generation.py

**File**: `src/transformers/pipelines/mask_generation.py`
**Keywords extracted**: 97

---

## Keyword Index

### `ChunkPipeline`

Occurrences: 3

Context: ...gging,     requires_backends, ) from .base import ChunkPipeline, build_pipeline_init_args   if is_torch_available...

[View in documentation](mask_generation.py_docs.md)

### `Image`

Occurrences: 14

Context: ...PING_NAMES  if TYPE_CHECKING:     from PIL import Image  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](mask_generation.py_docs.md)

### `MODEL_FOR_MASK_GENERATION_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_MASK_GENERATION_MAPPING_NAMES  if TYPE_CHECKING:     from PIL import Image  log...

[View in documentation](mask_generation.py_docs.md)

### `MaskGenerationPipeline`

Occurrences: 1

Context: ...t to output the masks in `RLE` format""", ) class MaskGenerationPipeline(ChunkPipeline):     """     Automatic mask genera...

[View in documentation](mask_generation.py_docs.md)

### `SamForMaskGeneration`

Occurrences: 1

Context: ..."     Automatic mask generation for images using `SamForMaskGeneration`. This pipeline predicts binary masks for an     ...

[View in documentation](mask_generation.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...collections import defaultdict from typing import TYPE_CHECKING, Any, Union, overload  from ..image_utils import ...

[View in documentation](mask_generation.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      if points_per_batch <= 0:             raise ValueError(                 "Cannot have points_per_batch<=0...

[View in documentation](mask_generation.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...params, postprocess_kwargs      @overload     def __call__(self, image: Union[str, "Image.Image"], *args: An...

[View in documentation](mask_generation.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ctor = False     _load_tokenizer = False      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](mask_generation.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...           **model_inputs,             }      def _forward(         self,         model_inputs,         pred...

[View in documentation](mask_generation.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...MODEL_FOR_MASK_GENERATION_MAPPING_NAMES)      def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}  ...

[View in documentation](mask_generation.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...utils import load_image from ..utils import (     add_end_docstrings,     is_torch_available,     logging,     require...

[View in documentation](mask_generation.py_docs.md)

### `all_boxes`

Occurrences: 5

Context: ...   all_scores = []         all_masks = []         all_boxes = []         for model_output in model_outputs:  ...

[View in documentation](mask_generation.py_docs.md)

### `all_masks`

Occurrences: 3

Context: ...hresh=0.7,     ):         all_scores = []         all_masks = []         all_boxes = []         for model_out...

[View in documentation](mask_generation.py_docs.md)

### `all_scores`

Occurrences: 5

Context: ...lse,         crops_nms_thresh=0.7,     ):         all_scores = []         all_masks = []         all_boxes = [...

[View in documentation](mask_generation.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...workers = kwargs.pop("num_workers", None)         batch_size = kwargs.pop("batch_size", None)         return s...

[View in documentation](mask_generation.py_docs.md)

### `batched_points`

Occurrences: 2

Context: ...range(0, n_points, points_per_batch):             batched_points = grid_points[:, i : i + points_per_batch, :, :] ...

[View in documentation](mask_generation.py_docs.md)

### `bounding_boxes`

Occurrences: 3

Context: ...oxes)         output_masks, iou_scores, rle_mask, bounding_boxes = self.image_processor.post_process_for_mask_gene...

[View in documentation](mask_generation.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...ires_backends, ) from .base import ChunkPipeline, build_pipeline_init_args   if is_torch_available():     import torch      ...

[View in documentation](mask_generation.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "torch")          self.check_model_type(MODEL_FOR_MASK_GENERATION_MAPPING_NAMES)      def...

[View in documentation](mask_generation.py_docs.md)

### `collections`

Occurrences: 1

Context: ...from collections import defaultdict from typing import TYPE_CHECKI...

[View in documentation](mask_generation.py_docs.md)

### `crop_boxes`

Occurrences: 2

Context: ... self.image_processor.size.get("height"))         crop_boxes, grid_points, cropped_images, input_labels = self...

[View in documentation](mask_generation.py_docs.md)

### `crop_n_points_downscale_factor`

Occurrences: 7

Context: ...atio"] = kwargs["crop_overlap_ratio"]         if "crop_n_points_downscale_factor" in kwargs:             preprocess_kwargs["crop_n...

[View in documentation](mask_generation.py_docs.md)

### `crop_overlap_ratio`

Occurrences: 6

Context: ...n_layers"] = kwargs["crops_n_layers"]         if "crop_overlap_ratio" in kwargs:             preprocess_kwargs["crop_o...

[View in documentation](mask_generation.py_docs.md)

### `cropped_images`

Occurrences: 2

Context: ...e.get("height"))         crop_boxes, grid_points, cropped_images, input_labels = self.image_processor.generate_cro...

[View in documentation](mask_generation.py_docs.md)

### `crops_n_layers`

Occurrences: 7

Context: ...er_crop"] = kwargs["points_per_crop"]         if "crops_n_layers" in kwargs:             preprocess_kwargs["crops_...

[View in documentation](mask_generation.py_docs.md)

### `crops_nms_thresh`

Occurrences: 6

Context: ..._area"] = kwargs["max_sprinkle_area"]         if "crops_nms_thresh" in kwargs:             postprocess_kwargs["crops...

[View in documentation](mask_generation.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...from collections import defaultdict from typing import TYPE_CHECKING, Any, Union, ove...

[View in documentation](mask_generation.py_docs.md)

### `device_placement`

Occurrences: 1

Context: ... = model_inputs.to(self.dtype)          with self.device_placement():             inference_context = self.get_infer...

[View in documentation](mask_generation.py_docs.md)

### `filter_masks`

Occurrences: 2

Context: ...o binary masks.                 - image_processor.filter_masks (on each minibatch loop): uses both `pred_iou_thr...

[View in documentation](mask_generation.py_docs.md)

### `forward_params`

Occurrences: 8

Context: ...args = {}         postprocess_kwargs = {}         forward_params = {}         # preprocess args         if "points...

[View in documentation](mask_generation.py_docs.md)

### `generate_crop_boxes`

Occurrences: 1

Context: ...opped_images, input_labels = self.image_processor.generate_crop_boxes(             image, target_size, crops_n_layers, ...

[View in documentation](mask_generation.py_docs.md)

### `get_image_embeddings`

Occurrences: 2

Context: ...ted only once.             Calls both `self.model.get_image_embeddings` and makes sure that the gradients are not comput...

[View in documentation](mask_generation.py_docs.md)

### `get_inference_context`

Occurrences: 1

Context: ...placement():             inference_context = self.get_inference_context()             with inference_context():          ...

[View in documentation](mask_generation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...KING:     from PIL import Image  logger = logging.get_logger(__name__)   @add_end_docstrings(     build_pipeli...

[View in documentation](mask_generation.py_docs.md)

### `grid_points`

Occurrences: 3

Context: ...processor.size.get("height"))         crop_boxes, grid_points, cropped_images, input_labels = self.image_proces...

[View in documentation](mask_generation.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_image_processor=True),     r"""         points_per_batch (*option...

[View in documentation](mask_generation.py_docs.md)

### `i_layer`

Occurrences: 1

Context: ...           layers to run, where each layer has 2**i_layer number of image crops.             crop_overlap_r...

[View in documentation](mask_generation.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...  ...     "https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png", points_per_batch=128     ....

[View in documentation](mask_generation.py_docs.md)

### `image_embeddings`

Occurrences: 4

Context: ...sinstance(embeddings, tuple):                     image_embeddings, intermediate_embeddings = embeddings            ...

[View in documentation](mask_generation.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...nction. The image is also preprocessed using the `image_processor`. This function `yields` a minibatch of          ...

[View in documentation](mask_generation.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport TYPE_CHECKING, Any, Union, overload  from ..image_utils import load_image from ..utils import (     add_e...

[View in documentation](mask_generation.py_docs.md)

### `inference_context`

Occurrences: 2

Context: ...        with self.device_placement():             inference_context = self.get_inference_context()             with i...

[View in documentation](mask_generation.py_docs.md)

### `input_boxes`

Occurrences: 4

Context: ...         "input_labels": labels,                 "input_boxes": crop_boxes,                 "is_last": is_last,...

[View in documentation](mask_generation.py_docs.md)

### `input_labels`

Occurrences: 3

Context: ...         crop_boxes, grid_points, cropped_images, input_labels = self.image_processor.generate_crop_boxes(      ...

[View in documentation](mask_generation.py_docs.md)

### `input_points`

Occurrences: 1

Context: ...ts_per_batch             yield {                 "input_points": batched_points,                 "input_labels":...

[View in documentation](mask_generation.py_docs.md)

### `intermediate_embeddings`

Occurrences: 3

Context: ...gs, tuple):                     image_embeddings, intermediate_embeddings = embeddings                     model_inputs["in...

[View in documentation](mask_generation.py_docs.md)

### `iou_scores`

Occurrences: 9

Context: ...es,             binarize=False,         )         iou_scores = model_outputs["iou_scores"]         masks, iou_...

[View in documentation](mask_generation.py_docs.md)

### `is_last`

Occurrences: 7

Context: ...t_labels[:, i : i + points_per_batch]             is_last = i == n_points - points_per_batch             yi...

[View in documentation](mask_generation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     logging,     requires_backends, ) from .base...

[View in documentation](mask_generation.py_docs.md)

### `load_image`

Occurrences: 2

Context: ..., Any, Union, overload  from ..image_utils import load_image from ..utils import (     add_end_docstrings,    ...

[View in documentation](mask_generation.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...     target_size = self.image_processor.size.get("longest_edge", self.image_processor.size.get("height"))       ...

[View in documentation](mask_generation.py_docs.md)

### `low_resolution_masks`

Occurrences: 4

Context: ... to avoid CPU GPU copies of ALL the masks         low_resolution_masks = model_outputs["pred_masks"]         postprocess...

[View in documentation](mask_generation.py_docs.md)

### `mask_threshold`

Occurrences: 10

Context: ..."] = kwargs["stability_score_offset"]         if "mask_threshold" in kwargs:             forward_params["mask_thre...

[View in documentation](mask_generation.py_docs.md)

### `max_hole_area`

Occurrences: 7

Context: ..."] = kwargs["stability_score_thresh"]         if "max_hole_area" in kwargs:             forward_params["max_hole_...

[View in documentation](mask_generation.py_docs.md)

### `max_sprinkle_area`

Occurrences: 8

Context: ...hole_area"] = kwargs["max_hole_area"]         if "max_sprinkle_area" in kwargs:             forward_params["max_sprin...

[View in documentation](mask_generation.py_docs.md)

### `model_inputs`

Occurrences: 15

Context: ... crop_n_points_downscale_factor         )         model_inputs = self.image_processor(images=cropped_images, ret...

[View in documentation](mask_generation.py_docs.md)

### `model_output`

Occurrences: 4

Context: ...all_masks = []         all_boxes = []         for model_output in model_outputs:             all_scores.append(m...

[View in documentation](mask_generation.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...uts.pop("reshaped_input_sizes").tolist()          model_outputs = self.model(**model_inputs)          # post proc...

[View in documentation](mask_generation.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_MASK_GENERATION_MAPPING_NAMES  i...

[View in documentation](mask_generation.py_docs.md)

### `n_points`

Occurrences: 4

Context: ...s["image_embeddings"] = image_embeddings          n_points = grid_points.shape[1]         points_per_batch =...

[View in documentation](mask_generation.py_docs.md)

### `num_workers`

Occurrences: 4

Context: ...d by the label and the mask.          """         num_workers = kwargs.pop("num_workers", None)         batch_s...

[View in documentation](mask_generation.py_docs.md)

### `original_sizes`

Occurrences: 5

Context: ...    is_last = model_inputs.pop("is_last")         original_sizes = model_inputs.pop("original_sizes").tolist()    ...

[View in documentation](mask_generation.py_docs.md)

### `output_bboxes_mask`

Occurrences: 6

Context: ...ster but use more GPU             memory.         output_bboxes_mask (`bool`, *optional*, default to `False`):        ...

[View in documentation](mask_generation.py_docs.md)

### `output_masks`

Occurrences: 2

Context: ...         all_boxes = torch.cat(all_boxes)         output_masks, iou_scores, rle_mask, bounding_boxes = self.imag...

[View in documentation](mask_generation.py_docs.md)

### `output_rle_mask`

Occurrences: 5

Context: ...thresh"] = kwargs["crops_nms_thresh"]         if "output_rle_mask" in kwargs:             postprocess_kwargs["outpu...

[View in documentation](mask_generation.py_docs.md)

### `output_rle_masks`

Occurrences: 1

Context: ...t to output the bounding box predictions.         output_rle_masks (`bool`, *optional*, default to `False`):        ...

[View in documentation](mask_generation.py_docs.md)

### `pipeline`

Occurrences: 8

Context: ...ion for images using `SamForMaskGeneration`. This pipeline predicts binary masks for an     image, given an ...

[View in documentation](mask_generation.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This segmentation pipeline can currently be...

[View in documentation](mask_generation.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...self.model.get_image_embeddings(model_inputs.pop("pixel_values"))                  # Handle both SAM (single ten...

[View in documentation](mask_generation.py_docs.md)

### `points_per_batch`

Occurrences: 18

Context: ..._args(has_image_processor=True),     r"""         points_per_batch (*optional*, int, default to 64):             Set...

[View in documentation](mask_generation.py_docs.md)

### `points_per_crop`

Occurrences: 5

Context: ..._batch"] = kwargs["points_per_batch"]         if "points_per_crop" in kwargs:             preprocess_kwargs["points...

[View in documentation](mask_generation.py_docs.md)

### `post_process_for_mask_generation`

Occurrences: 1

Context: ..., rle_mask, bounding_boxes = self.image_processor.post_process_for_mask_generation(             all_masks, all_scores, all_boxes, cr...

[View in documentation](mask_generation.py_docs.md)

### `post_process_masks`

Occurrences: 2

Context: ...      low_resolution_masks = self.image_processor.post_process_masks(                 low_resolution_masks,           ...

[View in documentation](mask_generation.py_docs.md)

### `postprocess`

Occurrences: 3

Context: ...s and models are on the same device.          3. `postprocess`: The most important part of the automatic mask g...

[View in documentation](mask_generation.py_docs.md)

### `postprocess_kwargs`

Occurrences: 10

Context: ...**kwargs):         preprocess_kwargs = {}         postprocess_kwargs = {}         forward_params = {}         # prepro...

[View in documentation](mask_generation.py_docs.md)

### `postprocess_masks`

Occurrences: 1

Context: ...   are induced:                 - image_processor.postprocess_masks (run on each minibatch loop): takes in the raw ou...

[View in documentation](mask_generation.py_docs.md)

### `postprocess_masks_for_amg`

Occurrences: 1

Context: ...move bad masks.                 - image_processor.postprocess_masks_for_amg applies the NSM on the mask to only keep relevant...

[View in documentation](mask_generation.py_docs.md)

### `pred_iou_thresh`

Occurrences: 7

Context: ...filter_masks (on each minibatch loop): uses both `pred_iou_thresh` and                   `stability_scores`. Also  ...

[View in documentation](mask_generation.py_docs.md)

### `pred_masks`

Occurrences: 1

Context: ...sks         low_resolution_masks = model_outputs["pred_masks"]         postprocess_kwargs = {}         if max_...

[View in documentation](mask_generation.py_docs.md)

### `preprocess`

Occurrences: 4

Context: ....      The pipeline works in 3 steps:         1. `preprocess`: A grid of 1024 points evenly separated is gener...

[View in documentation](mask_generation.py_docs.md)

### `preprocess_kwargs`

Occurrences: 8

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}         postprocess_kwargs = {}         forw...

[View in documentation](mask_generation.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...strings,     is_torch_available,     logging,     requires_backends, ) from .base import ChunkPipeline, build_pipelin...

[View in documentation](mask_generation.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 6

Context: ...del_inputs.pop("original_sizes").tolist()         reshaped_input_sizes = model_inputs.pop("reshaped_input_sizes").tolist...

[View in documentation](mask_generation.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...uts = self.image_processor(images=cropped_images, return_tensors="pt")         model_inputs = model_inputs.to(self...

[View in documentation](mask_generation.py_docs.md)

### `rle_mask`

Occurrences: 3

Context: ....cat(all_boxes)         output_masks, iou_scores, rle_mask, bounding_boxes = self.image_processor.post_proce...

[View in documentation](mask_generation.py_docs.md)

### `stability_score_offset`

Occurrences: 6

Context: ..._thresh"] = kwargs["pred_iou_thresh"]         if "stability_score_offset" in kwargs:             forward_params["stability...

[View in documentation](mask_generation.py_docs.md)

### `stability_score_thresh`

Occurrences: 6

Context: ...hreshold"] = kwargs["mask_threshold"]         if "stability_score_thresh" in kwargs:             forward_params["stability...

[View in documentation](mask_generation.py_docs.md)

### `stability_scores`

Occurrences: 1

Context: ...ses both `pred_iou_thresh` and                   `stability_scores`. Also                 applies a variety of filte...

[View in documentation](mask_generation.py_docs.md)

### `target_size`

Occurrences: 2

Context: ...mage = load_image(image, timeout=timeout)         target_size = self.image_processor.size.get("longest_edge", s...

[View in documentation](mask_generation.py_docs.md)

### `torch`

Occurrences: 4

Context: ...e_init_args   if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](mask_generation.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...t ones.      Example:      ```python     >>> from transformers import pipeline      >>> generator = pipeline(mod...

[View in documentation](mask_generation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections import defaultdict from typing import TYPE_CHECKING, Any, Union, overload  from ...

[View in documentation](mask_generation.py_docs.md)

