# Keywords: processing_idefics.py

**File**: `src/transformers/models/idefics/processing_idefics.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AutoProcessor`

Occurrences: 1

Context: ... = "HuggingFaceM4/idefics-9b"         processor = AutoProcessor.from_pretrained(checkpoint)         url = "https:...

[View in documentation](processing_idefics.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...urlparse  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_idefics.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_idefics.py_docs.md)

### `IdeficsImageProcessor`

Occurrences: 4

Context: ...csProcessor`] offers all the functionalities of [`IdeficsImageProcessor`] and [`LlamaTokenizerFast`]. See     the docstri...

[View in documentation](processing_idefics.py_docs.md)

### `IdeficsProcessor`

Occurrences: 5

Context: ...eturn all([result.scheme, result.netloc])   class IdeficsProcessor(ProcessorMixin):     r"""     Constructs a IDEFIC...

[View in documentation](processing_idefics.py_docs.md)

### `IdeficsProcessorKwargs`

Occurrences: 3

Context: ...dd_end_of_utterance_token: Optional[bool]   class IdeficsProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_idefics.py_docs.md)

### `IdeficsTextKwargs`

Occurrences: 2

Context: ...   import torch   IMAGE_TOKEN = "<image>"   class IdeficsTextKwargs(TextKwargs, total=False):     add_eos_token: Opti...

[View in documentation](processing_idefics.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import (     ProcessingK...

[View in documentation](processing_idefics.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...w, h), scale=(0.9, 1.0), interpolation=transforms.InterpolationMode.BICUBIC                 ),                 transf...

[View in documentation](processing_idefics.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 3

Context: ...unctionalities of [`IdeficsImageProcessor`] and [`LlamaTokenizerFast`]. See     the docstring of [`~IdeficsProcessor._...

