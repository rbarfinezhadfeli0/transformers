# Keywords: auto_docstring.py

**File**: `src/transformers/utils/auto_docstring.py`
**Keywords extracted**: 318

---

## Keyword Index

### `AutoMappings`

Occurrences: 1

Context: ...{cls.__name__}` but this class is not part of the AutoMappings. Remove the decorator"         )     # Assign the...

[View in documentation](auto_docstring.py_docs.md)

### `AutoProcessor`

Occurrences: 1

Context: ...  To prepare the array into `input_values`, the [`AutoProcessor`] should be used for padding and conversion     i...

[View in documentation](auto_docstring.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... by default.      Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and     [`P...

[View in documentation](auto_docstring.py_docs.md)

### `ChannelDimension`

Occurrences: 4

Context: ...a_format = {         "description": """     Only `ChannelDimension.FIRST` is supported. Added for compatibility with...

[View in documentation](auto_docstring.py_docs.md)

### `CityScapes`

Occurrences: 1

Context: ...emantic segmentation head on top e.g. for ADE20K, CityScapes.     """     ForAudioClassification = r"""     Th...

[View in documentation](auto_docstring.py_docs.md)

### `ClassAttrs`

Occurrences: 1

Context: ...yer on top of the pooled output).     """   class ClassAttrs:     # fmt: off     base_model_prefix = r"""     ...

[View in documentation](auto_docstring.py_docs.md)

### `ClassDocstring`

Occurrences: 5

Context: ...s, sequence_length, hidden_size)`",     }   class ClassDocstring:     PreTrainedModel = r"""     This model inheri...

[View in documentation](auto_docstring.py_docs.md)

### `DonutSwinConfig`

Occurrences: 1

Context: ...    "kosmos2-5": "Kosmos2_5Config",     "donut": "DonutSwinConfig",     "esmfold": "EsmConfig",     "parakeet": "Pa...

[View in documentation](auto_docstring.py_docs.md)

### `DynamicCache`

Occurrences: 1

Context: ...f no `past_key_values` are passed, [`~cache_utils.DynamicCache`] will be initialized by default.      The model ...

[View in documentation](auto_docstring.py_docs.md)

### `EsmConfig`

Occurrences: 1

Context: ...,     "donut": "DonutSwinConfig",     "esmfold": "EsmConfig",     "parakeet": "ParakeetCTCConfig", }  _re_che...

[View in documentation](auto_docstring.py_docs.md)

### `FlashAttention`

Occurrences: 1

Context: ...her the model's attention implementation supports FlashAttention.     """     _supports_sdpa = r"""     Whether th...

[View in documentation](auto_docstring.py_docs.md)

### `FlexAttention`

Occurrences: 1

Context: ...her the model's attention implementation supports FlexAttention.     """     _can_compile_fullgraph = r"""     Wh...

[View in documentation](auto_docstring.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ...g and conversion     into a tensor of type `torch.FloatTensor`. See [`{processor_class}.__call__`] for details....

[View in documentation](auto_docstring.py_docs.md)

### `ForAudioClassification`

Occurrences: 1

Context: ...d on top e.g. for ADE20K, CityScapes.     """     ForAudioClassification = r"""     The {model_name} Model with an audio c...

[View in documentation](auto_docstring.py_docs.md)

### `ForAudioFrameClassification`

Occurrences: 1

Context: ...er on top of the pooled     output).     """      ForAudioFrameClassification = r"""     The {model_name} Model with a frame cl...

[View in documentation](auto_docstring.py_docs.md)

### `ForConditionalGeneration`

Occurrences: 1

Context: ...amed-Entity-Recognition (NER) tasks.     """      ForConditionalGeneration = r"""     The {model_name} Model for token gener...

[View in documentation](auto_docstring.py_docs.md)

### `ForImageClassification`

Occurrences: 1

Context: ... r"""     The {model_name} backbone.     """      ForImageClassification = r"""     The {model_name} Model with an image c...

[View in documentation](auto_docstring.py_docs.md)

### `ForMultipleChoice`

Occurrences: 1

Context: ...tart logits` and `span end logits`).     """      ForMultipleChoice = r"""     The {model_name} Model with a multiple...

