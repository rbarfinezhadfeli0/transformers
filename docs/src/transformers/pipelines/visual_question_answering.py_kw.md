# Keywords: visual_question_answering.py

**File**: `src/transformers/pipelines/visual_question_answering.py`
**Keywords extracted**: 64

---

## Keyword Index

### `.pt_utils`

Occurrences: 2

Context: ...in dataset must be of type `transformers.pipelines.pt_utils.KeyDataset`                 Example:             ...

[View in documentation](visual_question_answering.py_docs.md)

### `AutoModelForVisualQuestionAnswering`

Occurrences: 1

Context: ..."     Visual Question Answering pipeline using a `AutoModelForVisualQuestionAnswering`. This pipeline is currently only     available i...

[View in documentation](visual_question_answering.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...rom typing import Union  from ..generation import GenerationConfig from ..utils import add_end_docstrings, is_torch_...

[View in documentation](visual_question_answering.py_docs.md)

### `Image`

Occurrences: 13

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](visual_question_answering.py_docs.md)

### `KeyDataset`

Occurrences: 7

Context: ...ANSWERING_MAPPING_NAMES     from .pt_utils import KeyDataset  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](visual_question_answering.py_docs.md)

### `MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING_NAMES     from .pt_utils import KeyDataset  logger = lo...

[View in documentation](visual_question_answering.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...e, is_vision_available, logging from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](visual_question_answering.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... This pipeline is currently only     available in PyTorch.      Unless the model you're using explicitly se...

[View in documentation](visual_question_answering.py_docs.md)

### `Union`

Occurrences: 2

Context: ...from typing import Union  from ..generation import GenerationConfig from ....

[View in documentation](visual_question_answering.py_docs.md)

### `VisualQuestionAnsweringPipeline`

Occurrences: 1

Context: ..._tokenizer=True, has_image_processor=True)) class VisualQuestionAnsweringPipeline(Pipeline):     """     Visual Question Answering ...

[View in documentation](visual_question_answering.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...rams, forward_params, postprocess_params      def __call__(         self,         image: Union["Image.Image"...

[View in documentation](visual_question_answering.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig(         max_new_tokens=256,     )      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](visual_question_answering.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...ge_features)         return model_inputs      def _forward(self, model_inputs, **generate_kwargs):         i...

[View in documentation](visual_question_answering.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...VISUAL_QUESTION_ANSWERING_MAPPING_NAMES)      def _sanitize_parameters(self, top_k=None, padding=None, truncation=None, ...

[View in documentation](visual_question_answering.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...ation import GenerationConfig from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging...

[View in documentation](visual_question_answering.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...    forward_params = {}         if getattr(self, "assistant_model", None) is not None:             forward_params["...

[View in documentation](visual_question_answering.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ... = self.assistant_model         if getattr(self, "assistant_tokenizer", None) is not None:             forward_params["...

[View in documentation](visual_question_answering.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...on_available, logging from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](visual_question_answering.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...inputs, **generate_kwargs):         if self.model.can_generate():             # User-defined `generation_config`...

[View in documentation](visual_question_answering.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   super().__init__(*args, **kwargs)         self.check_model_type(MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING_NAMES...

[View in documentation](visual_question_answering.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...vqa")     >>> image_url = "https://huggingface.co/datasets/Narsil/image_dummy/raw/main/lena.png"     >>> ora...

[View in documentation](visual_question_answering.py_docs.md)

### `forward_params`

Occurrences: 5

Context: ...     postprocess_params["top_k"] = top_k          forward_params = {}         if getattr(self, "assistant_model", ...

[View in documentation](visual_question_answering.py_docs.md)

### `generate_kwargs`

Occurrences: 4

Context: ...el_inputs      def _forward(self, model_inputs, **generate_kwargs):         if self.model.can_generate():          ...

[View in documentation](visual_question_answering.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](visual_question_answering.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rom .pt_utils import KeyDataset  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](visual_question_answering.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ...ings(build_pipeline_init_args(has_tokenizer=True, has_image_processor=True)) class VisualQuestionAnsweringPipeline(Pipe...

[View in documentation](visual_question_answering.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True, has_image_processor=True)) class VisualQues...

[View in documentation](visual_question_answering.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...age_url = "https://huggingface.co/datasets/Narsil/image_dummy/raw/main/lena.png"     >>> oracle(question="What ...

[View in documentation](visual_question_answering.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...         truncation=truncation,         )         image_features = self.image_processor(images=image, return_tenso...

[View in documentation](visual_question_answering.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...uncation,         )         image_features = self.image_processor(images=image, return_tensors="pt")         image_...

[View in documentation](visual_question_answering.py_docs.md)

### `image_url`

Occurrences: 5

Context: ...(model="dandelin/vilt-b32-finetuned-vqa")     >>> image_url = "https://huggingface.co/datasets/Narsil/image_d...

[View in documentation](visual_question_answering.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     f...

[View in documentation](visual_question_answering.py_docs.md)

### `is_dataset`

Occurrences: 3

Context: ... by the model for that label.         """         is_dataset = isinstance(image, KeyDataset)         is_image_...

