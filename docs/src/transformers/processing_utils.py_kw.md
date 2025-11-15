# Keywords: processing_utils.py

**File**: `src/transformers/processing_utils.py`
**Keywords extracted**: 402

---

## Keyword Index

### `AllKwargsForChatTemplate`

Occurrences: 4

Context: ...e     return_dict: Optional[bool] = False   class AllKwargsForChatTemplate(TypedDict, total=False):     processor_kwargs: Pr...

[View in documentation](processing_utils.py_docs.md)

### `Annotated`

Occurrences: 27

Context: ...class from pathlib import Path from typing import Annotated, Any, Literal, Optional, TypedDict, TypeVar, Unio...

[View in documentation](processing_utils.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...          return getattr(self, key)         raise AttributeError(f"{self.__class__.__name__} has no attribute {key...

[View in documentation](processing_utils.py_docs.md)

### `AudioInput`

Occurrences: 2

Context: ...port EntryNotFoundError  from .audio_utils import AudioInput, load_audio from .dynamic_module_utils import cus...

[View in documentation](processing_utils.py_docs.md)

### `AudioKwargs`

Occurrences: 3

Context: ...r, TensorType]], tensor_type_validator()]   class AudioKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](processing_utils.py_docs.md)

### `AutoClass`

Occurrences: 1

Context: ...    f"it should be registered using the relevant `AutoClass.register()` function so that "             f"othe...

