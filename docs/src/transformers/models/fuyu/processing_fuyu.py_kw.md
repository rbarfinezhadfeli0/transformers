# Keywords: processing_fuyu.py

**File**: `src/transformers/models/fuyu/processing_fuyu.py`
**Keywords extracted**: 230

---

## Keyword Index

### `FuyuBatchEncoding`

Occurrences: 2

Context: ...ch of sequences).          Returns:             [`FuyuBatchEncoding`]: A [`FuyuBatchEncoding`] with the following fie...

[View in documentation](processing_fuyu.py_docs.md)

### `FuyuBatchFeature`

Occurrences: 3

Context: ...ailable():     from .image_processing_fuyu import FuyuBatchFeature   logger = logging.get_logger(__name__)   if is_t...

[View in documentation](processing_fuyu.py_docs.md)

### `FuyuForConditionalGeneration`

Occurrences: 1

Context: ...        """         Post-processes the output of `FuyuForConditionalGeneration` to only return the text output.          Args:  ...

[View in documentation](processing_fuyu.py_docs.md)

### `FuyuImageProcessor`

Occurrences: 4

Context: ...yuProcessor`] offers all the functionalities of [`FuyuImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~Fuyu...

[View in documentation](processing_fuyu.py_docs.md)

### `FuyuProcessor`

Occurrences: 5

Context: ...t_scaled]   @requires(backends=("vision",)) class FuyuProcessor(ProcessorMixin):     r"""     Constructs a Fuyu p...

[View in documentation](processing_fuyu.py_docs.md)

### `FuyuProcessorKwargs`

Occurrences: 3

Context: ...NING_OF_ANSWER_STRING = "<0x04>"  # <boa>   class FuyuProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_fuyu.py_docs.md)

### `GenerateOutput`

Occurrences: 2

Context: ...ported yet.          Args:             outputs ([`GenerateOutput`]):                 Raw outputs from `generate`. ...

