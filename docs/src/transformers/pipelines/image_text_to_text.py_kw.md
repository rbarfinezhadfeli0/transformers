# Keywords: image_text_to_text.py

**File**: `src/transformers/pipelines/image_text_to_text.py`
**Keywords extracted**: 99

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 1

Context: ...    """     Image-text-to-text pipeline using an `AutoModelForImageTextToText`. This pipeline generates text given an image and...

[View in documentation](image_text_to_text.py_docs.md)

### `Chat`

Occurrences: 9

Context: ...RS = 0     NEW_TEXT = 1     FULL_TEXT = 2   class Chat:     """This class is intended to just be used in...

[View in documentation](image_text_to_text.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...rt Any, Union, overload  from ..generation import GenerationConfig from ..processing_utils import ProcessingKwargs, ...

[View in documentation](image_text_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_text_to_text.py_docs.md)

### `Image`

Occurrences: 24

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_images, valid...

[View in documentation](image_text_to_text.py_docs.md)

### `ImageTextToTextPipeline`

Occurrences: 1

Context: ...ild_pipeline_init_args(has_processor=True)) class ImageTextToTextPipeline(Pipeline):     """     Image-text-to-text pipelin...

[View in documentation](image_text_to_text.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...License.  import enum from collections.abc import Iterable from typing import Any, Union, overload  from ..g...

[View in documentation](image_text_to_text.py_docs.md)

### `KeyDataset`

Occurrences: 2

Context: ...T_TO_TEXT_MAPPING_NAMES     from .pt_utils import KeyDataset  logger = logging.get_logger(__name__)  IMAGE_TOK...

[View in documentation](image_text_to_text.py_docs.md)

### `MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES     from .pt_utils import KeyDataset  logger = lo...

[View in documentation](image_text_to_text.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](image_text_to_text.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t GenerationConfig from ..processing_utils import ProcessingKwargs, Unpack from ..utils import (     add_end_docstri...

[View in documentation](image_text_to_text.py_docs.md)

### `ReturnType`

Occurrences: 9

Context: ...logger(__name__)  IMAGE_TOKEN = "<image>"   class ReturnType(enum.Enum):     TENSORS = 0     NEW_TEXT = 1     ...

[View in documentation](image_text_to_text.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ... and "content" in message):                 raise ValueError("When passing chat dicts as input, each dict must...

[View in documentation](image_text_to_text.py_docs.md)

### `__call__`

Occurrences: 10

Context: ...kwargs, postprocess_params      @overload     def __call__(         self,         image: Union[str, "Image.I...

[View in documentation](image_text_to_text.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...an messages in the same conversation."""      def __init__(         self, messages: dict, images: Union[str,...

[View in documentation](image_text_to_text.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...inputs_text          return model_inputs      def _forward(self, model_inputs, generate_kwargs=None):       ...

[View in documentation](image_text_to_text.py_docs.md)

### `_is_chat`

Occurrences: 3

Context: ...ast provide either text or images.")          def _is_chat(arg):             return isinstance(arg, (list, t...

[View in documentation](image_text_to_text.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...EL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES)      def _sanitize_parameters(         self,         max_new_tokens=None,      ...

[View in documentation](image_text_to_text.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...rocessingKwargs, Unpack from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,...

[View in documentation](image_text_to_text.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...                 inputs.messages,                 add_generation_prompt=not continue_final_message,                 conti...

[View in documentation](image_text_to_text.py_docs.md)

### `add_images_to_messages`

Occurrences: 2

Context: ... a 'role' and 'content' key.")         messages = add_images_to_messages(messages, images)          self.messages = messag...

[View in documentation](image_text_to_text.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... = self.processor.tokenizer.encode(stop_sequence, add_special_tokens=False)             if len(stop_sequence_ids) > 1:...

[View in documentation](image_text_to_text.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...istant"             model_inputs = self.processor.apply_chat_template(                 inputs.messages,                ...

[View in documentation](image_text_to_text.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](image_text_to_text.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ... if supported         if getattr(self.processor, "chat_template", None) is not None:             logger.warning_o...

[View in documentation](image_text_to_text.py_docs.md)

### `chat_templating`

Occurrences: 1

Context: ..., see https://huggingface.co/docs/transformers/en/chat_templating"             )          # support text only gener...

[View in documentation](image_text_to_text.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES)      ...

[View in documentation](image_text_to_text.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...n_tensors=None,         return_type=None,         clean_up_tokenization_spaces=None,         stop_sequence=None,         continu...

[View in documentation](image_text_to_text.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import enum from collections.abc import Iterable from typing import Any, Union, ov...

[View in documentation](image_text_to_text.py_docs.md)

### `content_type`

Occurrences: 3

Context: ...tent, dict):                 continue             content_type = content.get("type")             if content_type...

[View in documentation](image_text_to_text.py_docs.md)

### `continue_final_message`

Occurrences: 18

Context: ..._spaces=None,         stop_sequence=None,         continue_final_message=None,         skip_special_tokens=None,         *...

[View in documentation](image_text_to_text.py_docs.md)

### `decoded_input`

Occurrences: 3

Context: ...erated_texts = []             for text_generated, decoded_input in zip(generated_texts, decoded_inputs):         ...

[View in documentation](image_text_to_text.py_docs.md)

### `decoded_inputs`

Occurrences: 2

Context: ...al_tokens, **postprocess_kwargs         )         decoded_inputs = self.processor.post_process_image_text_to_text(...

[View in documentation](image_text_to_text.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...if "input_ids" in model_inputs else model_inputs["decoder_input_ids"]         )  # for decoder-only models          #...

[View in documentation](image_text_to_text.py_docs.md)

### `enum`

Occurrences: 2

Context: ...ions and # limitations under the License.  import enum from collections.abc import Iterable from typing ...

[View in documentation](image_text_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...."                 )             generate_kwargs["eos_token_id"] = stop_sequence_ids[0]         if generate_kwar...

[View in documentation](image_text_to_text.py_docs.md)

### `forward_kwargs`

Occurrences: 8

Context: ...*kwargs: Unpack[ProcessingKwargs],     ):         forward_kwargs = {}         preprocess_params = {}         postp...

[View in documentation](image_text_to_text.py_docs.md)

### `full_texts`

Occurrences: 3

Context: ... return_type == ReturnType.FULL_TEXT:             full_texts = []             for prompt_text, generated_text ...

[View in documentation](image_text_to_text.py_docs.md)

### `generate_kwargs`

Occurrences: 20

Context: ...       self,         max_new_tokens=None,         generate_kwargs=None,         timeout=None,         return_full_t...

[View in documentation](image_text_to_text.py_docs.md)

### `generated`

Occurrences: 7

Context: ...* (`str`, present when `return_text=True`) -- The generated text.             - **generated_token_ids** (`tor...

[View in documentation](image_text_to_text.py_docs.md)

### `generated_sequence`

Occurrences: 7

Context: ...ration_config"] = self.generation_config          generated_sequence = self.model.generate(**model_inputs, **generate_...

[View in documentation](image_text_to_text.py_docs.md)

### `generated_text`

Occurrences: 15

Context: .../raw/main/parrots.png", text="A photo of")     [{'generated_text': 'a photo of two birds'}]     ```      ```python...

[View in documentation](image_text_to_text.py_docs.md)

### `generated_texts`

Occurrences: 6

Context: ...skip_special_tokens is not None else True         generated_texts = self.processor.post_process_image_text_to_text(...

[View in documentation](image_text_to_text.py_docs.md)

### `generated_token_ids`

Occurrences: 3

Context: ...eturn a combination of both `generated_text` and `generated_token_ids`):              - **generated_text** (`str`, pres...

[View in documentation](image_text_to_text.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](image_text_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rom .pt_utils import KeyDataset  logger = logging.get_logger(__name__)  IMAGE_TOKEN = "<image>"   class Return...

[View in documentation](image_text_to_text.py_docs.md)

### `has_processor`

Occurrences: 1

Context: ...es   @add_end_docstrings(build_pipeline_init_args(has_processor=True)) class ImageTextToTextPipeline(Pipeline):  ...

[View in documentation](image_text_to_text.py_docs.md)

### `idx_images`

Occurrences: 5

Context: ...tance(images, str):         images = [images]     idx_images = 0     for message in messages:         for cont...

[View in documentation](image_text_to_text.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ... >>> pipe("https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png", text="A photo of")     [{'...

[View in documentation](image_text_to_text.py_docs.md)

### `image_url`

Occurrences: 7

Context: ...TGI chat format             elif content_type == "image_url":                 if isinstance(content.get("imag...

[View in documentation](image_text_to_text.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_images, valid_images   if is_torch_av...

[View in documentation](image_text_to_text.py_docs.md)

### `index_input_text`

Occurrences: 3

Context: ... input text in the generated text                 index_input_text = text_generated.find(decoded_input)             ...

[View in documentation](image_text_to_text.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...   prompt_text = model_inputs.pop("text")         input_ids = (             model_inputs["input_ids"] if "inp...

[View in documentation](image_text_to_text.py_docs.md)

### `input_text`

Occurrences: 8

Context: ...max_new_tokens=20, return_full_text=False)     [{'input_text': [{'role': 'user',         'content': [{'type': ...

[View in documentation](image_text_to_text.py_docs.md)

### `input_texts`

Occurrences: 9

Context: ...one,         **postprocess_kwargs,     ):         input_texts = model_outputs["prompt_text"]         input_text...

[View in documentation](image_text_to_text.py_docs.md)

### `inputs_text`

Occurrences: 3

Context: ...ages = None             text = inputs             inputs_text = inputs         else:             images = load_...

[View in documentation](image_text_to_text.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](image_text_to_text.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requires_backends, ) from .base...

[View in documentation](image_text_to_text.py_docs.md)

### `load_images`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_images, valid_images   if is_torch_available():     from...

[View in documentation](image_text_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 9

Context: ... the following default values will be used:     - max_new_tokens: 256      Example:      ```python     >>> from tr...

[View in documentation](image_text_to_text.py_docs.md)

### `model_inputs`

Occurrences: 12

Context: ...s.messages[-1]["role"] == "assistant"             model_inputs = self.processor.apply_chat_template(            ...

[View in documentation](image_text_to_text.py_docs.md)

### `model_outputs`

Occurrences: 4

Context: ..._ids}      def postprocess(         self,         model_outputs,         return_type=ReturnType.FULL_TEXT,       ...

[View in documentation](image_text_to_text.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES...

[View in documentation](image_text_to_text.py_docs.md)

### `new_generated_texts`

Occurrences: 4

Context: ...between the input and generated text)             new_generated_texts = []             for text_generated, decoded_inpu...

[View in documentation](image_text_to_text.py_docs.md)

### `new_text`

Occurrences: 3

Context: ...e end of the last message                         new_text = dict(prompt_text.messages[-1]["content"][-1].it...

[View in documentation](image_text_to_text.py_docs.md)

### `pipeline`

Occurrences: 20

Context: ...ss is intended to just be used internally in this pipeline and not exposed to users. We convert chats     to...

[View in documentation](image_text_to_text.py_docs.md)

### `pipeline_tag`

Occurrences: 1

Context: ...gingface.co/models](https://huggingface.co/models?pipeline_tag=image-text-to-text).     """      _load_processor...

[View in documentation](image_text_to_text.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This image-text to text pipeline can curren...

[View in documentation](image_text_to_text.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 2

Context: ...lse True         generated_texts = self.processor.post_process_image_text_to_text(             generated_sequence, skip_special_tok...

[View in documentation](image_text_to_text.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...t": prompt_text, "input_ids": input_ids}      def postprocess(         self,         model_outputs,         ret...

[View in documentation](image_text_to_text.py_docs.md)

### `postprocess_kwargs`

Occurrences: 3

Context: ...None,         skip_special_tokens=None,         **postprocess_kwargs,     ):         input_texts = model_outputs["prom...

[View in documentation](image_text_to_text.py_docs.md)

### `postprocess_params`

Occurrences: 6

Context: ...wargs = {}         preprocess_params = {}         postprocess_params = {}          # Preprocess params         preproc...

[View in documentation](image_text_to_text.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...mages": images, "text": text}, **kwargs)      def preprocess(self, inputs=None, timeout=None, continue_final_m...

[View in documentation](image_text_to_text.py_docs.md)

### `preprocess_params`

Occurrences: 5

Context: ...args],     ):         forward_kwargs = {}         preprocess_params = {}         postprocess_params = {}          # P...

[View in documentation](image_text_to_text.py_docs.md)

### `processing_kwargs`

Occurrences: 3

Context: ...one, timeout=None, continue_final_message=None, **processing_kwargs):         if isinstance(inputs, Chat):           ...

[View in documentation](image_text_to_text.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... from ..generation import GenerationConfig from ..processing_utils import ProcessingKwargs, Unpack from ..utils impo...

[View in documentation](image_text_to_text.py_docs.md)

### `prompt_text`

Occurrences: 14

Context: ...erate_kwargs is None else generate_kwargs         prompt_text = model_inputs.pop("text")         input_ids = ( ...

[View in documentation](image_text_to_text.py_docs.md)

### `pt_utils`

Occurrences: 1

Context: ...EL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES     from .pt_utils import KeyDataset  logger = logging.get_logger(__...

[View in documentation](image_text_to_text.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](image_text_to_text.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...",                 tokenize=True,                 return_dict=True,             )             model_inputs["tex...

[View in documentation](image_text_to_text.py_docs.md)

### `return_full_text`

Occurrences: 6

Context: ... ]     >>> pipe(text=messages, max_new_tokens=20, return_full_text=False)     [{'input_text': [{'role': 'user',     ...

[View in documentation](image_text_to_text.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...eout=None,         return_full_text=None,         return_tensors=None,         return_type=None,         clean_up_...

[View in documentation](image_text_to_text.py_docs.md)

### `return_text`

Occurrences: 3

Context: ...e`, the decoded text is not returned.             return_text (`bool`, *optional*):                 Returns the...

[View in documentation](image_text_to_text.py_docs.md)

### `return_type`

Occurrences: 12

Context: ...l_text=None,         return_tensors=None,         return_type=None,         clean_up_tokenization_spaces=None, ...

[View in documentation](image_text_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...one,         continue_final_message=None,         skip_special_tokens=None,         **kwargs: Unpack[ProcessingKwargs],...

[View in documentation](image_text_to_text.py_docs.md)

### `stop_sequence`

Occurrences: 3

Context: ...       clean_up_tokenization_spaces=None,         stop_sequence=None,         continue_final_message=None,       ...

[View in documentation](image_text_to_text.py_docs.md)

### `stop_sequence_ids`

Occurrences: 3

Context: ...        if stop_sequence is not None:             stop_sequence_ids = self.processor.tokenizer.encode(stop_sequence, ...

[View in documentation](image_text_to_text.py_docs.md)

### `text_generated`

Occurrences: 4

Context: ...         new_generated_texts = []             for text_generated, decoded_input in zip(generated_texts, decoded_in...

[View in documentation](image_text_to_text.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ns: 256      Example:      ```python     >>> from transformers import pipeline      >>> pipe = pipeline(task="im...

[View in documentation](image_text_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt enum from collections.abc import Iterable from typing import Any, Union, overload  from ..generation im...

[View in documentation](image_text_to_text.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...Image      from ..image_utils import load_images, valid_images   if is_torch_available():     from ..models.auto...

[View in documentation](image_text_to_text.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...en(stop_sequence_ids) > 1:                 logger.warning_once(                     "Stopping on a multiple toke...

[View in documentation](image_text_to_text.py_docs.md)

