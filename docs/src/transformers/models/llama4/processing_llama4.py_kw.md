# Keywords: processing_llama4.py

**File**: `src/transformers/models/llama4/processing_llama4.py`
**Keywords extracted**: 108

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...    Constructs a Llama4 processor which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer i...

[View in documentation](processing_llama4.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ... TextInput  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput, make_flat_...

[View in documentation](processing_llama4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_llama4.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images   class Llama4Processor...

[View in documentation](processing_llama4.py_docs.md)

### `Llama4Processor`

Occurrences: 4

Context: ...nt<|header_end|>\n\n' }}\n{%- endif %}\n"   class Llama4Processor(ProcessorMixin):     r"""     Constructs a Llama4...

[View in documentation](processing_llama4.py_docs.md)

### `Llama4ProcessorKwargs`

Occurrences: 3

Context: ...port ImageInput, make_flat_list_of_images   class Llama4ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_llama4.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_llama4.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...mitations under the License.   from typing import Optional, Union  from transformers.processing_utils import...

[View in documentation](processing_llama4.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... from transformers.tokenization_utils_base import PreTokenizedInput, TextInput  from ...image_processing_utils import...

[View in documentation](processing_llama4.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):       ...

[View in documentation](processing_llama4.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](processing_llama4.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...or which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer into a single processor that inherits...

[View in documentation](processing_llama4.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ... Union  from transformers.processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from transformers.tokeniz...

[View in documentation](processing_llama4.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...formers.processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from transformers.tokenization_utils_base...

[View in documentation](processing_llama4.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_llama4.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_llama4.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput  from ...image_processing_utils import BatchFeatu...

[View in documentation](processing_llama4.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...   """         if text is None:             raise ValueError("You have to specify text.")          output_kwar...

[View in documentation](processing_llama4.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...nizer functionalities. See the [`~Llama4Processor.__call__`] and [`~Llama4Processor.decode`] for more inform...

[View in documentation](processing_llama4.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_llama4.py_docs.md)

### `_prompt_split_image`

Occurrences: 2

Context: ...le_global_token = tile_y_separator_token      def _prompt_split_image(self, aspect_ratio, num_patches_per_chunk):      ...

[View in documentation](processing_llama4.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...t|>\" }}\n    {%- endif %}\n{%- endfor %}\n{%- if add_generation_prompt %}\n    {{- '<|header_start|>assistant<|header_en...

[View in documentation](processing_llama4.py_docs.md)

### `aspect_ratio`

Occurrences: 2

Context: ...eparator_token      def _prompt_split_image(self, aspect_ratio, num_patches_per_chunk):         """         Crea...

[View in documentation](processing_llama4.py_docs.md)

### `aspect_ratios`

Occurrences: 3

Context: .../ self.downsample_ratio             )             aspect_ratios = image_inputs.pop("aspect_ratios")              ...

[View in documentation](processing_llama4.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_llama4.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...: "left",         },     }   chat_template = "{{- bos_token }}\n{%- if custom_tools is defined %}\n    {%- se...

[View in documentation](processing_llama4.py_docs.md)

### `chat_template`

Occurrences: 6

Context: ...       "padding_side": "left",         },     }   chat_template = "{{- bos_token }}\n{%- if custom_tools is defin...

[View in documentation](processing_llama4.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...age_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.start_of_img_token...

[View in documentation](processing_llama4.py_docs.md)

### `custom_tools`

Occurrences: 2

Context: ...    }   chat_template = "{{- bos_token }}\n{%- if custom_tools is defined %}\n    {%- set tools = custom_tools %...

[View in documentation](processing_llama4.py_docs.md)

### `date_string`

Occurrences: 3

Context: ..._user_message = true %}\n{%- endif %}\n{%- if not date_string is defined %}\n    {%- if strftime_now is defined...

[View in documentation](processing_llama4.py_docs.md)

### `downsample_factor`

Occurrences: 1

Context: ...e used to represent an image in the text.         downsample_factor (`int`, *optional*, defaults to 1):             T...

[View in documentation](processing_llama4.py_docs.md)

### `downsample_ratio`

Occurrences: 2

Context: ...nizer, chat_template=chat_template)          self.downsample_ratio = int(round(1.0 / (pixel_shuffle_ratio**2)))     ...

[View in documentation](processing_llama4.py_docs.md)

### `end_of_image_token`

Occurrences: 2

Context: ...  start_of_image_token="<|image_start|>",         end_of_image_token="<|image_end|>",         patch_token="<|patch|>",...

[View in documentation](processing_llama4.py_docs.md)

### `end_of_img_token`

Occurrences: 2

Context: ...resent the start of an image in the text.         end_of_img_token (`str`, *optional*, defaults to `"<|END_OF_IMG|>"...

[View in documentation](processing_llama4.py_docs.md)

### `fake_image_token`

Occurrences: 6

Context: ...        pixel_shuffle_ratio: float = 0.5,         fake_image_token="<|image|>",         image_token="<|image|>",    ...

[View in documentation](processing_llama4.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](processing_llama4.py_docs.md)

### `first_user_message`

Occurrences: 2

Context: ...{%- if messages | length != 0 %}\n        {%- set first_user_message = messages[0]['content']|trim %}\n        {%- set...

[View in documentation](processing_llama4.py_docs.md)

### `header_end`

Occurrences: 6

Context: ...tem_message %}\n    {{- \"<|header_start|>system<|header_end|>\n\n\" }}\n    {%- if tools is not none %}\n    ...

[View in documentation](processing_llama4.py_docs.md)

### `header_start`

Occurrences: 6

Context: ...- if user_supplied_system_message %}\n    {{- \"<|header_start|>system<|header_end|>\n\n\" }}\n    {%- if tools ...

[View in documentation](processing_llama4.py_docs.md)

### `image_end`

Occurrences: 2

Context: ...="<|image_start|>",         end_of_image_token="<|image_end|>",         patch_token="<|patch|>",         tile...

[View in documentation](processing_llama4.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...es, **output_kwargs["images_kwargs"])             image_height, image_width = image_inputs["pixel_values"][0].sh...

[View in documentation](processing_llama4.py_docs.md)

### `image_index`

Occurrences: 4

Context: ...flattened images."                 )              image_index = 0             processed_text = []             f...

[View in documentation](processing_llama4.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...  text = [text]          # Process images         image_inputs = {}         if images is not None:             i...

[View in documentation](processing_llama4.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...base import PreTokenizedInput, TextInput  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_llama4.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ....decode`] for more information.     Args:         image_processor ([`AutoImageProcessor`], *optional*):            ...

[View in documentation](processing_llama4.py_docs.md)

### `image_start`

Occurrences: 2

Context: ...oken="<|image|>",         start_of_image_token="<|image_start|>",         end_of_image_token="<|image_end|>",  ...

[View in documentation](processing_llama4.py_docs.md)

### `image_token`

Occurrences: 5

Context: ...to the size given to the image processor.         image_token (`str`, *optional*, defaults to `"<|image|>"`):  ...

[View in documentation](processing_llama4.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...      self.image_token = image_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_llama4.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images   cla...

[View in documentation](processing_llama4.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...wargs["images_kwargs"])             image_height, image_width = image_inputs["pixel_values"][0].shape[-2:]     ...

[View in documentation](processing_llama4.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_height, image_width = image_...

[View in documentation](processing_llama4.py_docs.md)

### `img_line_break_token`

Occurrences: 1

Context: ... to represent an image patch in the text.         img_line_break_token (`str`, *optional*, defaults to `"<|IMG_LINE_BREA...

[View in documentation](processing_llama4.py_docs.md)

### `img_patch_token`

Occurrences: 2

Context: ...epresent the end of an image in the text.         img_patch_token (`str`, *optional*, defaults to `"<|IMG_PATCH|>"`...

[View in documentation](processing_llama4.py_docs.md)

### `img_size`

Occurrences: 1

Context: ...e size of image patches for tokenization.         img_size (`int`, *optional*, defaults to 364):            ...

[View in documentation](processing_llama4.py_docs.md)

### `img_string`

Occurrences: 8

Context: ...with appropriate image tokens         """         img_string = "<|image_start|>"         ratio_h, ratio_w = as...

[View in documentation](processing_llama4.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if not ...

[View in documentation](processing_llama4.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_llama4.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_llama4.py_docs.md)

### `local_image_index`

Occurrences: 2

Context: ...              new_prompt = []                 for local_image_index, split_part in enumerate(prompt_splits):         ...

[View in documentation](processing_llama4.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_flat_list_of_images   class Llama4ProcessorKwargs(ProcessingKwargs, t...

[View in documentation](processing_llama4.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_llama4.py_docs.md)

### `new_prompt`

Occurrences: 4

Context: ...ompt.split(self.fake_image_token)                 new_prompt = []                 for local_image_index, split...

[View in documentation](processing_llama4.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...ntation of image tokens          Args:            num_patches: Number of patches in the image          Returns:...

[View in documentation](processing_llama4.py_docs.md)

### `num_patches_per_chunk`

Occurrences: 5

Context: ...      def _prompt_split_image(self, aspect_ratio, num_patches_per_chunk):         """         Create a structured string ...

[View in documentation](processing_llama4.py_docs.md)

### `output_kwargs`

Occurrences: 4

Context: ... ValueError("You have to specify text.")          output_kwargs = self._merge_kwargs(             Llama4Processor...

[View in documentation](processing_llama4.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "padding_side": "left",         },     }   chat_template = "{{-...

[View in documentation](processing_llama4.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...       The tokenizer is a required input.         patch_size (`int`, *optional*, defaults to 28):             ...

[View in documentation](processing_llama4.py_docs.md)

### `patch_token`

Occurrences: 2

Context: ...      end_of_image_token="<|image_end|>",         patch_token="<|patch|>",         tile_x_separator_token="<|ti...

[View in documentation](processing_llama4.py_docs.md)

### `pixel_shuffle_ratio`

Occurrences: 2

Context: ...nizer=None,         patch_size: int = 14,         pixel_shuffle_ratio: float = 0.5,         fake_image_token="<|image|>...

[View in documentation](processing_llama4.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_llama4.py_docs.md)

### `placeholder_count`

Occurrences: 3

Context: ...]             for prompt in text:                 placeholder_count = prompt.count(self.fake_image_token)            ...

[View in documentation](processing_llama4.py_docs.md)

### `processed_text`

Occurrences: 4

Context: ...       )              image_index = 0             processed_text = []             for prompt in text:             ...

[View in documentation](processing_llama4.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... typing import Optional, Union  from transformers.processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_llama4.py_docs.md)

### `prompt_splits`

Occurrences: 2

Context: ...mpt)                     continue                 prompt_splits = prompt.split(self.fake_image_token)            ...

[View in documentation](processing_llama4.py_docs.md)

### `python_end`

Occurrences: 1

Context: ...%- endfor %}\n        {%- endif %}\n       {{- '<|python_end|>' }}\n        {%- for tool_call in message.tool_...

[View in documentation](processing_llama4.py_docs.md)

### `python_start`

Occurrences: 1

Context: ...|>assistant<|header_end|>\n\n' -}}\n       {{- '<|python_start|>' }}\n        {%- if message['content'] is strin...

[View in documentation](processing_llama4.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...s = messages[1:] %}\n    {%- else %}\n        {{- raise_exception(\"Cannot put tools in the first user message when...

[View in documentation](processing_llama4.py_docs.md)

### `ratio_h`

Occurrences: 3

Context: ...""         img_string = "<|image_start|>"         ratio_h, ratio_w = aspect_ratio         if ratio_h * rati...

[View in documentation](processing_llama4.py_docs.md)

### `ratio_w`

Occurrences: 4

Context: ...  img_string = "<|image_start|>"         ratio_h, ratio_w = aspect_ratio         if ratio_h * ratio_w > 1: ...

[View in documentation](processing_llama4.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_llama4.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_llama4.py_docs.md)

### `split_part`

Occurrences: 2

Context: ...rompt = []                 for local_image_index, split_part in enumerate(prompt_splits):                     ...

[View in documentation](processing_llama4.py_docs.md)

### `start_of_image_token`

Occurrences: 2

Context: ...mage|>",         image_token="<|image|>",         start_of_image_token="<|image_start|>",         end_of_image_token="<|...

[View in documentation](processing_llama4.py_docs.md)

### `start_of_img_token`

Occurrences: 2

Context: ... factor by which to scale the patch size.         start_of_img_token (`str`, *optional*, defaults to `"<|START_OF_IMG|...

[View in documentation](processing_llama4.py_docs.md)

### `strftime_now`

Occurrences: 2

Context: ...n{%- if not date_string is defined %}\n    {%- if strftime_now is defined %}\n        {%- set date_string = strf...

[View in documentation](processing_llama4.py_docs.md)

### `system_message`

Occurrences: 4

Context: ...sages[0]['content'] is string %}\n        {%- set system_message = messages[0]['content']|trim %}\n    {%- else %}...

[View in documentation](processing_llama4.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)   __all__ = ["Llama4Processor"] ...

[View in documentation](processing_llama4.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ...text_kwargs"].pop("return_tensors", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_llama4.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding_side": "left",         }...

[View in documentation](processing_llama4.py_docs.md)

### `tile_global_token`

Occurrences: 2

Context: ... to represent an image patch in the text.         tile_global_token (`str`, *optional*, defaults to `"TILE_GLOBAL"`):...

[View in documentation](processing_llama4.py_docs.md)

### `tile_token`

Occurrences: 2

Context: ...ed to represent a line break in the text.         tile_token (`str`, *optional*, defaults to `"TILE"`):       ...

[View in documentation](processing_llama4.py_docs.md)

### `tile_x_separator`

Occurrences: 2

Context: ...en="<|patch|>",         tile_x_separator_token="<|tile_x_separator|>",         tile_y_separator_token="<|tile_y_sepa...

[View in documentation](processing_llama4.py_docs.md)

### `tile_x_separator_token`

Occurrences: 2

Context: ..._end|>",         patch_token="<|patch|>",         tile_x_separator_token="<|tile_x_separator|>",         tile_y_separator_...

[View in documentation](processing_llama4.py_docs.md)

### `tile_y_separator`

Occurrences: 2

Context: ...x_separator|>",         tile_y_separator_token="<|tile_y_separator|>",         chat_template=chat_template,         ...

[View in documentation](processing_llama4.py_docs.md)

### `tile_y_separator_token`

Occurrences: 2

Context: ...x_separator_token="<|tile_x_separator|>",         tile_y_separator_token="<|tile_y_separator|>",         chat_template=cha...

[View in documentation](processing_llama4.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...gKwargs, ProcessorMixin, Unpack from transformers.tokenization_utils_base import PreTokenizedInput, TextInput  from ...imag...

[View in documentation](processing_llama4.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...s(             Llama4ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_llama4.py_docs.md)

### `tokens_for_this_image`

Occurrences: 2

Context: ...ndex < placeholder_count:                         tokens_for_this_image = self._prompt_split_image(                      ...

[View in documentation](processing_llama4.py_docs.md)

### `tool_call`

Occurrences: 3

Context: ...\n       {{- '<|python_end|>' }}\n        {%- for tool_call in message.tool_calls %}\n           {{- '{\"name...

[View in documentation](processing_llama4.py_docs.md)

### `tool_calls`

Occurrences: 4

Context: ...e.role == 'ipython' or message.role == 'tool' or 'tool_calls' in message) %}\n    {{- '<|header_start|>' + mes...

[View in documentation](processing_llama4.py_docs.md)

### `tools_in_user_message`

Occurrences: 4

Context: ...tools = custom_tools %}\n{%- endif %}\n{%- if not tools_in_user_message is defined %}\n    {%- set tools_in_user_message ...

[View in documentation](processing_llama4.py_docs.md)

### `total_placeholders`

Occurrences: 3

Context: ... = image_inputs.pop("aspect_ratios")              total_placeholders = sum(prompt.count(self.fake_image_token) for pro...

[View in documentation](processing_llama4.py_docs.md)

### `transformers.processing_utils`

Occurrences: 1

Context: ...cense.   from typing import Optional, Union  from transformers.processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_llama4.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...ort ProcessingKwargs, ProcessorMixin, Unpack from transformers.tokenization_utils_base import PreTokenizedInput, TextInput  from ...imag...

[View in documentation](processing_llama4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  from transformers.process...

[View in documentation](processing_llama4.py_docs.md)

### `user_supplied_system_message`

Occurrences: 3

Context: ...  {%- set messages = messages[1:] %}\n    {%- set user_supplied_system_message = true %}\n{%- else %}\n    {%- set system_messag...

[View in documentation](processing_llama4.py_docs.md)

