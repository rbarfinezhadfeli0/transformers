# Keywords: processing_smolvlm.py

**File**: `src/transformers/models/smolvlm/processing_smolvlm.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AllKwargsForChatTemplate`

Occurrences: 2

Context: ...ed_list_of_images from ...processing_utils import AllKwargsForChatTemplate, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_smolvlm.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import BatchEncoding, TextInput from ...utils import is_num2words_avai...

[View in documentation](processing_smolvlm.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_neste...

[View in documentation](processing_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_smolvlm.py_docs.md)

### `IdeficsProcessor`

Occurrences: 2

Context: ...olVLMTokenizerFast`]. See     the docstring of [`~IdeficsProcessor.__call__`] and [`~IdeficsProcessor.decode`] for m...

[View in documentation](processing_smolvlm.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_ut...

[View in documentation](processing_smolvlm.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...o>")          if not num2words:             raise ImportError(                 "Package `num2words` is required...

[View in documentation](processing_smolvlm.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of...

[View in documentation](processing_smolvlm.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...CKING:     from ...tokenization_utils_base import PreTokenizedInput  logger = logging.get_logger(__name__)   if is_nu...

[View in documentation](processing_smolvlm.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...rocessor is a required input.         tokenizer (`PreTrainedTokenizerBase`):             An instance of [`PreTrainedTokeniz...

[View in documentation](processing_smolvlm.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...l return tensors of a particular framework. See [`PreTrainedTokenizerFast.__call__`] for more                 information. ...

[View in documentation](processing_smolvlm.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import AllKwargsForChatTemplate, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_smolvlm.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...mport AllKwargsForChatTemplate, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ba...

[View in documentation](processing_smolvlm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of type `list[Image...

[View in documentation](processing_smolvlm.py_docs.md)

### `SmolVLMProcessor`

Occurrences: 5

Context: ..."return_metadata": True,         },     }   class SmolVLMProcessor(ProcessorMixin):     r"""     Constructs a SmolVL...

[View in documentation](processing_smolvlm.py_docs.md)

### `SmolVLMProcessorKwargs`

Occurrences: 3

Context: ...ge, image_token, global_image_token     )   class SmolVLMProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_smolvlm.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...from datetime import timedelta from typing import TYPE_CHECKING, Optional, Union  from ...feature_extraction_util...

[View in documentation](processing_smolvlm.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...h size 1.             return_tensors (`Union[str, TensorType]`, *optional*):                 If set, will retu...

[View in documentation](processing_smolvlm.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ... ...tokenization_utils_base import BatchEncoding, TextInput from ...utils import is_num2words_available, is_v...

[View in documentation](processing_smolvlm.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... if len(split_sample) == 0:                 raise ValueError("The image token should be present in the text.")...

[View in documentation](processing_smolvlm.py_docs.md)

### `VideoInput`

Occurrences: 3

Context: ...ion_available, logging from ...video_utils import VideoInput   if is_vision_available():     from .video_proce...

[View in documentation](processing_smolvlm.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...t`]. See     the docstring of [`~IdeficsProcessor.__call__`] and [`~IdeficsProcessor.decode`] for more infor...

[View in documentation](processing_smolvlm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor,         t...

[View in documentation](processing_smolvlm.py_docs.md)

### `_prompt_single_image`

Occurrences: 3

Context: ..._image}"     )     return text_split_images   def _prompt_single_image(image_seq_len, fake_token_around_image, image_tok...

[View in documentation](processing_smolvlm.py_docs.md)

### `_prompt_split_image`

Occurrences: 2

Context: ...ion_prompt %}{{ 'Assistant:' }}{% endif %}"   def _prompt_split_image(     image_seq_len, image_rows, image_cols, fake_...

[View in documentation](processing_smolvlm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...{% endfor %}<end_of_utterance>\n{% endfor %}{% if add_generation_prompt %}{{ 'Assistant:' }}{% endif %}"   def _prompt_sp...

[View in documentation](processing_smolvlm.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_smolvlm.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...ture(inputs, tensor_type=return_tensors)      def apply_chat_template(         self,         conversation: Union[list[d...

[View in documentation](processing_smolvlm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ds         >>> input_tokens = processor.tokenizer.batch_decode(input_ids)         >>> print(input_tokens)       ...

[View in documentation](processing_smolvlm.py_docs.md)

### `begin_of_text`

Occurrences: 2

Context: ..._ids)         >>> print(input_tokens)         ['<|begin_of_text|><fake_token_around_image><global-img>((<image>)*...

[View in documentation](processing_smolvlm.py_docs.md)

### `chat_template`

Occurrences: 9

Context: ...// patch_size) ** 2) / (scale_factor**2))         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_smolvlm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...<image>")         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.end_of_utterance_t...

[View in documentation](processing_smolvlm.py_docs.md)

### `datetime`

Occurrences: 1

Context: ...cense. """ Processor class for SmolVLM. """  from datetime import timedelta from typing import TYPE_CHECKING...

[View in documentation](processing_smolvlm.py_docs.md)

### `do_image_splitting`

Occurrences: 1

Context: ...-Instruct")         >>> processor.image_processor.do_image_splitting = False  # Force as False to simplify the example...

[View in documentation](processing_smolvlm.py_docs.md)

### `duration_td`

Occurrences: 2

Context: ...else int(metadata.timestamps[-1])                 duration_td = timedelta(seconds=int(duration))               ...

[View in documentation](processing_smolvlm.py_docs.md)

### `end_of_utterance`

Occurrences: 2

Context: ... 'video' %}{{ '<video>' }}{% endif %}{% endfor %}<end_of_utterance>\n{% endfor %}{% if add_generation_prompt %}{{ 'A...

[View in documentation](processing_smolvlm.py_docs.md)

### `end_of_utterance_token`

Occurrences: 2

Context: ...vert_tokens_to_ids(self.image_token)         self.end_of_utterance_token = getattr(tokenizer, "end_of_utterance_token", "<...

[View in documentation](processing_smolvlm.py_docs.md)

### `expand_text_with_image_tokens`

Occurrences: 2

Context: ..., chat_template=chat_template, **kwargs)      def expand_text_with_image_tokens(self, text, image_rows, image_cols):         prom...

[View in documentation](processing_smolvlm.py_docs.md)

### `expand_text_with_video_tokens`

Occurrences: 2

Context: ...d(sample)          return prompt_strings      def expand_text_with_video_tokens(self, text, video_inputs):         num_frames = v...

[View in documentation](processing_smolvlm.py_docs.md)

### `fake_image_token`

Occurrences: 4

Context: ...tr] = None,         **kwargs,     ):         self.fake_image_token = getattr(tokenizer, "fake_image_token", "<fake_t...

[View in documentation](processing_smolvlm.py_docs.md)

### `fake_token_around_image`

Occurrences: 20

Context: ...image(     image_seq_len, image_rows, image_cols, fake_token_around_image, image_token, global_image_token ):     """Prompt...

[View in documentation](processing_smolvlm.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ng import TYPE_CHECKING, Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_smolvlm.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_nested_list_of_...

[View in documentation](processing_smolvlm.py_docs.md)

### `frame_count`

Occurrences: 1

Context: ...= DEFAULT_VIDEO_INTRO.format(                     frame_count=num2words(num_frames), video_duration=str(duratio...

[View in documentation](processing_smolvlm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...d_image          >>> processor = SmolVLMProcessor.from_pretrained("HuggingFaceM4/SmolVLM2-256M-Video-Instruct")    ...

[View in documentation](processing_smolvlm.py_docs.md)

### `get_image_prompt_string`

Occurrences: 2

Context: ...       + f"{fake_token_around_image}"     )   def get_image_prompt_string(     image_rows, image_cols, image_seq_len, fake_...

[View in documentation](processing_smolvlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s_base import PreTokenizedInput  logger = logging.get_logger(__name__)   if is_num2words_available():     from...

[View in documentation](processing_smolvlm.py_docs.md)

### `global_image_token`

Occurrences: 14

Context: ...image_cols, fake_token_around_image, image_token, global_image_token ):     """Prompt with expanded image tokens for w...

[View in documentation](processing_smolvlm.py_docs.md)

### `has_video`

Occurrences: 2

Context: ...          conversations = [conversation]          has_video = any(             (isinstance(content, dict) and...

[View in documentation](processing_smolvlm.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...or videos after #38105 DEFAULT_CHAT_TEMPLATE = "<|im_start|>{% for message in messages %}{{message['role'] |...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_cols`

Occurrences: 13

Context: ...rompt_split_image(     image_seq_len, image_rows, image_cols, fake_token_around_image, image_token, global_ima...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor (`SmolVLMImageProcessor`):             An instanc...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_prompt_string`

Occurrences: 8

Context: ...in zip(sample_rows, sample_cols):                 image_prompt_string = get_image_prompt_string(                     n_...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_prompt_strings`

Occurrences: 7

Context: ...en sequence of length `image_seq_len`             image_prompt_strings = []             for n_rows, n_cols in zip(sample...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_rows`

Occurrences: 13

Context: ...%}"   def _prompt_split_image(     image_seq_len, image_rows, image_cols, fake_token_around_image, image_token...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_seq_len`

Occurrences: 17

Context: ...t:' }}{% endif %}"   def _prompt_split_image(     image_seq_len, image_rows, image_cols, fake_token_around_image,...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...el used. It is computed as: image_seq_len = int(((image_size // patch_size) ** 2) / (scale_factor**2))        ...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_token`

Occurrences: 19

Context: ... image_rows, image_cols, fake_token_around_image, image_token, global_image_token ):     """Prompt with expande...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...tokenizer, "image_token", "<image>")         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_smolvlm.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images fro...

[View in documentation](processing_smolvlm.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ..."is_split_into_words": False,         },         "images_kwargs": {             "return_row_col_info": True,     ...

[View in documentation](processing_smolvlm.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if text...

[View in documentation](processing_smolvlm.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...t, return_tensors="pt", padding=True)         >>> input_ids = outputs.input_ids         >>> input_tokens = pr...

[View in documentation](processing_smolvlm.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...    >>> input_ids = outputs.input_ids         >>> input_tokens = processor.tokenizer.batch_decode(input_ids)    ...

[View in documentation](processing_smolvlm.py_docs.md)

### `inputs`

Occurrences: 7

Context: ...      "Probably `video_metadata` was missing from inputs and you passed pre-sampled frames. "             ...

[View in documentation](processing_smolvlm.py_docs.md)

### `is_num2words_available`

Occurrences: 2

Context: ...ort BatchEncoding, TextInput from ...utils import is_num2words_available, is_vision_available, logging from ...video_utils...

[View in documentation](processing_smolvlm.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ... True,             "padding": False,             "is_split_into_words": False,         },         "images_kwargs": {   ...

[View in documentation](processing_smolvlm.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...nput from ...utils import is_num2words_available, is_vision_available, logging from ...video_utils import VideoInput   ...

[View in documentation](processing_smolvlm.py_docs.md)

### `load_image`

Occurrences: 3

Context: ...         >>> from transformers.image_utils import load_image          >>> processor = SmolVLMProcessor.from_pr...

[View in documentation](processing_smolvlm.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_utils import AllKwargsForChatT...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_cols`

Occurrences: 2

Context: ...image_prompt_strings = []             for n_rows, n_cols in zip(sample_rows, sample_cols):                ...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_images`

Occurrences: 4

Context: ... is None:                     image_rows = [[0] * n_images for n_images in n_images_in_text]                ...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_images_in_images`

Occurrences: 3

Context: ....image_token) for sample in text]                 n_images_in_images = [len(sublist) for sublist in images]           ...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_images_in_text`

Occurrences: 8

Context: ...vide a string, or a list of strings")             n_images_in_text = sum(sample.count(self.image_token) for sample i...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_rows`

Occurrences: 2

Context: ...        image_prompt_strings = []             for n_rows, n_cols in zip(sample_rows, sample_cols):        ...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_videos_in_text`

Occurrences: 3

Context: ...             if text is not None:                 n_videos_in_text = [sample.count(self.video_token) for sample in t...

[View in documentation](processing_smolvlm.py_docs.md)

### `n_videos_in_videos`

Occurrences: 3

Context: ....video_token) for sample in text]                 n_videos_in_videos = [len(sublist) for sublist in videos]           ...

[View in documentation](processing_smolvlm.py_docs.md)

### `num2words`

Occurrences: 7

Context: ...__name__)   if is_num2words_available():     from num2words import num2words else:     num2words = None   # T...

[View in documentation](processing_smolvlm.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...h_video_tokens(self, text, video_inputs):         num_frames = video_inputs["pixel_values"].shape[1]         v...

[View in documentation](processing_smolvlm.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...fy exactly one of `images` or `videos`")          output_kwargs = self._merge_kwargs(             SmolVLMProcesso...

[View in documentation](processing_smolvlm.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... computed as: image_seq_len = int(((image_size // patch_size) ** 2) / (scale_factor**2))         chat_template...

[View in documentation](processing_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...video_inputs):         num_frames = video_inputs["pixel_values"].shape[1]         video_metadata = iter(video_in...

[View in documentation](processing_smolvlm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, make_nested_list_of_images from ...processing_utils import AllKwargsForChatTemplate, ProcessingKwargs...

[View in documentation](processing_smolvlm.py_docs.md)

### `prompt_strings`

Occurrences: 6

Context: ...kens(self, text, image_rows, image_cols):         prompt_strings = []         for sample, sample_rows, sample_cols...

[View in documentation](processing_smolvlm.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> from transformers import SmolVLMProce...

[View in documentation](processing_smolvlm.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...will be used to form         `pixel_values` when `return_dict=True`. If not provided, one will get only the for...

[View in documentation](processing_smolvlm.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ...       },         "videos_kwargs": {             "return_metadata": True,         },     }   class SmolVLMProcessor...

[View in documentation](processing_smolvlm.py_docs.md)

### `return_row_col_info`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "return_row_col_info": True,         },         "videos_kwargs": {    ...

[View in documentation](processing_smolvlm.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...>>> outputs = processor(images=images, text=text, return_tensors="pt", padding=True)         >>> input_ids = outpu...

[View in documentation](processing_smolvlm.py_docs.md)

### `row_x_col_y`

Occurrences: 1

Context: ...o                 `<fake_token_around_image>` + `<row_x_col_y>` + `<image>` * `image_seq_len` * <fake_token_aro...

[View in documentation](processing_smolvlm.py_docs.md)

### `sample_cols`

Occurrences: 2

Context: ...mpt_strings = []         for sample, sample_rows, sample_cols in zip(text, image_rows, image_cols):            ...

[View in documentation](processing_smolvlm.py_docs.md)

### `sample_rows`

Occurrences: 2

Context: ...:         prompt_strings = []         for sample, sample_rows, sample_cols in zip(text, image_rows, image_cols)...

[View in documentation](processing_smolvlm.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...eq_len = int(((image_size // patch_size) ** 2) / (scale_factor**2))         chat_template (`str`, *optional*): A...

[View in documentation](processing_smolvlm.py_docs.md)

### `split_sample`

Occurrences: 4

Context: ..._strings.append(image_prompt_string)              split_sample = sample.split(self.image_token)             if l...

[View in documentation](processing_smolvlm.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...text_inputs)          return BatchFeature(inputs, tensor_type=return_tensors)      def apply_chat_template(    ...

[View in documentation](processing_smolvlm.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ..., None)          if text is not None:             text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_smolvlm.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_smolvlm.py_docs.md)

### `text_split_images`

Occurrences: 5

Context: ... for when the image is split into patches."""     text_split_images = ""     for n_h in range(image_rows):         fo...

[View in documentation](processing_smolvlm.py_docs.md)

### `timedelta`

Occurrences: 2

Context: ...ssor class for SmolVLM. """  from datetime import timedelta from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](processing_smolvlm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import BatchEncoding, TextInput from ...utils imp...

[View in documentation](processing_smolvlm.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             SmolVLMProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_smolvlm.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...thon         >>> import requests         >>> from transformers import SmolVLMProcessor         >>> from transfor...

[View in documentation](processing_smolvlm.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...sformers import SmolVLMProcessor         >>> from transformers.image_utils import load_image          >>> processor = SmolVL...

[View in documentation](processing_smolvlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...SmolVLM. """  from datetime import timedelta from typing import TYPE_CHECKING, Optional, Union  from ...fe...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_duration`

Occurrences: 1

Context: ...               frame_count=num2words(num_frames), video_duration=str(duration_td)                 )               ...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_inputs`

Occurrences: 3

Context: ...    def expand_text_with_video_tokens(self, text, video_inputs):         num_frames = video_inputs["pixel_values...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_metadata`

Occurrences: 6

Context: ...s = video_inputs["pixel_values"].shape[1]         video_metadata = iter(video_inputs["video_metadata"])          p...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_processing_smolvlm`

Occurrences: 2

Context: ... VideoInput   if is_vision_available():     from .video_processing_smolvlm import (         DEFAULT_MEDIA_OUTTRO,         DE...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_processor`

Occurrences: 6

Context: ...model. The tokenizer is a required input.         video_processor (`SmolVLMImageProcessor`):             n instance...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_token`

Occurrences: 5

Context: ...  self.image_seq_len = image_seq_len         self.video_token = getattr(tokenizer, "video_token", "<video>")   ...

[View in documentation](processing_smolvlm.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...s_available, is_vision_available, logging from ...video_utils import VideoInput   if is_vision_available():    ...

[View in documentation](processing_smolvlm.py_docs.md)

### `videos_kwargs`

Occurrences: 2

Context: ... "return_row_col_info": True,         },         "videos_kwargs": {             "return_metadata": True,         ...

[View in documentation](processing_smolvlm.py_docs.md)

### `vision_inputs`

Occurrences: 8

Context: ... = make_nested_list_of_images(images)             vision_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_smolvlm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... metadata.fps is None:                     logger.warning_once(                         "SmolVLM requires frame ...

[View in documentation](processing_smolvlm.py_docs.md)