[View in documentation](visual_question_answering.py_docs.md)

### `is_image_batch`

Occurrences: 3

Context: ...s_dataset = isinstance(image, KeyDataset)         is_image_batch = isinstance(image, list) and all(isinstance(item...

[View in documentation](visual_question_answering.py_docs.md)

### `is_question_batch`

Occurrences: 3

Context: ...m, (Image.Image, str)) for item in image)         is_question_batch = isinstance(question, list) and all(isinstance(i...

[View in documentation](visual_question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ionConfig from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging from .base import P...

[View in documentation](visual_question_answering.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ls import add_end_docstrings, is_torch_available, is_vision_available, logging from .base import Pipeline, build_pipeli...

[View in documentation](visual_question_answering.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...yDataset                 >>> from datasets import load_dataset                  >>> dataset = load_dataset("dete...

[View in documentation](visual_question_answering.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     from ..models.auto....

[View in documentation](visual_question_answering.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ... the following default values will be used:     - max_new_tokens: 256      Example:      ```python     >>> from tr...

[View in documentation](visual_question_answering.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...d_image(inputs["image"], timeout=timeout)         model_inputs = self.tokenizer(             inputs["question"],...

[View in documentation](visual_question_answering.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...on_config"] = self.generation_config              model_outputs = self.model.generate(**model_inputs, **generate_...

[View in documentation](visual_question_answering.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPIN...

[View in documentation](visual_question_answering.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...   else:             if top_k > self.model.config.num_labels:                 top_k = self.model.config.num_la...

[View in documentation](visual_question_answering.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...                 {"answer": self.tokenizer.decode(output_ids, skip_special_tokens=True).strip()}              ...

[View in documentation](visual_question_answering.py_docs.md)

### `pipeline`

Occurrences: 18

Context: ...(Pipeline):     """     Visual Question Answering pipeline using a `AutoModelForVisualQuestionAnswering`. Th...

[View in documentation](visual_question_answering.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This visual question answering pipeline can...

[View in documentation](visual_question_answering.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def postprocess(self, model_outputs, top_k=5):         if self.mo...

[View in documentation](visual_question_answering.py_docs.md)

### `postprocess_params`

Occurrences: 3

Context: ...meout=None, **kwargs):         preprocess_params, postprocess_params = {}, {}         if padding is not None:         ...

[View in documentation](visual_question_answering.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...inputs, **kwargs)         return results      def preprocess(self, inputs, padding=False, truncation=False, ti...

[View in documentation](visual_question_answering.py_docs.md)

### `preprocess_params`

Occurrences: 5

Context: ...truncation=None, timeout=None, **kwargs):         preprocess_params, postprocess_params = {}, {}         if padding i...

[View in documentation](visual_question_answering.py_docs.md)

### `pt_utils`

Occurrences: 3

Context: ...VISUAL_QUESTION_ANSWERING_MAPPING_NAMES     from .pt_utils import KeyDataset  logger = logging.get_logger(__...

[View in documentation](visual_question_answering.py_docs.md)

### `question_image_pairs`

Occurrences: 3

Context: ...or is_dataset) and is_question_batch:             question_image_pairs = []             for q in question:              ...

[View in documentation](visual_question_answering.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...izer(             inputs["question"],             return_tensors="pt",             padding=padding,             tr...

[View in documentation](visual_question_answering.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...     {"answer": self.tokenizer.decode(output_ids, skip_special_tokens=True).strip()}                 for output_ids in ...

[View in documentation](visual_question_answering.py_docs.md)

### `top_k`

Occurrences: 12

Context: ...uestion="What is she wearing ?", image=image_url, top_k=1)     [{'score': 0.948, 'answer': 'hat'}]      >...

[View in documentation](visual_question_answering.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ns: 256      Example:      ```python     >>> from transformers import pipeline      >>> oracle = pipeline(model=...

[View in documentation](visual_question_answering.py_docs.md)

### `transformers.pipelines.pt_utils`

Occurrences: 2

Context: ...r dataset: the passed in dataset must be of type `transformers.pipelines.pt_utils.KeyDataset`                 Example:             ...

[View in documentation](visual_question_answering.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Union  from ..generation import Generation...

[View in documentation](visual_question_answering.py_docs.md)

