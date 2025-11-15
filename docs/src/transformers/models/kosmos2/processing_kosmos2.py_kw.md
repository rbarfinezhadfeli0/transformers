# Keywords: processing_kosmos2.py

**File**: `src/transformers/models/kosmos2/processing_kosmos2.py`
**Keywords extracted**: 146

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...tKwargs, Unpack from ...tokenization_utils import AddedToken from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_kosmos2.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...AddedToken from ...tokenization_utils_base import BatchEncoding, TextInput   BboxInput = Union[     list[tuple[in...

[View in documentation](processing_kosmos2.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_kosmos2.py_docs.md)

### `BboxInput`

Occurrences: 2

Context: ...tion_utils_base import BatchEncoding, TextInput   BboxInput = Union[     list[tuple[int, int]],     list[tupl...

[View in documentation](processing_kosmos2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2023 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_kosmos2.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, Pro...

[View in documentation](processing_kosmos2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Un...

[View in documentation](processing_kosmos2.py_docs.md)

### `Kosmos2ImagesKwargs`

Occurrences: 2

Context: ... list[Union[Optional[int], "NestedList"]]   class Kosmos2ImagesKwargs(ImagesKwargs, total=False):     bboxes: Optional[...

[View in documentation](processing_kosmos2.py_docs.md)

### `Kosmos2Processor`

Occurrences: 6

Context: ... "num_image_tokens": 64,         },     }   class Kosmos2Processor(ProcessorMixin):     r"""     Constructs an KOSMO...

[View in documentation](processing_kosmos2.py_docs.md)

### `Kosmos2ProcessorKwargs`

Occurrences: 3

Context: ...gs, total=False):     add_eos_token: bool   class Kosmos2ProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_kosmos2.py_docs.md)

### `Kosmos2TextKwargs`

Occurrences: 2

Context: ...t     first_image_token_id: Optional[int]   class Kosmos2TextKwargs(TextKwargs, total=False):     add_eos_token: bool...

[View in documentation](processing_kosmos2.py_docs.md)

### `NestedList`

Occurrences: 3

Context: ...],     list[list[tuple[float, float, float]]], ]  NestedList = list[Union[Optional[int], "NestedList"]]   clas...

[View in documentation](processing_kosmos2.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...ort copy import math import re from typing import Optional, Union  from ...image_processing_utils import Bat...

[View in documentation](processing_kosmos2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...put from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_kosmos2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...sing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils im...

[View in documentation](processing_kosmos2.py_docs.md)

### `TextInput`

Occurrences: 9

Context: ... ...tokenization_utils_base import BatchEncoding, TextInput   BboxInput = Union[     list[tuple[int, int]],  ...

[View in documentation](processing_kosmos2.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...t ImagesKwargs, ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils import AddedTo...

[View in documentation](processing_kosmos2.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...mages is None and text is None:             raise ValueError("You have to specify either images or text.")    ...

[View in documentation](processing_kosmos2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...rFast`]. See the docstring of [`~Kosmos2Processor.__call__`] and [`~Kosmos2Processor.decode`]     for more i...

[View in documentation](processing_kosmos2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ns that represent patch indices.     """      def __init__(self, image_processor, tokenizer, num_patch_index...

[View in documentation](processing_kosmos2.py_docs.md)

### `_check_bboxes_for_single_text`

Occurrences: 3

Context: ...)             )          return encoding      def _check_bboxes_for_single_text(self, bboxes):         """         Check `bboxes`...

[View in documentation](processing_kosmos2.py_docs.md)

### `_cleanup_spaces`

Occurrences: 2

Context: ..., adjusted_end))     return adjusted_entity   def _cleanup_spaces(text, entities):     """Remove the spaces around ...

[View in documentation](processing_kosmos2.py_docs.md)

### `_convert_bbox_to_patch_index_tokens`

Occurrences: 2

Context: ...              patch_index_1, patch_index_2 = self._convert_bbox_to_patch_index_tokens(box)                 patch_index_strings.append(f...

[View in documentation](processing_kosmos2.py_docs.md)

### `_insert_patch_index_tokens`

Occurrences: 2

Context: ...hrase> phrase text </phrase>`         text = self._insert_patch_index_tokens(text, bboxes)         return text      def prepro...

[View in documentation](processing_kosmos2.py_docs.md)

### `_preprocess_single_example`

Occurrences: 2

Context: ...a single example."                     )      def _preprocess_single_example(self, text, image, bboxes, img_info_tokens):     ...

[View in documentation](processing_kosmos2.py_docs.md)

### `add_eos_token`

Occurrences: 8

Context: ...s Kosmos2TextKwargs(TextKwargs, total=False):     add_eos_token: bool   class Kosmos2ProcessorKwargs(ProcessingKw...

[View in documentation](processing_kosmos2.py_docs.md)

### `add_special_tokens`

Occurrences: 12

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_kosmos2.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...strip=False, normalized=False))         tokenizer.add_tokens(tokens_to_add)          super().__init__(image_pr...

[View in documentation](processing_kosmos2.py_docs.md)

### `adjust_entity_positions`

Occurrences: 2

Context: ...]))      return entities_with_patch_indices   def adjust_entity_positions(entity, text):     """Adjust the positions of the...

[View in documentation](processing_kosmos2.py_docs.md)

### `adjusted_end`

Occurrences: 2

Context: ...tart = len(re.sub("<.*?>", "", text[:start]))     adjusted_end = len(re.sub("<.*?>", "", text[:end]))     adjust...

[View in documentation](processing_kosmos2.py_docs.md)

### `adjusted_entity`

Occurrences: 4

Context: ...ed_end = len(re.sub("<.*?>", "", text[:end]))     adjusted_entity = (entity_name, (adjusted_start, adjusted_end))  ...

[View in documentation](processing_kosmos2.py_docs.md)

### `adjusted_start`

Occurrences: 2

Context: ...tag tokens, patch index tokens, etc.) removed     adjusted_start = len(re.sub("<.*?>", "", text[:start]))     adju...

[View in documentation](processing_kosmos2.py_docs.md)

### `all_input_ids`

Occurrences: 4

Context: ...      image_embeds_position_mask = []             all_input_ids = encoding["input_ids"]             # not batched...

[View in documentation](processing_kosmos2.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...t_ids = [all_input_ids]                 encoding["attention_mask"] = [encoding["attention_mask"]]             for ...

[View in documentation](processing_kosmos2.py_docs.md)

### `base_image_embeds_position_mask`

Occurrences: 2

Context: ...t_image_token_id + num_image_tokens))             base_image_embeds_position_mask = [0] + [1] * num_image_tokens + [0]             ...

[View in documentation](processing_kosmos2.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...n the output. Argument passed to the tokenizer's `batch_decode` method.             **kwargs:                 Ad...

[View in documentation](processing_kosmos2.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... The output is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_...

[View in documentation](processing_kosmos2.py_docs.md)

### `bboxes_in_coords`

Occurrences: 2

Context: ...y = adjust_entity_positions(entity, text)         bboxes_in_coords = [patch_index_to_coordinate(bbox[0], bbox[1], nu...

[View in documentation](processing_kosmos2.py_docs.md)

### `boi_token`

Occurrences: 4

Context: ...          self.eod_token = "</doc>"          self.boi_token = "<image>"         self.eoi_token = "</image>"  ...

[View in documentation](processing_kosmos2.py_docs.md)

### `boo_token`

Occurrences: 2

Context: ...       self.eop_token = "</phrase>"          self.boo_token = "<object>"         self.eoo_token = "</object>"...

[View in documentation](processing_kosmos2.py_docs.md)

### `bop_token`

Occurrences: 2

Context: ...         self.eol_token = "</line>"          self.bop_token = "<phrase>"         self.eop_token = "</phrase>"...

[View in documentation](processing_kosmos2.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...tr):                     text = f"{self.tokenizer.bos_token}{text}"                 elif isinstance(text, lis...

[View in documentation](processing_kosmos2.py_docs.md)

### `cell_size`

Occurrences: 21

Context: ...  # Compute the size of each cell in the grid     cell_size = 1.0 / num_patches_per_side      # Compute the x...

[View in documentation](processing_kosmos2.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ..._index_0005><patch_index_0911></object>."     >>> clean_text, entities = clean_text_and_extract_entities_with_...

[View in documentation](processing_kosmos2.py_docs.md)

### `clean_text_and_extract_entities_with_bboxes`

Occurrences: 4

Context: ...       if cleanup_and_extract:             return clean_text_and_extract_entities_with_bboxes(caption)         return caption      def post_pro...

[View in documentation](processing_kosmos2.py_docs.md)

### `cleanup_and_extract`

Occurrences: 3

Context: ...sult      def post_process_generation(self, text, cleanup_and_extract=True):         caption = text.split(self.eoi_toke...

[View in documentation](processing_kosmos2.py_docs.md)

### `coordinate_to_patch_index`

Occurrences: 2

Context: ...m_patch_index_tokens))             idx_1, idx_2 = coordinate_to_patch_index(bbox, num_patches_per_side)          token_1 = f"...

[View in documentation](processing_kosmos2.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](processing_kosmos2.py_docs.md)

### `curr_pos`

Occurrences: 5

Context: ...the found `<phrase> ... </phrase>` pairs.         curr_pos = 0         buffer = []         for matched, bbox...

[View in documentation](processing_kosmos2.py_docs.md)

### `decode_string`

Occurrences: 3

Context: ...23e97d3ee10b57e97013556e3fd0d207a9b/kosmos-2/demo/decode_string.py#L35C1-L75C38 # (with format modifications) def...

[View in documentation](processing_kosmos2.py_docs.md)

### `delimiter_of_multi_objects`

Occurrences: 4

Context: ..._token = "</object>"          self.dom_token = "</delimiter_of_multi_objects/>"          self.grd_token = "<grounding>"       ...

[View in documentation](processing_kosmos2.py_docs.md)

### `dom_token`

Occurrences: 2

Context: ...       self.eoo_token = "</object>"          self.dom_token = "</delimiter_of_multi_objects/>"          self....

[View in documentation](processing_kosmos2.py_docs.md)

### `entities_with_patch_indices`

Occurrences: 6

Context: ...t to store the valid patch_index combinations     entities_with_patch_indices = []      for match in matches:         # span of...

[View in documentation](processing_kosmos2.py_docs.md)

### `entity_bboxes`

Occurrences: 5

Context: ....split("</delimiter_of_multi_objects/>")          entity_bboxes = []         for pair in patch_index_pairs:      ...

[View in documentation](processing_kosmos2.py_docs.md)

### `entity_name`

Occurrences: 10

Context: ...e to the text with special fields removed."""     entity_name, (start, end) = entity     # computed the length ...

[View in documentation](processing_kosmos2.py_docs.md)

### `entity_name_leading_spaces`

Occurrences: 2

Context: ...y_name, (start, end), bboxes in entities:         entity_name_leading_spaces = len(entity_name) - len(entity_name.lstrip())   ...

[View in documentation](processing_kosmos2.py_docs.md)

### `entity_name_trailing_spaces`

Occurrences: 2

Context: ...(entity_name) - len(entity_name.lstrip())         entity_name_trailing_spaces = len(entity_name) - len(entity_name.rstrip())   ...

[View in documentation](processing_kosmos2.py_docs.md)

### `eoc_token`

Occurrences: 2

Context: ...        self.eoi_token = "</image>"          self.eoc_token = "</chunk>"         self.eol_token = "</line>"  ...

[View in documentation](processing_kosmos2.py_docs.md)

### `eod_token`

Occurrences: 2

Context: ...nizer.return_token_type_ids = False          self.eod_token = "</doc>"          self.boi_token = "<image>"   ...

[View in documentation](processing_kosmos2.py_docs.md)

### `eoi_token`

Occurrences: 4

Context: ...          self.boi_token = "<image>"         self.eoi_token = "</image>"          self.eoc_token = "</chunk>"...

[View in documentation](processing_kosmos2.py_docs.md)

### `eol_token`

Occurrences: 2

Context: ...         self.eoc_token = "</chunk>"         self.eol_token = "</line>"          self.bop_token = "<phrase>" ...

[View in documentation](processing_kosmos2.py_docs.md)

### `eoo_token`

Occurrences: 2

Context: ...         self.boo_token = "<object>"         self.eoo_token = "</object>"          self.dom_token = "</delimi...

[View in documentation](processing_kosmos2.py_docs.md)

### `eop_token`

Occurrences: 2

Context: ...         self.bop_token = "<phrase>"         self.eop_token = "</phrase>"          self.boo_token = "<object>...

[View in documentation](processing_kosmos2.py_docs.md)

### `extract_entities_with_patch_indices`

Occurrences: 3

Context: ...tring.py#L4-L33 # (with format modifications) def extract_entities_with_patch_indices(text):     """Extract entities contained in `text...

[View in documentation](processing_kosmos2.py_docs.md)

### `first_image_token_id`

Occurrences: 8

Context: ...t accept `Sequence`     num_image_tokens: int     first_image_token_id: Optional[int]   class Kosmos2TextKwargs(TextKwar...

[View in documentation](processing_kosmos2.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...on      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=True, **kwargs):         """...

[View in documentation](processing_kosmos2.py_docs.md)

### `generated_texts`

Occurrences: 2

Context: ...list[str]`: The decoded text.         """         generated_texts = self.batch_decode(generated_outputs, skip_speci...

[View in documentation](processing_kosmos2.py_docs.md)

### `grd_token`

Occurrences: 2

Context: ... = "</delimiter_of_multi_objects/>"          self.grd_token = "<grounding>"          self.tag_tokens = [     ...

[View in documentation](processing_kosmos2.py_docs.md)

### `https`

Occurrences: 3

Context: ...+ lr_x      return ul_idx, lr_idx   # copied from https://github.com/microsoft/unilm/blob/97e4923e97d3ee1...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 13

Context: ...eed one more `0` (for `<s>`) at the beginning of `image_embeds_position_mask`.             with_bos = add_special_tokens      ...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_encoding`

Occurrences: 2

Context: ...ure()          if images is not None:             image_encoding = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...rt re from typing import Optional, Union  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...de`]     for more information.      Args:         image_processor (`CLIPImageProcessor`):             An instance o...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_token_ids`

Occurrences: 2

Context: ...        # the places of image tokens.             image_token_ids = list(range(first_image_token_id, first_image_to...

[View in documentation](processing_kosmos2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_kosmos2.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...al=False):     text_kwargs: Kosmos2TextKwargs     images_kwargs: Kosmos2ImagesKwargs     _defaults = {         "t...

[View in documentation](processing_kosmos2.py_docs.md)

### `img_info_tokens`

Occurrences: 4

Context: ...process_single_example(self, text, image, bboxes, img_info_tokens):         text = text.strip()         if image is...

[View in documentation](processing_kosmos2.py_docs.md)

### `img_tokens`

Occurrences: 2

Context: ...e actual) `<image>` token and `</image>`.         img_tokens = [self.boi_token] * num_image_tokens         img...

[View in documentation](processing_kosmos2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          bboxes ...

[View in documentation](processing_kosmos2.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ..._tokens + [0]              # loop over `encoding["input_ids"]`             input_ids = []             image_e...

[View in documentation](processing_kosmos2.py_docs.md)

### `latent_query_num`

Occurrences: 2

Context: ...tion.                 This should be the same as `latent_query_num` in the instance of `Kosmos2Config` you are using...

[View in documentation](processing_kosmos2.py_docs.md)

### `leading_spaces`

Occurrences: 3

Context: ...ntities in it."""     new_text = text.strip()     leading_spaces = len(text) - len(text.lstrip())      new_entitie...

[View in documentation](processing_kosmos2.py_docs.md)

### `lr_idx`

Occurrences: 7

Context: ...  ul_idx = ul_y * num_patches_per_side + ul_x     lr_idx = lr_y * num_patches_per_side + lr_x      return ...

[View in documentation](processing_kosmos2.py_docs.md)

### `lr_x`

Occurrences: 7

Context: ...ul_y = math.floor(y1 * num_patches_per_side)      lr_x = math.ceil(x2 * num_patches_per_side - 1)     lr...

[View in documentation](processing_kosmos2.py_docs.md)

### `lr_y`

Occurrences: 7

Context: ..._x = math.ceil(x2 * num_patches_per_side - 1)     lr_y = math.ceil(y2 * num_patches_per_side - 1)      u...

[View in documentation](processing_kosmos2.py_docs.md)

### `match_content`

Occurrences: 3

Context: ... span = match.span(2)         phrase_tag, phrase, match_content = match.groups()         if not phrase_tag:      ...

[View in documentation](processing_kosmos2.py_docs.md)

### `matched_phrases`

Occurrences: 4

Context: ...en(bboxes) == 0:             return text          matched_phrases = list(re.finditer(r"<phrase>.+?</phrase>", strin...

[View in documentation](processing_kosmos2.py_docs.md)

### `math`

Occurrences: 6

Context: ...cessor class for KOSMOS-2."""  import copy import math import re from typing import Optional, Union  fro...

[View in documentation](processing_kosmos2.py_docs.md)

### `max_len_padded`

Occurrences: 8

Context: ..., **output_kwargs["text_kwargs"])                 max_len_padded = len(text_encoding.input_ids[0])                ...

[View in documentation](processing_kosmos2.py_docs.md)

### `min_len_not_padded`

Occurrences: 2

Context: ...bda x: x[-1]                 )                 _, min_len_not_padded = sorted_length[0]                 idx, _ = sorte...

[View in documentation](processing_kosmos2.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...r text in generated_texts]      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_kosmos2.py_docs.md)

### `new_entities`

Occurrences: 3

Context: ...ding_spaces = len(text) - len(text.lstrip())      new_entities = []     for entity_name, (start, end), bboxes in...

[View in documentation](processing_kosmos2.py_docs.md)

### `new_text`

Occurrences: 2

Context: ...es around the text and the entities in it."""     new_text = text.strip()     leading_spaces = len(text) - l...

[View in documentation](processing_kosmos2.py_docs.md)

### `num_image_tokens`

Occurrences: 13

Context: ... NOTE: hub validators can't accept `Sequence`     num_image_tokens: int     first_image_token_id: Optional[int]   cl...

[View in documentation](processing_kosmos2.py_docs.md)

### `num_patch_index_tokens`

Occurrences: 6

Context: ...ast`]. The tokenizer is a required input.         num_patch_index_tokens (`int`, *optional*, defaults to 1024):           ...

[View in documentation](processing_kosmos2.py_docs.md)

### `num_patches_per_side`

Occurrences: 21

Context: ... else:             # use `self.tokenizer` to get `num_patches_per_side`             num_patches_per_side = int(math.sqrt...

[View in documentation](processing_kosmos2.py_docs.md)

### `output_kwargs`

Occurrences: 21

Context: ...have to specify either images or text.")          output_kwargs = self._merge_kwargs(             Kosmos2Processo...

[View in documentation](processing_kosmos2.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...                 input_ids = [x + [self.tokenizer.pad_token_id] * (max_len_padded - len(x)) for x in input_ids] ...

[View in documentation](processing_kosmos2.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...len_padded:                     if self.tokenizer.padding_side == "right":                         input_ids = [...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_idx_xxxx`

Occurrences: 1

Context: ...mg_info_tokens} {text}"          # Add `<object> <patch_idx_xxxx> <patch_idx_yyy> </object>` after `<phrase> phras...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_idx_yyy`

Occurrences: 1

Context: ...text}"          # Add `<object> <patch_idx_xxxx> <patch_idx_yyy> </object>` after `<phrase> phrase text </phrase>...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_index`

Occurrences: 3

Context: ...    # Initialize an empty list to store the valid patch_index combinations     entities_with_patch_indices = []...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_index_`

Occurrences: 11

Context: ...tch_index_tokens         patch_index_tokens = [f"<patch_index_{str(x).zfill(4)}>" for x in range(self.num_patch_...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_index_pairs`

Occurrences: 2

Context: ...miter to get individual patch_index pairs         patch_index_pairs = match_content.split("</delimiter_of_multi_objec...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_index_strings`

Occurrences: 4

Context: ...tuple):                 bbox = [bbox]             patch_index_strings = []             # A phrase could have multiple b...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_index_to_coordinate`

Occurrences: 2

Context: ...py#L35C1-L75C38 # (with format modifications) def patch_index_to_coordinate(ul_idx: int, lr_idx: int, num_patches_per_side: i...

[View in documentation](processing_kosmos2.py_docs.md)

### `patch_index_tokens`

Occurrences: 2

Context: ...tch_index_tokens = num_patch_index_tokens         patch_index_tokens = [f"<patch_index_{str(x).zfill(4)}>" for x in ra...

[View in documentation](processing_kosmos2.py_docs.md)

### `phrase_tag`

Occurrences: 2

Context: ...nd </phrase>         span = match.span(2)         phrase_tag, phrase, match_content = match.groups()         i...

[View in documentation](processing_kosmos2.py_docs.md)

### `position_str`

Occurrences: 2

Context: ...rings) == 0:                 continue             position_str = " </delimiter_of_multi_objects/> ".join(patch_i...

[View in documentation](processing_kosmos2.py_docs.md)

### `post_process_generation`

Occurrences: 2

Context: ...esult = result[0]          return result      def post_process_generation(self, text, cleanup_and_extract=True):         ca...

[View in documentation](processing_kosmos2.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...h_bboxes(caption)         return caption      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=True...

[View in documentation](processing_kosmos2.py_docs.md)

### `preprocess_examples`

Occurrences: 2

Context: ...     if text is not None:             text = self.preprocess_examples(text, images, bboxes, num_image_tokens=num_image_...

[View in documentation](processing_kosmos2.py_docs.md)

### `preprocess_text`

Occurrences: 1

Context: ...ure the arguments `texts` and `bboxes` passed to `preprocess_text` are both in "                         "batches o...

[View in documentation](processing_kosmos2.py_docs.md)

### `processed_text`

Occurrences: 2

Context: ...fields (tag tokens, patch index tokens, etc.)     processed_text = re.sub("<.*?>", "", text)      entities_with_pa...

[View in documentation](processing_kosmos2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorM...

[View in documentation](processing_kosmos2.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_kosmos2.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_kosmos2.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_kosmos2.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...= output_kwargs["text_kwargs"]["padding"]         return_tensors = output_kwargs["text_kwargs"].setdefault("return...

[View in documentation](processing_kosmos2.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "verbose": True,            ...

[View in documentation](processing_kosmos2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_length,)`.       ...

[View in documentation](processing_kosmos2.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ocess_image_text_to_text(self, generated_outputs, skip_special_tokens=True, **kwargs):         """         Post-process...

[View in documentation](processing_kosmos2.py_docs.md)

### `sorted_length`

Occurrences: 3

Context: ...       if isinstance(text, list):                 sorted_length = sorted(                     [(idx, len(x)) for ...

[View in documentation](processing_kosmos2.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...hich indicate the first image token).             start_index = int(with_bos) + 1              # Add `image_emb...

[View in documentation](processing_kosmos2.py_docs.md)

### `tag_tokens`

Occurrences: 2

Context: ...     self.grd_token = "<grounding>"          self.tag_tokens = [             self.eod_token,             self....

[View in documentation](processing_kosmos2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ..._mask,                     },                     tensor_type=return_tensors,                 )             )  ...

[View in documentation](processing_kosmos2.py_docs.md)

### `text_encoding`

Occurrences: 5

Context: ...n_tensors if images is None else None             text_encoding = self.tokenizer(text=text, **output_kwargs["text...

[View in documentation](processing_kosmos2.py_docs.md)

### `text_ids`

Occurrences: 6

Context: ..."] = [encoding["attention_mask"]]             for text_ids in all_input_ids:                 # change the id...

[View in documentation](processing_kosmos2.py_docs.md)

### `text_kwargs`

Occurrences: 18

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: Kosmos2TextKwargs     images_kwargs: Kosmos2Imag...

[View in documentation](processing_kosmos2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils import AddedToken from ...tokenization_utils_base...

[View in documentation](processing_kosmos2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...m ...tokenization_utils import AddedToken from ...tokenization_utils_base import BatchEncoding, TextInput   BboxInput = Uni...

[View in documentation](processing_kosmos2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             Kosmos2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_kosmos2.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_kosmos2.py_docs.md)

### `tokens_to_add`

Occurrences: 3

Context: ...x in range(self.num_patch_index_tokens)]          tokens_to_add = []         for token in self.tag_tokens + patch...

[View in documentation](processing_kosmos2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...MOS-2."""  import copy import math import re from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_kosmos2.py_docs.md)

### `ul_idx`

Occurrences: 7

Context: ...y = math.ceil(y2 * num_patches_per_side - 1)      ul_idx = ul_y * num_patches_per_side + ul_x     lr_idx =...

[View in documentation](processing_kosmos2.py_docs.md)

### `ul_x`

Occurrences: 7

Context: ...y1, x2, y2)` with `x2 > x1` and `y2 > y1`.")      ul_x = math.floor(x1 * num_patches_per_side)     ul_y ...

[View in documentation](processing_kosmos2.py_docs.md)

### `ul_y`

Occurrences: 7

Context: ... ul_x = math.floor(x1 * num_patches_per_side)     ul_y = math.floor(y1 * num_patches_per_side)      lr_x...

[View in documentation](processing_kosmos2.py_docs.md)

### `unk_token_id`

Occurrences: 2

Context: ...mation. If unset, will default to `self.tokenizer.unk_token_id + 1`.             add_eos_token (`bool`, defaults...

[View in documentation](processing_kosmos2.py_docs.md)

### `with_bos`

Occurrences: 3

Context: ...ning of `image_embeds_position_mask`.             with_bos = add_special_tokens              # The first (ac...

[View in documentation](processing_kosmos2.py_docs.md)