[View in documentation](processing_idefics.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...cessor class for IDEFICS. """  from typing import Optional, Union from urllib.parse import urlparse  from .....

[View in documentation](processing_idefics.py_docs.md)

### `PreTokenizedInput`

Occurrences: 4

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_idefics.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ... ImageInput from ...processing_utils import (     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ...

[View in documentation](processing_idefics.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ocessing_utils import (     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenizati...

[View in documentation](processing_idefics.py_docs.md)

### `RandomResizedCrop`

Occurrences: 1

Context: ...Compose(             [                 transforms.RandomResizedCrop(                     (w, h), scale=(0.9, 1.0), in...

[View in documentation](processing_idefics.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...oc section.             return_tensors (`str` or `TensorType`, *optional*, defaults to `TensorType.PYTORCH`): ...

[View in documentation](processing_idefics.py_docs.md)

### `TextInput`

Occurrences: 6

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_t...

[View in documentation](processing_idefics.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...t (     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_idefics.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...BIC                 ),                 transforms.ToTensor(),                 transforms.Normalize(mean=self...

[View in documentation](processing_idefics.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...mages is None and text is None:             raise ValueError("You need to specify either `text` or `images` an...

[View in documentation](processing_idefics.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...t`]. See     the docstring of [`~IdeficsProcessor.__call__`] and [`~IdeficsProcessor.decode`] for more infor...

[View in documentation](processing_idefics.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...en representing end of utterance     """      def __init__(self, image_processor, tokenizer=None, image_size...

[View in documentation](processing_idefics.py_docs.md)

### `add_end_of_utterance_token`

Occurrences: 8

Context: ...tal=False):     add_eos_token: Optional[bool]     add_end_of_utterance_token: Optional[bool]   class IdeficsProcessorKwargs(Pr...

[View in documentation](processing_idefics.py_docs.md)

### `add_eos_token`

Occurrences: 5

Context: ...s IdeficsTextKwargs(TextKwargs, total=False):     add_eos_token: Optional[bool]     add_end_of_utterance_token: O...

[View in documentation](processing_idefics.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": False,             "padding": "longest",       ...

[View in documentation](processing_idefics.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...rance>" in self.tokenizer.special_tokens_map.get("additional_special_tokens", [])         )      def __call__(         self, ...

[View in documentation](processing_idefics.py_docs.md)

### `all_attention_masks`

Occurrences: 2

Context: ...   all_texts = text_encoding["input_ids"]         all_attention_masks = text_encoding["attention_mask"]          # max_...

[View in documentation](processing_idefics.py_docs.md)

### `all_images`

Occurrences: 5

Context: ...en + fake_token          all_prompts = []         all_images = []         for sample in prompts:             #...

[View in documentation](processing_idefics.py_docs.md)

### `all_prompts`

Occurrences: 3

Context: ...rn fake_token + image_token + fake_token          all_prompts = []         all_images = []         for sample i...

[View in documentation](processing_idefics.py_docs.md)

### `all_texts`

Occurrences: 2

Context: ..._prompts, **output_kwargs["text_kwargs"])         all_texts = text_encoding["input_ids"]         all_attentio...

[View in documentation](processing_idefics.py_docs.md)

### `at_least_one_image`

Occurrences: 2

Context: ... max_num_images = max(1, max_num_images)          at_least_one_image = sum(len(x) for x in all_images) > 0         out...

[View in documentation](processing_idefics.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...s:             a dict with entries: `input_ids`, `attention_mask`, `pixel_values`, `image_attention_mask` which ca...

[View in documentation](processing_idefics.py_docs.md)

### `attn_mask`

Occurrences: 3

Context: ...1         incremental_mask[negatives] = 0         attn_mask = torch.nn.functional.one_hot(incremental_mask, n...

[View in documentation](processing_idefics.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ax_length=100)         generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](processing_idefics.py_docs.md)

### `batch_idx`

Occurrences: 14

Context: ...    eod_token_id = tokenizer.eos_token_id     for batch_idx in range(input_ids.size(0)):         count = -1  ...

[View in documentation](processing_idefics.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...ith <s>             full_text = f"{self.tokenizer.bos_token}"              # an image can either be an image ...

[View in documentation](processing_idefics.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "add_eos_token": False,         },         "common_kwargs": {"return_tensors": "pt"},     }   # copied from...

[View in documentation](processing_idefics.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...ds, fill_value=-1)     image_token_id = tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)     eod_token_id = tokenizer.eos_tok...

[View in documentation](processing_idefics.py_docs.md)

### `current_images`

Occurrences: 5

Context: ...s = min(image_count, max_num_images)              current_images = extracted_images[:local_max_num_images]        ...

[View in documentation](processing_idefics.py_docs.md)

### `default_image_dims`

Occurrences: 2

Context: ...okens_to_ids(IMAGE_TOKEN)         )          self.default_image_dims = (             self.image_processor.image_num_ch...

[View in documentation](processing_idefics.py_docs.md)

### `end_of_utterance`

Occurrences: 2

Context: ...ned_with_end_of_utterance_token = (             "<end_of_utterance>" in self.tokenizer.special_tokens_map.get("addit...

[View in documentation](processing_idefics.py_docs.md)

### `end_of_utterance_token`

Occurrences: 3

Context: ...d_image>"         image_token = "<image>"         end_of_utterance_token = "<end_of_utterance>"          def image_tokens(...

[View in documentation](processing_idefics.py_docs.md)

### `eod_token_id`

Occurrences: 3

Context: ... tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)     eod_token_id = tokenizer.eos_token_id     for batch_idx in ran...

[View in documentation](processing_idefics.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...oken:                 full_text += self.tokenizer.eos_token              image_objects = self.image_processor...

[View in documentation](processing_idefics.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ..._to_ids(IMAGE_TOKEN)     eod_token_id = tokenizer.eos_token_id     for batch_idx in range(input_ids.size(0)):   ...

[View in documentation](processing_idefics.py_docs.md)

### `extracted_images`

Occurrences: 2

Context: ...ks = []          for text_single, attention_mask, extracted_images in zip(all_texts, all_attention_masks, all_images...

[View in documentation](processing_idefics.py_docs.md)

### `fake_token`

Occurrences: 4

Context: ...rompts):             prompts = [prompts]          fake_token = "<fake_token_around_image>"         image_token...

[View in documentation](processing_idefics.py_docs.md)

### `fake_token_around_image`

Occurrences: 7

Context: ... the processor encounters an image it'll inject `<fake_token_around_image><image><fake_token_around_image>`         entry i...

[View in documentation](processing_idefics.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ... Union from urllib.parse import urlparse  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_idefics.py_docs.md)

### `fetch_images`

Occurrences: 2

Context: ...4777.jpg"         img = processor.image_processor.fetch_images([url])[0]          prompts = [             "User:...

[View in documentation](processing_idefics.py_docs.md)

### `fill_value`

Occurrences: 2

Context: ...image_attention_mask = torch.full_like(input_ids, fill_value=-1)     next_image_attention_mask = torch.full_li...

[View in documentation](processing_idefics.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...eM4/idefics-9b"         processor = AutoProcessor.from_pretrained(checkpoint)         url = "https://hips.hearstapp...

[View in documentation](processing_idefics.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...ids, tokenizer):     image_attention_mask = torch.full_like(input_ids, fill_value=-1)     next_image_attentio...

[View in documentation](processing_idefics.py_docs.md)

### `full_text`

Occurrences: 7

Context: ... trained on samples starting with <s>             full_text = f"{self.tokenizer.bos_token}"              # an...

[View in documentation](processing_idefics.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...cessor(text=prompts, return_tensors="pt")         generated_ids = model.generate(**inputs, max_length=100)       ...

[View in documentation](processing_idefics.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ... model.generate(**inputs, max_length=100)         generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](processing_idefics.py_docs.md)

### `image_attention_mask`

Occurrences: 13

Context: ...or_packed_input_ids_pt(input_ids, tokenizer):     image_attention_mask = torch.full_like(input_ids, fill_value=-1)     n...

[View in documentation](processing_idefics.py_docs.md)

### `image_attention_mask_for_packed_input_ids`

Occurrences: 2

Context: ...attn_mask   # copied from m4.training.packing def image_attention_mask_for_packed_input_ids(input_ids, tokenizer, return_tensors):     if ret...

[View in documentation](processing_idefics.py_docs.md)

### `image_attention_mask_for_packed_input_ids_pt`

Occurrences: 2

Context: ...s):     if return_tensors == "pt":         return image_attention_mask_for_packed_input_ids_pt(input_ids, tokenizer)   def image_attention_mask_...

[View in documentation](processing_idefics.py_docs.md)

### `image_count`

Occurrences: 2

Context: ...       padded_input_ids = text_single             image_count = padded_input_ids.count(self.image_token_id)    ...

[View in documentation](processing_idefics.py_docs.md)

### `image_list`

Occurrences: 2

Context: ...te `prompts`                 prompts = [[sample, *image_list] for image_list, sample in zip(images, text)]    ...

[View in documentation](processing_idefics.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...),                 transforms.Normalize(mean=self.image_mean, std=self.image_std),             ]         )    ...

[View in documentation](processing_idefics.py_docs.md)

### `image_num_channels`

Occurrences: 1

Context: ...t_image_dims = (             self.image_processor.image_num_channels,             self.image_processor.image_size,    ...

[View in documentation](processing_idefics.py_docs.md)

### `image_objects`

Occurrences: 6

Context: ...ything else is a verbatim prompt text             image_objects = []             last_was_image = False          ...

[View in documentation](processing_idefics.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...decode`] for more information.      Args:         image_processor (`IdeficsImageProcessor`):             An instanc...

[View in documentation](processing_idefics.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_idefics.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...ast`]. The tokenizer is a required input.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](processing_idefics.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ansforms.Normalize(mean=self.image_mean, std=self.image_std),             ]         )         inputs = proces...

[View in documentation](processing_idefics.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...image_token_id             if hasattr(tokenizer, "image_token")             else tokenizer.convert_tokens_to_id...

[View in documentation](processing_idefics.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...k = torch.full_like(input_ids, fill_value=-1)     image_token_id = tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)   ...

[View in documentation](processing_idefics.py_docs.md)

### `image_tokens`

Occurrences: 3

Context: ...terance_token = "<end_of_utterance>"          def image_tokens(last_was_image):             if last_was_image:  ...

[View in documentation](processing_idefics.py_docs.md)

### `image_transform`

Occurrences: 2

Context: ...    To do training do:          ```python         image_transform = transforms.Compose(             [              ...

[View in documentation](processing_idefics.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_idefics.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(image_objects, **output_kwargs["images_kwargs"])              all_prompts.append(full_text)    ...

[View in documentation](processing_idefics.py_docs.md)

### `incremental_mask`

Occurrences: 6

Context: ....packing def incremental_to_binary_attention_mask(incremental_mask, return_tensors, num_classes=-1):     # Set eleme...

[View in documentation](processing_idefics.py_docs.md)

### `incremental_to_binary_attention_mask`

Occurrences: 2

Context: ..."},     }   # copied from m4.training.packing def incremental_to_binary_attention_mask(incremental_mask, return_tensors, num_classes=-1)...

[View in documentation](processing_idefics.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          add_eos...

[View in documentation](processing_idefics.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...ing def image_attention_mask_for_packed_input_ids(input_ids, tokenizer, return_tensors):     if return_tensor...

[View in documentation](processing_idefics.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_torch_available():     import torch   IMA...

[View in documentation](processing_idefics.py_docs.md)

### `is_url`

Occurrences: 2

Context: ...e_attention_mask, next_image_attention_mask   def is_url(string):     """Checks if the passed string conta...

[View in documentation](processing_idefics.py_docs.md)

### `last_was_image`

Occurrences: 9

Context: ... = "<end_of_utterance>"          def image_tokens(last_was_image):             if last_was_image:                 ...

[View in documentation](processing_idefics.py_docs.md)

### `last_was_text`

Occurrences: 3

Context: ...[]             last_was_image = False             last_was_text = False             for i, item in enumerate(samp...

[View in documentation](processing_idefics.py_docs.md)

### `local_max_num_images`

Occurrences: 2

Context: ..._input_ids.count(self.image_token_id)             local_max_num_images = min(image_count, max_num_images)              c...

[View in documentation](processing_idefics.py_docs.md)

### `m4.training.packing`

Occurrences: 2

Context: ...: {"return_tensors": "pt"},     }   # copied from m4.training.packing def incremental_to_binary_attention_mask(incremen...

[View in documentation](processing_idefics.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...         generated_ids = model.generate(**inputs, max_length=100)         generated_text = processor.batch_dec...

[View in documentation](processing_idefics.py_docs.md)

### `max_num_images`

Occurrences: 8

Context: ...asks = text_encoding["attention_mask"]          # max_num_images has to be at least 1 even when there are no image...

[View in documentation](processing_idefics.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...k,             }         )      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_idefics.py_docs.md)

### `next_image_attention_mask`

Occurrences: 8

Context: ...k = torch.full_like(input_ids, fill_value=-1)     next_image_attention_mask = torch.full_like(input_ids, fill_value=-1)     i...

[View in documentation](processing_idefics.py_docs.md)

### `non_negative_indices`

Occurrences: 3

Context: ...mage_attention_mask[batch_idx][idx] = -1          non_negative_indices = next_image_attention_mask[batch_idx] != -1     ...

[View in documentation](processing_idefics.py_docs.md)

### `num_classes`

Occurrences: 7

Context: ..._attention_mask(incremental_mask, return_tensors, num_classes=-1):     # Set elements >= num_classes to -1     ...

[View in documentation](processing_idefics.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...ives] = 0         attn_mask = torch.nn.functional.one_hot(incremental_mask, num_classes=num_classes)       ...

[View in documentation](processing_idefics.py_docs.md)

### `output_attention_masks`

Occurrences: 5

Context: ...input_ids = []         output_images = []         output_attention_masks = []          for text_single, attention_mask, ex...

[View in documentation](processing_idefics.py_docs.md)

### `output_images`

Occurrences: 5

Context: ...images) > 0         output_input_ids = []         output_images = []         output_attention_masks = []         ...

[View in documentation](processing_idefics.py_docs.md)

### `output_input_ids`

Occurrences: 8

Context: ...age = sum(len(x) for x in all_images) > 0         output_input_ids = []         output_images = []         output_at...

[View in documentation](processing_idefics.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...       prompts = list(zip(images, text))          output_kwargs = self._merge_kwargs(             IdeficsProcesso...

[View in documentation](processing_idefics.py_docs.md)

### `padded_image_tensor`

Occurrences: 4

Context: ...   if return_tensors == "pt":                     padded_image_tensor = torch.zeros(max_num_images, *current_images.siz...

[View in documentation](processing_idefics.py_docs.md)

### `padded_input_ids`

Occurrences: 3

Context: ...ts, all_attention_masks, all_images):             padded_input_ids = text_single             image_count = padded_in...

[View in documentation](processing_idefics.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...ict with entries: `input_ids`, `attention_mask`, `pixel_values`, `image_attention_mask` which can be            ...

[View in documentation](processing_idefics.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import (     ProcessingKwargs,     ProcessorMixin...

[View in documentation](processing_idefics.py_docs.md)

### `return_tensors`

Occurrences: 18

Context: ...en": False,         },         "common_kwargs": {"return_tensors": "pt"},     }   # copied from m4.training.packin...

[View in documentation](processing_idefics.py_docs.md)

### `seen_eod`

Occurrences: 8

Context: ...ge(input_ids.size(0)):         count = -1         seen_eod = False         for idx, token_id in enumerate(in...

[View in documentation](processing_idefics.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         ```          In this example the...

[View in documentation](processing_idefics.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...           "<end_of_utterance>" in self.tokenizer.special_tokens_map.get("additional_special_tokens", [])         )   ...

[View in documentation](processing_idefics.py_docs.md)

### `text_encoding`

Occurrences: 3

Context: ...text_kwargs"].pop("return_tensors", "pt")         text_encoding = self.tokenizer(all_prompts, **output_kwargs["te...

[View in documentation](processing_idefics.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: IdeficsTextKwargs     _defaults = {         "tex...

[View in documentation](processing_idefics.py_docs.md)

### `text_single`

Occurrences: 2

Context: ...         output_attention_masks = []          for text_single, attention_mask, extracted_images in zip(all_text...

[View in documentation](processing_idefics.py_docs.md)

### `token_id`

Occurrences: 6

Context: ...nt = -1         seen_eod = False         for idx, token_id in enumerate(input_ids[batch_idx]):             i...

[View in documentation](processing_idefics.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...essorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_idefics.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             IdeficsProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_idefics.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_idefics.py_docs.md)

### `tokenizer_was_trained_with_end_of_utterance_token`

Occurrences: 2

Context: ...age_processor.image_size,         )          self.tokenizer_was_trained_with_end_of_utterance_token = (             "<end_of_utterance>" in self.toke...

[View in documentation](processing_idefics.py_docs.md)

### `torch`

Occurrences: 14

Context: ...h_available   if is_torch_available():     import torch   IMAGE_TOKEN = "<image>"   class IdeficsTextKwar...

[View in documentation](processing_idefics.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """ Processor class for IDEFICS. """  from typing import Optional, Union from urllib.parse import u...

[View in documentation](processing_idefics.py_docs.md)

### `urllib.parse`

Occurrences: 1

Context: ...ICS. """  from typing import Optional, Union from urllib.parse import urlparse  from ...feature_extraction_utils...

[View in documentation](processing_idefics.py_docs.md)

### `urlparse`

Occurrences: 2

Context: ...g import Optional, Union from urllib.parse import urlparse  from ...feature_extraction_utils import BatchFea...

[View in documentation](processing_idefics.py_docs.md)

### `which`

Occurrences: 4

Context: ...xin):     r"""     Constructs a IDEFICS processor which wraps a LLama tokenizer and IDEFICS image process...

[View in documentation](processing_idefics.py_docs.md)

