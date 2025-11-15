# Keywords: processing_florence2.py

**File**: `src/transformers/models/florence2/processing_florence2.py`
**Keywords extracted**: 167

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...e2Processor`] offers all the functionalities of [`AutoImageProcessor`] and [`BartTokenizerFast`]. See the     [`~Flore...

[View in documentation](processing_florence2.py_docs.md)

### `BartTokenizer`

Occurrences: 1

Context: ...or is a required input.         tokenizer (`Union[BartTokenizer, BartTokenizerFast]`, *optional*):             Th...

[View in documentation](processing_florence2.py_docs.md)

### `BartTokenizerFast`

Occurrences: 6

Context: ...e functionalities of [`AutoImageProcessor`] and [`BartTokenizerFast`]. See the     [`~Florence2Processor.__call__`] a...

[View in documentation](processing_florence2.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_florence2.py_docs.md)

### `Florence2PostProcessor`

Occurrences: 3

Context: ...0):             Task-specific parsing rules for [`Florence2PostProcessor`], e.g. regex patterns,             thresholds, o...

[View in documentation](processing_florence2.py_docs.md)

### `Florence2Processor`

Occurrences: 5

Context: ..."return_mm_token_type_ids": False},     }   class Florence2Processor(ProcessorMixin):     r"""     Constructs a Floren...

[View in documentation](processing_florence2.py_docs.md)

### `Florence2ProcessorKwargs`

Occurrences: 3

Context: ...ch  logger = logging.get_logger(__name__)   class Florence2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_florence2.py_docs.md)

### `FuyuForConditionalGeneration`

Occurrences: 1

Context: ...        """         Post-processes the output of `FuyuForConditionalGeneration` to only return the text output.          Args:  ...

