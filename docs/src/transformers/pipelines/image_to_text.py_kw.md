# Keywords: image_to_text.py

**File**: `src/transformers/pipelines/image_to_text.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 1

Context: ...ine):     """     Image To Text pipeline using a `AutoModelForImageTextToText`. This pipeline predicts a caption for a given im...

[View in documentation](image_to_text.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...rt Any, Union, overload  from ..generation import GenerationConfig from ..utils import (     add_end_docstrings,    ...

[View in documentation](image_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_to_text.py_docs.md)

### `Image`

Occurrences: 12

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](image_to_text.py_docs.md)

### `ImageToTextPipeline`

Occurrences: 1

Context: ..._tokenizer=True, has_image_processor=True)) class ImageToTextPipeline(Pipeline):     """     Image To Text pipeline usi...

[View in documentation](image_to_text.py_docs.md)

### `MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](image_to_text.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](image_to_text.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...tokens" in generate_kwargs:                 raise ValueError(                     "`max_new_tokens` is defined...

[View in documentation](image_to_text.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...params, forward_params, {}      @overload     def __call__(self, inputs: Union[str, "Image.Image"], **kwargs...

[View in documentation](image_to_text.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig(         max_new_tokens=256,     )      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](image_to_text.py_docs.md)

### `_forward`

Occurrences: 2

Context: ...ds"] = None          return model_inputs      def _forward(self, model_inputs, **generate_kwargs):         #...

[View in documentation](image_to_text.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...EL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES)      def _sanitize_parameters(self, max_new_tokens=None, generate_kwargs=None, ...

[View in documentation](image_to_text.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...import GenerationConfig from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,...

[View in documentation](image_to_text.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...          input_ids = self.tokenizer(text=prompt, add_special_tokens=False).input_ids                 input_ids = [sel...

[View in documentation](image_to_text.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...d_params.update(generate_kwargs)          if self.assistant_model is not None:             forward_params["assistan...

[View in documentation](image_to_text.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ...nt_model"] = self.assistant_model         if self.assistant_tokenizer is not None:             forward_params["tokenize...

[View in documentation](image_to_text.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](image_to_text.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES)      ...

[View in documentation](image_to_text.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...t_ids                 input_ids = [self.tokenizer.cls_token_id] + input_ids                 input_ids = torch.te...

[View in documentation](image_to_text.py_docs.md)

### `forward_params`

Occurrences: 7

Context: ..._kwargs=None, prompt=None, timeout=None):         forward_params = {}         preprocess_params = {}          if p...

[View in documentation](image_to_text.py_docs.md)

### `generate_kwargs`

Occurrences: 10

Context: ...f _sanitize_parameters(self, max_new_tokens=None, generate_kwargs=None, prompt=None, timeout=None):         forward...

[View in documentation](image_to_text.py_docs.md)

### `generated_text`

Occurrences: 3

Context: .../Narsil/image_dummy/raw/main/parrots.png")     [{'generated_text': 'two birds are standing next to each other '}] ...

[View in documentation](image_to_text.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](image_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...MAGE_TEXT_TO_TEXT_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](image_to_text.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ...ings(build_pipeline_init_args(has_tokenizer=True, has_image_processor=True)) class ImageToTextPipeline(Pipeline):     "...

[View in documentation](image_to_text.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True, has_image_processor=True)) class ImageToTex...

[View in documentation](image_to_text.py_docs.md)

### `header_text`

Occurrences: 1

Context: ...model_inputs = self.image_processor(images=image, header_text=prompt, return_tensors="pt")                 mode...

[View in documentation](image_to_text.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...captioner("https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png")     [{'generated_text': 't...

[View in documentation](image_to_text.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ype == "git":                 model_inputs = self.image_processor(images=image, return_tensors="pt")               ...

[View in documentation](image_to_text.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     i...

[View in documentation](image_to_text.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...uts = model_inputs.to(self.dtype)                 input_ids = self.tokenizer(text=prompt, add_special_tokens=...

[View in documentation](image_to_text.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](image_to_text.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requires_backends, ) from .base...

[View in documentation](image_to_text.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     import torch      f...

[View in documentation](image_to_text.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...fig          inputs = model_inputs.pop(self.model.main_input_name)         model_outputs = self.model.generate(inpu...

[View in documentation](image_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ... the following default values will be used:     - max_new_tokens: 256      Example:      ```python     >>> from tr...

[View in documentation](image_to_text.py_docs.md)

### `model_inputs`

Occurrences: 24

Context: ...          if model_type == "git":                 model_inputs = self.image_processor(images=image, return_tenso...

[View in documentation](image_to_text.py_docs.md)

### `model_outputs`

Occurrences: 4

Context: ...el_inputs.pop(self.model.main_input_name)         model_outputs = self.model.generate(inputs, **model_inputs, **g...

[View in documentation](image_to_text.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... text generation."                 )              model_type = self.model.config.model_type              if mo...

[View in documentation](image_to_text.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES...

[View in documentation](image_to_text.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ... model_outputs):         records = []         for output_ids in model_outputs:             record = {         ...

[View in documentation](image_to_text.py_docs.md)

### `pipeline`

Occurrences: 15

Context: ...TextPipeline(Pipeline):     """     Image To Text pipeline using a `AutoModelForImageTextToText`. This pipel...

[View in documentation](image_to_text.py_docs.md)

### `pipeline_tag`

Occurrences: 1

Context: ...gingface.co/models](https://huggingface.co/models?pipeline_tag=image-to-text).     """      _pipeline_calls_gene...

[View in documentation](image_to_text.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This image to text pipeline can currently b...

[View in documentation](image_to_text.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...ate_kwargs)         return model_outputs      def postprocess(self, model_outputs):         records = []       ...

[View in documentation](image_to_text.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...eturn super().__call__(inputs, **kwargs)      def preprocess(self, image, prompt=None, timeout=None):         ...

[View in documentation](image_to_text.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...imeout=None):         forward_params = {}         preprocess_params = {}          if prompt is not None:             ...

[View in documentation](image_to_text.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](image_to_text.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...model_inputs = self.image_processor(images=image, return_tensors="pt")                 model_inputs = model_inputs...

[View in documentation](image_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...                  output_ids,                     skip_special_tokens=True,                 )             }            ...

[View in documentation](image_to_text.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...uts = model_inputs.to(self.dtype)                 text_inputs = self.tokenizer(prompt, return_tensors="pt")    ...

[View in documentation](image_to_text.py_docs.md)

### `torch`

Occurrences: 2

Context: ...t load_image  if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](image_to_text.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ns: 256      Example:      ```python     >>> from transformers import pipeline      >>> captioner = pipeline(mod...

[View in documentation](image_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Any, Union, overload  from ..generation im...

[View in documentation](image_to_text.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...        if prompt is not None:             logger.warning_once(                 "Passing `prompt` to the `image-...

[View in documentation](image_to_text.py_docs.md)