[View in documentation](processing_fuyu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_fuyu.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...n  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import (     MultiModalD...

[View in documentation](processing_fuyu.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...e functionalities of [`FuyuImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~FuyuProcessor.__call__`] and [`...

[View in documentation](processing_fuyu.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ... ImageInput from ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Un...

[View in documentation](processing_fuyu.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_fuyu.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...r class for GIT """  import re from typing import Optional, Union  import numpy as np  from ...image_utils i...

[View in documentation](processing_fuyu.py_docs.md)

### `PreTokenizedInput`

Occurrences: 2

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_fuyu.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokeni...

[View in documentation](processing_fuyu.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_fuyu.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_fuyu.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_available, logging,...

[View in documentation](processing_fuyu.py_docs.md)

### `TextTokenConversions`

Occurrences: 1

Context: ...string prompt, converts the prompt into a list of TextTokenConversions.     """     # Wherever, we notice the [TOKEN_OPE...

[View in documentation](processing_fuyu.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...r=scale_factor,         )     else:         raise ValueError(f"Invalid number of ints: {len(num_ints)}")     #...

[View in documentation](processing_fuyu.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...lamaTokenizerFast`]. See the     [`~FuyuProcessor.__call__`] and [`~FuyuProcessor.decode`] for more informat...

[View in documentation](processing_fuyu.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer, **kwargs):     ...

[View in documentation](processing_fuyu.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...rn FuyuBatchFeature(data=batch_encoding)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_fuyu.py_docs.md)

### `_left_pad_inputs_with_attention_mask`

Occurrences: 2

Context: ...|NEWLINE|", add_special_tokens=False)[1]      def _left_pad_inputs_with_attention_mask(self, model_inputs: list[dict], return_attention_...

[View in documentation](processing_fuyu.py_docs.md)

### `_replace_string_repr_with_token_tags`

Occurrences: 2

Context: ...i_stream, dim=0))      return all_bi_stream   def _replace_string_repr_with_token_tags(prompt: str) -> str:     prompt = prompt.replace(...

[View in documentation](processing_fuyu.py_docs.md)

### `_segment_prompt_into_text_token_conversions`

Occurrences: 2

Context: ... TOKEN_BBOX_CLOSE_STRING)     return prompt   def _segment_prompt_into_text_token_conversions(prompt: str) -> list:     """     Given a string ...

[View in documentation](processing_fuyu.py_docs.md)

### `_tokenize_prompts_with_image_and_batch`

Occurrences: 2

Context: ...ring] + tokens + [token_space_close_string]   def _tokenize_prompts_with_image_and_batch(     tokenizer,     prompts: list[list[str]],    ...

[View in documentation](processing_fuyu.py_docs.md)

### `_transform_coordinates_and_tokenize`

Occurrences: 2

Context: ...ING])         )     return prompt_text_list   def _transform_coordinates_and_tokenize(prompt: str, scale_factor: float, tokenizer) -> l...

[View in documentation](processing_fuyu.py_docs.md)

### `_transform_within_tags`

Occurrences: 2

Context: ...to tokenize it             within_tag_tokenized = _transform_within_tags(elem[0], scale_factor, tokenizer)             # S...

[View in documentation](processing_fuyu.py_docs.md)

### `add_beginning_of_answer_token`

Occurrences: 3

Context: ..._BOS: bool,  # Same issue with types as above     add_beginning_of_answer_token: bool, ) -> tuple["torch.Tensor", "torch.Tensor"]...

[View in documentation](processing_fuyu.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_fuyu.py_docs.md)

### `all_bi_stream`

Occurrences: 3

Context: ... tensors, one for each item in the batch."""      all_bi_stream = []      for batch_index in range(batch_size):  ...

[View in documentation](processing_fuyu.py_docs.md)

### `all_bi_tokens_to_place`

Occurrences: 4

Context: ...,     }   def full_unpacked_stream_to_tensor(     all_bi_tokens_to_place: list[int],     full_unpacked_stream: list["torch...

[View in documentation](processing_fuyu.py_docs.md)

### `all_encodings`

Occurrences: 3

Context: ...n the full token ids and batch inputs ---         all_encodings = []          for prompt, scale_factor, image_unp...

[View in documentation](processing_fuyu.py_docs.md)

### `all_si_stream`

Occurrences: 3

Context: ...    for batch_index in range(batch_size):         all_si_stream = []          # First, construct full token strea...

[View in documentation](processing_fuyu.py_docs.md)

### `as_tuple`

Occurrences: 3

Context: ...starting_positions = (tokens == start_id).nonzero(as_tuple=True)[0]             ending_positions = (tokens =...

[View in documentation](processing_fuyu.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...image_patches": [], "image_patches_indices": [], "attention_mask": []}          for entry in model_inputs:        ...

[View in documentation](processing_fuyu.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...n the output. Argument passed to the tokenizer's `batch_decode` method.             **kwargs:                 Ad...

[View in documentation](processing_fuyu.py_docs.md)

### `batch_encoding`

Occurrences: 6

Context: ...g in model_image_input["image_patches"]])         batch_encoding = {             "input_ids": image_padded_unpacke...

[View in documentation](processing_fuyu.py_docs.md)

### `batch_images`

Occurrences: 3

Context: ...images, **output_kwargs["images_kwargs"])         batch_images = image_encoding["images"]         image_unpadded...

[View in documentation](processing_fuyu.py_docs.md)

### `batch_index`

Occurrences: 4

Context: ...in the batch."""      all_bi_stream = []      for batch_index in range(batch_size):         all_si_stream = [] ...

[View in documentation](processing_fuyu.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...m: list["torch.Tensor"],     fill_value: int,     batch_size: int,     new_seq_len: int,     offset: int, ) ->...

[View in documentation](processing_fuyu.py_docs.md)

### `batched_inputs`

Occurrences: 11

Context: ...es"].shape[1] for entry in model_inputs)          batched_inputs = {"input_ids": [], "image_patches": [], "image_p...

[View in documentation](processing_fuyu.py_docs.md)

### `batched_keys`

Occurrences: 3

Context: ...atched_inputs[key].append(padded_indices)         batched_keys = ["input_ids", "image_patches_indices"]         ...

[View in documentation](processing_fuyu.py_docs.md)

### `beginning_of_answer`

Occurrences: 4

Context: ...ns]     if add_beginning_of_answer_token:         beginning_of_answer = tokenizer.vocab[BEGINNING_OF_ANSWER_STRING]    ...

[View in documentation](processing_fuyu.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...ransformed_prompt_tokens      if add_BOS:         bos_token = tokenizer.vocab["<s>"]     else:         bos_to...

[View in documentation](processing_fuyu.py_docs.md)

### `bottom_scaled`

Occurrences: 2

Context: ...coords(np.array([left / 2]), scale_factor)[0]     bottom_scaled = original_to_transformed_w_coords(np.array([bott...

[View in documentation](processing_fuyu.py_docs.md)

### `construct_full_unpacked_stream`

Occurrences: 3

Context: ...ace + offset]      return new_padded_tensor   def construct_full_unpacked_stream(     num_real_text_tokens: Union[list[list[int]],...

[View in documentation](processing_fuyu.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...om tokens                 coords = self.tokenizer.convert_ids_to_tokens(tokens[start + 1 : end])                  # Scale...

[View in documentation](processing_fuyu.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 5

Context: ...end_token):             start_id = self.tokenizer.convert_tokens_to_ids(start_token)             end_id = self.tokenizer....

[View in documentation](processing_fuyu.py_docs.md)

### `crop_left`

Occurrences: 1

Context: ..._h).astype(np.int32)   # Simplified assuming self.crop_left = self.padding_left = 0 def original_to_transform...

[View in documentation](processing_fuyu.py_docs.md)

### `crop_top`

Occurrences: 1

Context: ...rompts_length_tensor   # Simplified assuming self.crop_top = self.padding_top = 0 def original_to_transforme...

[View in documentation](processing_fuyu.py_docs.md)

### `dummy_image_index`

Occurrences: 2

Context: ...et it?         self.pad_token_id = 0         self.dummy_image_index = -1         self.image_token_id = tokenizer.enco...

[View in documentation](processing_fuyu.py_docs.md)

### `end_id`

Occurrences: 2

Context: ...er.convert_tokens_to_ids(start_token)             end_id = self.tokenizer.convert_tokens_to_ids(end_token)...

[View in documentation](processing_fuyu.py_docs.md)

### `end_token`

Occurrences: 2

Context: ...    def find_delimiters_pair(tokens, start_token, end_token):             start_id = self.tokenizer.convert_t...

[View in documentation](processing_fuyu.py_docs.md)

### `ending_positions`

Occurrences: 3

Context: ...= start_id).nonzero(as_tuple=True)[0]             ending_positions = (tokens == end_id).nonzero(as_tuple=True)[0]   ...

[View in documentation](processing_fuyu.py_docs.md)

### `extra_image_inputs`

Occurrences: 2

Context: ...essor.model_input_names` is also modified         extra_image_inputs = [             "image_input_ids",             "i...

[View in documentation](processing_fuyu.py_docs.md)

### `fill_value`

Occurrences: 4

Context: ...  full_unpacked_stream: list["torch.Tensor"],     fill_value: int,     batch_size: int,     new_seq_len: int, ...

[View in documentation](processing_fuyu.py_docs.md)

### `find_delimiters_pair`

Occurrences: 3

Context: ..._height / height, max_width / width)          def find_delimiters_pair(tokens, start_token, end_token):             star...

[View in documentation](processing_fuyu.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...ns=prompts_length,             input_stream=torch.full_like(prompt_tokens, -1),             image_tokens=mode...

[View in documentation](processing_fuyu.py_docs.md)

### `full_unpacked_stream`

Occurrences: 6

Context: ...ensor(     all_bi_tokens_to_place: list[int],     full_unpacked_stream: list["torch.Tensor"],     fill_value: int,     b...

[View in documentation](processing_fuyu.py_docs.md)

### `full_unpacked_stream_to_tensor`

Occurrences: 2

Context: ...mm_token_type_ids": False,         },     }   def full_unpacked_stream_to_tensor(     all_bi_tokens_to_place: list[int],     full_...

[View in documentation](processing_fuyu.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...ts      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=True, **kwargs):         """...

[View in documentation](processing_fuyu.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g_fuyu import FuyuBatchFeature   logger = logging.get_logger(__name__)   if is_torch_available():     import t...

[View in documentation](processing_fuyu.py_docs.md)

### `get_sample_encoding`

Occurrences: 2

Context: ...], dim=0)          return batched_inputs      def get_sample_encoding(         self,         prompts,         scale_fac...

[View in documentation](processing_fuyu.py_docs.md)

### `height_scale_factor`

Occurrences: 2

Context: ...   for image_size in image_sizes:                 height_scale_factor = padded_height / image_size[0]                 w...

[View in documentation](processing_fuyu.py_docs.md)

### `image_adjustment`

Occurrences: 3

Context: ...ase since subsequences are not supported.         image_adjustment = image_tokens[batch_index][0]         subsequenc...

[View in documentation](processing_fuyu.py_docs.md)

### `image_encoding`

Occurrences: 5

Context: ..."images_kwargs"]["return_tensors"] = "pt"         image_encoding = self.image_processor.preprocess(images, **outpu...

[View in documentation](processing_fuyu.py_docs.md)

### `image_input`

Occurrences: 2

Context: ...essor.preprocess_with_tokenizer_info(             image_input=tensor_batch_images,             image_present=im...

[View in documentation](processing_fuyu.py_docs.md)

### `image_input_ids`

Occurrences: 3

Context: ...kens,             image_tokens=model_image_input["image_input_ids"],             batch_size=1,             num_sub_...

[View in documentation](processing_fuyu.py_docs.md)

### `image_newline_id`

Occurrences: 8

Context: ...AKER|", add_special_tokens=False)[1]         self.image_newline_id = tokenizer.encode("|NEWLINE|", add_special_token...

[View in documentation](processing_fuyu.py_docs.md)

### `image_padded_unpacked_tokens`

Occurrences: 4

Context: ...beginning_of_answer_token=True,         )         image_padded_unpacked_tokens = construct_full_unpacked_stream(             num...

[View in documentation](processing_fuyu.py_docs.md)

### `image_patch_indices_per_batch`

Occurrences: 2

Context: ... -1),             image_tokens=model_image_input["image_patch_indices_per_batch"],             batch_size=1,             num_sub_...

[View in documentation](processing_fuyu.py_docs.md)

### `image_patch_indices_per_subsequence`

Occurrences: 1

Context: ...s = [             "image_input_ids",             "image_patch_indices_per_subsequence",             "images",             "image_patch_...

[View in documentation](processing_fuyu.py_docs.md)

### `image_patch_input_indices`

Occurrences: 2

Context: ...acking logic for the image patch indices.         image_patch_input_indices = full_unpacked_stream_to_tensor(             all...

[View in documentation](processing_fuyu.py_docs.md)

### `image_patches`

Occurrences: 9

Context: ...uts)          batched_inputs = {"input_ids": [], "image_patches": [], "image_patches_indices": [], "attention_mas...

[View in documentation](processing_fuyu.py_docs.md)

### `image_patches_indices`

Occurrences: 7

Context: ...      max_length_image_patch_indices = max(entry["image_patches_indices"].shape[1] for entry in model_inputs)          ba...

[View in documentation](processing_fuyu.py_docs.md)

### `image_patches_tensor`

Occurrences: 2

Context: ...en_batch,             offset=0,         )         image_patches_tensor = torch.stack([img[0] for img in model_image_inpu...

[View in documentation](processing_fuyu.py_docs.md)

### `image_placeholder_id`

Occurrences: 5

Context: ...d_heights,         image_unpadded_widths,         image_placeholder_id,         image_newline_id,         tensor_batch_i...

[View in documentation](processing_fuyu.py_docs.md)

### `image_present`

Occurrences: 4

Context: ...e_id,         tensor_batch_images,     ):         image_present = torch.ones(1, 1, 1)         model_image_input =...

[View in documentation](processing_fuyu.py_docs.md)

### `image_processing_fuyu`

Occurrences: 1

Context: ...ort requires   if is_torch_available():     from .image_processing_fuyu import FuyuBatchFeature   logger = logging.get_lo...

[View in documentation](processing_fuyu.py_docs.md)

### `image_processor`

Occurrences: 18

Context: ...decode`] for more information.      Args:         image_processor ([`FuyuImageProcessor`]):             The image p...

[View in documentation](processing_fuyu.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_fuyu.py_docs.md)

### `image_scale_factors`

Occurrences: 1

Context: ..._widths"]         scale_factors = image_encoding["image_scale_factors"]         self.subsequence_length = 1  # Each bat...

[View in documentation](processing_fuyu.py_docs.md)

### `image_size`

Occurrences: 7

Context: ..._patches = [1] * len(image_sizes)             for image_size in image_sizes:                 height_scale_fact...

[View in documentation](processing_fuyu.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...coding)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_fuyu.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...         self.dummy_image_index = -1         self.image_token_id = tokenizer.encode("|SPEAKER|", add_special_token...

[View in documentation](processing_fuyu.py_docs.md)

### `image_tokens`

Occurrences: 4

Context: ...h.Tensor"],     input_stream: "torch.Tensor",     image_tokens: list[list["torch.Tensor"]],     batch_size: int,...

[View in documentation](processing_fuyu.py_docs.md)

### `image_unpadded_h`

Occurrences: 4

Context: ...         image_present=image_present,             image_unpadded_h=image_unpadded_heights,             image_unpadde...

[View in documentation](processing_fuyu.py_docs.md)

### `image_unpadded_height`

Occurrences: 2

Context: ...encodings = []          for prompt, scale_factor, image_unpadded_height, image_unpadded_width, tensor_batch_image in zip(...

[View in documentation](processing_fuyu.py_docs.md)

### `image_unpadded_heights`

Occurrences: 6

Context: ...,         prompts,         scale_factors,         image_unpadded_heights,         image_unpadded_widths,         image_pla...

[View in documentation](processing_fuyu.py_docs.md)

### `image_unpadded_w`

Occurrences: 4

Context: ...ge_unpadded_h=image_unpadded_heights,             image_unpadded_w=image_unpadded_widths,             image_placehol...

[View in documentation](processing_fuyu.py_docs.md)

### `image_unpadded_width`

Occurrences: 2

Context: ... for prompt, scale_factor, image_unpadded_height, image_unpadded_width, tensor_batch_image in zip(             prompts, ...

[View in documentation](processing_fuyu.py_docs.md)

### `image_unpadded_widths`

Occurrences: 6

Context: ..._factors,         image_unpadded_heights,         image_unpadded_widths,         image_placeholder_id,         image_newl...

[View in documentation](processing_fuyu.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_fuyu.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...sing assumes torch tensors         output_kwargs["images_kwargs"]["return_tensors"] = "pt"         image_encoding...

[View in documentation](processing_fuyu.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ailable, logging, requires_backends from ...utils.import_utils import requires   if is_torch_available():     fr...

[View in documentation](processing_fuyu.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         return_m...

[View in documentation](processing_fuyu.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...tend(tokenizer(elem[0], add_special_tokens=False).input_ids)     return transformed_prompt_tokens   def _tran...

[View in documentation](processing_fuyu.py_docs.md)

### `input_stream`

Occurrences: 5

Context: ...kens: Union[list[list[int]], "torch.Tensor"],     input_stream: "torch.Tensor",     image_tokens: list[list["tor...

[View in documentation](processing_fuyu.py_docs.md)

### `is_bbox`

Occurrences: 1

Context: ..."     # Make a namedtuple that stores "text" and "is_bbox"      # We want to do the following: Tokenize the...

[View in documentation](processing_fuyu.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_fuyu.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available, logging, requires_backends from ...utils.import_...

[View in documentation](processing_fuyu.py_docs.md)

### `left_scaled`

Occurrences: 2

Context: ..._coords(np.array([top / 2]), scale_factor)[0]     left_scaled = original_to_transformed_h_coords(np.array([left...

[View in documentation](processing_fuyu.py_docs.md)

### `max_height`

Occurrences: 4

Context: ...          if target_size is None:                 max_height = self.image_processor.size["height"]            ...

[View in documentation](processing_fuyu.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...:] for seq in generated_outputs         ]         max_len = max(len(seq) for seq in unpadded_output_sequenc...

[View in documentation](processing_fuyu.py_docs.md)

### `max_length_image_patch_indices`

Occurrences: 2

Context: ...ids"].shape[1] for entry in model_inputs)         max_length_image_patch_indices = max(entry["image_patches_indices"].shape[1] for...

[View in documentation](processing_fuyu.py_docs.md)

### `max_length_input_ids`

Occurrences: 2

Context: ...list[dict], return_attention_mask: bool):         max_length_input_ids = max(entry["input_ids"].shape[1] for entry in mo...

[View in documentation](processing_fuyu.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ....Tensor"]]],     max_tokens_to_generate: int,     max_position_embeddings: int,     add_BOS: bool,  # Same issue with types...

[View in documentation](processing_fuyu.py_docs.md)

### `max_prompt_len`

Occurrences: 4

Context: ...pts_tokens]     # Get the max prompts length.     max_prompt_len: int = np.max(prompts_length)     # Number of tok...

[View in documentation](processing_fuyu.py_docs.md)

### `max_prompt_length`

Occurrences: 2

Context: ...uences=self.subsequence_length,         )         max_prompt_length = max(x.shape[-1] for x in image_padded_unpacked_...

[View in documentation](processing_fuyu.py_docs.md)

### `max_seq_len_batch`

Occurrences: 3

Context: ...1] for x in image_padded_unpacked_tokens)         max_seq_len_batch = min(max_prompt_length + self.max_tokens_to_gene...

[View in documentation](processing_fuyu.py_docs.md)

### `max_tokens_to_generate`

Occurrences: 9

Context: ...actors: Optional[list[list["torch.Tensor"]]],     max_tokens_to_generate: int,     max_position_embeddings: int,     add_B...

[View in documentation](processing_fuyu.py_docs.md)

### `max_width`

Occurrences: 4

Context: ...lf.image_processor.size["height"]                 max_width = self.image_processor.size["width"]             ...

[View in documentation](processing_fuyu.py_docs.md)

### `mm_token_type_ids`

Occurrences: 5

Context: ...put_ids = batch_encoding["input_ids"]             mm_token_type_ids = torch.zeros_like(input_ids)             mm_toke...

[View in documentation](processing_fuyu.py_docs.md)

### `model`

Occurrences: 7

Context: ...embeddings = 16384  # TODO Can't derive this from model files: where to set it?         self.pad_token_id...

[View in documentation](processing_fuyu.py_docs.md)

### `model_image_input`

Occurrences: 6

Context: ...      image_present = torch.ones(1, 1, 1)         model_image_input = self.image_processor.preprocess_with_tokenizer_...

[View in documentation](processing_fuyu.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ..._special_tokens, **kwargs)      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_fuyu.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...   def _left_pad_inputs_with_attention_mask(self, model_inputs: list[dict], return_attention_mask: bool):       ...

[View in documentation](processing_fuyu.py_docs.md)

### `new_padded_tensor`

Occurrences: 3

Context: ...  # Create padded tensors for the full batch.     new_padded_tensor = torch.full(         [batch_size, new_seq_len], ...

[View in documentation](processing_fuyu.py_docs.md)

### `new_seq_len`

Occurrences: 4

Context: ..."],     fill_value: int,     batch_size: int,     new_seq_len: int,     offset: int, ) -> "torch.Tensor":     "...

[View in documentation](processing_fuyu.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ..."]              num_image_tokens = []             num_image_patches = [1] * len(image_sizes)             for image_si...

[View in documentation](processing_fuyu.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...idth = size["height"], size["width"]              num_image_tokens = []             num_image_patches = [1] * len(im...

[View in documentation](processing_fuyu.py_docs.md)

### `num_int_strs`

Occurrences: 3

Context: ...   # Convert the text into a list of strings.     num_int_strs = text.split(",")     if len(num_int_strs) == 2: ...

[View in documentation](processing_fuyu.py_docs.md)

### `num_ints`

Occurrences: 11

Context: ..._BBOX_CLOSE_STRING]      # Remove all spaces from num_ints     num_ints = [float(num.strip()) for num in num...

[View in documentation](processing_fuyu.py_docs.md)

### `num_ints_translated`

Occurrences: 3

Context: ...med image size     if len(num_ints) == 2:         num_ints_translated = scale_point_to_transformed_image(x=num_ints[0],...

[View in documentation](processing_fuyu.py_docs.md)

### `num_padding_indices`

Occurrences: 2

Context: ...  # for image_patches_indices                     num_padding_indices = max_length_image_patch_indices - tensor.shape[1...

[View in documentation](processing_fuyu.py_docs.md)

### `num_padding_tokens`

Occurrences: 3

Context: ...       if key == "input_ids":                     num_padding_tokens = max_length_input_ids - tensor.shape[1]         ...

[View in documentation](processing_fuyu.py_docs.md)

### `num_real_text_tokens`

Occurrences: 4

Context: ..._tensor   def construct_full_unpacked_stream(     num_real_text_tokens: Union[list[list[int]], "torch.Tensor"],     inpu...

[View in documentation](processing_fuyu.py_docs.md)

### `num_real_tokens`

Occurrences: 2

Context: ...nt, input_stream[batch_index, 0]], dim=0)         num_real_tokens = image_adjustment.shape[0] + num_real_text_token...

[View in documentation](processing_fuyu.py_docs.md)

### `num_sub_sequences`

Occurrences: 3

Context: ...t[list["torch.Tensor"]],     batch_size: int,     num_sub_sequences: int, ) -> list["torch.Tensor"]:     """Takes an ...

[View in documentation](processing_fuyu.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort re from typing import Optional, Union  import numpy as np  from ...image_utils import ImageInput from...

[View in documentation](processing_fuyu.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...[0], num_padding_tokens, dtype=torch.long), torch.ones_like(tensor)],                         dim=1,         ...

[View in documentation](processing_fuyu.py_docs.md)

### `optimal_scale_factor`

Occurrences: 3

Context: ...or = padded_width / image_size[1]                 optimal_scale_factor = min(height_scale_factor, width_scale_factor)   ...

[View in documentation](processing_fuyu.py_docs.md)

### `original_coords`

Occurrences: 4

Context: ...ding_top = 0 def original_to_transformed_h_coords(original_coords, scale_h):     return np.round(original_coords * ...

[View in documentation](processing_fuyu.py_docs.md)

### `original_size`

Occurrences: 6

Context: ...tes.         """          def scale_factor_to_fit(original_size, target_size=None):             height, width = o...

[View in documentation](processing_fuyu.py_docs.md)

### `original_to_transformed_h_coords`

Occurrences: 4

Context: ...assuming self.crop_top = self.padding_top = 0 def original_to_transformed_h_coords(original_coords, scale_h):     return np.round(or...

[View in documentation](processing_fuyu.py_docs.md)

### `original_to_transformed_w_coords`

Occurrences: 4

Context: ...suming self.crop_left = self.padding_left = 0 def original_to_transformed_w_coords(original_coords, scale_w):     return np.round(or...

[View in documentation](processing_fuyu.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...r text or images. Both cannot be None.")          output_kwargs = self._merge_kwargs(             FuyuProcessorKw...

[View in documentation](processing_fuyu.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...s from model files: where to set it?         self.pad_token_id = 0         self.dummy_image_index = -1         s...

[View in documentation](processing_fuyu.py_docs.md)

### `padded_height`

Occurrences: 3

Context: ...("size") or self.image_processor.size             padded_height, padded_width = size["height"], size["width"]    ...

[View in documentation](processing_fuyu.py_docs.md)

### `padded_indices`

Occurrences: 2

Context: ...tch_indices - tensor.shape[1]                     padded_indices = torch.cat(                         [           ...

[View in documentation](processing_fuyu.py_docs.md)

### `padded_input_ids`

Occurrences: 2

Context: ...h_input_ids - tensor.shape[1]                     padded_input_ids = torch.cat(                         [           ...

[View in documentation](processing_fuyu.py_docs.md)

### `padded_output_sequences`

Occurrences: 3

Context: ...     # convert to torch and pad sequences         padded_output_sequences = torch.full((len(unpadded_output_sequences), max...

[View in documentation](processing_fuyu.py_docs.md)

### `padded_width`

Occurrences: 3

Context: ...f.image_processor.size             padded_height, padded_width = size["height"], size["width"]              num_...

[View in documentation](processing_fuyu.py_docs.md)

### `padding_left`

Occurrences: 1

Context: ...32)   # Simplified assuming self.crop_left = self.padding_left = 0 def original_to_transformed_w_coords(original...

[View in documentation](processing_fuyu.py_docs.md)

### `padding_size`

Occurrences: 2

Context: ...nce prompt exceeds sequence length.")             padding_size = samples_length - prompt_length             prom...

[View in documentation](processing_fuyu.py_docs.md)

### `padding_top`

Occurrences: 1

Context: ...nsor   # Simplified assuming self.crop_top = self.padding_top = 0 def original_to_transformed_h_coords(original...

[View in documentation](processing_fuyu.py_docs.md)

### `post_process_box_coordinates`

Occurrences: 1

Context: ...    return MultiModalData(**vision_data)      def post_process_box_coordinates(self, outputs, target_sizes=None):         """   ...

[View in documentation](processing_fuyu.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...ults.append(seq)          return results      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=True...

[View in documentation](processing_fuyu.py_docs.md)

### `preprocess_with_tokenizer_info`

Occurrences: 2

Context: ...         model_image_input = self.image_processor.preprocess_with_tokenizer_info(             image_input=tensor_batch_images,    ...

[View in documentation](processing_fuyu.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...np  from ...image_utils import ImageInput from ...processing_utils import (     MultiModalData,     ProcessingKwargs...

[View in documentation](processing_fuyu.py_docs.md)

### `prompt_length`

Occurrences: 2

Context: ...kens, prompts_length):         for prompt_tokens, prompt_length in zip(prompt_tokens_seq, prompts_length_seq):   ...

[View in documentation](processing_fuyu.py_docs.md)

### `prompt_seq`

Occurrences: 6

Context: ...       transformed_prompt_tokens = []         for prompt_seq, scale_factor_seq in zip(prompts, scale_factors):...

[View in documentation](processing_fuyu.py_docs.md)

### `prompt_split`

Occurrences: 3

Context: ...ING})"     )     # Split by the regex pattern     prompt_split = regex_pattern.split(prompt)     for i, elem in ...

[View in documentation](processing_fuyu.py_docs.md)

### `prompt_text_list`

Occurrences: 5

Context: ...ING, TOKEN_CLOSE_STRING], we split the prompt     prompt_text_list: list = []     regex_pattern = re.compile(       ...

[View in documentation](processing_fuyu.py_docs.md)

### `prompt_tokens`

Occurrences: 6

Context: ... zip(prompts_tokens, prompts_length):         for prompt_tokens, prompt_length in zip(prompt_tokens_seq, prompts_...

[View in documentation](processing_fuyu.py_docs.md)

### `prompt_tokens_seq`

Occurrences: 2

Context: ...t to be of the same size: samples_length.     for prompt_tokens_seq, prompts_length_seq in zip(prompts_tokens, prompt...

[View in documentation](processing_fuyu.py_docs.md)

### `prompts_length`

Occurrences: 7

Context: ... equal length.     # Get the prompts length.      prompts_length = [[len(x) for x in prompts_tokens_seq] for promp...

[View in documentation](processing_fuyu.py_docs.md)

### `prompts_length_seq`

Occurrences: 2

Context: ... size: samples_length.     for prompt_tokens_seq, prompts_length_seq in zip(prompts_tokens, prompts_length):         f...

[View in documentation](processing_fuyu.py_docs.md)

### `prompts_length_tensor`

Occurrences: 2

Context: ...rch.tensor(prompts_tokens, dtype=torch.int64)     prompts_length_tensor = torch.tensor(prompts_length, dtype=torch.int64)...

[View in documentation](processing_fuyu.py_docs.md)

### `prompts_tokens`

Occurrences: 7

Context: ...pt in prompt_seq] for prompt_seq in prompts]      prompts_tokens = transformed_prompt_tokens      if add_BOS:     ...

[View in documentation](processing_fuyu.py_docs.md)

### `prompts_tokens_seq`

Occurrences: 2

Context: ...s length.      prompts_length = [[len(x) for x in prompts_tokens_seq] for prompts_tokens_seq in prompts_tokens]     # ...

[View in documentation](processing_fuyu.py_docs.md)

### `prompts_tokens_tensor`

Occurrences: 2

Context: ...structured format, we can convert to tensors.     prompts_tokens_tensor = torch.tensor(prompts_tokens, dtype=torch.int64)...

[View in documentation](processing_fuyu.py_docs.md)

### `regex_pattern`

Occurrences: 2

Context: ...it the prompt     prompt_text_list: list = []     regex_pattern = re.compile(         f"({TOKEN_BBOX_OPEN_STRING}...

[View in documentation](processing_fuyu.py_docs.md)

### `requires`

Occurrences: 2

Context: ...quires_backends from ...utils.import_utils import requires   if is_torch_available():     from .image_proces...

[View in documentation](processing_fuyu.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...from ...utils import is_torch_available, logging, requires_backends from ...utils.import_utils import requires   if i...

[View in documentation](processing_fuyu.py_docs.md)

### `return_attention_mask`

Occurrences: 7

Context: ...ng": False,             "stride": 0,             "return_attention_mask": True,             "return_overflowing_tokens": ...

[View in documentation](processing_fuyu.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...     "return_token_type_ids": False,             "return_length": False,             "verbose": True,            ...

[View in documentation](processing_fuyu.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ... False,             "verbose": True,             "return_mm_token_type_ids": False,         },     }   def full_unpacked_str...

[View in documentation](processing_fuyu.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_fuyu.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...      "return_attention_mask": True,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_fuyu.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_fuyu.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...h tensors         output_kwargs["images_kwargs"]["return_tensors"] = "pt"         image_encoding = self.image_proc...

[View in documentation](processing_fuyu.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "return_length": False,     ...

[View in documentation](processing_fuyu.py_docs.md)

### `right_scaled`

Occurrences: 2

Context: ...ords(np.array([bottom / 2]), scale_factor)[0]     right_scaled = original_to_transformed_h_coords(np.array([righ...

[View in documentation](processing_fuyu.py_docs.md)

### `sample_encoding`

Occurrences: 2

Context: ...idths, tensor_batch_images         ):             sample_encoding = self.get_sample_encoding(                 promp...

[View in documentation](processing_fuyu.py_docs.md)

### `samples_length`

Occurrences: 4

Context: ...er of tokens in the each sample of the batch.     samples_length = min(max_prompt_len + max_tokens_to_generate, ma...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_bbox_to_transformed_image`

Occurrences: 2

Context: ...len(num_ints) == 4:         num_ints_translated = scale_bbox_to_transformed_image(             top=num_ints[0],             left=nu...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_factor`

Occurrences: 19

Context: ... _transform_coordinates_and_tokenize(prompt: str, scale_factor: float, tokenizer) -> list[int]:     """     This...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_factor_seq`

Occurrences: 2

Context: ...formed_prompt_tokens = []         for prompt_seq, scale_factor_seq in zip(prompts, scale_factors):             trans...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_factor_to_fit`

Occurrences: 3

Context: ...le rescaled coordinates.         """          def scale_factor_to_fit(original_size, target_size=None):             hei...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_factors`

Occurrences: 9

Context: ...     tokenizer,     prompts: list[list[str]],     scale_factors: Optional[list[list["torch.Tensor"]]],     max_to...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_h`

Occurrences: 2

Context: ...original_to_transformed_h_coords(original_coords, scale_h):     return np.round(original_coords * scale_h)....

[View in documentation](processing_fuyu.py_docs.md)

### `scale_point_to_transformed_image`

Occurrences: 2

Context: ...len(num_ints) == 2:         num_ints_translated = scale_point_to_transformed_image(x=num_ints[0], y=num_ints[1], scale_factor=scale_...

[View in documentation](processing_fuyu.py_docs.md)

### `scale_w`

Occurrences: 2

Context: ...original_to_transformed_w_coords(original_coords, scale_w):     return np.round(original_coords * scale_w)....

[View in documentation](processing_fuyu.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 containing the token ids of the...

[View in documentation](processing_fuyu.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ocess_image_text_to_text(self, generated_outputs, skip_special_tokens=True, **kwargs):         """         Post-process...

[View in documentation](processing_fuyu.py_docs.md)

### `start_id`

Occurrences: 2

Context: ...pair(tokens, start_token, end_token):             start_id = self.tokenizer.convert_tokens_to_ids(start_toke...

[View in documentation](processing_fuyu.py_docs.md)

### `start_token`

Occurrences: 2

Context: ... width)          def find_delimiters_pair(tokens, start_token, end_token):             start_id = self.tokenize...

[View in documentation](processing_fuyu.py_docs.md)

### `starting_positions`

Occurrences: 3

Context: ...zer.convert_tokens_to_ids(end_token)              starting_positions = (tokens == start_id).nonzero(as_tuple=True)[0] ...

[View in documentation](processing_fuyu.py_docs.md)

### `subsequence_length`

Occurrences: 3

Context: ... batch_size=1,             num_sub_sequences=self.subsequence_length,         )         # Construct inputs for image p...

[View in documentation](processing_fuyu.py_docs.md)

### `subsequence_stream`

Occurrences: 2

Context: ...adjustment = image_tokens[batch_index][0]         subsequence_stream = torch.cat([image_adjustment, input_stream[batch...

[View in documentation](processing_fuyu.py_docs.md)

### `target_size`

Occurrences: 3

Context: ..."          def scale_factor_to_fit(original_size, target_size=None):             height, width = original_size ...

[View in documentation](processing_fuyu.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...  def post_process_box_coordinates(self, outputs, target_sizes=None):         """         Transforms raw coordin...

[View in documentation](processing_fuyu.py_docs.md)

### `tensor_batch_image`

Occurrences: 2

Context: ...tor, image_unpadded_height, image_unpadded_width, tensor_batch_image in zip(             prompts, scale_factors, image...

[View in documentation](processing_fuyu.py_docs.md)

### `tensor_batch_images`

Occurrences: 5

Context: ...placeholder_id,         image_newline_id,         tensor_batch_images,     ):         image_present = torch.ones(1, 1, ...

[View in documentation](processing_fuyu.py_docs.md)

### `text_encoding`

Occurrences: 2

Context: ...ed image. Make sure it is intended.")             text_encoding = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_fuyu.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_fuyu.py_docs.md)

### `text_seq`

Occurrences: 2

Context: ...instance(text, list):                 prompts = [[text_seq] for text_seq in text]          # --- Preprocess ...

[View in documentation](processing_fuyu.py_docs.md)

### `token_seq`

Occurrences: 2

Context: ... since that is what will be completed         for token_seq in prompts_tokens:             token_seq[-1].appe...

[View in documentation](processing_fuyu.py_docs.md)

### `token_space_close_string`

Occurrences: 3

Context: ... tokenizer.vocab[TOKEN_POINT_OPEN_STRING]         token_space_close_string = tokenizer.vocab[TOKEN_POINT_CLOSE_STRING]     e...

[View in documentation](processing_fuyu.py_docs.md)

### `token_space_open_string`

Occurrences: 3

Context: ... are any open or close tags, remove them.         token_space_open_string = tokenizer.vocab[TOKEN_POINT_OPEN_STRING]       ...

[View in documentation](processing_fuyu.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Kwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_fuyu.py_docs.md)

### `tokenize_within_tag`

Occurrences: 1

Context: ...-> when we see a point or box, tokenize using the tokenize_within_tag function     # When point or box close tag, conti...

[View in documentation](processing_fuyu.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             FuyuProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_fuyu.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_fuyu.py_docs.md)

### `tokens`

Occurrences: 40

Context: ...torch.Tensor":     """Takes an unpacked stream of tokens (i.e. a list of tensors, one for each item in the...

[View in documentation](processing_fuyu.py_docs.md)

### `tokens_to_boxes`

Occurrences: 2

Context: ...[0])             return (None, None)          def tokens_to_boxes(tokens, original_size):             while (pair :...

[View in documentation](processing_fuyu.py_docs.md)

### `tokens_to_place`

Occurrences: 5

Context: ... tensor.     for bi in range(batch_size):         tokens_to_place = all_bi_tokens_to_place[bi]         new_padded_t...

[View in documentation](processing_fuyu.py_docs.md)

### `tokens_to_points`

Occurrences: 2

Context: ... 1 :]], 0)             return tokens          def tokens_to_points(tokens, original_size):             while (pair :...

[View in documentation](processing_fuyu.py_docs.md)

### `top_scaled`

Occurrences: 2

Context: ...t: float, scale_factor: float ) -> list[int]:     top_scaled = original_to_transformed_w_coords(np.array([top ...

[View in documentation](processing_fuyu.py_docs.md)

### `torch`

Occurrences: 55

Context: ...r(__name__)   if is_torch_available():     import torch   TEXT_REPR_BBOX_OPEN = "<box>" TEXT_REPR_BBOX_CL...

[View in documentation](processing_fuyu.py_docs.md)

### `transformed_prompt_tokens`

Occurrences: 8

Context: ...nt_prompt_into_text_token_conversions(prompt)     transformed_prompt_tokens: list[int] = []     for elem in prompt_text_list:...

[View in documentation](processing_fuyu.py_docs.md)

### `typing`

Occurrences: 1

Context: .../Text processor class for GIT """  import re from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_fuyu.py_docs.md)

### `unpacked_image_patch_indices_per_batch`

Occurrences: 2

Context: ...Construct inputs for image patch indices.         unpacked_image_patch_indices_per_batch = construct_full_unpacked_stream(             num...

[View in documentation](processing_fuyu.py_docs.md)

### `unpadded_output_sequences`

Occurrences: 4

Context: ...swer token, pad to have consistent length         unpadded_output_sequences = [             seq[(seq == beginning_of_answer)....

[View in documentation](processing_fuyu.py_docs.md)

### `variable_sized`

Occurrences: 2

Context: ...   image_newline_id=image_newline_id,             variable_sized=True,         )         # FIXME max_tokens_to_gen...

[View in documentation](processing_fuyu.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_fuyu.py_docs.md)

### `width_scale_factor`

Occurrences: 2

Context: ...r = padded_height / image_size[0]                 width_scale_factor = padded_width / image_size[1]                 op...

[View in documentation](processing_fuyu.py_docs.md)

### `within_tag_tokenized`

Occurrences: 2

Context: ...is a location, we need to tokenize it             within_tag_tokenized = _transform_within_tags(elem[0], scale_factor, t...

[View in documentation](processing_fuyu.py_docs.md)

### `x_scaled`

Occurrences: 2

Context: ... y: float, scale_factor: float) -> list[int]:     x_scaled = original_to_transformed_w_coords(np.array([x / ...

[View in documentation](processing_fuyu.py_docs.md)

### `y_scaled`

Occurrences: 2

Context: ..._w_coords(np.array([x / 2]), scale_factor)[0]     y_scaled = original_to_transformed_h_coords(np.array([y / ...

[View in documentation](processing_fuyu.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...input_ids"]             mm_token_type_ids = torch.zeros_like(input_ids)             mm_token_type_ids[input_id...

[View in documentation](processing_fuyu.py_docs.md)