[View in documentation](processing_florence2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Microsoft and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](processing_florence2.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import MultiModalData, P...

[View in documentation](processing_florence2.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_florence2.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_florence2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_florence2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...wards all its arguments to BartTokenizerFast's [`~PreTrainedTokenizer.batch_decode`]. Please         refer to the docst...

[View in documentation](processing_florence2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_florence2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_florence2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_florence2.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_florence2.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_available, logging ...

[View in documentation](processing_florence2.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...ompt != task_token:                         raise ValueError(f"Task token {task_token} should be the only cont...

[View in documentation](processing_florence2.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...okenizerFast`]. See the     [`~Florence2Processor.__call__`] and [`~Florence2Processor.decode`] for more inf...

[View in documentation](processing_florence2.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...   thresholds, or banned tokens.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_florence2.py_docs.md)

### `_construct_prompts`

Occurrences: 2

Context: ...__(image_processor, tokenizer, **kwargs)      def _construct_prompts(self, text: Union[str, list[str]]) -> list[str]: ...

[View in documentation](processing_florence2.py_docs.md)

### `_find_matched_token_indices`

Occurrences: 1

Context: ...name": phrase})         return instances      def _find_matched_token_indices(self, cur_span: tuple[int, int], token_spans: lis...

[View in documentation](processing_florence2.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...ut_names + image_processor_input_names))      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_florence2.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...prompts         output_kwargs["text_kwargs"].pop("add_special_tokens", None)         return_tensors = output_kwargs["t...

[View in documentation](processing_florence2.py_docs.md)

### `all_special_tokens`

Occurrences: 3

Context: ...ned_grounding_tokens", [])         )         self.all_special_tokens = set(self.tokenizer.all_special_tokens)         ...

[View in documentation](processing_florence2.py_docs.md)

### `allow_empty_phrase`

Occurrences: 10

Context: ...str,         image_size: tuple[int, int],         allow_empty_phrase: bool = False,     ) -> list[dict[str, Any]]:    ...

[View in documentation](processing_florence2.py_docs.md)

### `area_threshold`

Occurrences: 5

Context: ...tern: Optional[str], image_size: tuple[int, int], area_threshold: float = 0.0     ) -> list[dict[str, Any]]:      ...

[View in documentation](processing_florence2.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_florence2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_florence2.py_docs.md)

### `banned_grounding_tokens`

Occurrences: 3

Context: ...elf.parse_task_config = config or {}         self.banned_grounding_tokens = set(             self.parse_task_config.get("ph...

[View in documentation](processing_florence2.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...ext_inputs}, tensor_type=return_tensors)      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_florence2.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... The output is expected to be a tensor of shape `(batch_size, sequence_length)`                 containing the...

[View in documentation](processing_florence2.py_docs.md)

### `bbox_bins`

Occurrences: 4

Context: ...xes_matches:                 continue             bbox_bins = [[int(m.group(j)) for j in range(1, 5)] for m i...

[View in documentation](processing_florence2.py_docs.md)

### `bboxes_labels`

Occurrences: 4

Context: ...or_polygons":             bboxes = []             bboxes_labels = []             polygons = []             polygo...

[View in documentation](processing_florence2.py_docs.md)

### `bins_h`

Occurrences: 7

Context: ...ocations as integers.         """         bins_w, bins_h = self.quantize_bins         size_w, size_h = siz...

[View in documentation](processing_florence2.py_docs.md)

### `bins_w`

Occurrences: 7

Context: ...ntized locations as integers.         """         bins_w, bins_h = self.quantize_bins         size_w, size...

[View in documentation](processing_florence2.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...image_tokens                     + self.tokenizer.bos_token                     + sample                     ...

[View in documentation](processing_florence2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...e = sequence[1:] if sequence[0] == self.tokenizer.bos_token_id else sequence  # Skip BOS if present             ...

[View in documentation](processing_florence2.py_docs.md)

### `box_pattern`

Occurrences: 6

Context: ...</od>|<box>|</box>|<bbox>|</bbox>|<loc_)"         box_pattern = r"<loc_(\d+)><loc_(\d+)><loc_(\d+)><loc_(\d+)>"...

[View in documentation](processing_florence2.py_docs.md)

### `boxes_matches`

Occurrences: 6

Context: ...ding_tokens:                 continue             boxes_matches = list(re.finditer(box_pattern, phrase_text))    ...

[View in documentation](processing_florence2.py_docs.md)

### `cat_name`

Occurrences: 10

Context: ...] for inst in parsed]             labels = [inst["cat_name"] for inst in parsed]             final_answer = ...

[View in documentation](processing_florence2.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...     """         filtered_tokens = self.tokenizer.convert_ids_to_tokens(token_ids, skip_special_tokens=False)         tex...

[View in documentation](processing_florence2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...  else:                 sub_text = self.tokenizer.convert_tokens_to_string([token])             span = (len(text), len(text)...

[View in documentation](processing_florence2.py_docs.md)

### `cur_span`

Occurrences: 3

Context: ...tances      def _find_matched_token_indices(self, cur_span: tuple[int, int], token_spans: list[tuple[int, in...

[View in documentation](processing_florence2.py_docs.md)

### `decode`

Occurrences: 7

Context: ...ce2Processor.__call__`] and [`~Florence2Processor.decode`] for more information.      Args:         image_...

[View in documentation](processing_florence2.py_docs.md)

### `decode_with_spans`

Occurrences: 2

Context: ... be 2 or 4, got {locations.shape[-1]}.")      def decode_with_spans(self, token_ids: list[int]) -> tuple[str, list[tu...

[View in documentation](processing_florence2.py_docs.md)

### `dequantize`

Occurrences: 6

Context: ... be 2 or 4, got {locations.shape[-1]}.")      def dequantize(self, locations: "torch.Tensor", size: tuple[int,...

[View in documentation](processing_florence2.py_docs.md)

### `description_with_bboxes`

Occurrences: 5

Context: ...ILED_CAPTION>": "pure_text",             "<OD>": "description_with_bboxes",             "<DENSE_REGION_CAPTION>": "descript...

[View in documentation](processing_florence2.py_docs.md)

### `description_with_bboxes_or_polygons`

Occurrences: 4

Context: ...ons",             "<OPEN_VOCABULARY_DETECTION>": "description_with_bboxes_or_polygons",             "<REGION_TO_CATEGORY>": "pure_text"...

[View in documentation](processing_florence2.py_docs.md)

### `description_with_polygons`

Occurrences: 3

Context: ...labels": labels}         elif post_proc_type in ["description_with_polygons", "polygons"]:             polygons = [inst["poly...

[View in documentation](processing_florence2.py_docs.md)

### `dq_x`

Occurrences: 2

Context: ...    x, y = locations.split(1, dim=-1)             dq_x = (x + 0.5) * per_bin_w             dq_y = (y + 0...

[View in documentation](processing_florence2.py_docs.md)

### `dq_xmax`

Occurrences: 2

Context: ...   dq_ymin = (ymin + 0.5) * per_bin_h             dq_xmax = (xmax + 0.5) * per_bin_w             dq_ymax = ...

[View in documentation](processing_florence2.py_docs.md)

### `dq_xmin`

Occurrences: 2

Context: ...ax, ymax = locations.split(1, dim=-1)             dq_xmin = (xmin + 0.5) * per_bin_w             dq_ymin = ...

[View in documentation](processing_florence2.py_docs.md)

### `dq_y`

Occurrences: 2

Context: ...         dq_x = (x + 0.5) * per_bin_w             dq_y = (y + 0.5) * per_bin_h             return torch....

[View in documentation](processing_florence2.py_docs.md)

### `dq_ymax`

Occurrences: 2

Context: ...   dq_xmax = (xmax + 0.5) * per_bin_w             dq_ymax = (ymax + 0.5) * per_bin_h             return tor...

[View in documentation](processing_florence2.py_docs.md)

### `dq_ymin`

Occurrences: 2

Context: ...   dq_xmin = (xmin + 0.5) * per_bin_w             dq_ymin = (ymin + 0.5) * per_bin_h             dq_xmax = ...

[View in documentation](processing_florence2.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...    + sample                     + self.tokenizer.eos_token                 )                 expanded_image_...

[View in documentation](processing_florence2.py_docs.md)

### `expanded_image_prompts`

Occurrences: 3

Context: ...ith the expanded image token sequence             expanded_image_prompts = []             for sample in prompt_strings:   ...

[View in documentation](processing_florence2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_florence2.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ... (start, end) for each token.         """         filtered_tokens = self.tokenizer.convert_ids_to_tokens(token_ids,...

[View in documentation](processing_florence2.py_docs.md)

### `final_answer`

Occurrences: 8

Context: ...    if post_proc_type == "pure_text":             final_answer = parsed.replace("<s>", "").replace("</s>", "").s...

[View in documentation](processing_florence2.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...a)      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=False, **kwargs):         ""...

[View in documentation](processing_florence2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class Florence2ProcessorKwargs(Proces...

[View in documentation](processing_florence2.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ..._kwargs,             **kwargs,         )          image_inputs = {}         if images is not None:             i...

[View in documentation](processing_florence2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor (`AutoImageProcessor`, *optional*):             T...

[View in documentation](processing_florence2.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_florence2.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...          self.num_image_tokens = image_processor.image_seq_length         self.num_additional_image_tokens = num_ad...

[View in documentation](processing_florence2.py_docs.md)

### `image_size`

Occurrences: 36

Context: ...ration(self, text=None, sequence=None, task=None, image_size=None) -> dict[str, Any]:         """         Post...

[View in documentation](processing_florence2.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...names))      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_florence2.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...ocessor_config, tokenizer=tokenizer)         self.image_token = tokenizer.image_token         self.image_token_...

[View in documentation](processing_florence2.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ....image_token = tokenizer.image_token         self.image_token_id = tokenizer.image_token_id          super().__ini...

[View in documentation](processing_florence2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_florence2.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])          if text is None:             logger.w...

[View in documentation](processing_florence2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_i...

[View in documentation](processing_florence2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_florence2.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...     if task_token in prompt:                     input_text = prompt.replace(task_token, "").strip()         ...

[View in documentation](processing_florence2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_florence2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](processing_florence2.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_florence2.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_florence2.py_docs.md)

### `num_additional_image_tokens`

Occurrences: 4

Context: ...       The tokenizer is a required input.         num_additional_image_tokens (`int`, *optional*, defaults to 0):             N...

[View in documentation](processing_florence2.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ....image_seq_length] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)              vision_data...

[View in documentation](processing_florence2.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ... in the region {input}?",         }          self.num_image_tokens = image_processor.image_seq_length         self.n...

[View in documentation](processing_florence2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_florence2.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...fy at least one of `images` or `text`.")          output_kwargs = self._merge_kwargs(             Florence2Proces...

[View in documentation](processing_florence2.py_docs.md)

### `parse_description_with_bboxes_from_text_and_spans`

Occurrences: 4

Context: ... cur_span[0] or span[0] >= cur_span[1])]      def parse_description_with_bboxes_from_text_and_spans(         self,         text: str,         image_s...

[View in documentation](processing_florence2.py_docs.md)

### `parse_description_with_polygons_from_text_and_spans`

Occurrences: 4

Context: ...pend(instance)          return instances      def parse_description_with_polygons_from_text_and_spans(         self,         text: str,         image_s...

[View in documentation](processing_florence2.py_docs.md)

### `parse_ocr_from_text_and_spans`

Occurrences: 2

Context: ....append(span)         return text, spans      def parse_ocr_from_text_and_spans(         self, text: str, pattern: Optional[str],...

[View in documentation](processing_florence2.py_docs.md)

### `parse_phrase_grounding_from_text_and_spans`

Occurrences: 2

Context: ...ntent.strip()})         return instances      def parse_phrase_grounding_from_text_and_spans(         self, text: str, image_size: tuple[int, ...

[View in documentation](processing_florence2.py_docs.md)

### `parse_task_config`

Occurrences: 5

Context: ...:         self.tokenizer = tokenizer         self.parse_task_config = config or {}         self.banned_grounding_toke...

[View in documentation](processing_florence2.py_docs.md)

### `parse_tasks`

Occurrences: 10

Context: ...e,             image_size=image_size,             parse_tasks=[post_proc_type],         )[post_proc_type]      ...

[View in documentation](processing_florence2.py_docs.md)

### `parsed_dict`

Occurrences: 10

Context: ...xt, _ = self.decode_with_spans(sequence)          parsed_dict = {"text": text}          tasks_to_parse = parse_...

[View in documentation](processing_florence2.py_docs.md)

### `per_bin_h`

Occurrences: 8

Context: ... size         per_bin_w = size_w / bins_w         per_bin_h = size_h / bins_h          if locations.shape[-1]...

[View in documentation](processing_florence2.py_docs.md)

### `per_bin_w`

Occurrences: 8

Context: ...antize_bins         size_w, size_h = size         per_bin_w = size_w / bins_w         per_bin_h = size_h / bi...

[View in documentation](processing_florence2.py_docs.md)

### `phrase_grounding`

Occurrences: 5

Context: ...s",             "<CAPTION_TO_PHRASE_GROUNDING>": "phrase_grounding",             "<REFERRING_EXPRESSION_SEGMENTATION...

[View in documentation](processing_florence2.py_docs.md)

### `phrase_pattern`

Occurrences: 4

Context: ....replace("</s>", "").replace("<pad>", "")         phrase_pattern = r"([^<]+(?:<loc_\d+>){4,})"         phrases = r...

[View in documentation](processing_florence2.py_docs.md)

### `phrase_text`

Occurrences: 18

Context: ...><loc_(\d+)>"          instances = []         for phrase_text in phrases:             phrase_text = phrase_text...

[View in documentation](processing_florence2.py_docs.md)

### `phrase_text_strip`

Occurrences: 3

Context: ...]         for phrase_text in phrases:             phrase_text_strip = re.sub(r"^<loc_\d+>", "", phrase_text, count=1)...

[View in documentation](processing_florence2.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_florence2.py_docs.md)

### `poly_bins`

Occurrences: 9

Context: ...oly_str = poly_match.group(1)                     poly_bins = [int(m.group(1)) for m in re.finditer(r"<loc_(\...

[View in documentation](processing_florence2.py_docs.md)

### `poly_coords`

Occurrences: 2

Context: ...   poly_bins = poly_bins[:-1]                     poly_coords = (                         self.dequantize(torch...

[View in documentation](processing_florence2.py_docs.md)

### `poly_inst`

Occurrences: 2

Context: ...  poly_instances = [phrase_text]              for poly_inst in poly_instances:                 poly_matches =...

[View in documentation](processing_florence2.py_docs.md)

### `poly_instance_pattern`

Occurrences: 2

Context: ...box>|</box>|<bbox>|</bbox>|<loc_|<poly>)"         poly_instance_pattern = rf"{re.escape(polygon_start_token)}(.*?){re.esc...

[View in documentation](processing_florence2.py_docs.md)

### `poly_instances`

Occurrences: 3

Context: ...polygon_end_token in phrase_text:                 poly_instances = [m.group(1) for m in re.finditer(poly_instance_...

[View in documentation](processing_florence2.py_docs.md)

### `poly_match`

Occurrences: 2

Context: ...                polygons = []                 for poly_match in poly_matches:                     poly_str = p...

[View in documentation](processing_florence2.py_docs.md)

### `poly_matches`

Occurrences: 3

Context: ... for poly_inst in poly_instances:                 poly_matches = list(re.finditer(box_pattern, poly_inst))      ...

[View in documentation](processing_florence2.py_docs.md)

### `poly_str`

Occurrences: 2

Context: ...r poly_match in poly_matches:                     poly_str = poly_match.group(1)                     poly_bi...

[View in documentation](processing_florence2.py_docs.md)

### `polygon_end_token`

Occurrences: 6

Context: ...     polygon_start_token: str = "<poly>",         polygon_end_token: str = "</poly>",         with_box_at_start: bool...

[View in documentation](processing_florence2.py_docs.md)

### `polygon_sep_token`

Occurrences: 5

Context: ...        allow_empty_phrase: bool = False,         polygon_sep_token: str = "<sep>",         polygon_start_token: str ...

[View in documentation](processing_florence2.py_docs.md)

### `polygon_start_token`

Occurrences: 6

Context: ...        polygon_sep_token: str = "<sep>",         polygon_start_token: str = "<poly>",         polygon_end_token: str =...

[View in documentation](processing_florence2.py_docs.md)

### `polygons_labels`

Occurrences: 4

Context: ...labels = []             polygons = []             polygons_labels = []             for inst in parsed:             ...

[View in documentation](processing_florence2.py_docs.md)

### `post_proc_type`

Occurrences: 10

Context: ... must be provided for post-processing.")          post_proc_type = self.tasks_answer_post_processing_type.get(task...

[View in documentation](processing_florence2.py_docs.md)

### `post_process_generation`

Occurrences: 1

Context: ...al_tokens=skip_special_tokens, **kwargs)      def post_process_generation(self, text=None, sequence=None, task=None, image_...

[View in documentation](processing_florence2.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...    return MultiModalData(**vision_data)      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=Fals...

[View in documentation](processing_florence2.py_docs.md)

### `post_processor`

Occurrences: 2

Context: ...essor_config = post_processor_config         self.post_processor = Florence2PostProcessor(config=post_processor_co...

[View in documentation](processing_florence2.py_docs.md)

### `post_processor_config`

Occurrences: 5

Context: ...tokens appended, no need to set this arg.         post_processor_config (`dict`,  *optional*, defaults to 0):            ...

[View in documentation](processing_florence2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_florence2.py_docs.md)

### `prompt_strings`

Occurrences: 5

Context: ...t match number of texts ({len(text)}).")          prompt_strings = self._construct_prompts(text)          # Add im...

[View in documentation](processing_florence2.py_docs.md)

### `pure_text`

Occurrences: 11

Context: ...er_post_processing_type = {             "<OCR>": "pure_text",             "<OCR_WITH_REGION>": "ocr",        ...

[View in documentation](processing_florence2.py_docs.md)

### `q_xmax`

Occurrences: 2

Context: ...r_bin_h).floor().clamp(0, bins_h - 1)             q_xmax = (xmax / per_bin_w).floor().clamp(0, bins_w - 1)...

[View in documentation](processing_florence2.py_docs.md)

### `q_xmin`

Occurrences: 2

Context: ...ax, ymax = locations.split(1, dim=-1)             q_xmin = (xmin / per_bin_w).floor().clamp(0, bins_w - 1)...

[View in documentation](processing_florence2.py_docs.md)

### `q_ymax`

Occurrences: 2

Context: ...r_bin_w).floor().clamp(0, bins_w - 1)             q_ymax = (ymax / per_bin_h).floor().clamp(0, bins_h - 1)...

[View in documentation](processing_florence2.py_docs.md)

### `q_ymin`

Occurrences: 2

Context: ...r_bin_w).floor().clamp(0, bins_w - 1)             q_ymin = (ymin / per_bin_h).floor().clamp(0, bins_h - 1)...

[View in documentation](processing_florence2.py_docs.md)

### `quad_bins`

Occurrences: 2

Context: ...   for content, *quad_str in matches:             quad_bins = [int(i) for i in quad_str]             quad_box...

[View in documentation](processing_florence2.py_docs.md)

### `quad_box`

Occurrences: 7

Context: ...oc_type == "ocr":             quad_boxes = [inst["quad_box"] for inst in parsed]             labels = [inst[...

[View in documentation](processing_florence2.py_docs.md)

### `quad_boxes`

Occurrences: 3

Context: ...        elif post_proc_type == "ocr":             quad_boxes = [inst["quad_box"] for inst in parsed]          ...

[View in documentation](processing_florence2.py_docs.md)

### `quad_str`

Occurrences: 2

Context: ...width, height = image_size          for content, *quad_str in matches:             quad_bins = [int(i) for i...

[View in documentation](processing_florence2.py_docs.md)

### `quantize`

Occurrences: 1

Context: ...       self.quantize_bins = (1000, 1000)      def quantize(self, locations: "torch.Tensor", size: tuple[int,...

[View in documentation](processing_florence2.py_docs.md)

### `quantize_bins`

Occurrences: 3

Context: ...t(self.tokenizer.all_special_tokens)         self.quantize_bins = (1000, 1000)      def quantize(self, locations:...

[View in documentation](processing_florence2.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_florence2.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...ts = {         "text_kwargs": {"padding": False, "return_mm_token_type_ids": False},     }   class Florence2Processor(Proces...

[View in documentation](processing_florence2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_florence2.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 containing the token ids of the...

[View in documentation](processing_florence2.py_docs.md)

### `size_h`

Occurrences: 4

Context: ...ns_w, bins_h = self.quantize_bins         size_w, size_h = size         per_bin_w = size_w / bins_w       ...

[View in documentation](processing_florence2.py_docs.md)

### `size_w`

Occurrences: 4

Context: ...      bins_w, bins_h = self.quantize_bins         size_w, size_h = size         per_bin_w = size_w / bins_...

[View in documentation](processing_florence2.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...ocess_image_text_to_text(self, generated_outputs, skip_special_tokens=False, **kwargs):         """         Post-proces...

[View in documentation](processing_florence2.py_docs.md)

### `sub_text`

Occurrences: 4

Context: ...token in self.all_special_tokens:                 sub_text = token             else:                 sub_tex...

[View in documentation](processing_florence2.py_docs.md)

### `task_prompt`

Occurrences: 4

Context: ... tasks without inputs             for task_token, task_prompt in self.task_prompts_without_inputs.items():     ...

[View in documentation](processing_florence2.py_docs.md)

### `task_prompts_with_input`

Occurrences: 2

Context: ...proposals in the image.",         }          self.task_prompts_with_input = {             "<CAPTION_TO_PHRASE_GROUNDING>": ...

[View in documentation](processing_florence2.py_docs.md)

### `task_prompts_without_inputs`

Occurrences: 2

Context: ...ION_PROPOSAL>": "bboxes",         }          self.task_prompts_without_inputs = {             "<OCR>": "What is the text in the...

[View in documentation](processing_florence2.py_docs.md)

### `task_token`

Occurrences: 7

Context: ... # Check for tasks without inputs             for task_token, task_prompt in self.task_prompts_without_inputs....

[View in documentation](processing_florence2.py_docs.md)

### `tasks_answer_post_processing_type`

Occurrences: 2

Context: ...ct] = None,         **kwargs,     ):         self.tasks_answer_post_processing_type = {             "<OCR>": "pure_text",            ...

[View in documentation](processing_florence2.py_docs.md)

### `tasks_to_parse`

Occurrences: 2

Context: ...e)          parsed_dict = {"text": text}          tasks_to_parse = parse_tasks or self.parse_task_config.keys()   ...

[View in documentation](processing_florence2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**image_inputs, **text_inputs}, tensor_type=return_tensors)      def batch_decode(self, *args...

[View in documentation](processing_florence2.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(             prompt_strings, **o...

[View in documentation](processing_florence2.py_docs.md)

### `text_kwargs`

Occurrences: 5

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {"padding": False, "return_mm_token_type_ids": ...

[View in documentation](processing_florence2.py_docs.md)

### `text_pattern`

Occurrences: 4

Context: ...hrases = re.findall(phrase_pattern, text)         text_pattern = r"^\s*(.*?)(?=<od>|</od>|<box>|</box>|<bbox>|</...

[View in documentation](processing_florence2.py_docs.md)

### `token_ids`

Occurrences: 3

Context: ...ns.shape[-1]}.")      def decode_with_spans(self, token_ids: list[int]) -> tuple[str, list[tuple[int, int]]]:...

[View in documentation](processing_florence2.py_docs.md)

### `token_spans`

Occurrences: 2

Context: ...ed_token_indices(self, cur_span: tuple[int, int], token_spans: list[tuple[int, int]]) -> list[int]:         ret...

[View in documentation](processing_florence2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_florence2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            Florence2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_florence2.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_florence2.py_docs.md)

### `torch`

Occurrences: 25

Context: ...le, logging   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Fl...

[View in documentation](processing_florence2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...d # limitations under the License. import re from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](processing_florence2.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_florence2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...s"])          if text is None:             logger.warning_once("You are using Florence-2 without a text prefix."...

[View in documentation](processing_florence2.py_docs.md)

### `with_box_at_start`

Occurrences: 3

Context: ...      polygon_end_token: str = "</poly>",         with_box_at_start: bool = False,     ) -> list[dict[str, Any]]:    ...

[View in documentation](processing_florence2.py_docs.md)

### `x_coords`

Occurrences: 3

Context: ...           if area_threshold > 0:                 x_coords = quad_box[0::2]                 y_coords = quad_...

[View in documentation](processing_florence2.py_docs.md)

### `y_coords`

Occurrences: 3

Context: ...        x_coords = quad_box[0::2]                 y_coords = quad_box[1::2]                 # Apply the Shoe...

[View in documentation](processing_florence2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_florence2.py_docs.md)

