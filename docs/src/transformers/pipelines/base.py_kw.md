# Keywords: base.py

**File**: `src/transformers/pipelines/base.py`
**Keywords extracted**: 258

---

## Keyword Index

### `ArgumentHandler`

Occurrences: 2

Context: ...lf.task = task         self.model = model   class ArgumentHandler(ABC):     """     Base interface for handling arg...

[View in documentation](base.py_docs.md)

### `AutoConfig`

Occurrences: 4

Context: ...elcard import ModelCard from ..models.auto import AutoConfig, AutoTokenizer from ..processing_utils import Pro...

[View in documentation](base.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t ModelCard from ..models.auto import AutoConfig, AutoTokenizer from ..processing_utils import ProcessorMixin fro...

[View in documentation](base.py_docs.md)

### `BaseImageProcessor`

Occurrences: 5

Context: ...rationConfig from ..image_processing_utils import BaseImageProcessor from ..modelcard import ModelCard from ..models.a...

[View in documentation](base.py_docs.md)

### `ChunkPipeline`

Occurrences: 3

Context: ...postprocess_params)         elif isinstance(self, ChunkPipeline):             return next(                 iter( ...

[View in documentation](base.py_docs.md)

### `CsvPipelineDataFormat`

Occurrences: 2

Context: ...         elif format == "csv":             return CsvPipelineDataFormat(output_path, input_path, column, overwrite=overwr...

[View in documentation](base.py_docs.md)

### `DataLoader`

Occurrences: 7

Context: ...    import torch     from torch.utils.data import DataLoader, Dataset      from ..modeling_utils import PreTra...

[View in documentation](base.py_docs.md)

### `DictReader`

Occurrences: 1

Context: ...f.input_path, "r") as f:             reader = csv.DictReader(f)             for row in reader:                ...

[View in documentation](base.py_docs.md)

### `DictWriter`

Occurrences: 1

Context: ...   if len(data) > 0:                 writer = csv.DictWriter(f, list(data[0].keys()))                 writer.w...

[View in documentation](base.py_docs.md)

### `FeatureExtractionPipeline`

Occurrences: 1

Context: ...e below).      Some pipeline, like for instance [`FeatureExtractionPipeline`] (`'feature-extraction'`) output large tensor ob...

[View in documentation](base.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...eTrainedFeatureExtractor from ..generation import GenerationConfig from ..image_processing_utils import BaseImagePro...

[View in documentation](base.py_docs.md)

### `GeneratorType`

Occurrences: 1

Context: ...)         is_generator = isinstance(inputs, types.GeneratorType)         is_list = isinstance(inputs, list)      ...

[View in documentation](base.py_docs.md)

### `GenericTensor`

Occurrences: 4

Context: ...ble,     is_torch_xpu_available,     logging, )   GenericTensor = Union[list["GenericTensor"], "torch.Tensor"]  i...

[View in documentation](base.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](base.py_docs.md)

### `ImageSegmentationPipeline`

Occurrences: 1

Context: ...patible change, if users called                 # ImageSegmentationPipeline(.., feature_extractor=MyFeatureExtractor())      ...

[View in documentation](base.py_docs.md)

### `JsonPipelineDataFormat`

Occurrences: 2

Context: ..."         if format == "json":             return JsonPipelineDataFormat(output_path, input_path, column, overwrite=overwr...

[View in documentation](base.py_docs.md)

### `KeyError`

Occurrences: 4

Context: ...rwrite=overwrite)         else:             raise KeyError(f"Unknown reader {format} (Available reader are j...

[View in documentation](base.py_docs.md)

### `ModelCard`

Occurrences: 3

Context: ...import BaseImageProcessor from ..modelcard import ModelCard from ..models.auto import AutoConfig, AutoTokeniz...

[View in documentation](base.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...ort PreTrainedTokenizer from ..utils import (     ModelOutput,     PushToHubMixin,     add_end_docstrings,     ...

[View in documentation](base.py_docs.md)

### `MyFeatureExtractor`

Occurrences: 1

Context: ...# ImageSegmentationPipeline(.., feature_extractor=MyFeatureExtractor())                 # then we should keep working ...

[View in documentation](base.py_docs.md)

### `NotImplementedError`

Occurrences: 9

Context: ...ef __call__(self, *args, **kwargs):         raise NotImplementedError()   class PipelineDataFormat:     """     Base cl...