[View in documentation](processing_utils.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...ansformers.models.auto.feature_extraction_auto", "AutoFeatureExtractor"),         "audio_processor": ("transformers.mode...

[View in documentation](processing_utils.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...transformers.models.auto.image_processing_auto", "AutoImageProcessor"),         "video_processor": ("transformers.mode...

[View in documentation](processing_utils.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...     def register_for_auto_class(cls, auto_class="AutoProcessor"):         """         Register this class with a...

[View in documentation](processing_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...: ("transformers.models.auto.tokenization_auto", "AutoTokenizer"),     }      def __getitem__(self, key):        ...

[View in documentation](processing_utils.py_docs.md)

### `AutoVideoProcessor`

Occurrences: 1

Context: ...transformers.models.auto.video_processing_auto", "AutoVideoProcessor"),         "feature_extractor": ("transformers.mo...

[View in documentation](processing_utils.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 1

Context: ...: "ImageProcessingMixin",     "video_processor": "BaseVideoProcessor", }  if sys.version_info >= (3, 11):     Unpack =...

[View in documentation](processing_utils.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...object_save from .feature_extraction_utils import BatchFeature from .image_utils import ChannelDimension, ImageI...

[View in documentation](processing_utils.py_docs.md)

### `ChannelDimension`

Occurrences: 9

Context: ...tils import BatchFeature from .image_utils import ChannelDimension, ImageInput, is_vision_available from .tokenizati...

[View in documentation](processing_utils.py_docs.md)

### `ChatTemplateLoadKwargs`

Occurrences: 3

Context: ...stant_tokens_mask: Optional[bool] = False   class ChatTemplateLoadKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](processing_utils.py_docs.md)

### `CommonKwargs`

Occurrences: 1

Context: ...       class MyProcessingKwargs(ProcessingKwargs, CommonKwargs, TextKwargs, ImagesKwargs, total=False):         ...

[View in documentation](processing_utils.py_docs.md)

### `CustomImagesKwargs`

Occurrences: 2

Context: ...ssingKwargs, total=False):         images_kwargs: CustomImagesKwargs      CustomProcessorKwargs.__annotations__["image...

[View in documentation](processing_utils.py_docs.md)

### `CustomProcessorKwargs`

Occurrences: 2

Context: ... can be done as follows:      ```python     class CustomProcessorKwargs(ProcessingKwargs, total=False):         images_kw...

[View in documentation](processing_utils.py_docs.md)

### `DacModel`

Occurrences: 1

Context: ...TO_BASE_CLASS_MAPPING = {     "audio_tokenizer": "DacModel",     "audio_processor": "FeatureExtractionMixin"...

[View in documentation](processing_utils.py_docs.md)

### `EntryNotFoundError`

Occurrences: 2

Context: ...ate_typed_dict from huggingface_hub.errors import EntryNotFoundError  from .audio_utils import AudioInput, load_audio ...

[View in documentation](processing_utils.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 5

Context: ...o_tokenizer": "DacModel",     "audio_processor": "FeatureExtractionMixin",     "tokenizer": ("PreTrainedTokenizerBase", "M...

[View in documentation](processing_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_utils.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...eature from .image_utils import ChannelDimension, ImageInput, is_vision_available from .tokenization_utils_bas...

[View in documentation](processing_utils.py_docs.md)

### `ImageProcessingMixin`

Occurrences: 2

Context: ..."FeatureExtractionMixin",     "image_processor": "ImageProcessingMixin",     "video_processor": "BaseVideoProcessor", } ...

[View in documentation](processing_utils.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...For extended documentation, check the appropriate ImageProcessor     class methods and docstrings.      Attributes...

[View in documentation](processing_utils.py_docs.md)

### `ImagesKwargs`

Occurrences: 5

Context: ...r, TensorType]], tensor_type_validator()]   class ImagesKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](processing_utils.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...key not in self._MAPPING_NAMES:             raise KeyError(key)         module_name, attr_name = self._MAPPI...

[View in documentation](processing_utils.py_docs.md)

### `MistralCommonTokenizer`

Occurrences: 1

Context: ...n",     "tokenizer": ("PreTrainedTokenizerBase", "MistralCommonTokenizer"),     "feature_extractor": "FeatureExtractionMix...

[View in documentation](processing_utils.py_docs.md)

### `ModalityKwargs`

Occurrences: 1

Context: ...            # In those cases, we don’t declare a `ModalityKwargs` attribute in the TypedDict.             # Instea...

[View in documentation](processing_utils.py_docs.md)

### `ModelImagesKwargs`

Occurrences: 2

Context: ...adding a new image kwarg for this model     class ModelImagesKwargs(ImagesKwargs, total=False):         new_image_kwa...

[View in documentation](processing_utils.py_docs.md)

### `ModelProcessorKwargs`

Occurrences: 9

Context: ...es for existing keys,     it should have its own `ModelProcessorKwargs` class that inherits from `ProcessingKwargs` to p...

[View in documentation](processing_utils.py_docs.md)

### `MultiModalData`

Occurrences: 1

Context: ...s: ProcessorChatTemplateKwargs   @dataclass class MultiModalData:     """     Dataclass that holds extra useful da...

[View in documentation](processing_utils.py_docs.md)

### `MyProcessingKwargs`

Occurrences: 1

Context: ....                 ```python                 class MyProcessingKwargs(ProcessingKwargs, CommonKwargs, TextKwargs, Image...

[View in documentation](processing_utils.py_docs.md)

### `NumPy`

Occurrences: 8

Context: ...rch.Tensor` objects.             - `'np'`: Return NumPy `np.ndarray` objects.     """      text_pair: Opt...

[View in documentation](processing_utils.py_docs.md)

### `PILImageResampling`

Occurrences: 5

Context: ..._vision_available():     from .image_utils import PILImageResampling  logger = logging.get_logger(__name__)  # type hi...

[View in documentation](processing_utils.py_docs.md)

### `PaddingStrategy`

Occurrences: 5

Context: ...ilable from .tokenization_utils_base import (     PaddingStrategy,     PreTokenizedInput,     PreTrainedTokenizerBa...

[View in documentation](processing_utils.py_docs.md)

### `Path`

Occurrences: 4

Context: ... dataclasses import dataclass from pathlib import Path from typing import Annotated, Any, Literal, Optio...

[View in documentation](processing_utils.py_docs.md)

### `PathLike`

Occurrences: 8

Context: ... to_json_file(self, json_file_path: Union[str, os.PathLike]):         """         Save this instance to a JS...

[View in documentation](processing_utils.py_docs.md)

### `PreTokenizedInput`

Occurrences: 11

Context: ...tion_utils_base import (     PaddingStrategy,     PreTokenizedInput,     PreTrainedTokenizerBase,     TextInput,     ...

[View in documentation](processing_utils.py_docs.md)

### `PreTrainedAudioTokenizerBase`

Occurrences: 2

Context: ...orch_available():     from .modeling_utils import PreTrainedAudioTokenizerBase  if is_vision_available():     from .image_utils ...

[View in documentation](processing_utils.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ... the tokenizer         [`~tokenization_utils_base.PreTrainedTokenizer.from_pretrained`] methods. Please refer to the do...

[View in documentation](processing_utils.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 5

Context: ...(     PaddingStrategy,     PreTokenizedInput,     PreTrainedTokenizerBase,     TextInput,     TruncationStrategy, ) from .u...

[View in documentation](processing_utils.py_docs.md)

### `ProcessingKwargs`

Occurrences: 10

Context: ...r, TensorType]], tensor_type_validator()]   class ProcessingKwargs(TypedDict, total=False):     """     Base class f...

[View in documentation](processing_utils.py_docs.md)

### `ProcessingMixin`

Occurrences: 4

Context: ...g a         processor of type [`~processing_utils.ProcessingMixin`] using `from_args_and_dict`.          Parameters...

[View in documentation](processing_utils.py_docs.md)

### `ProcessorChatTemplateKwargs`

Occurrences: 2

Context: ..._audio_from_video: Optional[bool] = False   class ProcessorChatTemplateKwargs(ChatTemplateLoadKwargs, TokenizerChatTemplateKwar...

[View in documentation](processing_utils.py_docs.md)

### `ProcessorMixin`

Occurrences: 9

Context: ...ng the type of processor class that inherits from ProcessorMixin SpecificProcessorType = TypeVar("SpecificProcesso...

[View in documentation](processing_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 4

Context: ...ESSOR_CHAT_TEMPLATE_FILE,     PROCESSOR_NAME,     PushToHubMixin,     TensorType,     cached_file,     copy_func, ...

[View in documentation](processing_utils.py_docs.md)

### `PyTorch`

Occurrences: 8

Context: ...ceptable values are:             - `'pt'`: Return PyTorch `torch.Tensor` objects.             - `'np'`: Ret...

[View in documentation](processing_utils.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 1

Context: ...tractor file saved using the                   [`~SequenceFeatureExtractor.save_pretrained`] method, e.g., `./my_model_direc...

[View in documentation](processing_utils.py_docs.md)

### `SpecificProcessorType`

Occurrences: 4

Context: ...processor class that inherits from ProcessorMixin SpecificProcessorType = TypeVar("SpecificProcessorType", bound="Process...

[View in documentation](processing_utils.py_docs.md)

### `TensorType`

Occurrences: 10

Context: ...FILE,     PROCESSOR_NAME,     PushToHubMixin,     TensorType,     cached_file,     copy_func,     direct_trans...

[View in documentation](processing_utils.py_docs.md)

### `TextInput`

Occurrences: 11

Context: ...eTokenizedInput,     PreTrainedTokenizerBase,     TextInput,     TruncationStrategy, ) from .utils import (  ...

[View in documentation](processing_utils.py_docs.md)

### `TextKwargs`

Occurrences: 4

Context: ...se:     Unpack = typing_extensions.Unpack   class TextKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](processing_utils.py_docs.md)

### `TokenizerChatTemplateKwargs`

Occurrences: 2

Context: ...     **AudioKwargs.__annotations__,     }   class TokenizerChatTemplateKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](processing_utils.py_docs.md)

### `TruncationStrategy`

Occurrences: 4

Context: ...,     PreTrainedTokenizerBase,     TextInput,     TruncationStrategy, ) from .utils import (     AUDIO_TOKENIZER_NAME,...

[View in documentation](processing_utils.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ...t in self.get_attributes():                 raise TypeError(f"Unexpected keyword argument {key}.")         fo...

[View in documentation](processing_utils.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ...ort Annotated, Any, Literal, Optional, TypedDict, TypeVar, Union  import numpy as np import typing_extensio...

[View in documentation](processing_utils.py_docs.md)

### `TypedDict`

Occurrences: 11

Context: ... typing import Annotated, Any, Literal, Optional, TypedDict, TypeVar, Union  import numpy as np import typing...

[View in documentation](processing_utils.py_docs.md)

### `ValueError`

Occurrences: 16

Context: ...rainedAudioTokenizerBase)):                 raise ValueError(                     f"Tried to use `{proper_clas...

[View in documentation](processing_utils.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...eo_metadata_validator, ) from .video_utils import VideoInput, VideoMetadataType   if is_torch_available():    ...

[View in documentation](processing_utils.py_docs.md)

### `VideoMetadata`

Occurrences: 1

Context: ...s the whole video.         video_metadata (`Union[VideoMetadata, dict]`, *optional*):             Metadata of the...

[View in documentation](processing_utils.py_docs.md)

### `VideoMetadataType`

Occurrences: 2

Context: ...validator, ) from .video_utils import VideoInput, VideoMetadataType   if is_torch_available():     from .modeling_uti...

[View in documentation](processing_utils.py_docs.md)

### `VideosKwargs`

Occurrences: 3

Context: ...bool]     image_seq_length: Optional[int]   class VideosKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](processing_utils.py_docs.md)

### `_LazyAutoProcessorMapping`

Occurrences: 2

Context: ...ransformers_import(Path(__file__).parent)   class _LazyAutoProcessorMapping(dict):     """     Lazy dictionary to avoid circu...

[View in documentation](processing_utils.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...            Whether or not [`~ASTFeatureExtractor.__call__`] should return `attention_mask`.         return_...

[View in documentation](processing_utils.py_docs.md)

### `__contains__`

Occurrences: 2

Context: ...       return getattr(module, attr_name)      def __contains__(self, key):         return key in self._MAPPING_N...

[View in documentation](processing_utils.py_docs.md)

### `__getitem__`

Occurrences: 2

Context: ...enization_auto", "AutoTokenizer"),     }      def __getitem__(self, key):         if key not in self._MAPPING_N...

[View in documentation](processing_utils.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...e to match the attributes class attribute     def __init__(self, *args, **kwargs):         # First, extract ...

[View in documentation](processing_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...     writer.write(self.to_json_string())      def __repr__(self):         attributes_repr = [f"- {name}: {re...

[View in documentation](processing_utils.py_docs.md)

### `_check_special_mm_tokens`

Occurrences: 1

Context: ...al_tokens=skip_special_tokens, **kwargs)      def _check_special_mm_tokens(self, text: list[str], text_inputs: "BatchFeature...

[View in documentation](processing_utils.py_docs.md)

### `_get_arguments_from_pretrained`

Occurrences: 2

Context: ...      kwargs["token"] = token          args = cls._get_arguments_from_pretrained(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](processing_utils.py_docs.md)

### `_merge_kwargs`

Occurrences: 2

Context: ...self.__class__.__name__}")          kwargs = self._merge_kwargs(             self.valid_processor_kwargs,        ...

[View in documentation](processing_utils.py_docs.md)

### `accepted_args_and_kwargs`

Occurrences: 3

Context: ...n overlap between args and processor_dict         accepted_args_and_kwargs = cls.__init__.__code__.co_varnames[: cls.__init_...

[View in documentation](processing_utils.py_docs.md)

### `add_generation_prompt`

Occurrences: 6

Context: ...les of passing documents with chat templates.     add_generation_prompt (bool, *optional*):         If this is set, a pro...

[View in documentation](processing_utils.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...  docstrings associated.      Attributes:         add_special_tokens (`bool`, *optional*)             Whether or not t...

[View in documentation](processing_utils.py_docs.md)

### `additional_chat_template_files`

Occurrences: 4

Context: ...ined_model_name_or_path, PROCESSOR_NAME)          additional_chat_template_files = {}         resolved_additional_chat_template_fi...

[View in documentation](processing_utils.py_docs.md)

### `against`

Occurrences: 1

Context: ...   """         Checks the passed argument's class against the expected transformers class. In case of an un...

[View in documentation](processing_utils.py_docs.md)

### `apply_chat_template`

Occurrences: 7

Context: ...):     """     Keyword arguments for tokenizer's `apply_chat_template`, when it is called from within a processor.     ...

[View in documentation](processing_utils.py_docs.md)

### `args_in_init`

Occurrences: 2

Context: ...@classmethod     def get_attributes(cls):         args_in_init = inspect.signature(cls.__init__).parameters.keys...

[View in documentation](processing_utils.py_docs.md)

### `args_to_update`

Occurrences: 2

Context: ...ocessor_dict to avoid duplicate arguments         args_to_update = {             i: valid_kwargs.pop(arg)         ...

[View in documentation](processing_utils.py_docs.md)

### `argument_name`

Occurrences: 6

Context: ...s)      def check_argument_for_proper_class(self, argument_name, argument):         """         Checks the passed...

[View in documentation](processing_utils.py_docs.md)

### `assistant_end_char`

Occurrences: 2

Context: ...                        for assistant_start_char, assistant_end_char in generation_indices[i]:                        ...

[View in documentation](processing_utils.py_docs.md)

### `assistant_masks`

Occurrences: 4

Context: ...sistant_tokens_mask", False):                     assistant_masks = []                     offset_mapping = out.pop...

[View in documentation](processing_utils.py_docs.md)

### `assistant_start_char`

Occurrences: 3

Context: ...tart, end in offsets]                         for assistant_start_char, assistant_end_char in generation_indices[i]:    ...

[View in documentation](processing_utils.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... [`~ASTFeatureExtractor.__call__`] should return `attention_mask`.         return_tensors (`str` or [`~utils.Tenso...

[View in documentation](processing_utils.py_docs.md)

### `attr_class`

Occurrences: 1

Context: ...rocessor classes.     """      # Names need to be attr_class for attr in attributes     _auto_class = None    ...

[View in documentation](processing_utils.py_docs.md)

### `attr_input_names`

Occurrences: 2

Context: ...= getattr(self, attribute_name, None)             attr_input_names = getattr(attribute, "model_input_names")        ...

[View in documentation](processing_utils.py_docs.md)

### `attr_name`

Occurrences: 3

Context: ...         raise KeyError(key)         module_name, attr_name = self._MAPPING_NAMES[key]         module = __imp...

[View in documentation](processing_utils.py_docs.md)

### `attribute`

Occurrences: 25

Context: ...ically import the Transformers module to grab the attribute classes of the processor from their names. transf...

[View in documentation](processing_utils.py_docs.md)

### `attribute_name`

Occurrences: 21

Context: ...pected keyword argument {key}.")         for arg, attribute_name in zip(args, self.get_attributes()):             ...

[View in documentation](processing_utils.py_docs.md)

### `attribute_output`

Occurrences: 2

Context: ...t None and attribute is not None:                 attribute_output = attribute(input_data, **kwargs[input_kwargs])  ...

[View in documentation](processing_utils.py_docs.md)

### `attribute_to_kwargs`

Occurrences: 2

Context: ...else {},             **kwargs,         )          attribute_to_kwargs = {             "tokenizer": (text, "text_kwargs"...

[View in documentation](processing_utils.py_docs.md)

### `attributes_repr`

Occurrences: 4

Context: ...o_json_string())      def __repr__(self):         attributes_repr = [f"- {name}: {repr(getattr(self, name))}" for n...

[View in documentation](processing_utils.py_docs.md)

### `attrs_to_save`

Occurrences: 3

Context: ...__init__`.         # or in the attributes         attrs_to_save = list(sig.parameters) + self.__class__.get_attri...

[View in documentation](processing_utils.py_docs.md)

### `audio_fnames`

Occurrences: 2

Context: ...type"] in ["image", "video"]]                     audio_fnames = [                         content[key]         ...

[View in documentation](processing_utils.py_docs.md)

### `audio_kwargs`

Occurrences: 5

Context: ...        **VideosKwargs.__annotations__,     }     audio_kwargs: AudioKwargs = {         **AudioKwargs.__annotati...

[View in documentation](processing_utils.py_docs.md)

### `audio_processor`

Occurrences: 2

Context: ...traction_auto", "AutoFeatureExtractor"),         "audio_processor": ("transformers.models.auto.feature_extraction_a...

[View in documentation](processing_utils.py_docs.md)

### `audio_tokenizer`

Occurrences: 18

Context: ...apping()  MODALITY_TO_BASE_CLASS_MAPPING = {     "audio_tokenizer": "DacModel",     "audio_processor": "FeatureExtr...

[View in documentation](processing_utils.py_docs.md)

### `audio_tokenizer_class`

Occurrences: 4

Context: ...        audio_tokenizer_dict = {                 "audio_tokenizer_class": self.audio_tokenizer.__class__.__name__,       ...

[View in documentation](processing_utils.py_docs.md)

### `audio_tokenizer_dict`

Occurrences: 8

Context: ...      if "audio_tokenizer" in output:             audio_tokenizer_dict = {                 "audio_tokenizer_class": self...

[View in documentation](processing_utils.py_docs.md)

### `audio_tokenizer_kwargs`

Occurrences: 2

Context: ...oading the audio tokenizer (if available)         audio_tokenizer_kwargs = copy.deepcopy(kwargs)          cache_dir = kwar...

[View in documentation](processing_utils.py_docs.md)

### `audio_tokenizer_name_or_path`

Occurrences: 2

Context: ...io_tokenizer.__class__.__name__,                 "audio_tokenizer_name_or_path": self.audio_tokenizer.name_or_path,             ...

[View in documentation](processing_utils.py_docs.md)

### `audio_tokenizer_path`

Occurrences: 2

Context: ...enizer_dict["audio_tokenizer_class"])             audio_tokenizer_path = audio_tokenizer_dict["audio_tokenizer_name_or_p...

[View in documentation](processing_utils.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...gface_hub.errors import EntryNotFoundError  from .audio_utils import AudioInput, load_audio from .dynamic_modul...

[View in documentation](processing_utils.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoProcessor"):         """         Register th...

[View in documentation](processing_utils.py_docs.md)

### `auto_map`

Occurrences: 3

Context: ... attributes to be kept         attrs_to_save += ["auto_map"]          if "tokenizer" in output:             ...

[View in documentation](processing_utils.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](processing_utils.py_docs.md)

### `auto_processor_class`

Occurrences: 4

Context: ...ODALITY_TO_AUTOPROCESSOR_MAPPING:                 auto_processor_class = MODALITY_TO_AUTOPROCESSOR_MAPPING[sub_processor...

[View in documentation](processing_utils.py_docs.md)

### `batch_audios`

Occurrences: 5

Context: ...  batch_images, batch_videos = [], []             batch_audios = []             for conversation in conversation...

[View in documentation](processing_utils.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ..."other functions can find it!"         )      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_utils.py_docs.md)

### `batch_images`

Occurrences: 4

Context: ...m_load_kwargs"]          if tokenize:             batch_images, batch_videos = [], []             batch_audios =...

[View in documentation](processing_utils.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... The output is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_...

[View in documentation](processing_utils.py_docs.md)

### `batch_videos`

Occurrences: 4

Context: ...]          if tokenize:             batch_images, batch_videos = [], []             batch_audios = []           ...

[View in documentation](processing_utils.py_docs.md)

### `bisect`

Occurrences: 3

Context: .../loading class for common processors. """  import bisect import copy import inspect import json import os ...

[View in documentation](processing_utils.py_docs.md)

### `bisect_left`

Occurrences: 2

Context: ...]:                             start_pos = bisect.bisect_left(offset_starts, assistant_start_char)             ...

[View in documentation](processing_utils.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...batched else prompt             if self.tokenizer.bos_token is not None and single_prompt.startswith(self.tok...

[View in documentation](processing_utils.py_docs.md)

### `cache`

Occurrences: 3

Context: ...                 # Load from local folder or from cache or download from model Hub and cache             ...

[View in documentation](processing_utils.py_docs.md)

### `cache_dir`

Occurrences: 17

Context: ...tokenizer_kwargs = copy.deepcopy(kwargs)          cache_dir = kwargs.pop("cache_dir", None)         force_dow...

[View in documentation](processing_utils.py_docs.md)

### `cached_file`

Occurrences: 8

Context: ...SOR_NAME,     PushToHubMixin,     TensorType,     cached_file,     copy_func,     direct_transformers_import,  ...

[View in documentation](processing_utils.py_docs.md)

### `cast_array_to_list`

Occurrences: 3

Context: ...value)             return dictionary          def cast_array_to_list(dictionary):             """             Numpy ar...

[View in documentation](processing_utils.py_docs.md)

### `char_end`

Occurrences: 1

Context: ...           Whether or not to return `(char_start, char_end)` for each token.         return_length (`bool`, ...

[View in documentation](processing_utils.py_docs.md)

### `char_start`

Occurrences: 1

Context: ...ptional*):             Whether or not to return `(char_start, char_end)` for each token.         return_length...

[View in documentation](processing_utils.py_docs.md)

### `char_tokenizer`

Occurrences: 2

Context: ...      del output["protein_tokenizer"]         if "char_tokenizer" in output:             del output["char_tokenize...

[View in documentation](processing_utils.py_docs.md)

### `chat_template`

Occurrences: 45

Context: ... never be a positional arg         setattr(self, "chat_template", kwargs.pop("chat_template", None))          # C...

[View in documentation](processing_utils.py_docs.md)

### `chat_template_dir`

Occurrences: 3

Context: ....join(save_directory, CHAT_TEMPLATE_FILE)         chat_template_dir = os.path.join(save_directory, CHAT_TEMPLATE_DIR)...

[View in documentation](processing_utils.py_docs.md)

### `chat_template_json`

Occurrences: 2

Context: ...ile, encoding="utf-8") as reader:                 chat_template_json = json.loads(reader.read())                 chat_...

[View in documentation](processing_utils.py_docs.md)

### `chat_template_utils`

Occurrences: 1

Context: ...  list_repo_templates,     logging, ) from .utils.chat_template_utils import render_jinja_template from .utils.type_val...

[View in documentation](processing_utils.py_docs.md)

### `chat_templates`

Occurrences: 11

Context: ...inja             # and the other templates in the chat_templates/ directory             for template_name, templat...

[View in documentation](processing_utils.py_docs.md)

### `chat_templating`

Occurrences: 2

Context: ...(https://huggingface.co/docs/transformers/main/en/chat_templating#automated-function-conversion-for-tool-use)      ...

[View in documentation](processing_utils.py_docs.md)

### `check_argument_for_proper_class`

Occurrences: 3

Context: ...ne)) is not None:             proper_class = self.check_argument_for_proper_class("audio_tokenizer", audio_tokenizer)             i...

[View in documentation](processing_utils.py_docs.md)

### `class`

Occurrences: 40

Context: ... under the License. """ Processing saving/loading class for common processors. """  import bisect import ...

[View in documentation](processing_utils.py_docs.md)

### `class_name`

Occurrences: 5

Context: ...:             argument_name = "tokenizer"         class_name = MODALITY_TO_BASE_CLASS_MAPPING.get(argument_nam...

[View in documentation](processing_utils.py_docs.md)

### `co_argcount`

Occurrences: 1

Context: ...it__.__code__.co_varnames[: cls.__init__.__code__.co_argcount][1:]          # validate both processor_dict and ...

[View in documentation](processing_utils.py_docs.md)

### `co_varnames`

Occurrences: 1

Context: ... accepted_args_and_kwargs = cls.__init__.__code__.co_varnames[: cls.__init__.__code__.co_argcount][1:]         ...

[View in documentation](processing_utils.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](processing_utils.py_docs.md)

### `common_kwargs`

Occurrences: 7

Context: ...put_kwargs.update(default_kwargs)          # For `common_kwargs` just update all modality-specific kwargs with sa...

[View in documentation](processing_utils.py_docs.md)

### `continue_final_message`

Occurrences: 6

Context: ...emplate for this argument to have any effect.     continue_final_message (bool, *optional*):         If this is set, the c...

[View in documentation](processing_utils.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...masks"] = assistant_masks                     out.convert_to_tensors(tensor_type=kwargs.get("return_tensors"))        ...

[View in documentation](processing_utils.py_docs.md)

### `copy`

Occurrences: 10

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](processing_utils.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...hToHubMixin,     TensorType,     cached_file,     copy_func,     direct_transformers_import,     download_url...

[View in documentation](processing_utils.py_docs.md)

### `crop_size`

Occurrences: 6

Context: ... of the input to `size["shortest_edge"]`.         crop_size (`dict[str, int]`, *optional*):             Desir...

[View in documentation](processing_utils.py_docs.md)

### `current_mask`

Occurrences: 3

Context: ...in range(len(input_ids)):                         current_mask = [0] * len(input_ids[i])                        ...

[View in documentation](processing_utils.py_docs.md)

### `custom_class`

Occurrences: 6

Context: ...kup_location in lookup_locations:             for custom_class in lookup_location._extra_content.values():      ...

[View in documentation](processing_utils.py_docs.md)

### `custom_object_save`

Occurrences: 3

Context: ...put, load_audio from .dynamic_module_utils import custom_object_save from .feature_extraction_utils import BatchFeatur...

[View in documentation](processing_utils.py_docs.md)

### `custom_subclass`

Occurrences: 4

Context: ...nce(custom_class, tuple):                     for custom_subclass in custom_class:                         if custo...

[View in documentation](processing_utils.py_docs.md)

### `data_format`

Occurrences: 4

Context: ...        Whether to center crop the image.         data_format (`ChannelDimension` or `str`, *optional*):       ...

[View in documentation](processing_utils.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ... import sys import typing from dataclasses import dataclass from pathlib import Path from typing import Annot...

[View in documentation](processing_utils.py_docs.md)

### `dataclasses`

Occurrences: 2

Context: ...port json import os import sys import typing from dataclasses import dataclass from pathlib import Path from ty...

[View in documentation](processing_utils.py_docs.md)

### `decode`

Occurrences: 6

Context: ...er"):             raise ValueError(f"Cannot batch decode text: {self.__class__.__name__} has no tokenizer....

[View in documentation](processing_utils.py_docs.md)

### `default_kwargs`

Occurrences: 7

Context: ...          "videos_kwargs": {},         }          default_kwargs = {             "text_kwargs": {},             "i...

[View in documentation](processing_utils.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ... of the input to `size["shortest_edge"]`.         default_to_square (`bool`, *optional*, defaults to `self.default_to...

[View in documentation](processing_utils.py_docs.md)

### `default_value`

Occurrences: 2

Context: ...plate.__annotations__[kwarg_type]                 default_value = getattr(kwarg_type_defaults, key, None)        ...

[View in documentation](processing_utils.py_docs.md)

### `device_validator`

Occurrences: 3

Context: ...template from .utils.type_validators import (     device_validator,     image_size_validator,     padding_validator,...

[View in documentation](processing_utils.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...  TensorType,     cached_file,     copy_func,     direct_transformers_import,     download_url,     is_offline_mode,     is_re...

[View in documentation](processing_utils.py_docs.md)

### `disable_grouping`

Occurrences: 2

Context: ...'np'`: Return NumPy `np.ndarray` objects.         disable_grouping (`bool`, *optional*):             Whether to grou...

[View in documentation](processing_utils.py_docs.md)

### `do_center_crop`

Occurrences: 4

Context: ... int, "width" int}` to pad the images to.         do_center_crop (`bool`, *optional*):             Whether to cent...

[View in documentation](processing_utils.py_docs.md)

### `do_convert_rgb`

Occurrences: 5

Context: ... methods and docstrings.      Attributes:         do_convert_rgb (`bool`):             Whether to convert the vide...

[View in documentation](processing_utils.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...ale factor to use if rescaling the image.         do_normalize (`bool`, *optional*):             Whether to norm...

[View in documentation](processing_utils.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...ument is not provided.             - `False` or `'do_not_pad'`         max_length (`int`, *optional*):        ...

[View in documentation](processing_utils.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...eviation to use if normalizing the image.         do_pad (`bool`, *optional*):             Whether to pad ...

[View in documentation](processing_utils.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...ling filter to use if resizing the image.         do_rescale (`bool`, *optional*):             Whether to resc...

[View in documentation](processing_utils.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...ether to convert the video to RGB format.         do_resize (`bool`, *optional*):             Whether to resi...

[View in documentation](processing_utils.py_docs.md)

### `do_sample_frames`

Occurrences: 6

Context: ...  Whether to pad the images in the batch.         do_sample_frames (`bool`, *optional*):             Whether to samp...

[View in documentation](processing_utils.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...   copy_func,     direct_transformers_import,     download_url,     is_offline_mode,     is_remote_url,     is_t...

[View in documentation](processing_utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ... .audio_utils import AudioInput, load_audio from .dynamic_module_utils import custom_object_save from .feature_extractio...

[View in documentation](processing_utils.py_docs.md)

### `elif`

Occurrences: 11

Context: ... dictionary[key] = value.tolist()                 elif isinstance(value, dict):                     dict...

[View in documentation](processing_utils.py_docs.md)

### `end_pos`

Occurrences: 3

Context: ...assistant_start_char)                             end_pos = bisect.bisect_left(offset_starts, assistant_end...

[View in documentation](processing_utils.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ....         """         os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](processing_utils.py_docs.md)

### `feature_extraction_auto`

Occurrences: 2

Context: ...  "feature_extractor": ("transformers.models.auto.feature_extraction_auto", "AutoFeatureExtractor"),         "audio_process...

[View in documentation](processing_utils.py_docs.md)

### `feature_extraction_utils`

Occurrences: 4

Context: ...amic_module_utils import custom_object_save from .feature_extraction_utils import BatchFeature from .image_utils import Chan...

[View in documentation](processing_utils.py_docs.md)

### `feature_extractor`

Occurrences: 7

Context: ...processing_auto", "AutoVideoProcessor"),         "feature_extractor": ("transformers.models.auto.feature_extraction_a...

[View in documentation](processing_utils.py_docs.md)

### `file_type`

Occurrences: 1

Context: ....pop("_from_auto", False)          user_agent = {"file_type": "processor", "from_auto_class": from_auto_class...

[View in documentation](processing_utils.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](processing_utils.py_docs.md)

### `force_download`

Occurrences: 15

Context: ...cache_dir = kwargs.pop("cache_dir", None)         force_download = kwargs.pop("force_download", False)         pro...

[View in documentation](processing_utils.py_docs.md)

### `from`

Occurrences: 44

Context: ...ct import json import os import sys import typing from dataclasses import dataclass from pathlib import ...

[View in documentation](processing_utils.py_docs.md)

### `from_args_and_dict`

Occurrences: 3

Context: ...type [`~processing_utils.ProcessingMixin`] using `from_args_and_dict`.          Parameters:             pretrained_mod...

[View in documentation](processing_utils.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)          user_a...

[View in documentation](processing_utils.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ... subfolder = kwargs.pop("subfolder", "")          from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](processing_utils.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...      can be reloaded using the [`~ProcessorMixin.from_pretrained`] method.          <Tip>          This class meth...

[View in documentation](processing_utils.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...pt      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=True, **kwargs):         """...

[View in documentation](processing_utils.py_docs.md)

### `generation_indices`

Occurrences: 2

Context: ...     batch_videos.append(videos)          prompt, generation_indices = render_jinja_template(             conversation...

[View in documentation](processing_utils.py_docs.md)

### `get_attributes`

Occurrences: 15

Context: ...for key in kwargs:             if key not in self.get_attributes():                 raise TypeError(f"Unexpected k...

[View in documentation](processing_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...utils import PILImageResampling  logger = logging.get_logger(__name__)  # type hinting: specifying the type of...

[View in documentation](processing_utils.py_docs.md)

### `get_possibly_dynamic_module`

Occurrences: 4

Context: ...me, tuple):             proper_class = tuple(self.get_possibly_dynamic_module(n) for n in class_name if n is not None)         ...

[View in documentation](processing_utils.py_docs.md)

### `get_processor_dict`

Occurrences: 2

Context: ...    return return_files      @classmethod     def get_processor_dict(         cls, pretrained_model_name_or_path: Unio...

[View in documentation](processing_utils.py_docs.md)

### `high_priority_kwargs`

Occurrences: 2

Context: ...rve BC.                 ```python                 high_priority_kwargs = {"crop_size" = {"height": 222, "width": 222}, "...

[View in documentation](processing_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ... import numpy as np import typing_extensions from huggingface_hub.dataclasses import validate_typed_dict from huggi...

[View in documentation](processing_utils.py_docs.md)

### `huggingface_hub.dataclasses`

Occurrences: 1

Context: ... import numpy as np import typing_extensions from huggingface_hub.dataclasses import validate_typed_dict from huggingface_hub.e...

[View in documentation](processing_utils.py_docs.md)

### `huggingface_hub.errors`

Occurrences: 1

Context: ...e_hub.dataclasses import validate_typed_dict from huggingface_hub.errors import EntryNotFoundError  from .audio_utils impo...

[View in documentation](processing_utils.py_docs.md)

### `ids_count`

Occurrences: 3

Context: ...getattr(self, f"{modality}_token_id")             ids_count = [list(ids).count(token_id) for ids in text_inpu...

[View in documentation](processing_utils.py_docs.md)

### `im_list`

Occurrences: 2

Context: ...          images_exist = any((im is not None) for im_list in batch_images for im in im_list)             vi...

[View in documentation](processing_utils.py_docs.md)

### `image_fnames`

Occurrences: 2

Context: ..."audio"                     ]                     image_fnames = [                         vision_info[key]     ...

[View in documentation](processing_utils.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...          Whether to normalize the image.         image_mean (`float` or `list[float] or tuple[float, float, f...

[View in documentation](processing_utils.py_docs.md)

### `image_processing_auto`

Occurrences: 1

Context: ...    "image_processor": ("transformers.models.auto.image_processing_auto", "AutoImageProcessor"),         "video_processor...

[View in documentation](processing_utils.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...xin.from_pretrained`], image processor         [`~image_processing_utils.ImageProcessingMixin`] and the tokenizer         ...

[View in documentation](processing_utils.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...ccessed.     """      _MAPPING_NAMES = {         "image_processor": ("transformers.models.auto.image_processing_aut...

[View in documentation](processing_utils.py_docs.md)

### `image_processor_class`

Occurrences: 1

Context: ... "max_length"})                 image_processor = image_processor_class(...)                 processor(tokenizer, image_p...

[View in documentation](processing_utils.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ... only relevant for fast image processing.         image_seq_length (`int`, *optional*):             The number of im...

[View in documentation](processing_utils.py_docs.md)

### `image_size_validator`

Occurrences: 6

Context: ...ype_validators import (     device_validator,     image_size_validator,     padding_validator,     positive_any_number, ...

[View in documentation](processing_utils.py_docs.md)

### `image_std`

Occurrences: 4

Context: ...    Mean to use if normalizing the image.         image_std (`float` or `list[float] or tuple[float, float, f...

[View in documentation](processing_utils.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...eature_extraction_utils import BatchFeature from .image_utils import ChannelDimension, ImageInput, is_vision_av...

[View in documentation](processing_utils.py_docs.md)

### `images_exist`

Occurrences: 2

Context: ...   kwargs["do_sample_frames"] = True              images_exist = any((im is not None) for im_list in batch_image...

[View in documentation](processing_utils.py_docs.md)

### `images_kwargs`

Occurrences: 10

Context: ...sorKwargs(ProcessingKwargs, total=False):         images_kwargs: ModelImagesKwargs         _defaults = {         ...

[View in documentation](processing_utils.py_docs.md)

### `init_kwargs`

Occurrences: 4

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs if hasattr(self, "tokenizer") else {},           ...

[View in documentation](processing_utils.py_docs.md)

### `input_data`

Occurrences: 3

Context: ...= getattr(self, attribute_name, None)             input_data, input_kwargs = attribute_to_kwargs[attribute_nam...

[View in documentation](processing_utils.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...el dimension format for the output image.         input_data_format (`ChannelDimension` or `str`, *optional*):       ...

[View in documentation](processing_utils.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...g = out.pop("offset_mapping")                     input_ids = out["input_ids"]                     for i in r...

[View in documentation](processing_utils.py_docs.md)

### `input_kwargs`

Occurrences: 2

Context: ...lf, attribute_name, None)             input_data, input_kwargs = attribute_to_kwargs[attribute_name]            ...

[View in documentation](processing_utils.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...processors. """  import bisect import copy import inspect import json import os import sys import typing fr...

[View in documentation](processing_utils.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ...onversation[0], "content")         ):             is_batched = True             conversations = conversation  ...

[View in documentation](processing_utils.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...HAT_TEMPLATE_DIR)                 if template_dir.is_dir():                     for template_file in templ...

[View in documentation](processing_utils.py_docs.md)

### `is_local`

Occurrences: 4

Context: ...path = str(pretrained_model_name_or_path)         is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](processing_utils.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...direct_transformers_import,     download_url,     is_offline_mode,     is_remote_url,     is_torch_available,     l...

[View in documentation](processing_utils.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ...mport,     download_url,     is_offline_mode,     is_remote_url,     is_torch_available,     list_repo_templates,...

[View in documentation](processing_utils.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...s from the end of the truncated sequence.         is_split_into_words (`bool`, *optional*):             Whether or not ...

[View in documentation](processing_utils.py_docs.md)

### `is_tokenizers_fast`

Occurrences: 2

Context: ... render it directly                 pass          is_tokenizers_fast = hasattr(self, "tokenizer") and self.tokenizer._...

[View in documentation](processing_utils.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ..._url,     is_offline_mode,     is_remote_url,     is_torch_available,     list_repo_templates,     logging, ) from .ut...

[View in documentation](processing_utils.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ....image_utils import ChannelDimension, ImageInput, is_vision_available from .tokenization_utils_base import (     Paddin...

[View in documentation](processing_utils.py_docs.md)

### `json`

Occurrences: 15

Context: ...  import bisect import copy import inspect import json import os import sys import typing from dataclass...

[View in documentation](processing_utils.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path: Union[str, os.PathLike]):         """         Sa...

[View in documentation](processing_utils.py_docs.md)

### `keys`

Occurrences: 12

Context: ...       return key in self._MAPPING_NAMES      def keys(self):         return self._MAPPING_NAMES.keys() ...

[View in documentation](processing_utils.py_docs.md)

### `kwarg_type`

Occurrences: 4

Context: ...    "template_kwargs": {},         }          for kwarg_type in processed_kwargs:             for key in AllKw...

[View in documentation](processing_utils.py_docs.md)

### `kwarg_type_defaults`

Occurrences: 2

Context: ...ns__[kwarg_type].__annotations__:                 kwarg_type_defaults = AllKwargsForChatTemplate.__annotations__[kwarg_...

[View in documentation](processing_utils.py_docs.md)

### `kwarg_value`

Occurrences: 7

Context: ...       if modality in kwargs:                     kwarg_value = kwargs[modality].pop(modality_key, "__empty__")...

[View in documentation](processing_utils.py_docs.md)

### `kwargs.`

Occurrences: 29

Context: ...tional arg         setattr(self, "chat_template", kwargs.pop("chat_template", None))          # Check audio...

[View in documentation](processing_utils.py_docs.md)

### `kwargs_from_config`

Occurrences: 3

Context: ...t_kwargs(processor_config, valid_kwargs):         kwargs_from_config = set(processor_config.keys())         valid_kwar...

[View in documentation](processing_utils.py_docs.md)

### `list_repo_templates`

Occurrences: 2

Context: ...e,     is_remote_url,     is_torch_available,     list_repo_templates,     logging, ) from .utils.chat_template_utils i...

[View in documentation](processing_utils.py_docs.md)

### `load_audio`

Occurrences: 3

Context: ...tFoundError  from .audio_utils import AudioInput, load_audio from .dynamic_module_utils import custom_object_s...

[View in documentation](processing_utils.py_docs.md)

### `load_audio_from_video`

Occurrences: 3

Context: ...ly. If not passed, the whole video is loaded.     load_audio_from_video (`bool`, *optional*):             Whether to use ...

[View in documentation](processing_utils.py_docs.md)

### `local`

Occurrences: 3

Context: ...AME              try:                 # Load from local folder or from cache or download from model Hub a...

[View in documentation](processing_utils.py_docs.md)

### `local_files_only`

Occurrences: 20

Context: ...        token = kwargs.pop("token", None)         local_files_only = kwargs.pop("local_files_only", False)         r...

[View in documentation](processing_utils.py_docs.md)

### `lookup_location`

Occurrences: 2

Context: ...AUDIO_TOKENIZATION_MAPPING,         ]         for lookup_location in lookup_locations:             for custom_class...

[View in documentation](processing_utils.py_docs.md)

### `lookup_locations`

Occurrences: 2

Context: ...getattr(transformers_module, module_name)         lookup_locations = [             transformers_module.IMAGE_PROCESS...

[View in documentation](processing_utils.py_docs.md)

### `map_preprocessor_kwargs`

Occurrences: 7

Context: ...          "videos_kwargs": {},         }          map_preprocessor_kwargs = {             "text_kwargs": "tokenizer",      ...

[View in documentation](processing_utils.py_docs.md)

### `max_length`

Occurrences: 17

Context: ...       Activates and controls truncation.         max_length (`int`, *optional*):             Controls the max...

[View in documentation](processing_utils.py_docs.md)

### `merged_typed_dict`

Occurrences: 1

Context: ... typed_dict_obj = TypedDict(                     "merged_typed_dict",                     {**preprocessor_typed_dict_...

[View in documentation](processing_utils.py_docs.md)

### `method`

Occurrences: 18

Context: ...rocessingKwargs],     ):         """         Main method to prepare for model inputs. This method forwards...

[View in documentation](processing_utils.py_docs.md)

### `methods`

Occurrences: 6

Context: ... documentation, check out tokenization_utils_base methods and     docstrings associated.      Attributes:  ...

[View in documentation](processing_utils.py_docs.md)

### `mm_load_kwargs`

Occurrences: 7

Context: ...alse):     processor_kwargs: ProcessingKwargs     mm_load_kwargs: ChatTemplateLoadKwargs     template_kwargs: Proc...

[View in documentation](processing_utils.py_docs.md)

### `modality_key`

Occurrences: 15

Context: ...ith arguments from tokenizer init             for modality_key in modality_valid_kwargs:                 # init ...

[View in documentation](processing_utils.py_docs.md)

### `modality_valid_kwargs`

Occurrences: 6

Context: ... helps prevent accidental mismatches.             modality_valid_kwargs = set(ModelProcessorKwargs.__annotations__[modali...

[View in documentation](processing_utils.py_docs.md)

### `model`

Occurrences: 31

Context: ...y to pad the returned sequences (according to the model's padding side and padding             index) amo...

[View in documentation](processing_utils.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...er.decode(*args, **kwargs)      @property     def model_input_names(self):         model_input_names = []         for...

[View in documentation](processing_utils.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...MetadataType   if is_torch_available():     from .modeling_utils import PreTrainedAudioTokenizerBase  if is_vision...

[View in documentation](processing_utils.py_docs.md)

### `module_name`

Occurrences: 8

Context: ...NG_NAMES:             raise KeyError(key)         module_name, attr_name = self._MAPPING_NAMES[key]         mod...

[View in documentation](processing_utils.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...atureExtractor.save_pretrained`] method, e.g., `./my_model_directory/`.                 - a path or url to a saved fea...

[View in documentation](processing_utils.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...dio_tokenizer_name_or_path": self.audio_tokenizer.name_or_path,             }             output["audio_tokenize...

[View in documentation](processing_utils.py_docs.md)

### `new_image_kwarg`

Occurrences: 2

Context: ...lImagesKwargs(ImagesKwargs, total=False):         new_image_kwarg: Optional[bool]      class ModelProcessorKwargs(P...

[View in documentation](processing_utils.py_docs.md)

### `non_modality_kwargs`

Occurrences: 2

Context: ...update modality kwargs with passed kwargs         non_modality_kwargs = set(kwargs) - set(output_kwargs)         for mo...

[View in documentation](processing_utils.py_docs.md)

### `num_audio_tokens`

Occurrences: 1

Context: ... num_video_tokens: Optional[list[int]] = None     num_audio_tokens: Optional[list[int]] = None     num_image_patches...

[View in documentation](processing_utils.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ...duration, fps and total number of frames.         num_frames (`int`, *optional*):             Maximum number o...

[View in documentation](processing_utils.py_docs.md)

### `num_image_patches`

Occurrences: 1

Context: ... num_audio_tokens: Optional[list[int]] = None     num_image_patches: Optional[list[int]] = None      def __contains__...

[View in documentation](processing_utils.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ... might change its API in the future.     """      num_image_tokens: Optional[list[int]] = None     num_video_tokens:...

[View in documentation](processing_utils.py_docs.md)

### `num_video_tokens`

Occurrences: 1

Context: ... num_image_tokens: Optional[list[int]] = None     num_video_tokens: Optional[list[int]] = None     num_audio_tokens:...

[View in documentation](processing_utils.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...eral, Optional, TypedDict, TypeVar, Union  import numpy as np import typing_extensions from huggingface_h...

[View in documentation](processing_utils.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...o_hub.__doc__.format(         object="processor", object_class="AutoProcessor", object_files="processor files"  ...

[View in documentation](processing_utils.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...object="processor", object_class="AutoProcessor", object_files="processor files"     ) ...

[View in documentation](processing_utils.py_docs.md)

### `offset_mapping`

Occurrences: 3

Context: ...         assistant_masks = []                     offset_mapping = out.pop("offset_mapping")                     i...

[View in documentation](processing_utils.py_docs.md)

### `offset_starts`

Occurrences: 3

Context: ...fsets = offset_mapping[i]                         offset_starts = [start for start, end in offsets]              ...

[View in documentation](processing_utils.py_docs.md)

### `output_chat_template_file_jinja`

Occurrences: 5

Context: ...path.join(save_directory, PROCESSOR_NAME)         output_chat_template_file_jinja = os.path.join(save_directory, CHAT_TEMPLATE_FILE...

[View in documentation](processing_utils.py_docs.md)

### `output_kwarg`

Occurrences: 2

Context: ...wargs) - set(output_kwargs)         for modality, output_kwarg in output_kwargs.items():             modality_va...

[View in documentation](processing_utils.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ...ence over defaults.          Returns:             output_kwargs (`Dict`):                 Dictionary of per-modal...

[View in documentation](processing_utils.py_docs.md)

### `output_processor_file`

Occurrences: 4

Context: ...lus we save chat_template in its own file         output_processor_file = os.path.join(save_directory, PROCESSOR_NAME)   ...

[View in documentation](processing_utils.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ...  Whether to pad the images in the batch.         pad_size (`dict[str, int]`, *optional*):             The s...

[View in documentation](processing_utils.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...r not the input is already pre-tokenized.         pad_to_multiple_of (`int`, *optional*):             If set, will pad...

[View in documentation](processing_utils.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...t to print more information and warnings.         padding_side (`str`, *optional*):             The side on whic...

[View in documentation](processing_utils.py_docs.md)

### `padding_validator`

Occurrences: 3

Context: ...  device_validator,     image_size_validator,     padding_validator,     positive_any_number,     positive_int,     r...

[View in documentation](processing_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort typing from dataclasses import dataclass from pathlib import Path from typing import Annotated, Any, Li...

[View in documentation](processing_utils.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...or local path which will be used to form         `pixel_values` when `return_dict=True`. If not provided, one wi...

[View in documentation](processing_utils.py_docs.md)

### `positive_any_number`

Occurrences: 2

Context: ... image_size_validator,     padding_validator,     positive_any_number,     positive_int,     resampling_validator,     ...

[View in documentation](processing_utils.py_docs.md)

### `positive_int`

Occurrences: 8

Context: ...  padding_validator,     positive_any_number,     positive_int,     resampling_validator,     tensor_type_valida...

[View in documentation](processing_utils.py_docs.md)

### `possible_modality_keywords`

Occurrences: 2

Context: ...os_kwargs": "video_processor",         }          possible_modality_keywords = {"text", "audio", "videos", "images"}         u...

[View in documentation](processing_utils.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...n out["input_ids"]         return prompt      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=True...

[View in documentation](processing_utils.py_docs.md)

### `preprocessor_config`

Occurrences: 2

Context: ...template_filepath}")          # Create a unified `preprocessor_config.json` and save all attributes as a composite conf...

[View in documentation](processing_utils.py_docs.md)

### `preprocessor_typed_dict_obj`

Occurrences: 2

Context: ...one:                     continue                 preprocessor_typed_dict_obj = getattr(preprocessor, "valid_kwargs")          ...

[View in documentation](processing_utils.py_docs.md)

### `preprocessor_valid_kwargs`

Occurrences: 6

Context: ...processor_kwargs[modality], None)                 preprocessor_valid_kwargs = (                     getattr(preprocessor, "va...

[View in documentation](processing_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 31

Context: ...ssmethod     def get_processor_dict(         cls, pretrained_model_name_or_path: Union[str, os.PathLike], **kwargs     ) -> tuple...

[View in documentation](processing_utils.py_docs.md)

### `processed_kwargs`

Occurrences: 9

Context: ...ld be used by different parts of template         processed_kwargs = {             "mm_load_kwargs": {},            ...

[View in documentation](processing_utils.py_docs.md)

### `processing`

Occurrences: 14

Context: ...al=False):     """     Keyword arguments for text processing. For extended documentation, check out tokenizati...

[View in documentation](processing_utils.py_docs.md)

### `processing_utils`

Occurrences: 4

Context: ... for instantiating a         processor of type [`~processing_utils.ProcessingMixin`] using `from_args_and_dict`.    ...

[View in documentation](processing_utils.py_docs.md)

### `processor`

Occurrences: 52

Context: ...__name__)  # type hinting: specifying the type of processor class that inherits from ProcessorMixin SpecificP...

[View in documentation](processing_utils.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ...essor_class" is correctly             # saved as "processor_class"             _processor_class = dictionary.pop("_...

[View in documentation](processing_utils.py_docs.md)

### `processor_config`

Occurrences: 7

Context: ... file. The other attributes are saved as part of `processor_config.json`             if attribute_name == "tokenizer...

[View in documentation](processing_utils.py_docs.md)

### `processor_dict`

Occurrences: 22

Context: ..._template` in its own file. We can't get it from `processor_dict` as we popped it in `to_dict`         # to avoid ...

[View in documentation](processing_utils.py_docs.md)

### `processor_file`

Occurrences: 5

Context: ...isdir(pretrained_model_name_or_path):             processor_file = os.path.join(pretrained_model_name_or_path, PRO...

[View in documentation](processing_utils.py_docs.md)

### `processor_kwargs`

Occurrences: 1

Context: ...wargsForChatTemplate(TypedDict, total=False):     processor_kwargs: ProcessingKwargs     mm_load_kwargs: ChatTemplat...

[View in documentation](processing_utils.py_docs.md)

### `proper_class`

Occurrences: 6

Context: ...audio_tokenizer", None)) is not None:             proper_class = self.check_argument_for_proper_class("audio_tok...

[View in documentation](processing_utils.py_docs.md)

### `protein_tokenizer`

Occurrences: 3

Context: ...      del output["qformer_tokenizer"]         if "protein_tokenizer" in output:             del output["protein_token...

[View in documentation](processing_utils.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...}"      def save_pretrained(self, save_directory, push_to_hub: bool = False, **kwargs):         """         Sav...

[View in documentation](processing_utils.py_docs.md)

### `qformer_tokenizer`

Occurrences: 2

Context: ...:             del output["tokenizer"]         if "qformer_tokenizer" in output:             del output["qformer_token...

[View in documentation](processing_utils.py_docs.md)

### `raise`

Occurrences: 28

Context: ...   if key not in self._MAPPING_NAMES:             raise KeyError(key)         module_name, attr_name = se...

[View in documentation](processing_utils.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...al*):             The sampling rate at which the `raw_speech` input was sampled.         raw_speech (`np.ndarr...

[View in documentation](processing_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...      return attributes      @classmethod     def register_for_auto_class(cls, auto_class="AutoProcessor"):         """    ...

[View in documentation](processing_utils.py_docs.md)

### `render_jinja_template`

Occurrences: 2

Context: ...logging, ) from .utils.chat_template_utils import render_jinja_template from .utils.type_validators import (     device_v...

[View in documentation](processing_utils.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](processing_utils.py_docs.md)

### `resampling_validator`

Occurrences: 3

Context: ...r,     positive_any_number,     positive_int,     resampling_validator,     tensor_type_validator,     truncation_valida...

[View in documentation](processing_utils.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...ther to rescale the image by the specified scale `rescale_factor`.         rescale_factor (`int` or `float`, *opti...

[View in documentation](processing_utils.py_docs.md)

### `resolved_additional_chat_template_files`

Occurrences: 4

Context: ...      additional_chat_template_files = {}         resolved_additional_chat_template_files = {}         if os.path.isfile(pretrained_model_n...

[View in documentation](processing_utils.py_docs.md)

### `resolved_audio_tokenizer_file`

Occurrences: 6

Context: ...esolved_raw_chat_template_file = None             resolved_audio_tokenizer_file = None             is_local = True         elif i...

[View in documentation](processing_utils.py_docs.md)

### `resolved_chat_template_file`

Occurrences: 5

Context: ...file as pretrained_model_name_or_path             resolved_chat_template_file = None             resolved_raw_chat_template_fil...

[View in documentation](processing_utils.py_docs.md)

### `resolved_processor_file`

Occurrences: 8

Context: ...sfile(pretrained_model_name_or_path):             resolved_processor_file = pretrained_model_name_or_path             # can...

[View in documentation](processing_utils.py_docs.md)

### `resolved_raw_chat_template_file`

Occurrences: 5

Context: ...   resolved_chat_template_file = None             resolved_raw_chat_template_file = None             resolved_audio_tokenizer_file ...

[View in documentation](processing_utils.py_docs.md)

### `return_assistant_mask`

Occurrences: 1

Context: ...s["template_kwargs"],  # different flags such as `return_assistant_mask`             **self.tokenizer.special_tokens_map,...

[View in documentation](processing_utils.py_docs.md)

### `return_assistant_tokens_mask`

Occurrences: 7

Context: ... at the same time as `add_generation_prompt`.     return_assistant_tokens_mask (`bool`, defaults to `False`):         Whether to...

[View in documentation](processing_utils.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...        Whether to return token type IDs.         return_attention_mask (`bool`, *optional*):             Whether to retu...

[View in documentation](processing_utils.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...       Whether to tokenize the output or not.     return_dict (`bool`, defaults to `False`):         Whether to...

[View in documentation](processing_utils.py_docs.md)

### `return_files`

Occurrences: 2

Context: ...cessor saved in {output_processor_file}")         return_files = [output_processor_file]          if push_to_hub...

[View in documentation](processing_utils.py_docs.md)

### `return_length`

Occurrences: 2

Context: ... `(char_start, char_end)` for each token.         return_length (`bool`, *optional*):             Whether or not ...

[View in documentation](processing_utils.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ... only relevant for fast image processing.         return_metadata (`bool`, *optional*):             Whether to retu...

[View in documentation](processing_utils.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 2

Context: ...he side on which padding will be applied.         return_mm_token_type_ids (`bool`, *optional*):             Whether to retu...

[View in documentation](processing_utils.py_docs.md)

### `return_offsets_mapping`

Occurrences: 3

Context: ...o return special tokens mask information.         return_offsets_mapping (`bool`, *optional*):             Whether or not ...

[View in documentation](processing_utils.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 2

Context: ...    Whether to return the attention mask.         return_overflowing_tokens (`bool`, *optional*):             Whether or not ...

[View in documentation](processing_utils.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 2

Context: ...ot to return overflowing token sequences.         return_special_tokens_mask (`bool`, *optional*):             Whether or not ...

[View in documentation](processing_utils.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...ndicating mm placeholder token positions.         return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_utils.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...ence to a multiple of the provided value.         return_token_type_ids (`bool`, *optional*):             Whether to retu...

[View in documentation](processing_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 3

Context: ...   processor_dict = processor_dict.copy()         return_unused_kwargs = kwargs.pop("return_unused_kwargs", False)      ...

[View in documentation](processing_utils.py_docs.md)

### `sampling_rate`

Occurrences: 7

Context: ...ts for audio processing.      Attributes:         sampling_rate (`int`, *optional*):             The sampling rat...

[View in documentation](processing_utils.py_docs.md)

### `save_directory`

Occurrences: 14

Context: ...to_json_string()}"      def save_pretrained(self, save_directory, push_to_hub: bool = False, **kwargs):         ""...

[View in documentation](processing_utils.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...ibutes_repr}\n\n{self.to_json_string()}"      def save_pretrained(self, save_directory, push_to_hub: bool = False, ...

[View in documentation](processing_utils.py_docs.md)

### `save_public_processor_class`

Occurrences: 3

Context: ...         del output["chat_template"]          def save_public_processor_class(dictionary):             # make sure private name...

[View in documentation](processing_utils.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_length,)`.       ...

[View in documentation](processing_utils.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...   Resize the shorter side of the input to `size["shortest_edge"]`.         crop_size (`dict[str, int]`, *optiona...

[View in documentation](processing_utils.py_docs.md)

### `single_prompt`

Occurrences: 2

Context: ...without actionable solution for users             single_prompt = prompt[0] if is_batched else prompt            ...

[View in documentation](processing_utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ocess_image_text_to_text(self, generated_outputs, skip_special_tokens=True, **kwargs):         """         Post-process...

[View in documentation](processing_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...          return json.dumps(dictionary, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](processing_utils.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...turn_assistant_mask`             **self.tokenizer.special_tokens_map,  # tokenizer special tokens are used by some tem...

[View in documentation](processing_utils.py_docs.md)

### `start_pos`

Occurrences: 5

Context: ...eneration_indices[i]:                             start_pos = bisect.bisect_left(offset_starts, assistant_sta...

[View in documentation](processing_utils.py_docs.md)

### `start_token`

Occurrences: 1

Context: ...             ):                                 # start_token is out of bounds maybe due to truncation.        ...

[View in documentation](processing_utils.py_docs.md)

### `sub_processor`

Occurrences: 4

Context: ...ESSOR_MAPPING[sub_processor_type]                 sub_processor = auto_processor_class.from_pretrained(pretrained...

[View in documentation](processing_utils.py_docs.md)

### `sub_processor_type`

Occurrences: 10

Context: ...meters.keys()         attributes = []         for sub_processor_type in args_in_init:             # don't treat audio_...

[View in documentation](processing_utils.py_docs.md)

### `sub_processors`

Occurrences: 2

Context: ... # get args from processor init signature         sub_processors = cls.get_attributes()         for sub_processor_...

[View in documentation](processing_utils.py_docs.md)

### `template_dir`

Occurrences: 3

Context: ...   else:             if is_local:                 template_dir = Path(pretrained_model_name_or_path, CHAT_TEMPLA...

[View in documentation](processing_utils.py_docs.md)

### `template_file`

Occurrences: 7

Context: ...if template_dir.is_dir():                     for template_file in template_dir.glob("*.jinja"):                 ...

[View in documentation](processing_utils.py_docs.md)

### `template_filepath`

Occurrences: 3

Context: ..._template_dir, exist_ok=True)                     template_filepath = os.path.join(chat_template_dir, f"{template_nam...

[View in documentation](processing_utils.py_docs.md)

### `template_kwargs`

Occurrences: 7

Context: ...gs     mm_load_kwargs: ChatTemplateLoadKwargs     template_kwargs: ProcessorChatTemplateKwargs   @dataclass class M...

[View in documentation](processing_utils.py_docs.md)

### `template_name`

Occurrences: 9

Context: ... in the chat_templates/ directory             for template_name, template in self.chat_template.items():         ...

[View in documentation](processing_utils.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ..._masks                     out.convert_to_tensors(tensor_type=kwargs.get("return_tensors"))                 ret...

[View in documentation](processing_utils.py_docs.md)

### `tensor_type_validator`

Occurrences: 5

Context: ...,     positive_int,     resampling_validator,     tensor_type_validator,     truncation_validator,     video_metadata_val...

[View in documentation](processing_utils.py_docs.md)

### `text_count`

Occurrences: 3

Context: ... for ids in text_inputs["input_ids"]]             text_count = [sample.count(token_str) for sample in text]   ...

[View in documentation](processing_utils.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...f _check_special_mm_tokens(self, text: list[str], text_inputs: "BatchFeature", modalities: list[str]):         ...

[View in documentation](processing_utils.py_docs.md)

### `text_kwargs`

Occurrences: 8

Context: ...w_image_kwarg": False,             }             "text_kwargs": {                 "padding": "max_length",     ...

[View in documentation](processing_utils.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ...: Return NumPy `np.ndarray` objects.     """      text_pair: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](processing_utils.py_docs.md)

### `text_pair_target`

Occurrences: 1

Context: ...t, list[TextInput], list[PreTokenizedInput]]]     text_pair_target: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](processing_utils.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...t, list[TextInput], list[PreTokenizedInput]]]     text_target: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](processing_utils.py_docs.md)

### `that`

Occurrences: 33

Context: ...e hinting: specifying the type of processor class that inherits from ProcessorMixin SpecificProcessorTyp...

[View in documentation](processing_utils.py_docs.md)

### `their`

Occurrences: 4

Context: ... grab the attribute classes of the processor from their names. transformers_module = direct_transformers_...

[View in documentation](processing_utils.py_docs.md)

### `this`

Occurrences: 35

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](processing_utils.py_docs.md)

### `those`

Occurrences: 2

Context: ...ngMixin`]: The processor object instantiated from those             parameters.         """         proce...

[View in documentation](processing_utils.py_docs.md)

### `to_dict`

Occurrences: 5

Context: ...          )          return proper_class      def to_dict(self) -> dict[str, Any]:         """         Seri...

[View in documentation](processing_utils.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ...ionary, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_file_path: Union[str, os.PathLike]):  ...

[View in documentation](processing_utils.py_docs.md)

### `to_json_string`

Occurrences: 3

Context: ..._class__.__name__          return output      def to_json_string(self) -> str:         """         Serializes this...

[View in documentation](processing_utils.py_docs.md)

### `token_id`

Occurrences: 4

Context: ...         continue                             for token_id in range(start_pos, end_pos if end_pos else len(i...

[View in documentation](processing_utils.py_docs.md)

### `token_str`

Occurrences: 2

Context: ..."         for modality in modalities:             token_str = getattr(self, f"{modality}_token")             ...

[View in documentation](processing_utils.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...,         "tokenizer": ("transformers.models.auto.tokenization_auto", "AutoTokenizer"),     }      def __getitem__(se...

[View in documentation](processing_utils.py_docs.md)

### `tokenization_utils_base`

Occurrences: 6

Context: ...lDimension, ImageInput, is_vision_available from .tokenization_utils_base import (     PaddingStrategy,     PreTokenizedInp...

[View in documentation](processing_utils.py_docs.md)

### `tokenizer`

Occurrences: 54

Context: ...traction_auto", "AutoFeatureExtractor"),         "tokenizer": ("transformers.models.auto.tokenization_auto", ...

[View in documentation](processing_utils.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...            ```python                 tokenizer = tokenizer_class(..., {"padding": "max_length"})                 i...

[View in documentation](processing_utils.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 6

Context: ...         self.valid_processor_kwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs if hasattr(self, "toke...

[View in documentation](processing_utils.py_docs.md)

### `transformers.models.auto`

Occurrences: 6

Context: ...  _MAPPING_NAMES = {         "image_processor": ("transformers.models.auto.image_processing_auto", "AutoImageProcessor"),   ...

[View in documentation](processing_utils.py_docs.md)

### `transformers_module`

Occurrences: 8

Context: ...ribute classes of the processor from their names. transformers_module = direct_transformers_import(Path(__file__).paren...

[View in documentation](processing_utils.py_docs.md)

### `truncation_validator`

Occurrences: 3

Context: ...ampling_validator,     tensor_type_validator,     truncation_validator,     video_metadata_validator, ) from .video_util...

[View in documentation](processing_utils.py_docs.md)

### `type_validators`

Occurrences: 1

Context: ...te_utils import render_jinja_template from .utils.type_validators import (     device_validator,     image_size_val...

[View in documentation](processing_utils.py_docs.md)

### `typed_dict_obj`

Occurrences: 4

Context: ...ignored."                     )          for key, typed_dict_obj in ModelProcessorKwargs.__annotations__.items(): ...

[View in documentation](processing_utils.py_docs.md)

### `typing`

Occurrences: 3

Context: ...t inspect import json import os import sys import typing from dataclasses import dataclass from pathlib im...

[View in documentation](processing_utils.py_docs.md)

### `typing_extensions`

Occurrences: 2

Context: ...edDict, TypeVar, Union  import numpy as np import typing_extensions from huggingface_hub.dataclasses import validate_...

[View in documentation](processing_utils.py_docs.md)

### `unused_keys`

Occurrences: 3

Context: ...    valid_kwargs_set = set(valid_kwargs)          unused_keys = kwargs_from_config - valid_kwargs_set         v...

[View in documentation](processing_utils.py_docs.md)

### `unused_kwarg`

Occurrences: 2

Context: ... kwargs will raise a warning or error         for unused_kwarg in cls.get_attributes() + ["auto_map", "processor...

[View in documentation](processing_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 4

Context: ...date both processor_dict and given kwargs         unused_kwargs, valid_kwargs = cls.validate_init_kwargs(        ...

[View in documentation](processing_utils.py_docs.md)

### `used_keys`

Occurrences: 5

Context: ...s = {"text", "audio", "videos", "images"}         used_keys = set()          # get defaults from set model pr...

[View in documentation](processing_utils.py_docs.md)

### `user_agent`

Occurrences: 12

Context: ..._class = kwargs.pop("_from_auto", False)          user_agent = {"file_type": "processor", "from_auto_class": f...

[View in documentation](processing_utils.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          if is_offline_mode() a...

[View in documentation](processing_utils.py_docs.md)

### `valid_keys`

Occurrences: 3

Context: ...s = kwargs_from_config - valid_kwargs_set         valid_keys = kwargs_from_config & valid_kwargs_set          ...

[View in documentation](processing_utils.py_docs.md)

### `valid_kwargs`

Occurrences: 14

Context: ...ssor_dict and given kwargs         unused_kwargs, valid_kwargs = cls.validate_init_kwargs(             processor...

[View in documentation](processing_utils.py_docs.md)

### `valid_kwargs_set`

Occurrences: 3

Context: ...rom_config = set(processor_config.keys())         valid_kwargs_set = set(valid_kwargs)          unused_keys = kwargs...

[View in documentation](processing_utils.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 2

Context: ...for attr in attributes     _auto_class = None     valid_processor_kwargs = ProcessingKwargs      # args have to match the ...

[View in documentation](processing_utils.py_docs.md)

### `validate_init_kwargs`

Occurrences: 2

Context: ... kwargs         unused_kwargs, valid_kwargs = cls.validate_init_kwargs(             processor_config=processor_dict, val...

[View in documentation](processing_utils.py_docs.md)

### `validate_typed_dict`

Occurrences: 2

Context: ...xtensions from huggingface_hub.dataclasses import validate_typed_dict from huggingface_hub.errors import EntryNotFoundE...

[View in documentation](processing_utils.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...video_processor": "BaseVideoProcessor", }  if sys.version_info >= (3, 11):     Unpack = typing.Unpack else:     ...

[View in documentation](processing_utils.py_docs.md)

### `vid_list`

Occurrences: 2

Context: ...         videos_exist = any((vid is not None) for vid_list in batch_videos for vid in vid_list)             ...

[View in documentation](processing_utils.py_docs.md)

### `video_fnames`

Occurrences: 3

Context: ...  images.extend(image_fnames)                     video_fnames = [                         vision_info[key]     ...

[View in documentation](processing_utils.py_docs.md)

### `video_metadata`

Occurrences: 2

Context: ...processing or to process the whole video.         video_metadata (`Union[VideoMetadata, dict]`, *optional*):      ...

[View in documentation](processing_utils.py_docs.md)

### `video_metadata_validator`

Occurrences: 2

Context: ...sor_type_validator,     truncation_validator,     video_metadata_validator, ) from .video_utils import VideoInput, VideoMeta...

[View in documentation](processing_utils.py_docs.md)

### `video_processing_auto`

Occurrences: 1

Context: ...    "video_processor": ("transformers.models.auto.video_processing_auto", "AutoVideoProcessor"),         "feature_extract...

[View in documentation](processing_utils.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...processing_auto", "AutoImageProcessor"),         "video_processor": ("transformers.models.auto.video_processing_aut...

[View in documentation](processing_utils.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._validator,     video_metadata_validator, ) from .video_utils import VideoInput, VideoMetadataType   if is_torc...

[View in documentation](processing_utils.py_docs.md)

### `videos_exist`

Occurrences: 2

Context: ...st in batch_images for im in im_list)             videos_exist = any((vid is not None) for vid_list in batch_vid...

[View in documentation](processing_utils.py_docs.md)

### `videos_kwargs`

Occurrences: 5

Context: ...        **ImagesKwargs.__annotations__,     }     videos_kwargs: VideosKwargs = {         **VideosKwargs.__annota...

[View in documentation](processing_utils.py_docs.md)

### `vision_info`

Occurrences: 8

Context: ...         image_fnames = [                         vision_info[key]                         for vision_info in v...

[View in documentation](processing_utils.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...("chat_template") is not None:             logger.warning_once(                 "Chat templates should be in a '...

[View in documentation](processing_utils.py_docs.md)

### `which`

Occurrences: 11

Context: ...side (`str`, *optional*):             The side on which padding will be applied.         return_mm_token_...

[View in documentation](processing_utils.py_docs.md)

### `with`

Occurrences: 39

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](processing_utils.py_docs.md)

### `within`

Occurrences: 2

Context: ...r's `apply_chat_template`, when it is called from within a processor.      tools (`list[Dict]`, *optional*...

[View in documentation](processing_utils.py_docs.md)