[View in documentation](auto_docstring.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...es without any specific head on top.     """      ForPreTraining = r"""     The {model_name} Model with a specifie...

[View in documentation](auto_docstring.py_docs.md)

### `ForPrediction`

Occurrences: 1

Context: ... for tasks like Speaker Diarization.     """      ForPrediction = r"""     The {model_name} Model with a distribu...

[View in documentation](auto_docstring.py_docs.md)

### `ForQuestionAnswering`

Occurrences: 1

Context: ...ion head on top e.g. for GLUE tasks.     """      ForQuestionAnswering = r"""     The {model_name} transformer with a sp...

[View in documentation](auto_docstring.py_docs.md)

### `ForSemanticSegmentation`

Occurrences: 1

Context: ...cation head on top e.g. for ImageNet.     """     ForSemanticSegmentation = r"""     The {model_name} Model with a semantic...

[View in documentation](auto_docstring.py_docs.md)

### `ForSequenceClassification`

Occurrences: 1

Context: ...tes without any specific head on to.     """      ForSequenceClassification = r"""     The {model_name} Model with a sequence...

[View in documentation](auto_docstring.py_docs.md)

### `ForTokenClassification`

Occurrences: 1

Context: ... a `language modeling` head on top."     """      ForTokenClassification = r"""     The {model_name} transformer with a to...

[View in documentation](auto_docstring.py_docs.md)

### `ForwardRef`

Occurrences: 6

Context: ...as an invalid type"                 )         if "ForwardRef" in param_type:             param_type = re.sub(r...

[View in documentation](auto_docstring.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](auto_docstring.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 1

Context: ...al fields."         )         class MyModelOutput(ImageClassifierOutput):             r'''             loss (`torch.Float...

[View in documentation](auto_docstring.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...with an image classification head on top e.g. for ImageNet.     """     ForSemanticSegmentation = r"""     T...

[View in documentation](auto_docstring.py_docs.md)

### `ImageProcessorArgs`

Occurrences: 4

Context: ....+?)\]\((https://huggingface\.co/.+?)\)")   class ImageProcessorArgs:     images = {         "description": """     Im...

[View in documentation](auto_docstring.py_docs.md)

### `ImageProcessorFast`

Occurrences: 2

Context: ...  "preprocess", }  UNROLL_KWARGS_CLASSES = {     "ImageProcessorFast", }  HARDCODED_CONFIG_FOR_MODELS = {     "openai"...

[View in documentation](auto_docstring.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...       ).get(model_name, None)             except ImportError:                 # In case a library is not insta...

[View in documentation](auto_docstring.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...           )[model_name_lowercase]         except KeyError:             if model_name_lowercase in HARDCODED...

[View in documentation](auto_docstring.py_docs.md)

### `ModelArgs`

Occurrences: 3

Context: ...ls.     """,         "shape": None,     }   class ModelArgs:     labels = {         "description": """     La...

[View in documentation](auto_docstring.py_docs.md)

### `ModelConfig`

Occurrences: 1

Context: ...            else:                 config_class = "ModelConfig"                 print(                     f"[ER...

[View in documentation](auto_docstring.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ...prepare_output_docstrings, ) from .generic import ModelOutput   PATH_TO_TRANSFORMERS = Path("src").resolve() / ...

[View in documentation](auto_docstring.py_docs.md)

### `ModelOutputArgs`

Occurrences: 3

Context: ...e, sequence_length, feature_dim)`",     }   class ModelOutputArgs:     last_hidden_state = {         "description":...

[View in documentation](auto_docstring.py_docs.md)

### `MyAwesomeModel`

Occurrences: 4

Context: ...  ```python         @auto_docstring         class MyAwesomeModel(PreTrainedModel):             def __init__(self, ...

[View in documentation](auto_docstring.py_docs.md)

### `MyModelOutput`

Occurrences: 1

Context: ... with additional fields."         )         class MyModelOutput(ImageClassifierOutput):             r'''         ...

[View in documentation](auto_docstring.py_docs.md)

### `MySpecialModel`

Occurrences: 1

Context: ...or improved performance."         )         class MySpecialModel(PreTrainedModel):             def __init__(self, ...

[View in documentation](auto_docstring.py_docs.md)

### `Path`

Occurrences: 2

Context: ...ect import os import textwrap from pathlib import Path from typing import get_args  import regex as re  ...

[View in documentation](auto_docstring.py_docs.md)

### `PreTrainedModel`

Occurrences: 9

Context: ...del, only the configuration. Check out the     [`~PreTrainedModel.from_pretrained`] method to load the model weight...

[View in documentation](auto_docstring.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and     [`PreTrainedTokenizer.__call__`]...

[View in documentation](auto_docstring.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...pruning heads     etc.)      This model is also a PyTorch [torch.nn.Module](https://pytorch.org/docs/stable...

[View in documentation](auto_docstring.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ... of the pooled output and a     softmax) e.g. for RocStories/SWAG tasks.     """      ForMaskedLM = r"""     T...

[View in documentation](auto_docstring.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ... "description": """     Span-start scores (before SoftMax).     """,         "shape": "of shape `(batch_siz...

[View in documentation](auto_docstring.py_docs.md)

### `TextModel`

Occurrences: 1

Context: ...es without any specific head on top.     """      TextModel = r"""     The bare {model_name} Text Model outpu...

[View in documentation](auto_docstring.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...intro is None and not is_dataclass:         raise ValueError(             f"`{cls.__name__}` is not registered...

[View in documentation](auto_docstring.py_docs.md)

### `WithProjection`

Occurrences: 1

Context: ... on top for time-series forecasting.     """      WithProjection = r"""     The {model_name} Model with a projecti...

[View in documentation](auto_docstring.py_docs.md)

### `__init__`

Occurrences: 9

Context: ...ocstring, indent_level + 4)     # No examples for __init__ methods or if the class is not a model     elif p...

[View in documentation](auto_docstring.py_docs.md)

### `_get_model_info`

Occurrences: 2

Context: ...dent_level + 4)      return intro_docstring   def _get_model_info(func, parent_class):     """     Extract model in...

[View in documentation](auto_docstring.py_docs.md)

### `_get_parameter_info`

Occurrences: 4

Context: ..._type = ""      return param_type, optional   def _get_parameter_info(param_name, documented_params, source_args_dict, ...

[View in documentation](auto_docstring.py_docs.md)

### `_process_example_section`

Occurrences: 2

Context: ...return return_docstring, func_documentation   def _process_example_section(     func_documentation, func, parent_class, clas...

[View in documentation](auto_docstring.py_docs.md)

### `_process_kwargs_parameters`

Occurrences: 2

Context: ...  sig_line_end += 1     return sig_line_end   def _process_kwargs_parameters(sig, func, parent_class, documented_kwargs, inden...

[View in documentation](auto_docstring.py_docs.md)

### `_process_parameter_type`

Occurrences: 2

Context: ...el_name_lowercase, class_name, config_class   def _process_parameter_type(param, param_name, func):     """     Process and...

[View in documentation](auto_docstring.py_docs.md)

### `_process_parameters_section`

Occurrences: 2

Context: ...                    )      return docstring   def _process_parameters_section(     func_documentation, sig, func, class_name, m...

[View in documentation](auto_docstring.py_docs.md)

### `_process_regular_parameters`

Occurrences: 2

Context: ...additional_info, description, is_documented   def _process_regular_parameters(     sig, func, class_name, documented_params, in...

[View in documentation](auto_docstring.py_docs.md)

### `_process_returns_section`

Occurrences: 2

Context: ...cumented_parameters))      return docstring   def _process_returns_section(func_documentation, sig, config_class, indent_lev...

[View in documentation](auto_docstring.py_docs.md)

### `add_intro`

Occurrences: 3

Context: ... sig.return_annotation != inspect._empty:         add_intro, return_annotation = contains_type(sig.return_ann...

[View in documentation](auto_docstring.py_docs.md)

### `add_intro_docstring`

Occurrences: 2

Context: ...me             break      return checkpoint   def add_intro_docstring(func, class_name, indent_level=0):     intro_docs...

[View in documentation](auto_docstring.py_docs.md)

### `add_router_probs`

Occurrences: 2

Context: ...put_router_logits=True` is passed or when `config.add_router_probs=True`",     }      router_probs = {         "desc...

[View in documentation](auto_docstring.py_docs.md)

### `additional_info`

Occurrences: 37

Context: ...ecoding.     """,         "shape": None,         "additional_info": "returned when `use_cache=True` is passed or wh...

[View in documentation](auto_docstring.py_docs.md)

### `arg_name`

Occurrences: 1

Context: ...w the             standard docstring convention: `arg_name (`type`, *optional*, defaults to `value`): Descri...

[View in documentation](auto_docstring.py_docs.md)

### `args_class`

Occurrences: 2

Context: ...ple)):         args_classes_dict = {}         for args_class in args_classes:             args_classes_dict.up...

[View in documentation](auto_docstring.py_docs.md)

### `args_classes`

Occurrences: 4

Context: ...  return docstring   def get_args_doc_from_source(args_classes: object | list[object]) -> dict:     if isinstanc...

[View in documentation](auto_docstring.py_docs.md)

### `args_classes_dict`

Occurrences: 3

Context: ... isinstance(args_classes, (list, tuple)):         args_classes_dict = {}         for args_class in args_classes:     ...

[View in documentation](auto_docstring.py_docs.md)

### `args_match`

Occurrences: 5

Context: ...ompile(r"(?:Args:)(\n.*)?(\n)?$", re.DOTALL)      args_match = args_pattern.search(docstring)     # still try ...

[View in documentation](auto_docstring.py_docs.md)

### `args_pattern`

Occurrences: 2

Context: ...)]     else:         remainder_docstring = ""     args_pattern = re.compile(r"(?:Args:)(\n.*)?(\n)?$", re.DOTALL...

[View in documentation](auto_docstring.py_docs.md)

### `args_section`

Occurrences: 12

Context: ...p() == "":             docstring_intro = None     args_section = args_match.group(1).lstrip("\n") if args_match ...

[View in documentation](auto_docstring.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...hape `(batch_size, sequence_length)`",     }      attention_mask = {         "description": """     Mask to avoid ...

[View in documentation](auto_docstring.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...nedModel):             def __init__(self, config, attention_type: str = "standard"):                 r'''         ...

[View in documentation](auto_docstring.py_docs.md)

### `auto`

Occurrences: 10

Context: ...his attribute will enable the use of `device_map="auto"` in the `from_pretrained` method.     """     _s...

[View in documentation](auto_docstring.py_docs.md)

### `auto_class_docstring`

Occurrences: 3

Context: ...   func.__doc__ = docstring     return func   def auto_class_docstring(cls, custom_intro=None, custom_args=None, checkpo...

[View in documentation](auto_docstring.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...ly add it to HARDCODED_CONFIG_FOR_MODELS in utils/auto_docstring.py"                 )      return model_name_lowe...

[View in documentation](auto_docstring.py_docs.md)

### `auto_docstring_decorator`

Occurrences: 3

Context: ...t return ModelOutput subclasses.     """      def auto_docstring_decorator(obj):         if len(obj.__qualname__.split("."))...

[View in documentation](auto_docstring.py_docs.md)

### `auto_method_docstring`

Occurrences: 4

Context: ...        break      return example_docstring   def auto_method_docstring(     func, parent_class=None, custom_intro=None, ...

[View in documentation](auto_docstring.py_docs.md)

### `auto_module`

Occurrences: 11

Context: ...mport     from transformers.models import auto as auto_module      placeholders_dict = {}     for placeholder i...

[View in documentation](auto_docstring.py_docs.md)

### `aux_loss`

Occurrences: 2

Context: ... "returned when `labels` is provided",     }      aux_loss = {         "description": """     aux_loss for t...

[View in documentation](auto_docstring.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...).     """   class ClassAttrs:     # fmt: off     base_model_prefix = r"""     A string indicating the attribute asso...

[View in documentation](auto_docstring.py_docs.md)

### `batch_size`

Occurrences: 55

Context: ...cab_size]`.     """,         "shape": "of shape `(batch_size, sequence_length)`",     }      num_logits_to_kee...

[View in documentation](auto_docstring.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...tuple.     """,         "shape": None,     }      cache_position = {         "description": """     Indices depict...

[View in documentation](auto_docstring.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...he=True` or `config.use_cache=True`.      Only [`~cache_utils.Cache`] instance is allowed as input, see our [kv...

[View in documentation](auto_docstring.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ... """     Size of the output image after applying `center_crop`.     """,         "shape": None,     }      do_p...

[View in documentation](auto_docstring.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...     from the input image. Can be one of:     - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](auto_docstring.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ... in (num_channels, height, width) format.     - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](auto_docstring.py_docs.md)

### `checkpoint_example`

Occurrences: 6

Context: ...ING          # Get checkpoint example         if (checkpoint_example := checkpoint) is None:             try:         ...

[View in documentation](auto_docstring.py_docs.md)

### `ckpt_link`

Occurrences: 4

Context: ...ogle-bert/bert-base-uncased')`     for ckpt_name, ckpt_link in checkpoints:         # allow the link to end w...

[View in documentation](auto_docstring.py_docs.md)

### `ckpt_link_from_name`

Occurrences: 2

Context: ...t name corresponds to the checkpoint link         ckpt_link_from_name = f"https://huggingface.co/{ckpt_name}"         i...

[View in documentation](auto_docstring.py_docs.md)

### `ckpt_name`

Occurrences: 3

Context: ...gface.co/google-bert/bert-base-uncased')`     for ckpt_name, ckpt_link in checkpoints:         # allow the li...

[View in documentation](auto_docstring.py_docs.md)

### `class_name`

Occurrences: 22

Context: ...return checkpoint   def add_intro_docstring(func, class_name, indent_level=0):     intro_docstring = ""     if...

[View in documentation](auto_docstring.py_docs.md)

### `co_filename`

Occurrences: 6

Context: ...me} of {func.__qualname__} in file {func.__code__.co_filename} has an invalid type"                 )         i...

[View in documentation](auto_docstring.py_docs.md)

### `config_class`

Occurrences: 25

Context: ...rocessing_auto", "PROCESSOR_MAPPING_NAMES"),     "config_class": ("configuration_auto", "CONFIG_MAPPING_NAMES"),...

[View in documentation](auto_docstring.py_docs.md)

### `config_class_name`

Occurrences: 3

Context: ...ion_auto.CONFIG_MAPPING_NAMES                     config_class_name = HARDCODED_CONFIG_FOR_MODELS[model_name_lowercas...

[View in documentation](auto_docstring.py_docs.md)

### `config_source`

Occurrences: 3

Context: ...= None      # source code of `config_class`     # config_source = inspect.getsource(config_class)     config_sour...

[View in documentation](auto_docstring.py_docs.md)

### `configuration_auto`

Occurrences: 3

Context: ..."PROCESSOR_MAPPING_NAMES"),     "config_class": ("configuration_auto", "CONFIG_MAPPING_NAMES"), }  UNROLL_KWARGS_METHO...

[View in documentation](auto_docstring.py_docs.md)

### `contains_type`

Occurrences: 3

Context: ...ntro     return params, remainder_docstring   def contains_type(type_hint, target_type) -> tuple[bool, object | N...

[View in documentation](auto_docstring.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ..."shape": "of shape `(batch_size, sequence_length, conv_dim[-1])`",     }      projection_state = {         "...

[View in documentation](auto_docstring.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...image.     """,         "shape": None,     }      crop_size = {         "description": """     Size of the ou...

[View in documentation](auto_docstring.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...of shape `(batch_size, hidden_size)`",     }      cross_attentions = {         "description": """     Tuple of `torc...

[View in documentation](auto_docstring.py_docs.md)

### `custom_args`

Occurrences: 23

Context: ...(     func, parent_class=None, custom_intro=None, custom_args=None, checkpoint=None, source_args_dict=None ):  ...

[View in documentation](auto_docstring.py_docs.md)

### `custom_field`

Occurrences: 2

Context: ...               The loss of the model.             custom_field (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](auto_docstring.py_docs.md)

### `custom_intro`

Occurrences: 22

Context: ...to_method_docstring(     func, parent_class=None, custom_intro=None, custom_args=None, checkpoint=None, source_a...

[View in documentation](auto_docstring.py_docs.md)

### `custom_parameter`

Occurrences: 5

Context: ...nedModel):             def __init__(self, config, custom_parameter: int = 10):                 r'''                 ...

[View in documentation](auto_docstring.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...nsors.     """,         "shape": None,     }      data_format = {         "description": """     Only `ChannelD...

[View in documentation](auto_docstring.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...hape `(batch_size, sequence_length)`",     }      decoder_attention_mask = {         "description": """     Mask to avoid ...

[View in documentation](auto_docstring.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...n `config.output_hidden_states=True`",     }      decoder_attentions = {         "description": """     Tuple of `torc...

[View in documentation](auto_docstring.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...when `config.output_attentions=True`",     }      decoder_hidden_states = {         "description": """     Tuple of `torc...

[View in documentation](auto_docstring.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...size, sequence_length, hidden_size)`",     }      decoder_input_ids = {         "description": """     Indices of dec...

[View in documentation](auto_docstring.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 4

Context: ...batch_size, target_sequence_length)`",     }      decoder_inputs_embeds = {         "description": """     Optionally, in...

[View in documentation](auto_docstring.py_docs.md)

### `default_pattern`

Occurrences: 2

Context: ...  return None   def parse_default(docstring):     default_pattern = re.compile(r"(defaults to \s*[^)]*)")     match...

[View in documentation](auto_docstring.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...vided.     """,         "shape": None,     }      default_to_square = {         "description": """     Whether to def...

[View in documentation](auto_docstring.py_docs.md)

### `deprecated_arguments`

Occurrences: 1

Context: ...on   ARGS_TO_IGNORE = {"self", "kwargs", "args", "deprecated_arguments"}   def get_indent_level(func):     # Use this in...

[View in documentation](auto_docstring.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...s. Setting this attribute will enable the use of `device_map="auto"` in the `from_pretrained` method.     """ ...

[View in documentation](auto_docstring.py_docs.md)

### `disable_grouping`

Occurrences: 1

Context: ...mages.     """,         "shape": None,     }      disable_grouping = {         "description": """     Whether to dis...

[View in documentation](auto_docstring.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...True`.     """,         "shape": None,     }      do_center_crop = {         "description": """     Whether to cen...

[View in documentation](auto_docstring.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...True`.     """,         "shape": None,     }      do_convert_rgb = {         "description": """     Whether to con...

[View in documentation](auto_docstring.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...True`.     """,         "shape": None,     }      do_normalize = {         "description": """     Whether to nor...

[View in documentation](auto_docstring.py_docs.md)

### `do_pad`

Occurrences: 2

Context: ...crop`.     """,         "shape": None,     }      do_pad = {         "description": """     Whether to pad...

[View in documentation](auto_docstring.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...in images with pixel values between 0 and 1, set `do_rescale=False`.     """,         "shape": None,     }    ...

[View in documentation](auto_docstring.py_docs.md)

### `do_resize`

Occurrences: 2

Context: ...alse`.     """,         "shape": None,     }      do_resize = {         "description": """     Whether to res...

[View in documentation](auto_docstring.py_docs.md)

### `doc_class`

Occurrences: 5

Context: ... a data class         is_dataclass = True         doc_class = cls.__doc__         if custom_args is None and ...

[View in documentation](auto_docstring.py_docs.md)

### `docstring`

Occurrences: 100

Context: ...     config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` are ignored  ...

[View in documentation](auto_docstring.py_docs.md)

### `docstring_args`

Occurrences: 4

Context: ... is_dataclass = False     docstring_init = ""     docstring_args = ""     if "PreTrainedModel" in (x.__name__ for ...

[View in documentation](auto_docstring.py_docs.md)

### `docstring_init`

Occurrences: 4

Context: ...auto as auto_module      is_dataclass = False     docstring_init = ""     docstring_args = ""     if "PreTrainedMo...

[View in documentation](auto_docstring.py_docs.md)

### `docstring_intro`

Occurrences: 12

Context: ...ocstring, if args are not preceded by "Args:"     docstring_intro = None     if args_match:         docstring_intro...

[View in documentation](auto_docstring.py_docs.md)

### `documentation`

Occurrences: 11

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](auto_docstring.py_docs.md)

### `documented_kwargs`

Occurrences: 8

Context: ...rocess_kwargs_parameters(sig, func, parent_class, documented_kwargs, indent_level, undocumented_parameters):     """ ...

[View in documentation](auto_docstring.py_docs.md)

### `documented_params`

Occurrences: 17

Context: ...e, optional   def _get_parameter_info(param_name, documented_params, source_args_dict, param_type, optional):     """...

[View in documentation](auto_docstring.py_docs.md)

### `either`

Occurrences: 4

Context: ..., # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. # See the License for the spe...

[View in documentation](auto_docstring.py_docs.md)

### `else`

Occurrences: 43

Context: ...       docstring = docstring[: match.start()]     else:         remainder_docstring = ""     args_patter...

[View in documentation](auto_docstring.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...""" input to the layer of shape `(batch, seq_len, embed_dim)""",         "shape": None,     }      interpolat...

[View in documentation](auto_docstring.py_docs.md)

### `encode_images`

Occurrences: 1

Context: ...to_docstring(custom_args=VISION_ARGS)         def encode_images(self, pixel_values=None, image_features=None):   ...

[View in documentation](auto_docstring.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...size, sequence_length, hidden_size)`",     }      encoder_attention_mask = {         "description": """     Mask to avoid ...

[View in documentation](auto_docstring.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...n `config.output_hidden_states=True`",     }      encoder_attentions = {         "description": """     Tuple of `torc...

[View in documentation](auto_docstring.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...batch_size, target_sequence_length)`",     }      encoder_hidden_states = {         "description": """     Sequence of hi...

[View in documentation](auto_docstring.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...when `config.output_attentions=True`",     }      encoder_last_hidden_state = {         "description": """     Sequence of hi...

[View in documentation](auto_docstring.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...  "shape": "of shape `(batch_size,)`",     }      encoder_outputs = {         "description": """     Tuple consists...

[View in documentation](auto_docstring.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...hape `(batch_size, sequence_length)`",     }      end_logits = {         "description": """     Span-end score...

[View in documentation](auto_docstring.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...  "shape": "of shape `(batch_size,)`",     }      end_positions = {         "description": """     Labels for pos...

[View in documentation](auto_docstring.py_docs.md)

### `equalize_indent`

Occurrences: 3

Context: ...(len(func.__qualname__.split(".")) - 1) * 4   def equalize_indent(docstring, indent_level):     """     Adjust the ...

[View in documentation](auto_docstring.py_docs.md)

### `example_annotation`

Occurrences: 5

Context: ...f checkpoint_example is not None:                 example_annotation = ""                 task = model_task.group()   ...

[View in documentation](auto_docstring.py_docs.md)

### `example_docstring`

Occurrences: 9

Context: ...ansformers.models import auto as auto_module      example_docstring = ""      # Use existing example section if avail...

[View in documentation](auto_docstring.py_docs.md)

### `existing`

Occurrences: 3

Context: ...rams = {}     documented_kwargs = {}      # Parse existing docstring if available     if func_documentation ...

[View in documentation](auto_docstring.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...       expected_output="...",                     expected_loss="...",                     qa_target_start_index=...

[View in documentation](auto_docstring.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...heckpoint=checkpoint_example,                     expected_output="...",                     expected_loss="...",  ...

[View in documentation](auto_docstring.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...ch_size, config.xvector_output_dim)`",     }      extract_features = {         "description": """     Sequence of ex...

[View in documentation](auto_docstring.py_docs.md)

### `feature_dim`

Occurrences: 1

Context: ..."shape": "of shape `(batch_size, sequence_length, feature_dim)`",     }   class ModelOutputArgs:     last_hidde...

[View in documentation](auto_docstring.py_docs.md)

### `feature_extraction_auto`

Occurrences: 1

Context: ...MAPPING_NAMES"),     "feature_extractor_class": ("feature_extraction_auto", "FEATURE_EXTRACTOR_MAPPING_NAMES"),     "proces...

[View in documentation](auto_docstring.py_docs.md)

### `feature_extractor_`

Occurrences: 1

Context: ...ing_*_fast.py",     "image_processing_*.py",     "feature_extractor_*.py", ]  PLACEHOLDER_TO_AUTO_MODULE = {     "imag...

[View in documentation](auto_docstring.py_docs.md)

### `feature_extractor_class`

Occurrences: 4

Context: ...ing_auto", "VIDEO_PROCESSOR_MAPPING_NAMES"),     "feature_extractor_class": ("feature_extraction_auto", "FEATURE_EXTRACTOR_...

[View in documentation](auto_docstring.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...hape `(batch_size, sequence_length)`",     }      feature_maps = {         "description": """     Feature maps o...

[View in documentation](auto_docstring.py_docs.md)

### `file_name`

Occurrences: 4

Context: ...ath.sep)[-3] != "models":         return None     file_name = path.split(os.path.sep)[-1]     for file_type i...

[View in documentation](auto_docstring.py_docs.md)

### `file_type`

Occurrences: 4

Context: ...  file_name = path.split(os.path.sep)[-1]     for file_type in AUTODOC_FILES:         start = file_type.split...

[View in documentation](auto_docstring.py_docs.md)

### `fill_description`

Occurrences: 1

Context: ...ription": description if description else "\n    <fill_description>",                 "default": param_default,     ...

[View in documentation](auto_docstring.py_docs.md)

### `fill_type`

Occurrences: 1

Context: ...          "type": param_type if param_type else "<fill_type>",                 "optional": optional,         ...

[View in documentation](auto_docstring.py_docs.md)

### `find_sig_line`

Occurrences: 1

Context: ...      )      return docstring, missing_args   def find_sig_line(lines, line_end):     parenthesis_count = 0     s...

[View in documentation](auto_docstring.py_docs.md)

### `format_args_docstring`

Occurrences: 2

Context: ...= placeholder      return placeholders_dict   def format_args_docstring(docstring, model_name):     """     Replaces plac...

[View in documentation](auto_docstring.py_docs.md)

### `forward`

Occurrences: 7

Context: ...    intro_docstring = ""     if func.__name__ == "forward":         intro_docstring = rf"""The [`{class_nam...

[View in documentation](auto_docstring.py_docs.md)

### `found_sig`

Occurrences: 3

Context: ...nthesis_count = 0     sig_line_end = line_end     found_sig = False     while not found_sig:         for char...

[View in documentation](auto_docstring.py_docs.md)

### `found_type`

Occurrences: 3

Context: ...ns_type(arg, target_type)[0] for arg in args]     found_type = any(found_type_tuple)     if found_type:       ...

[View in documentation](auto_docstring.py_docs.md)

### `found_type_tuple`

Occurrences: 3

Context: ...lass(type(type_hint), target_type), type_hint     found_type_tuple = [contains_type(arg, target_type)[0] for arg in ...

[View in documentation](auto_docstring.py_docs.md)

### `frame_size`

Occurrences: 2

Context: ..."of shape `(batch_size, num_frames, num_channels, frame_size, frame_size)`",     }      vision_feature_layer =...

[View in documentation](auto_docstring.py_docs.md)

### `from`

Occurrences: 36

Context: ...icense.  import inspect import os import textwrap from pathlib import Path from typing import get_args  ...

[View in documentation](auto_docstring.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...nfiguration. Check out the     [`~PreTrainedModel.from_pretrained`] method to load the model weights.     """,     ...

[View in documentation](auto_docstring.py_docs.md)

### `func_documentation`

Occurrences: 30

Context: ... docstring   def _process_parameters_section(     func_documentation, sig, func, class_name, model_name_lowercase, par...

[View in documentation](auto_docstring.py_docs.md)

### `function`

Occurrences: 31

Context: ...pe):             Description of arg2.      # This function will also return the remaining part of the docstr...

[View in documentation](auto_docstring.py_docs.md)

### `fusion_strategy`

Occurrences: 2

Context: ... vision features from the vision encoder.         fusion_strategy (`str`, *optional*, defaults to "concat"):       ...

[View in documentation](auto_docstring.py_docs.md)

### `get_args`

Occurrences: 2

Context: ...twrap from pathlib import Path from typing import get_args  import regex as re  from .doc import (     MODEL...

[View in documentation](auto_docstring.py_docs.md)

### `get_args_doc_from_source`

Occurrences: 5

Context: ...:                 pass     return docstring   def get_args_doc_from_source(args_classes: object | list[object]) -> dict:    ...

[View in documentation](auto_docstring.py_docs.md)

### `get_checkpoint_from_config_class`

Occurrences: 3

Context: ...asses_dict     return args_classes.__dict__   def get_checkpoint_from_config_class(config_class):     checkpoint = None      # sourc...

[View in documentation](auto_docstring.py_docs.md)

### `get_indent_level`

Occurrences: 4

Context: ..., "kwargs", "args", "deprecated_arguments"}   def get_indent_level(func):     # Use this instead of `inspect.getsour...

[View in documentation](auto_docstring.py_docs.md)

### `get_model_name`

Occurrences: 4

Context: ...dex(True)]     return found_type, type_hint   def get_model_name(obj):     """     Get the model name from the fil...

[View in documentation](auto_docstring.py_docs.md)

### `get_placeholders_dict`

Occurrences: 2

Context: ...me in the path: {path}")     return "model"   def get_placeholders_dict(placeholders: list, model_name: str) -> dict:    ...

[View in documentation](auto_docstring.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...tional embeddings of shape `(batch_size, seq_len, head_dim)`,     with `head_dim` being the embedding dimens...

[View in documentation](auto_docstring.py_docs.md)

### `here`

Occurrences: 5

Context: ... based on     empirical observations, as detailed here: https://github.com/huggingface/transformers/pull...

[View in documentation](auto_docstring.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ..."shape": "of shape `(batch_size, sequence_length, hidden_size)`",     }      encoder_attention_mask = {        ...

[View in documentation](auto_docstring.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors for     more detail.     ...

[View in documentation](auto_docstring.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...        Pixel values of the input images.         image_features (`torch.FloatTensor`, *optional*):             Pr...

[View in documentation](auto_docstring.py_docs.md)

### `image_hidden_states`

Occurrences: 1

Context: ...pe `(batch_size,config.project_dim)`",     }      image_hidden_states = {         "description": """     Image hidden s...

[View in documentation](auto_docstring.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...image.     """,         "shape": None,     }      image_mean = {         "description": """     Image mean to ...

[View in documentation](auto_docstring.py_docs.md)

### `image_processing_`

Occurrences: 2

Context: ... "tokenization_*.py",     "processing_*.py",     "image_processing_*_fast.py",     "image_processing_*.py",     "feat...

[View in documentation](auto_docstring.py_docs.md)

### `image_processing_auto`

Occurrences: 1

Context: ...TO_AUTO_MODULE = {     "image_processor_class": ("image_processing_auto", "IMAGE_PROCESSOR_MAPPING_NAMES"),     "video_pr...

[View in documentation](auto_docstring.py_docs.md)

### `image_processor_class`

Occurrences: 5

Context: ...tor_*.py", ]  PLACEHOLDER_TO_AUTO_MODULE = {     "image_processor_class": ("image_processing_auto", "IMAGE_PROCESSOR_MAPP...

[View in documentation](auto_docstring.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: .../38157     """,         "shape": None,     }      image_seq_length = {         "description": """     The number of ...

[View in documentation](auto_docstring.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...   "shape": "of shape `(batch_size, num_channels, image_size, image_size)`",     }      pixel_values_videos = ...

[View in documentation](auto_docstring.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...ull"`.     """,         "shape": None,     }      image_sizes = {         "description": """     The sizes of t...

[View in documentation](auto_docstring.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...True`.     """,         "shape": None,     }      image_std = {         "description": """     Image standard...

[View in documentation](auto_docstring.py_docs.md)

### `indent_level`

Occurrences: 41

Context: ...t(".")) - 1) * 4   def equalize_indent(docstring, indent_level):     """     Adjust the indentation of a docstri...

[View in documentation](auto_docstring.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...ssors.     """,         "shape": None,     }      input_data_format = {         "description": """     The channel di...

[View in documentation](auto_docstring.py_docs.md)

### `input_features`

Occurrences: 1

Context: ... shape `(batch_size, height, width)`",     }      input_features = {         "description": """     The tensors co...

[View in documentation](auto_docstring.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...n `[0, ...,     config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](auto_docstring.py_docs.md)

### `input_size`

Occurrences: 3

Context: ... or `(batch_size, num_samples, prediction_length, input_size)`",     }      params = {         "description": ...

[View in documentation](auto_docstring.py_docs.md)

### `input_values`

Occurrences: 2

Context: ...hape `(batch_size, sequence_length)`",     }      input_values = {         "description": """     Float values o...

[View in documentation](auto_docstring.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...gth)`.     """,         "shape": None,     }      inputs_embeds = {         "description": """     Optionally, in...

[View in documentation](auto_docstring.py_docs.md)

### `inspect`

Occurrences: 18

Context: ...ions and # limitations under the License.  import inspect import os import textwrap from pathlib import Pat...

[View in documentation](auto_docstring.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ... embed_dim)""",         "shape": None,     }      interpolate_pos_encoding = {         "description": """     Whether to int...

[View in documentation](auto_docstring.py_docs.md)

### `intro_docstring`

Occurrences: 5

Context: ..._docstring(func, class_name, indent_level=0):     intro_docstring = ""     if func.__name__ == "forward":         i...

[View in documentation](auto_docstring.py_docs.md)

### `is_dataclass`

Occurrences: 5

Context: ...ansformers.models import auto as auto_module      is_dataclass = False     docstring_init = ""     docstring_arg...

[View in documentation](auto_docstring.py_docs.md)

### `is_documented`

Occurrences: 9

Context: ...= None     shape = None     shape_string = ""     is_documented = True     additional_info = None     optional_st...

[View in documentation](auto_docstring.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...lf-attention blocks and optionally if     `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](auto_docstring.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).     If no `past_key_values` are passed, [`~cach...

[View in documentation](auto_docstring.py_docs.md)

### `kwarg_param`

Occurrences: 6

Context: ...spect.Parameter.VAR_KEYWORD         ]         for kwarg_param in kwargs_parameters:             # If kwargs not...

[View in documentation](auto_docstring.py_docs.md)

### `kwargs_docstring`

Occurrences: 2

Context: ...      # Process **kwargs parameters if needed     kwargs_docstring = _process_kwargs_parameters(         sig, func, ...

[View in documentation](auto_docstring.py_docs.md)

### `kwargs_documentation`

Occurrences: 3

Context: ...   # Extract documentation for kwargs             kwargs_documentation = kwarg_param.annotation.__args__[0].__doc__     ...

[View in documentation](auto_docstring.py_docs.md)

### `kwargs_param`

Occurrences: 3

Context: ...ameters         kwargs_parameters = [             kwargs_param             for _, kwargs_param in sig.parameters...

[View in documentation](auto_docstring.py_docs.md)

### `kwargs_parameters`

Occurrences: 2

Context: ... # get all unpackable "kwargs" parameters         kwargs_parameters = [             kwargs_param             for _, k...

[View in documentation](auto_docstring.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...       "description": """     Tuple consists of (`last_hidden_state`, *optional*: `hidden_states`, *optional*: `atten...

[View in documentation](auto_docstring.py_docs.md)

### `line_end`

Occurrences: 2

Context: ...ocstring, missing_args   def find_sig_line(lines, line_end):     parenthesis_count = 0     sig_line_end = li...

[View in documentation](auto_docstring.py_docs.md)

### `logits_to_keep`

Occurrences: 2

Context: ...rence.     """,         "shape": None,     }      logits_to_keep = {         "description": """     If an `int`, c...

[View in documentation](auto_docstring.py_docs.md)

### `match_end`

Occurrences: 4

Context: ..., func_documentation)) is not None     ):         match_end = re.search(r"(?m)^([ \t]*)(?=Example)", func_doc...

[View in documentation](auto_docstring.py_docs.md)

### `match_start`

Occurrences: 3

Context: ...      func_documentation is not None         and (match_start := re.search(r"(?m)^([ \t]*)(?=Return)", func_doc...

[View in documentation](auto_docstring.py_docs.md)

### `max_indent_level`

Occurrences: 3

Context: ...     return None   def parse_docstring(docstring, max_indent_level=0, return_intro=False):     """     Parse the doc...

[View in documentation](auto_docstring.py_docs.md)

### `missing_args`

Occurrences: 4

Context: ...args_dict is None else source_args_dict     )     missing_args = {}      for param_name, param in sig.parameters...

[View in documentation](auto_docstring.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...MPLE_DOCSTRINGS[task].format(                     model_class=class_name,                     checkpoint=checkp...

[View in documentation](auto_docstring.py_docs.md)

### `model_list_for_task`

Occurrences: 2

Context: ...t_for_task in MODELS_TO_PIPELINE:                 model_list_for_task = getattr(auto_module.modeling_auto, name_model_l...

[View in documentation](auto_docstring.py_docs.md)

### `model_name`

Occurrences: 24

Context: ...behavior.     """      Model = r"""     The bare {model_name} Model outputting raw hidden-states without any s...

[View in documentation](auto_docstring.py_docs.md)

### `model_name_for_auto_config`

Occurrences: 3

Context: ...G_MAPPING_NAMES.values():                         model_name_for_auto_config = [                             k for k, v in CON...

[View in documentation](auto_docstring.py_docs.md)

### `model_name_lowercase`

Occurrences: 33

Context: ...h(start) and file_name.endswith(end):             model_name_lowercase = file_name[len(start) : -len(end)]             r...

[View in documentation](auto_docstring.py_docs.md)

### `model_name_title`

Occurrences: 3

Context: ...   model_name_lowercase = get_model_name(cls)     model_name_title = " ".join([k.title() for k in model_name_lowerca...

[View in documentation](auto_docstring.py_docs.md)

### `model_task`

Occurrences: 3

Context: ...{'|'.join(PT_SAMPLE_DOCSTRINGS.keys())})"         model_task = re.search(task, class_name)         CONFIG_MAPP...

[View in documentation](auto_docstring.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...        model_list_for_task = getattr(auto_module.modeling_auto, name_model_list_for_task)                 if cla...

[View in documentation](auto_docstring.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...ion embeddings. Selected in the range `[0, config.n_positions - 1]`.      [What are position IDs?](../glossary#...

[View in documentation](auto_docstring.py_docs.md)

### `name`

Occurrences: 26

Context: ...ef get_model_name(obj):     """     Get the model name from the file path of the object.     """     pat...

[View in documentation](auto_docstring.py_docs.md)

### `name_model_list_for_task`

Occurrences: 3

Context: ...s in a pipeline to get an example             for name_model_list_for_task in MODELS_TO_PIPELINE:                 model_list...

[View in documentation](auto_docstring.py_docs.md)

### `num_bins`

Occurrences: 1

Context: ..."shape": "of shape `(batch_size, sequence_length, num_bins)`",     }      predicted_depth = {         "descr...

[View in documentation](auto_docstring.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.     - `"channels_last"` o...

[View in documentation](auto_docstring.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...ch layer) of shape `(batch_size, sequence_length, num_experts)`.      Router logits of the model, useful to com...

[View in documentation](auto_docstring.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...    """,         "shape": "of shape `(batch_size, num_frames, num_channels, frame_size, frame_size)`",     }  ...

[View in documentation](auto_docstring.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,     sequence_length)`.      Att...

[View in documentation](auto_docstring.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...    """,         "shape": "of shape `(batch_size, num_images, sequence_length, hidden_size)`",     }      vide...

[View in documentation](auto_docstring.py_docs.md)

### `num_logits_to_keep`

Occurrences: 2

Context: ...hape `(batch_size, sequence_length)`",     }      num_logits_to_keep = {         "description": """     Calculate logi...

[View in documentation](auto_docstring.py_docs.md)

### `num_params`

Occurrences: 1

Context: ...    "shape": "of shape `(batch_size, num_samples, num_params)`",     }      loc = {         "description": """...

[View in documentation](auto_docstring.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...    """,         "shape": "of shape `(batch_size, num_samples, prediction_length)` or `(batch_size, num_samples...

[View in documentation](auto_docstring.py_docs.md)

### `optional_string`

Occurrences: 9

Context: ..._documented = True     additional_info = None     optional_string = r", *optional*" if optional else ""      if par...

[View in documentation](auto_docstring.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...ues`).     """,         "shape": None,     }      output_attentions = {         "description": """     Whether or not...

[View in documentation](auto_docstring.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...etail.     """,         "shape": None,     }      output_hidden_states = {         "description": """     Whether or not...

[View in documentation](auto_docstring.py_docs.md)

### `output_router_logits`

Occurrences: 2

Context: ...coder.     """,         "shape": None,     }      output_router_logits = {         "description": """     Whether or not...

[View in documentation](auto_docstring.py_docs.md)

### `output_router_probs`

Occurrences: 2

Context: ... None,         "additional_info": "returned when `output_router_probs=True` and `config.add_router_probs=True` is passe...

[View in documentation](auto_docstring.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ...model.     """,         "shape": None,     }      pad_size = {         "description": """     The size in `{...

[View in documentation](auto_docstring.py_docs.md)

### `param_default`

Occurrences: 16

Context: ... func)          # Check for default value         param_default = ""         if param.default != inspect._empty a...

[View in documentation](auto_docstring.py_docs.md)

### `param_description`

Occurrences: 7

Context: ...ault = parse_default(additional_info)             param_description = match.group(4).strip()             # set first ...

[View in documentation](auto_docstring.py_docs.md)

### `param_docstring`

Occurrences: 5

Context: ...g             if additional_info:                 param_docstring = f"{param_name} ({param_type}{additional_info}):...

[View in documentation](auto_docstring.py_docs.md)

### `param_name`

Occurrences: 44

Context: ...param_pattern.finditer(args_section):             param_name = match.group(1)             param_type = match.g...

[View in documentation](auto_docstring.py_docs.md)

### `param_pattern`

Occurrences: 2

Context: ..., 0)     params = {}     if args_section:         param_pattern = re.compile(             # |--- Group 1 ---|| Gr...

[View in documentation](auto_docstring.py_docs.md)

### `param_type`

Occurrences: 85

Context: ...          param_name = match.group(1)             param_type = match.group(2)             # param_type = match...

[View in documentation](auto_docstring.py_docs.md)

### `param_type_annotation`

Occurrences: 4

Context: ... each kwarg parameter             for param_name, param_type_annotation in kwarg_param.annotation.__args__[0].__annotatio...

[View in documentation](auto_docstring.py_docs.md)

### `parent_class`

Occurrences: 26

Context: ...eturn intro_docstring   def _get_model_info(func, parent_class):     """     Extract model information from a fu...

[View in documentation](auto_docstring.py_docs.md)

### `parenthesis_count`

Occurrences: 4

Context: ...ng_args   def find_sig_line(lines, line_end):     parenthesis_count = 0     sig_line_end = line_end     found_sig = F...

[View in documentation](auto_docstring.py_docs.md)

### `parse_default`

Occurrences: 2

Context: ...return " " + match.group(1)     return None   def parse_default(docstring):     default_pattern = re.compile(r"(d...

[View in documentation](auto_docstring.py_docs.md)

### `parse_docstring`

Occurrences: 4

Context: ...return " " + match.group(1)     return None   def parse_docstring(docstring, max_indent_level=0, return_intro=False...

[View in documentation](auto_docstring.py_docs.md)

### `parse_shape`

Occurrences: 2

Context: ...wrap.dedent(docstring), " " * indent_level)   def parse_shape(docstring):     shape_pattern = re.compile(r"(of ...

[View in documentation](auto_docstring.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...hape `(batch_size, sequence_length)`",     }      past_key_values = {         "description": """     Pre-computed h...

[View in documentation](auto_docstring.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...e.  import inspect import os import textwrap from pathlib import Path from typing import get_args  import r...

[View in documentation](auto_docstring.py_docs.md)

### `pipeline_name`

Occurrences: 2

Context: ...model_list_for_task.values():                     pipeline_name = MODELS_TO_PIPELINE[name_model_list_for_task]   ...

[View in documentation](auto_docstring.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ..."shape": "of shape `(batch_size, 2)`",     }      pixel_mask = {         "description": """     Mask to avoid ...

[View in documentation](auto_docstring.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ngth).     """,         "shape": None,     }      pixel_values = {         "description": """     The tensors co...

[View in documentation](auto_docstring.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...m_channels, image_size, image_size)`",     }      pixel_values_videos = {         "description": """     The tensors co...

[View in documentation](auto_docstring.py_docs.md)

### `place_holder_value`

Occurrences: 8

Context: ..._TO_AUTO_MODULE:             try:                 place_holder_value = getattr(                     getattr(auto_modul...

[View in documentation](auto_docstring.py_docs.md)

### `placeholders_dict`

Occurrences: 7

Context: ...ansformers.models import auto as auto_module      placeholders_dict = {}     for placeholder in placeholders:        ...

[View in documentation](auto_docstring.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...when `config.output_attentions=True`",     }      pooler_output = {         "description": """     Last layer hid...

[View in documentation](auto_docstring.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...dings.     """,         "shape": None,     }      position_embeddings = {         "description": """     Tuple containi...

[View in documentation](auto_docstring.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...hape `(batch_size, sequence_length)`",     }      position_ids = {         "description": """     Indices of pos...

[View in documentation](auto_docstring.py_docs.md)

### `pre_block`

Occurrences: 7

Context: ...         if custom_intro is not None:             pre_block = equalize_indent(custom_intro, indent_level)    ...

[View in documentation](auto_docstring.py_docs.md)

### `predefined`

Occurrences: 2

Context: ...ments. It inspects function signatures, retrieves predefined docstrings     for common arguments (like `input_...

[View in documentation](auto_docstring.py_docs.md)

### `predicted_depth`

Occurrences: 1

Context: ...ch_size, sequence_length, num_bins)`",     }      predicted_depth = {         "description": """     Predicted dept...

[View in documentation](auto_docstring.py_docs.md)

### `prediction_length`

Occurrences: 2

Context: ...    "shape": "of shape `(batch_size, num_samples, prediction_length)` or `(batch_size, num_samples, prediction_length...

[View in documentation](auto_docstring.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...TRACTOR_MAPPING_NAMES"),     "processor_class": ("processing_auto", "PROCESSOR_MAPPING_NAMES"),     "config_class":...

[View in documentation](auto_docstring.py_docs.md)

### `processor_class`

Occurrences: 5

Context: ...n_auto", "FEATURE_EXTRACTOR_MAPPING_NAMES"),     "processor_class": ("processing_auto", "PROCESSOR_MAPPING_NAMES"),...

[View in documentation](auto_docstring.py_docs.md)

### `project_dim`

Occurrences: 1

Context: ...",         "shape": "of shape `(batch_size,config.project_dim)`",     }      image_hidden_states = {         "d...

[View in documentation](auto_docstring.py_docs.md)

### `projection_state`

Occurrences: 1

Context: ...ize, sequence_length, conv_dim[-1])`",     }      projection_state = {         "description": """     Text embedding...

[View in documentation](auto_docstring.py_docs.md)

### `qa_target_end_index`

Occurrences: 2

Context: ...    qa_target_start_index=14,                     qa_target_end_index=15,                     mask="<mask>",           ...

[View in documentation](auto_docstring.py_docs.md)

### `qa_target_start_index`

Occurrences: 2

Context: ...         expected_loss="...",                     qa_target_start_index=14,                     qa_target_end_index=15,  ...

[View in documentation](auto_docstring.py_docs.md)

### `regex`

Occurrences: 1

Context: ...b import Path from typing import get_args  import regex as re  from .doc import (     MODELS_TO_PIPELINE,...

[View in documentation](auto_docstring.py_docs.md)

### `remainder_docstring`

Occurrences: 9

Context: ...xample|Return)", docstring)     if match:         remainder_docstring = docstring[match.start() :]         docstring = ...

[View in documentation](auto_docstring.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...image.     """,         "shape": None,     }      rescale_factor = {         "description": """     Rescale factor...

[View in documentation](auto_docstring.py_docs.md)

### `return_annotation`

Occurrences: 5

Context: ... from return annotation if available     elif sig.return_annotation is not None and sig.return_annotation != inspect....

[View in documentation](auto_docstring.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...etail.     """,         "shape": None,     }      return_dict = {         "description": """     Whether or not...

[View in documentation](auto_docstring.py_docs.md)

### `return_docstring`

Occurrences: 13

Context: ...dent_level (`int`): Indentation level     """     return_docstring = ""      # Extract returns section from existing...

[View in documentation](auto_docstring.py_docs.md)

### `return_intro`

Occurrences: 2

Context: ...ef parse_docstring(docstring, max_indent_level=0, return_intro=False):     """     Parse the docstring to extrac...

[View in documentation](auto_docstring.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...o RGB.     """,         "shape": None,     }      return_tensors = {         "description": """     Returns stacke...

[View in documentation](auto_docstring.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...when `config.output_attentions=True`",     }      router_logits = {         "description": """     Tuple of `torc...

[View in documentation](auto_docstring.py_docs.md)

### `router_probs`

Occurrences: 1

Context: ... when `config.add_router_probs=True`",     }      router_probs = {         "description": """     Tuple of `torc...

[View in documentation](auto_docstring.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...iption": """ input to the layer of shape `(batch, seq_len, embed_dim)""",         "shape": None,     }     ...

[View in documentation](auto_docstring.py_docs.md)

### `sequence_length`

Occurrences: 36

Context: ...    """,         "shape": "of shape `(batch_size, sequence_length)`",     }      num_logits_to_keep = {         "de...

[View in documentation](auto_docstring.py_docs.md)

### `set_min_indent`

Occurrences: 20

Context: ...twrap.indent(docstring, " " * indent_level)   def set_min_indent(docstring, indent_level):     """     Adjust the ...

[View in documentation](auto_docstring.py_docs.md)

### `shape_pattern`

Occurrences: 2

Context: ...* indent_level)   def parse_shape(docstring):     shape_pattern = re.compile(r"(of shape\s*(?:`.*?`|\(.*?\)))")  ...

[View in documentation](auto_docstring.py_docs.md)

### `shape_string`

Occurrences: 12

Context: ...  """     description = None     shape = None     shape_string = ""     is_documented = True     additional_info...

[View in documentation](auto_docstring.py_docs.md)

### `sig_line_end`

Occurrences: 4

Context: ...e(lines, line_end):     parenthesis_count = 0     sig_line_end = line_end     found_sig = False     while not fo...

[View in documentation](auto_docstring.py_docs.md)

### `size_divisor`

Occurrences: 1

Context: ...model.     """,         "shape": None,     }      size_divisor = {         "description": """     The size by wh...

[View in documentation](auto_docstring.py_docs.md)

### `source_args_dict`

Occurrences: 20

Context: ...get_parameter_info(param_name, documented_params, source_args_dict, param_type, optional):     """     Get parameter...

[View in documentation](auto_docstring.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ... "returned when `labels` is provided",     }      start_logits = {         "description": """     Span-start sco...

[View in documentation](auto_docstring.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...ights.     """,         "shape": None,     }      start_positions = {         "description": """     Labels for pos...

[View in documentation](auto_docstring.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ... """     _tied_weights_keys = r"""     A list of `state_dict` keys that are potentially tied to another key in...

[View in documentation](auto_docstring.py_docs.md)

### `static_features`

Occurrences: 1

Context: ...ize,)` or `(batch_size, input_size)`",     }      static_features = {         "description": """     Static feature...

[View in documentation](auto_docstring.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ing modules on top of the base model.     """     supports_gradient_checkpointing = r"""     Whether the model supports gradient ch...

[View in documentation](auto_docstring.py_docs.md)

### `target_sequence_length`

Occurrences: 3

Context: ...    """,         "shape": "of shape `(batch_size, target_sequence_length)`",     }      encoder_hidden_states = {         ...

[View in documentation](auto_docstring.py_docs.md)

### `target_type`

Occurrences: 5

Context: ...emainder_docstring   def contains_type(type_hint, target_type) -> tuple[bool, object | None]:     """     Check...

[View in documentation](auto_docstring.py_docs.md)

### `textwrap`

Occurrences: 4

Context: ...der the License.  import inspect import os import textwrap from pathlib import Path from typing import get_a...

[View in documentation](auto_docstring.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...hape `(batch_size, sequence_length)`",     }      token_type_ids = {         "description": """     Segment token ...

[View in documentation](auto_docstring.py_docs.md)

### `transformers.models`

Occurrences: 4

Context: ...  # import here to avoid circular import     from transformers.models import auto as auto_module      placeholders_dict...

[View in documentation](auto_docstring.py_docs.md)

### `type_hint`

Occurrences: 8

Context: ...n params, remainder_docstring   def contains_type(type_hint, target_type) -> tuple[bool, object | None]:     ...

[View in documentation](auto_docstring.py_docs.md)

### `typing`

Occurrences: 9

Context: ... os import textwrap from pathlib import Path from typing import get_args  import regex as re  from .doc im...

[View in documentation](auto_docstring.py_docs.md)

### `undocumented_parameters`

Occurrences: 11

Context: ...unc, class_name, documented_params, indent_level, undocumented_parameters, source_args_dict, parent_class ):     """     Pr...

[View in documentation](auto_docstring.py_docs.md)

### `unprocessed_length`

Occurrences: 1

Context: ...tates given to this model) of shape `(batch_size, unprocessed_length)` instead of all `input_ids`     of shape `(batch...

[View in documentation](auto_docstring.py_docs.md)

### `unroll_kwargs`

Occurrences: 4

Context: ...add typed kwargs description to the docstring     unroll_kwargs = func.__name__ in UNROLL_KWARGS_METHODS     if n...

[View in documentation](auto_docstring.py_docs.md)

### `unroll_kwargs_class`

Occurrences: 2

Context: ...l kwargs         unroll_kwargs = any(             unroll_kwargs_class in parent_class.__name__ for unroll_kwargs_class ...

[View in documentation](auto_docstring.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ... the model at a previous stage of decoding, when `use_cache=True` or `config.use_cache=True`.      Only [`~ca...

[View in documentation](auto_docstring.py_docs.md)

### `video_hidden_states`

Occurrences: 1

Context: ...ages, sequence_length, hidden_size)`",     }      video_hidden_states = {         "description": """     Video hidden s...

[View in documentation](auto_docstring.py_docs.md)

### `video_processing_auto`

Occurrences: 1

Context: ...R_MAPPING_NAMES"),     "video_processor_class": ("video_processing_auto", "VIDEO_PROCESSOR_MAPPING_NAMES"),     "feature_...

[View in documentation](auto_docstring.py_docs.md)

### `video_processor_class`

Occurrences: 4

Context: ...ing_auto", "IMAGE_PROCESSOR_MAPPING_NAMES"),     "video_processor_class": ("video_processing_auto", "VIDEO_PROCESSOR_MAPP...

[View in documentation](auto_docstring.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...m_channels, frame_size, frame_size)`",     }      vision_feature_layer = {         "description": """     The index of t...

[View in documentation](auto_docstring.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ...tures.     """,         "shape": None,     }      vision_feature_select_strategy = {         "description": """     The feature se...

[View in documentation](auto_docstring.py_docs.md)

### `vision_features`

Occurrences: 2

Context: ... ```python         MULTIMODAL_ARGS = r'''         vision_features (`torch.FloatTensor`, *optional*):             Pr...

[View in documentation](auto_docstring.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... Indices should either be in `[0, ...,     config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](auto_docstring.py_docs.md)

### `with`

Occurrences: 36

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](auto_docstring.py_docs.md)

### `xvector_output_dim`

Occurrences: 1

Context: ...,         "shape": "of shape `(batch_size, config.xvector_output_dim)`",     }      extract_features = {         "desc...

[View in documentation](auto_docstring.py_docs.md)

### `z_loss`

Occurrences: 3

Context: ...re used to compute the auxiliary     loss and the z_loss for Mixture of Experts models.     """,         "...

[View in documentation](auto_docstring.py_docs.md)