[View in documentation](base.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...      self,         save_directory: Union[str, os.PathLike],         safe_serialization: bool = True,       ...

[View in documentation](base.py_docs.md)

### `PeftModel`

Occurrences: 1

Context: ...e-extraction": ["PeftModelForFeatureExtraction", "PeftModel"],     "question-answering": ["PeftModelForQuesti...

[View in documentation](base.py_docs.md)

### `PeftModelForFeatureExtraction`

Occurrences: 1

Context: ...rQuestionAnswering"],     "feature-extraction": ["PeftModelForFeatureExtraction", "PeftModel"],     "question-answering": ["PeftM...

[View in documentation](base.py_docs.md)

### `PeftModelForQuestionAnswering`

Occurrences: 3

Context: ...FT_TASKS = {     "document-question-answering": ["PeftModelForQuestionAnswering"],     "feature-extraction": ["PeftModelForFeatur...

[View in documentation](base.py_docs.md)

### `PeftModelForSequenceClassification`

Occurrences: 3

Context: ...ModelForSeq2SeqLM"],     "text-classification": ["PeftModelForSequenceClassification"],     "sentiment-analysis": ["PeftModelForSequen...

[View in documentation](base.py_docs.md)

### `PeftModelForTokenClassification`

Occurrences: 2

Context: ...ModelForCausalLM"],     "token-classification": ["PeftModelForTokenClassification"],     "ner": ["PeftModelForTokenClassification"]...

[View in documentation](base.py_docs.md)

### `PipedPipelineDataFormat`

Occurrences: 2

Context: ...        elif format == "pipe":             return PipedPipelineDataFormat(output_path, input_path, column, overwrite=overwr...

[View in documentation](base.py_docs.md)

### `Pipeline`

Occurrences: 15

Context: ...ture_extractor is None:         raise ValueError("Pipeline without tokenizer or feature_extractor cannot do ...

[View in documentation](base.py_docs.md)

### `PipelineChunkIterator`

Occurrences: 2

Context: ... transformers.pipelines.pt_utils import (         PipelineChunkIterator,         PipelineDataset,         PipelineIterato...

[View in documentation](base.py_docs.md)

### `PipelineDataFormat`

Occurrences: 10

Context: ...rgs):         raise NotImplementedError()   class PipelineDataFormat:     """     Base class for all the pipeline supp...

[View in documentation](base.py_docs.md)

### `PipelineDataset`

Occurrences: 2

Context: ...s import (         PipelineChunkIterator,         PipelineDataset,         PipelineIterator,         PipelinePackIt...

[View in documentation](base.py_docs.md)

### `PipelineException`

Occurrences: 1

Context: ...sistant_model, loaded_assistant_tokenizer   class PipelineException(Exception):     """     Raised by a [`Pipeline`] ...

[View in documentation](base.py_docs.md)

### `PipelineIterator`

Occurrences: 5

Context: ...neChunkIterator,         PipelineDataset,         PipelineIterator,         PipelinePackIterator,     )   @add_end_d...

[View in documentation](base.py_docs.md)

### `PipelinePackIterator`

Occurrences: 2

Context: ...ipelineDataset,         PipelineIterator,         PipelinePackIterator,     )   @add_end_docstrings(     build_pipeline_...

[View in documentation](base.py_docs.md)

### `PipelineRegistry`

Occurrences: 1

Context: ...ess_params)         return final_iterator   class PipelineRegistry:     def __init__(self, supported_tasks: dict[str...

[View in documentation](base.py_docs.md)

### `PreTrainedFeatureExtractor`

Occurrences: 2

Context: ...bject_save from ..feature_extraction_utils import PreTrainedFeatureExtractor from ..generation import GenerationConfig from .....

[View in documentation](base.py_docs.md)

### `PreTrainedModel`

Occurrences: 10

Context: ...Loader, Dataset      from ..modeling_utils import PreTrainedModel else:     Dataset = None   logger = logging.get_l...

[View in documentation](base.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 7

Context: ...t ProcessorMixin from ..tokenization_utils import PreTrainedTokenizer from ..utils import (     ModelOutput,     PushTo...

[View in documentation](base.py_docs.md)

### `ProcessorMixin`

Occurrences: 4

Context: ...fig, AutoTokenizer from ..processing_utils import ProcessorMixin from ..tokenization_utils import PreTrainedTokeni...

[View in documentation](base.py_docs.md)

### `PushToHubMixin`

Occurrences: 3

Context: ...enizer from ..utils import (     ModelOutput,     PushToHubMixin,     add_end_docstrings,     copy_func,     is_to...

[View in documentation](base.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...is_torch_available():         raise RuntimeError("PyTorch should be installed. Please follow the instructio...

[View in documentation](base.py_docs.md)

### `RuntimeError`

Occurrences: 3

Context: ...""     if not is_torch_available():         raise RuntimeError("PyTorch should be installed. Please follow the i...

[View in documentation](base.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ...   docstring += r"""         feature_extractor ([`SequenceFeatureExtractor`]):             The feature extractor that will b...

[View in documentation](base.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...os.path import abspath, exists from typing import TYPE_CHECKING, Any, Optional, Union  from ..dynamic_module_util...

[View in documentation](base.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...   break             except (OSError, ValueError, TypeError, RuntimeError):                 # `from_pretraine...

[View in documentation](base.py_docs.md)

### `UserDict`

Occurrences: 3

Context: ...mport ABC, abstractmethod from collections import UserDict from contextlib import contextmanager from os.pat...

[View in documentation](base.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ..._fn(items):     if len(items) != 1:         raise ValueError("This collate_fn is meant to be used with batch_s...

[View in documentation](base.py_docs.md)

### `_ScikitCompat`

Occurrences: 2

Context: ...         return super().save_binary(data)   class _ScikitCompat(ABC):     """     Interface layer for the Scikit ...

[View in documentation](base.py_docs.md)

### `__call__`

Occurrences: 8

Context: ...   """     Raised by a [`Pipeline`] when handling __call__.      Args:         task (`str`): The task of the...

[View in documentation](base.py_docs.md)

### `__init__`

Occurrences: 13

Context: ...): The error message to display.     """      def __init__(self, task: str, model: str, reason: str):       ...

[View in documentation](base.py_docs.md)

### `__iter__`

Occurrences: 4

Context: ...sn't exist on disk")      @abstractmethod     def __iter__(self):         raise NotImplementedError()      @...

[View in documentation](base.py_docs.md)

### `_ensure_tensor_on_device`

Occurrences: 9

Context: ...he proper device.         """         return self._ensure_tensor_on_device(inputs, self.device)      def _ensure_tensor_on_d...

[View in documentation](base.py_docs.md)

### `_forward`

Occurrences: 7

Context: ...a dictionary of everything necessary for         `_forward` to run properly. It should contain at least one ...

[View in documentation](base.py_docs.md)

### `_pad`

Occurrences: 2

Context: ...sed with batch_size=1")     return items[0]   def _pad(items, key, padding_value, padding_side):     bat...

[View in documentation](base.py_docs.md)

### `_sanitize_parameters`

Occurrences: 6

Context: ...*kwargs,     ):         # We need to pop them for _sanitize_parameters call later         _, _, _ = kwargs.pop("args_par...

[View in documentation](base.py_docs.md)

### `abspath`

Occurrences: 3

Context: ...textlib import contextmanager from os.path import abspath, exists from typing import TYPE_CHECKING, Any, Op...

[View in documentation](base.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...import (     ModelOutput,     PushToHubMixin,     add_end_docstrings,     copy_func,     is_torch_available,     is_to...

[View in documentation](base.py_docs.md)

### `all_outputs`

Occurrences: 3

Context: ...ams, forward_params, postprocess_params):         all_outputs = []         for model_inputs in self.preprocess(...

[View in documentation](base.py_docs.md)

### `all_traceback`

Occurrences: 4

Context: ...er suitable model classes from {model}")          all_traceback = {}         for model_class in class_tuple:     ...

[View in documentation](base.py_docs.md)

### `args_parser`

Occurrences: 2

Context: ...asses/pipelines.html#pipeline-batching) .         args_parser ([`~pipelines.ArgumentHandler`], *optional*):    ...

[View in documentation](base.py_docs.md)

### `assistant_config`

Occurrences: 2

Context: ...     if isinstance(assistant_model, str):         assistant_config = AutoConfig.from_pretrained(assistant_model)    ...

[View in documentation](base.py_docs.md)

### `assistant_model`

Occurrences: 10

Context: ...ssistant_model(     model: "PreTrainedModel",     assistant_model: Optional[Union[str, "PreTrainedModel"]],     ass...

[View in documentation](base.py_docs.md)

### `assistant_tokenizer`

Occurrences: 5

Context: ...del: Optional[Union[str, "PreTrainedModel"]],     assistant_tokenizer: Optional[PreTrainedTokenizer], ) -> tuple[Option...

[View in documentation](base.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...0][key], torch.Tensor):         # Others include `attention_mask` etc...         shape = items[0][key].shape      ...

[View in documentation](base.py_docs.md)

### `attribute`

Occurrences: 2

Context: ...             # `_default_generation_config` class attribute             default_pipeline_generation_config = ...

[View in documentation](base.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...ueError("This collate_fn is meant to be used with batch_size=1")     return items[0]   def _pad(items, key, pa...

[View in documentation](base.py_docs.md)

### `binary_output`

Occurrences: 5

Context: ..._binary_output:         docstring += r"""         binary_output (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](base.py_docs.md)

### `binary_path`

Occurrences: 3

Context: ...h, _ = os.path.splitext(self.output_path)         binary_path = os.path.extsep.join((path, "pickle"))          ...

[View in documentation](base.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...   for token in ("eos_token_id", "pad_token_id", "bos_token_id")     )     if same_vocab_size and same_special_t...

[View in documentation](base.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 3

Context: ...lf, X):         raise NotImplementedError()   def build_pipeline_init_args(     has_tokenizer: bool = False,     has_feature...

[View in documentation](base.py_docs.md)

### `call_count`

Occurrences: 3

Context: ...en_id = self.tokenizer.pad_token_id          self.call_count = 0         self._batch_size = kwargs.pop("batch_...

[View in documentation](base.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...y) the loaded tokenizer.     """     if not model.can_generate() or assistant_model is None:         return None...

[View in documentation](base.py_docs.md)

### `can_use_iterator`

Occurrences: 3

Context: ...e = is_dataset or is_generator or is_list         can_use_iterator = is_dataset or is_generator or is_list          ...

[View in documentation](base.py_docs.md)

### `check_device`

Occurrences: 3

Context: ...vice.type == "xpu" and not is_torch_xpu_available(check_device=True)) or (                 device.type == "hpu" ...

[View in documentation](base.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...         else:             return inputs      def check_model_type(self, supported_models: Union[list[str], dict]): ...

[View in documentation](base.py_docs.md)

### `check_task`

Occurrences: 1

Context: ...ask.sort()         return supported_task      def check_task(self, task: str) -> tuple[str, dict, Any]:       ...

[View in documentation](base.py_docs.md)

### `class_name`

Occurrences: 2

Context: ...del, str):             error = ""             for class_name, trace in all_traceback.items():                 ...

[View in documentation](base.py_docs.md)

### `class_tuple`

Occurrences: 6

Context: ...    model_kwargs["_from_pipeline"] = task         class_tuple = model_classes if model_classes is not None else...

[View in documentation](base.py_docs.md)

### `collate_fn`

Occurrences: 7

Context: ...f len(items) != 1:         raise ValueError("This collate_fn is meant to be used with batch_size=1")     retur...

[View in documentation](base.py_docs.md)

### `collections`

Occurrences: 3

Context: ...sions and # limitations under the License. import collections import copy import csv import importlib import js...

[View in documentation](base.py_docs.md)

### `column_x`

Occurrences: 1

Context: ...vided, then the output will be a dictionary with {column_x: value_x}      Args:         output_path (`str`):...

[View in documentation](base.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...tractmethod from collections import UserDict from contextlib import contextmanager from os.path import abspath...

[View in documentation](base.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...ollections import UserDict from contextlib import contextmanager from os.path import abspath, exists from typing i...

[View in documentation](base.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](base.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...,     PushToHubMixin,     add_end_docstrings,     copy_func,     is_torch_available,     is_torch_cuda_availa...

[View in documentation](base.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...tional, Union  from ..dynamic_module_utils import custom_object_save from ..feature_extraction_utils import PreTrained...

[View in documentation](base.py_docs.md)

### `custom_pipelines`

Occurrences: 4

Context: ...e_info = self._registered_impl.copy()             custom_pipelines = {}             for task, info in pipeline_info....

[View in documentation](base.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ties to work with multi-columns like mapping from datasets columns to     pipelines keyword arguments throug...

[View in documentation](base.py_docs.md)

### `default_input_names`

Occurrences: 1

Context: ...config.     _pipeline_calls_generate = False      default_input_names = None      def __init__(         self,         m...

[View in documentation](base.py_docs.md)

### `default_models`

Occurrences: 3

Context: ...fault models for options {task_options}")         default_models = defaults[task_options]["model"]     elif "model...

[View in documentation](base.py_docs.md)

### `default_pipeline_generation_config`

Occurrences: 4

Context: ...lt_generation_config` class attribute             default_pipeline_generation_config = getattr(self, "_default_generation_config", Gen...

[View in documentation](base.py_docs.md)

### `device_placement`

Occurrences: 3

Context: ...odel, "dtype", None)      @contextmanager     def device_placement(self):         """         Context Manager allowi...

[View in documentation](base.py_docs.md)

### `dtype`

Occurrences: 20

Context: ...min(item[key].shape[1] for item in items)         dtype = items[0][key].dtype          if dim == 2 and ma...

[View in documentation](base.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...mport TYPE_CHECKING, Any, Optional, Union  from ..dynamic_module_utils import custom_object_save from ..feature_extracti...

[View in documentation](base.py_docs.md)

### `either`

Occurrences: 2

Context: ..., # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. # See the License for the spe...

[View in documentation](base.py_docs.md)

### `ensure_tensor_on_device`

Occurrences: 1

Context: ...   yield         else:             yield      def ensure_tensor_on_device(self, **inputs):         """         Ensure PyTor...

[View in documentation](base.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...     "`pipe.tokenizer.pad_token_id = model.config.eos_token_id`."             )         else:             t_padd...

[View in documentation](base.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...       return         os.makedirs(save_directory, exist_ok=True)          if hasattr(self, "_registered_impl...

[View in documentation](base.py_docs.md)

### `f_output`

Occurrences: 2

Context: ...ckle"))          with open(binary_path, "wb+") as f_output:             pickle.dump(data, f_output)         ...

[View in documentation](base.py_docs.md)

### `f_padding_side`

Occurrences: 7

Context: ...t_padding_side = None     # Feature extractor     f_padding_side = None     if tokenizer is None and feature_extra...

[View in documentation](base.py_docs.md)

### `f_padding_value`

Occurrences: 3

Context: ...n be images, where no padding is expected         f_padding_value = getattr(feature_extractor, "padding_value", Non...

[View in documentation](base.py_docs.md)

### `fallback_tried`

Occurrences: 3

Context: ...e surfacing an error to the user.                 fallback_tried = False                 if "dtype" in kwargs:    ...

[View in documentation](base.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...mic_module_utils import custom_object_save from ..feature_extraction_utils import PreTrainedFeatureExtractor from ..generati...

[View in documentation](base.py_docs.md)

### `feature_extractor`

Occurrences: 31

Context: ...or item in items]   def pad_collate_fn(tokenizer, feature_extractor):     # Tokenizer     t_padding_side = None     #...

[View in documentation](base.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ....full([batch_size, max_length] + list(shape[2:]), fill_value=padding_value, dtype=dtype)          for i, item ...

[View in documentation](base.py_docs.md)

### `final_iterator`

Occurrences: 6

Context: ...ard_params, loader_batch_size=batch_size)         final_iterator = PipelineIterator(model_iterator, self.postproce...

[View in documentation](base.py_docs.md)

### `format_exc`

Occurrences: 2

Context: ...  all_traceback[model_class.__name__] = traceback.format_exc()                         continue               ...

[View in documentation](base.py_docs.md)

### `forward`

Occurrences: 9

Context: ...face to transformers' pipelines. This method will forward to __call__().         """         return self(X)...

[View in documentation](base.py_docs.md)

### `forward_parameters`

Occurrences: 1

Context: ...(self, input_tensors: dict[str, GenericTensor], **forward_parameters: dict) -> ModelOutput:         """         _forwa...

[View in documentation](base.py_docs.md)

### `forward_params`

Occurrences: 23

Context: ...ch.no_grad      def forward(self, model_inputs, **forward_params):         with self.device_placement():          ...

[View in documentation](base.py_docs.md)

### `from`

Occurrences: 30

Context: ...t pickle import sys import traceback import types from abc import ABC, abstractmethod from collections i...

[View in documentation](base.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...of keyword arguments passed along to the model's `from_pretrained(...,             **model_kwargs)` function.      ...

[View in documentation](base.py_docs.md)

### `from_str`

Occurrences: 1

Context: ...    return binary_path      @staticmethod     def from_str(         format: str,         output_path: Option...

[View in documentation](base.py_docs.md)

### `generation_config`

Occurrences: 11

Context: ...l._prepare_generation_config(                     generation_config=default_pipeline_generation_config, use_model_def...

[View in documentation](base.py_docs.md)

### `get_default_model_and_revision`

Occurrences: 1

Context: ...n{error}\n"             )      return model   def get_default_model_and_revision(targeted_task: dict, task_options: Optional[Any])...

[View in documentation](base.py_docs.md)

### `get_inference_context`

Occurrences: 2

Context: ...ntedError("postprocess not implemented")      def get_inference_context(self):         return torch.no_grad      def forw...

[View in documentation](base.py_docs.md)

### `get_iterator`

Occurrences: 6

Context: ...ice("cpu"))         return model_outputs      def get_iterator(         self, inputs, num_workers: int, batch_si...

[View in documentation](base.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...Model else:     Dataset = None   logger = logging.get_logger(__name__)   def no_collate_fn(items):     if len(...

[View in documentation](base.py_docs.md)

### `get_supported_tasks`

Occurrences: 2

Context: ...        self.task_aliases = task_aliases      def get_supported_tasks(self) -> list[str]:         supported_task = list...

[View in documentation](base.py_docs.md)

### `has_feature_extractor`

Occurrences: 4

Context: ...e_init_args(     has_tokenizer: bool = False,     has_feature_extractor: bool = False,     has_image_processor: bool = Fa...

[View in documentation](base.py_docs.md)

### `has_image_processor`

Occurrences: 4

Context: ...lse,     has_feature_extractor: bool = False,     has_image_processor: bool = False,     has_processor: bool = False,  ...

[View in documentation](base.py_docs.md)

### `has_processor`

Occurrences: 4

Context: ...False,     has_image_processor: bool = False,     has_processor: bool = False,     supports_binary_output: bool =...

[View in documentation](base.py_docs.md)

### `has_tokenizer`

Occurrences: 4

Context: ...mentedError()   def build_pipeline_init_args(     has_tokenizer: bool = False,     has_feature_extractor: bool = ...

[View in documentation](base.py_docs.md)

### `hf_device_map`

Occurrences: 6

Context: ...elcard          # `accelerate` device map         hf_device_map = getattr(self.model, "hf_device_map", None)     ...

[View in documentation](base.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... from ..generation import GenerationConfig from ..image_processing_utils import BaseImageProcessor from ..modelcard import...

[View in documentation](base.py_docs.md)

### `image_processor`

Occurrences: 16

Context: ...mage_processor:         docstring += r"""         image_processor ([`BaseImageProcessor`]):             The image p...

[View in documentation](base.py_docs.md)

### `implementing`

Occurrences: 1

Context: ...d across     different pipelines.      Base class implementing pipelined operations. Pipeline workflow is define...

[View in documentation](base.py_docs.md)

### `import_module`

Occurrences: 1

Context: ...:                 transformers_module = importlib.import_module("transformers")                 _class = getattr(...

[View in documentation](base.py_docs.md)

### `importlib`

Occurrences: 2

Context: ... import collections import copy import csv import importlib import json import os import pickle import sys im...

[View in documentation](base.py_docs.md)

### `inference_context`

Occurrences: 2

Context: ...        with self.device_placement():             inference_context = self.get_inference_context()             with i...

[View in documentation](base.py_docs.md)

### `inner`

Occurrences: 2

Context: ...e:         padding_side = f_padding_side      def inner(items):         keys = set(items[0].keys())      ...

[View in documentation](base.py_docs.md)

### `input_features`

Occurrences: 2

Context: ... items], dim=0)         elif dim == 4 and key == "input_features":             # this is probably a mel spectrogra...

[View in documentation](base.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...          )         # input_values, input_pixels, input_ids, ...         padded = {}         for key in keys:...

[View in documentation](base.py_docs.md)

### `input_path`

Occurrences: 21

Context: ...(`str`): Where to save the outgoing data.         input_path (`str`): Where to look for the input data.       ...

[View in documentation](base.py_docs.md)

### `input_pixels`

Occurrences: 1

Context: ...keys})"                 )         # input_values, input_pixels, input_ids, ...         padded = {}         for k...

[View in documentation](base.py_docs.md)

### `input_tensors`

Occurrences: 1

Context: ...ted")      @abstractmethod     def _forward(self, input_tensors: dict[str, GenericTensor], **forward_parameters: ...

[View in documentation](base.py_docs.md)

### `input_values`

Occurrences: 2

Context: ...          f" {keys})"                 )         # input_values, input_pixels, input_ids, ...         padded = {}...

[View in documentation](base.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...torch.device("cpu")          if torch.distributed.is_available() and torch.distributed.is_initialized():        ...

[View in documentation](base.py_docs.md)

### `is_dataset`

Occurrences: 3

Context: ...               " dataset",             )          is_dataset = Dataset is not None and isinstance(inputs, Data...

[View in documentation](base.py_docs.md)

### `is_generator`

Occurrences: 3

Context: ... not None and isinstance(inputs, Dataset)         is_generator = isinstance(inputs, types.GeneratorType)        ...

[View in documentation](base.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ....distributed.is_available() and torch.distributed.is_initialized():             self.device = self.model.device   ...

[View in documentation](base.py_docs.md)

### `is_iterable`

Occurrences: 2

Context: ...      is_list = isinstance(inputs, list)          is_iterable = is_dataset or is_generator or is_list         c...

[View in documentation](base.py_docs.md)

### `is_list`

Occurrences: 4

Context: ...= isinstance(inputs, types.GeneratorType)         is_list = isinstance(inputs, list)          is_iterable =...

[View in documentation](base.py_docs.md)

### `is_multi_columns`

Occurrences: 4

Context: ...",") if column is not None else [""]         self.is_multi_columns = len(self.column) > 1          if self.is_multi_...

[View in documentation](base.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...Mixin,     add_end_docstrings,     copy_func,     is_torch_available,     is_torch_cuda_available,     is_torch_hpu_av...

[View in documentation](base.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 2

Context: ...rings,     copy_func,     is_torch_available,     is_torch_cuda_available,     is_torch_hpu_available,     is_torch_mlu_ava...

[View in documentation](base.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 4

Context: ...torch_available,     is_torch_cuda_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_mps_ava...

[View in documentation](base.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 2

Context: ...h_cuda_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_mps_available,     is_torch_musa_av...

[View in documentation](base.py_docs.md)

### `is_torch_mps_available`

Occurrences: 2

Context: ...ch_hpu_available,     is_torch_mlu_available,     is_torch_mps_available,     is_torch_musa_available,     is_torch_npu_av...

[View in documentation](base.py_docs.md)

### `is_torch_musa_available`

Occurrences: 2

Context: ...ch_mlu_available,     is_torch_mps_available,     is_torch_musa_available,     is_torch_npu_available,     is_torch_xpu_ava...

[View in documentation](base.py_docs.md)

### `is_torch_npu_available`

Occurrences: 2

Context: ...h_mps_available,     is_torch_musa_available,     is_torch_npu_available,     is_torch_xpu_available,     logging, )   Gen...

[View in documentation](base.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 4

Context: ...h_musa_available,     is_torch_npu_available,     is_torch_xpu_available,     logging, )   GenericTensor = Union[list["Gen...

[View in documentation](base.py_docs.md)

### `iterate`

Occurrences: 2

Context: ...        elif is_iterable:             return self.iterate(inputs, preprocess_params, forward_params, postpr...

[View in documentation](base.py_docs.md)

### `json`

Occurrences: 8

Context: ...ns import copy import csv import importlib import json import os import pickle import sys import traceba...

[View in documentation](base.py_docs.md)

### `last_module`

Occurrences: 2

Context: ...le_name = info["impl"].__module__                 last_module = module_name.split(".")[-1]                 # Ch...

[View in documentation](base.py_docs.md)

### `load_assistant_model`

Occurrences: 2

Context: ...tion_xx_to_yy"')      return default_models   def load_assistant_model(     model: "PreTrainedModel",     assistant_mode...

[View in documentation](base.py_docs.md)

### `load_model`

Occurrences: 2

Context: ...de)         return padded      return inner   def load_model(     model,     config: AutoConfig,     model_cla...

[View in documentation](base.py_docs.md)

### `loaded_assistant_model`

Occurrences: 7

Context: ...toConfig.from_pretrained(assistant_model)         loaded_assistant_model = load_model(assistant_model, config=assistant_co...

[View in documentation](base.py_docs.md)

### `loaded_assistant_tokenizer`

Occurrences: 5

Context: ...o(device=model.device, dtype=model.dtype)         loaded_assistant_tokenizer = AutoTokenizer.from_pretrained(assistant_model) ...

[View in documentation](base.py_docs.md)

### `loader_batch_size`

Occurrences: 2

Context: ...terator(dataloader, self.forward, forward_params, loader_batch_size=batch_size)         final_iterator = PipelineIter...

[View in documentation](base.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...   pipelines](https://huggingface.co/transformers/main_classes/pipelines.html#pipeline-batching) .         args_...

[View in documentation](base.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...cat([item[key] for item in items], dim=0)         max_length = max(item[key].shape[1] for item in items)      ...

[View in documentation](base.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...pared_generation_config                 # if the `max_new_tokens` is set to the pipeline default, but `max_length`...

[View in documentation](base.py_docs.md)

### `min_length`

Occurrences: 2

Context: ...max(item[key].shape[1] for item in items)         min_length = min(item[key].shape[1] for item in items)      ...

[View in documentation](base.py_docs.md)

### `model_class`

Occurrences: 5

Context: ...{model}")          all_traceback = {}         for model_class in class_tuple:             kwargs = model_kwargs...

[View in documentation](base.py_docs.md)

### `model_classes`

Occurrences: 5

Context: ...oad_model(     model,     config: AutoConfig,     model_classes: Optional[tuple[type, ...]] = None,     task: Opt...

[View in documentation](base.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...      return torch.no_grad      def forward(self, model_inputs, **forward_params):         with self.device_plac...

[View in documentation](base.py_docs.md)

### `model_iterator`

Occurrences: 4

Context: ...h_size=batch_size, collate_fn=collate_fn)         model_iterator = PipelineIterator(dataloader, self.forward, forw...

[View in documentation](base.py_docs.md)

### `model_kwargs`

Occurrences: 6

Context: ....]] = None,     task: Optional[str] = None,     **model_kwargs, ):     """     Load a model.      If `model` is ...

[View in documentation](base.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...end(SUPPORTED_PEFT_TASKS[self.task])              model_name = None             for model_name in supported_mo...

[View in documentation](base.py_docs.md)

### `model_outputs`

Occurrences: 9

Context: ...")      @abstractmethod     def postprocess(self, model_outputs: ModelOutput, **postprocess_parameters: dict) -> ...

[View in documentation](base.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...utils.data import DataLoader, Dataset      from ..modeling_utils import PreTrainedModel else:     Dataset = None  ...

[View in documentation](base.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...               info = info.copy()                 module_name = info["impl"].__module__                 last_mo...

[View in documentation](base.py_docs.md)

### `no_collate_fn`

Occurrences: 3

Context: ...one   logger = logging.get_logger(__name__)   def no_collate_fn(items):     if len(items) != 1:         raise Val...

[View in documentation](base.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get_inference_context(self):         return torch.no_grad      def forward(self, model_inputs, **forward_pa...

[View in documentation](base.py_docs.md)

### `num_workers`

Occurrences: 23

Context: ...      A task-identifier for the pipeline.         num_workers (`int`, *optional*, defaults to 8):             W...

[View in documentation](base.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...ush_to_hub.__doc__.format(         object="pipe", object_class="pipeline", object_files="pipeline file"     ).re...

[View in documentation](base.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...(         object="pipe", object_class="pipeline", object_files="pipeline file"     ).replace(".from_pretrained",...

[View in documentation](base.py_docs.md)

### `os.path`

Occurrences: 4

Context: ...erDict from contextlib import contextmanager from os.path import abspath, exists from typing import TYPE_CH...

[View in documentation](base.py_docs.md)

### `output_path`

Occurrences: 28

Context: ...rg_1=dataset_column_1` format.      Args:         output_path (`str`): Where to save the outgoing data.        ...

[View in documentation](base.py_docs.md)

### `p_mask`

Occurrences: 1

Context: ...value = f_padding_value             elif key in {"p_mask", "special_tokens_mask"}:                 _paddin...

[View in documentation](base.py_docs.md)

### `pad_collate_fn`

Occurrences: 3

Context: ...       return [item[key] for item in items]   def pad_collate_fn(tokenizer, feature_extractor):     # Tokenizer   ...

[View in documentation](base.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...                 "Pipeline with tokenizer without pad_token cannot do batching. You can try to set it with " ...

[View in documentation](base.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...   if tokenizer is not None:         if tokenizer.pad_token_id is None:             raise ValueError(           ...

[View in documentation](base.py_docs.md)

### `padding_side`

Occurrences: 8

Context: ...rn items[0]   def _pad(items, key, padding_value, padding_side):     batch_size = len(items)     if isinstance(i...

[View in documentation](base.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ...ze=1")     return items[0]   def _pad(items, key, padding_value, padding_side):     batch_size = len(items)     i...

[View in documentation](base.py_docs.md)

### `pickle`

Occurrences: 6

Context: ...csv import importlib import json import os import pickle import sys import traceback import types from abc...

[View in documentation](base.py_docs.md)

### `piped`

Occurrences: 2

Context: ...t(PipelineDataFormat):     """     Read data from piped input to the python process. For multi columns da...

[View in documentation](base.py_docs.md)

### `pipeline_class`

Occurrences: 3

Context: ...ipeline(         self,         task: str,         pipeline_class: type,         pt_model: Optional[Union[type, tup...

[View in documentation](base.py_docs.md)

### `pipeline_info`

Occurrences: 2

Context: ...             # Add info to the config             pipeline_info = self._registered_impl.copy()             custom...

[View in documentation](base.py_docs.md)

### `pipeline_parameters`

Occurrences: 1

Context: ...stractmethod     def _sanitize_parameters(self, **pipeline_parameters):         """         _sanitize_parameters will b...

[View in documentation](base.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...y] for item in items], dim=0)         if key in ["pixel_values", "image"]:             # This is probable image ...

[View in documentation](base.py_docs.md)

### `postprocess`

Occurrences: 8

Context: ... the various `preprocess`,         `forward` and `postprocess` methods. Do not fill dictionaries if the caller ...

[View in documentation](base.py_docs.md)

### `postprocess_parameters`

Occurrences: 1

Context: ...f postprocess(self, model_outputs: ModelOutput, **postprocess_parameters: dict) -> Any:         """         Postprocess wi...

[View in documentation](base.py_docs.md)

### `postprocess_params`

Occurrences: 21

Context: ...tch_size: int, preprocess_params, forward_params, postprocess_params     ):         if isinstance(inputs, collections....

[View in documentation](base.py_docs.md)

### `predict`

Occurrences: 2

Context: ...otImplementedError()      @abstractmethod     def predict(self, X):         raise NotImplementedError()   d...

[View in documentation](base.py_docs.md)

### `prepared_generation_config`

Occurrences: 2

Context: ...d to update the generation config                 prepared_generation_config, kwargs = self.model._prepare_generation_config( ...

[View in documentation](base.py_docs.md)

### `preprocess`

Occurrences: 10

Context: ...s of the resolved parameters used by the various `preprocess`,         `forward` and `postprocess` methods. Do...

[View in documentation](base.py_docs.md)

### `preprocess_parameters`

Occurrences: 1

Context: ...actmethod     def preprocess(self, input_: Any, **preprocess_parameters: dict) -> dict[str, GenericTensor]:         """  ...

[View in documentation](base.py_docs.md)

### `preprocess_params`

Occurrences: 22

Context: ... self, inputs, num_workers: int, batch_size: int, preprocess_params, forward_params, postprocess_params     ):       ...

[View in documentation](base.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...dels.auto import AutoConfig, AutoTokenizer from ..processing_utils import ProcessorMixin from ..tokenization_utils i...

[View in documentation](base.py_docs.md)

### `pt_model`

Occurrences: 7

Context: ... task: str,         pipeline_class: type,         pt_model: Optional[Union[type, tuple[type]]] = None,      ...

[View in documentation](base.py_docs.md)

### `pt_utils`

Occurrences: 1

Context: ...orch_available():     from transformers.pipelines.pt_utils import (         PipelineChunkIterator,         P...

[View in documentation](base.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ments passed along to the [`~utils.PushToHubMixin.push_to_hub`] method.         """         if os.path.isfile(s...

[View in documentation](base.py_docs.md)

### `register_pipeline`

Occurrences: 1

Context: ...) + ['translation_XX_to_YY']}"         )      def register_pipeline(         self,         task: str,         pipelin...

[View in documentation](base.py_docs.md)

### `run_multi`

Occurrences: 2

Context: ...uts             else:                 return self.run_multi(inputs, preprocess_params, forward_params, postpr...

[View in documentation](base.py_docs.md)

### `run_single`

Occurrences: 5

Context: ...          )         else:             return self.run_single(inputs, preprocess_params, forward_params, postpr...

[View in documentation](base.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ... save_directory: Union[str, os.PathLike],         safe_serialization: bool = True,         **kwargs: Any,     ):      ...

[View in documentation](base.py_docs.md)

### `same_special_tokens`

Occurrences: 2

Context: ...e == loaded_assistant_model.config.vocab_size     same_special_tokens = all(         getattr(model.config, token) == ge...

[View in documentation](base.py_docs.md)

### `same_vocab_size`

Occurrences: 2

Context: ...we need to keep the assistant     # tokenizer     same_vocab_size = model.config.vocab_size == loaded_assistant_mod...

[View in documentation](base.py_docs.md)

### `save`

Occurrences: 10

Context: ...      Args:         output_path (`str`): Where to save the outgoing data.         input_path (`str`): Wh...

[View in documentation](base.py_docs.md)

### `save_binary`

Occurrences: 3

Context: ... """         raise NotImplementedError()      def save_binary(self, data: Union[dict, list[dict]]) -> str:     ...

[View in documentation](base.py_docs.md)

### `save_directory`

Occurrences: 11

Context: ...r      def save_pretrained(         self,         save_directory: Union[str, os.PathLike],         safe_serializat...

[View in documentation](base.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...image_processor = self.feature_extractor      def save_pretrained(         self,         save_directory: Union[str,...

[View in documentation](base.py_docs.md)

### `special_tokens_mask`

Occurrences: 1

Context: ...padding_value             elif key in {"p_mask", "special_tokens_mask"}:                 _padding_value = 1            ...

[View in documentation](base.py_docs.md)

### `supported_models`

Occurrences: 9

Context: ...    return inputs      def check_model_type(self, supported_models: Union[list[str], dict]):         """         Che...

[View in documentation](base.py_docs.md)

### `supported_models_names`

Occurrences: 7

Context: ...list):  # Create from a model mapping             supported_models_names = []             if self.task in SUPPORTED_PEFT_T...

[View in documentation](base.py_docs.md)

### `supported_task`

Occurrences: 3

Context: ...f get_supported_tasks(self) -> list[str]:         supported_task = list(self.supported_tasks.keys()) + list(self.t...

[View in documentation](base.py_docs.md)

### `supported_tasks`

Occurrences: 10

Context: ...   class PipelineRegistry:     def __init__(self, supported_tasks: dict[str, Any], task_aliases: dict[str, str]) ->...

[View in documentation](base.py_docs.md)

### `supports_binary_output`

Occurrences: 3

Context: ...ool = False,     has_processor: bool = False,     supports_binary_output: bool = True, ) -> str:     docstring = r"""     ...

[View in documentation](base.py_docs.md)

### `t_padding_side`

Occurrences: 7

Context: ...okenizer, feature_extractor):     # Tokenizer     t_padding_side = None     # Feature extractor     f_padding_side...

[View in documentation](base.py_docs.md)

### `t_padding_value`

Occurrences: 2

Context: ...ken_id`."             )         else:             t_padding_value = tokenizer.pad_token_id             t_padding_si...

[View in documentation](base.py_docs.md)

### `targeted_task`

Occurrences: 8

Context: ...return model   def get_default_model_and_revision(targeted_task: dict, task_options: Optional[Any]) -> tuple[str,...

[View in documentation](base.py_docs.md)

### `task_aliases`

Occurrences: 6

Context: ...f __init__(self, supported_tasks: dict[str, Any], task_aliases: dict[str, str]) -> None:         self.supported_...

[View in documentation](base.py_docs.md)

### `task_impl`

Occurrences: 5

Context: ...ple):             pt_model = (pt_model,)          task_impl = {"impl": pipeline_class, "pt": pt_model}       ...

[View in documentation](base.py_docs.md)

### `task_options`

Occurrences: 6

Context: ...t_default_model_and_revision(targeted_task: dict, task_options: Optional[Any]) -> tuple[str, str]:     """     S...

[View in documentation](base.py_docs.md)

### `task_specific_params`

Occurrences: 6

Context: ...in the generation config.             #       2. `task_specific_params` is a legacy feature and should be removed in a f...

[View in documentation](base.py_docs.md)

### `this_task_params`

Occurrences: 4

Context: ...and task in task_specific_params:                 this_task_params = task_specific_params.get(task)                 ...

[View in documentation](base.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ass._registered_impl = {task: task_impl}      def to_dict(self):         return self.supported_tasks ...

[View in documentation](base.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...e = 1             elif key in {"attention_mask", "token_type_ids"}:                 _padding_value = 0            ...

[View in documentation](base.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...m ..processing_utils import ProcessorMixin from ..tokenization_utils import PreTrainedTokenizer from ..utils import ( ...

[View in documentation](base.py_docs.md)

### `torch`

Occurrences: 42

Context: ...)   GenericTensor = Union[list["GenericTensor"], "torch.Tensor"]  if is_torch_available() or TYPE_CHECKIN...

[View in documentation](base.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ble() or TYPE_CHECKING:     import torch     from torch.utils.data import DataLoader, Dataset      from ..modeling_u...

[View in documentation](base.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ... _ = kwargs.pop("args_parser", None), kwargs.pop("torch_dtype", None), kwargs.pop("dtype", None)          self....

[View in documentation](base.py_docs.md)

### `traceback`

Occurrences: 5

Context: ...rt json import os import pickle import sys import traceback import types from abc import ABC, abstractmethod ...

[View in documentation](base.py_docs.md)

### `transform`

Occurrences: 2

Context: ...mpatibility.     """      @abstractmethod     def transform(self, X):         raise NotImplementedError()    ...

[View in documentation](base.py_docs.md)

### `transformers.pipelines.pt_utils`

Occurrences: 1

Context: ...ification"], }  if is_torch_available():     from transformers.pipelines.pt_utils import (         PipelineChunkIterator,         P...

[View in documentation](base.py_docs.md)

### `transformers_module`

Occurrences: 2

Context: ...itecture in config.architectures:                 transformers_module = importlib.import_module("transformers")        ...

[View in documentation](base.py_docs.md)

### `translation_xx_to_yy`

Occurrences: 2

Context: ...can\'t be correctly selected. You probably meant "translation_xx_to_yy"')      return default_models   def load_assistan...

[View in documentation](base.py_docs.md)

### `types`

Occurrences: 2

Context: ... import pickle import sys import traceback import types from abc import ABC, abstractmethod from collecti...

[View in documentation](base.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tmanager from os.path import abspath, exists from typing import TYPE_CHECKING, Any, Optional, Union  from ...

[View in documentation](base.py_docs.md)

### `use_model_defaults`

Occurrences: 1

Context: ...ration_config=default_pipeline_generation_config, use_model_defaults=True, **kwargs                 )                 ...

[View in documentation](base.py_docs.md)

### `value_x`

Occurrences: 1

Context: ...n the output will be a dictionary with {column_x: value_x}      Args:         output_path (`str`): Where to...

[View in documentation](base.py_docs.md)

### `values`

Occurrences: 8

Context: ...   The format of the desired pipeline. Acceptable values are `"json"`, `"csv"` or `"pipe"`.             ou...

[View in documentation](base.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...   # tokenizer     same_vocab_size = model.config.vocab_size == loaded_assistant_model.config.vocab_size     s...

[View in documentation](base.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...el), `None` otherwise.         """         logger.warning_once("`torch_dtype` attribute is deprecated. Use `dtyp...

[View in documentation](base.py_docs.md)

### `which`

Occurrences: 6

Context: ...         # We have a list of 1-dim torch tensors, which can be stacked without padding             return...

[View in documentation](base.py_docs.md)

