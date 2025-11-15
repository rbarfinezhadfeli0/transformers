# Keywords: configuration_utils.py

**File**: `src/transformers/configuration_utils.py`
**Keywords extracted**: 274

---

## Keyword Index

### `.utils`

Occurrences: 1

Context: ...r or not the model should return a [`~transformers.utils.ModelOutput`] instead of a plain tuple.         i...

[View in documentation](configuration_utils.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...os.path.isfile(save_directory):             raise AssertionError(f"Provided path ({save_directory}) should be a di...

[View in documentation](configuration_utils.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...     setattr(self, key, value)             except AttributeError as err:                 logger.error(f"Can't set ...

[View in documentation](configuration_utils.py_docs.md)

### `AutoConfig`

Occurrences: 5

Context: ...reate       the correct object in [`~transformers.AutoConfig`].     - **has_no_defaults_at_init** (`bool`) -- ...

[View in documentation](configuration_utils.py_docs.md)

### `BertConfig`

Occurrences: 6

Context: ...s show the examples on a         # derived class: BertConfig         config = BertConfig.from_pretrained(     ...

[View in documentation](configuration_utils.py_docs.md)

### `CamelCasing`

Occurrences: 1

Context: ...is only here for BC - we did not have the correct CamelCasing before PretrainedConfig = PreTrainedConfig   ALLO...

[View in documentation](configuration_utils.py_docs.md)

### `EncoderDecoderConfig`

Occurrences: 1

Context: ...    (but not necessarily) such as [`~transformers.EncoderDecoderConfig`] or [`~RagConfig`]. They have to be initialized ...

[View in documentation](configuration_utils.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...  that can be used as decoder models within the [`EncoderDecoderModel`] class, which consists of all models            ...

[View in documentation](configuration_utils.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...on -- you should set     them in a [~transformers.GenerationConfig]. Check the documentation of [~transformers.Gener...

[View in documentation](configuration_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_utils.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...ed in several composite models             # e.g. LlamaConfig. In that case we try to see if there is match in ...

[View in documentation](configuration_utils.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...t the model should return a [`~transformers.utils.ModelOutput`] instead of a plain tuple.         is_encoder_de...

[View in documentation](configuration_utils.py_docs.md)

### `PathLike`

Occurrences: 14

Context: ...ef save_pretrained(self, save_directory: str | os.PathLike, push_to_hub: bool = False, **kwargs):         ""...

[View in documentation](configuration_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 33

Context: ...fying the type of config class that inherits from PreTrainedConfig SpecificPreTrainedConfigType = TypeVar("SpecificP...

[View in documentation](configuration_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ...            Store the string that was passed to [`PreTrainedModel.from_pretrained`] as `pretrained_model_name_or_pa...

[View in documentation](configuration_utils.py_docs.md)

### `PretrainedConfig`

Occurrences: 1

Context: ... - we did not have the correct CamelCasing before PretrainedConfig = PreTrainedConfig   ALLOWED_LAYER_TYPES = (     ...

[View in documentation](configuration_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 3

Context: ...ckpoint from .utils import (     CONFIG_NAME,     PushToHubMixin,     cached_file,     copy_func,     download_url...

[View in documentation](configuration_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...     The id of the _separation_ token.          > PyTorch specific parameters          tie_word_embeddings ...

[View in documentation](configuration_utils.py_docs.md)

### `RagConfig`

Occurrences: 1

Context: ...h as [`~transformers.EncoderDecoderConfig`] or [`~RagConfig`]. They have to be initialized from       two or ...

[View in documentation](configuration_utils.py_docs.md)

### `SpecificPreTrainedConfigType`

Occurrences: 8

Context: ... config class that inherits from PreTrainedConfig SpecificPreTrainedConfigType = TypeVar("SpecificPreTrainedConfigType", bound="...

[View in documentation](configuration_utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...json import os import warnings from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union  from packaging im...

[View in documentation](configuration_utils.py_docs.md)

### `TrainingArguments`

Occurrences: 1

Context: ... API, pass `gradient_checkpointing=True` in your `TrainingArguments`."             )          # Additional attributes...

[View in documentation](configuration_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...not isinstance(old_v, str):                 raise TypeError(                     f"You can only update int, f...

[View in documentation](configuration_utils.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ... from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union  from packaging import version  from . imp...

[View in documentation](configuration_utils.py_docs.md)

### `UnicodeDecodeError`

Occurrences: 1

Context: ...commit_hash         except (json.JSONDecodeError, UnicodeDecodeError):             raise OSError(f"It looks like the c...

[View in documentation](configuration_utils.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...default_generation_parameters)}",                 UserWarning,             )          os.makedirs(save_director...

[View in documentation](configuration_utils.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...not isinstance(label2id, dict):             raise ValueError("Argument label2id should be a dictionary.")     ...

[View in documentation](configuration_utils.py_docs.md)

### `XxxForSequenceClassification`

Occurrences: 1

Context: ...`str`, *optional*):             Problem type for `XxxForSequenceClassification` models. Can be one of `"regression"`,           ...

[View in documentation](configuration_utils.py_docs.md)

### `__eq__`

Occurrences: 1

Context: ...r.read()         return json.loads(text)      def __eq__(self, other):         return isinstance(other, Pr...

[View in documentation](configuration_utils.py_docs.md)

### `__getattribute__`

Occurrences: 6

Context: ...tr__(self, key, value):         if key in super().__getattribute__("attribute_map"):             key = super().__get...

[View in documentation](configuration_utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...    return super().__getattribute__(key)      def __init__(         self,         *,         # All models co...

[View in documentation](configuration_utils.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...ass__.__name__} {self.to_json_string()}"      def __iter__(self):         yield from self.__dict__      def ...

[View in documentation](configuration_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...g) and (self.__dict__ == other.__dict__)      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](configuration_utils.py_docs.md)

### `__setattr__`

Occurrences: 2

Context: ...ne     _auto_class: Optional[str] = None      def __setattr__(self, key, value):         if key in super().__ge...

[View in documentation](configuration_utils.py_docs.md)

### `__version__`

Occurrences: 3

Context: ...ion  from packaging import version  from . import __version__ from .dynamic_module_utils import custom_object_s...

[View in documentation](configuration_utils.py_docs.md)

### `_attn_implementation`

Occurrences: 11

Context: ... sets it recursively on sub-configs)         self._attn_implementation = kwargs.pop("attn_implementation", None)        ...

[View in documentation](configuration_utils.py_docs.md)

### `_create_id_label_maps`

Occurrences: 3

Context: ...       if self.id2label is None:             self._create_id_label_maps(num_labels if num_labels is not None else 2)     ...

[View in documentation](configuration_utils.py_docs.md)

### `_dict_from_json_file`

Occurrences: 3

Context: ...oad config dict                 config_dict = cls._dict_from_json_file(resolved_config_file)              config_dict["_...

[View in documentation](configuration_utils.py_docs.md)

### `_get_config_dict`

Occurrences: 3

Context: ...ase config file         config_dict, kwargs = cls._get_config_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](configuration_utils.py_docs.md)

### `_get_global_generation_defaults`

Occurrences: 3

Context: ...        for parameter_name, default_value in self._get_global_generation_defaults().items():             setattr(self, parameter_na...

[View in documentation](configuration_utils.py_docs.md)

### `_get_non_default_generation_parameters`

Occurrences: 2

Context: ...         non_default_generation_parameters = self._get_non_default_generation_parameters()         if len(non_default_generation_parameter...

[View in documentation](configuration_utils.py_docs.md)

### `_remove_keys_not_serialized`

Occurrences: 4

Context: ...rializable_config_dict[key] = value          self._remove_keys_not_serialized(serializable_config_dict)          # Key removed ...

[View in documentation](configuration_utils.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ...n differs from `self.config.hidden_size`.         add_cross_attention (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...)         self._attn_implementation = kwargs.pop("attn_implementation", None)          # Drop the transformers version ...

[View in documentation](configuration_utils.py_docs.md)

### `attribute_map`

Occurrences: 10

Context: ...   outputs of the model during inference.     - **attribute_map** (`dict[str, str]`) -- A dict that maps model sp...

[View in documentation](configuration_utils.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoConfig"):         """         Register this ...

[View in documentation](configuration_utils.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](configuration_utils.py_docs.md)

### `available_versions`

Occurrences: 2

Context: ...       configuration_files_map[v] = file_name     available_versions = sorted(configuration_files_map.keys())      # D...

[View in documentation](configuration_utils.py_docs.md)

### `bad_words_ids`

Occurrences: 1

Context: ...  "encoder_no_repeat_ngram_size": 0,             "bad_words_ids": None,             "num_return_sequences": 1,   ...

[View in documentation](configuration_utils.py_docs.md)

### `base_config_key`

Occurrences: 5

Context: ...6` weights.     """      model_type: str = ""     base_config_key: str = ""     sub_configs: dict[str, type["PreTra...

[View in documentation](configuration_utils.py_docs.md)

### `base_model_ep_plan`

Occurrences: 1

Context: ... Optional[dict[str, tuple[list[str]]]] = None     base_model_ep_plan: Optional[dict[str, tuple[list[str]]]] = None    ...

[View in documentation](configuration_utils.py_docs.md)

### `base_model_pp_plan`

Occurrences: 5

Context: ...e when `model.tensor_parallel` is called.     - **base_model_pp_plan** (`dict[str, tuple[list[str]]]`) -- A dict that ...

[View in documentation](configuration_utils.py_docs.md)

### `base_model_tp_plan`

Occurrences: 5

Context: ... standardized       naming of attributes.     - **base_model_tp_plan** (`dict[str, Any]`) -- A dict that maps sub-modu...

[View in documentation](configuration_utils.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 1

Context: ...            "suppress_tokens": None,             "begin_suppress_tokens": None,             # Deprecated arguments (moved...

[View in documentation](configuration_utils.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ng of each text before calling the model.         bos_token_id (`int`, *optional*):             The id of the _b...

[View in documentation](configuration_utils.py_docs.md)

### `cache`

Occurrences: 5

Context: ... should be cached if the                 standard cache should not be used.             force_download (`...

[View in documentation](configuration_utils.py_docs.md)

### `cache_dir`

Occurrences: 8

Context: ...ed_model_name_or_path: str | os.PathLike,         cache_dir: str | os.PathLike | None = None,         force_d...

[View in documentation](configuration_utils.py_docs.md)

### `cached_file`

Occurrences: 3

Context: ...import (     CONFIG_NAME,     PushToHubMixin,     cached_file,     copy_func,     download_url,     extract_com...

[View in documentation](configuration_utils.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 4

Context: ...l to have the exact same parameter names.         chunk_size_feed_forward (`int`, *optional*, defaults to `0`):            ...

[View in documentation](configuration_utils.py_docs.md)

### `chunked_attention`

Occurrences: 1

Context: ...  "full_attention",     "sliding_attention",     "chunked_attention",     "linear_attention",  # used in minimax )   ...

[View in documentation](configuration_utils.py_docs.md)

### `class_config_dict`

Occurrences: 4

Context: ...         # get class specific config dict         class_config_dict = self.__class__().to_dict() if not self.has_no_d...

[View in documentation](configuration_utils.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...d_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"          The keys to change have to already exis...

[View in documentation](configuration_utils.py_docs.md)

### `commit_hash`

Occurrences: 5

Context: ...o_class = kwargs.pop("_from_auto", False)         commit_hash = kwargs.pop("_commit_hash", None)          gguf_...

[View in documentation](configuration_utils.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](configuration_utils.py_docs.md)

### `config_dict`

Occurrences: 44

Context: ...ly         kwargs["revision"] = revision          config_dict, kwargs = cls.get_config_dict(pretrained_model_na...

[View in documentation](configuration_utils.py_docs.md)

### `config_obj`

Occurrences: 6

Context: ...= recursive_diff_dict(value, default_config_dict, config_obj=getattr(self, key, None))                 if "mod...

[View in documentation](configuration_utils.py_docs.md)

### `config_to_return`

Occurrences: 14

Context: ...if len(valid_text_config_names) == 1:             config_to_return = getattr(self, valid_text_config_names[0])      ...

[View in documentation](configuration_utils.py_docs.md)

### `configuration_file`

Occurrences: 10

Context: ..."configuration_files" in config_dict:             configuration_file = get_configuration_file(config_dict["configurati...

[View in documentation](configuration_utils.py_docs.md)

### `configuration_files`

Occurrences: 5

Context: ...us toward another config file to use.         if "configuration_files" in config_dict:             configuration_file =...

[View in documentation](configuration_utils.py_docs.md)

### `configuration_files_map`

Occurrences: 4

Context: ...`str`: The configuration file to use.     """     configuration_files_map = {}     for file_name in configuration_files:   ...

[View in documentation](configuration_utils.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](configuration_utils.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...IG_NAME,     PushToHubMixin,     cached_file,     copy_func,     download_url,     extract_commit_hash,     i...

[View in documentation](configuration_utils.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 4

Context: ...coder-only or encoder-only architectures.         cross_attention_hidden_size (`bool`, *optional*):             The hidden size...

[View in documentation](configuration_utils.py_docs.md)

### `current_attn`

Occurrences: 2

Context: ...ll"""         # Set if for current config         current_attn = getattr(self, "_attn_implementation", None)    ...

[View in documentation](configuration_utils.py_docs.md)

### `current_attr`

Occurrences: 4

Context: ...         if hasattr(config, key):                 current_attr = getattr(config, key)                 # To autho...

[View in documentation](configuration_utils.py_docs.md)

### `current_attr_updated`

Occurrences: 3

Context: ... and isinstance(value, dict):                     current_attr_updated = current_attr.to_dict()                     curr...

[View in documentation](configuration_utils.py_docs.md)

### `current_subconfig_attn`

Occurrences: 2

Context: ...        if subconfig is not None:                 current_subconfig_attn = getattr(subconfig, "_attn_implementation", None...

[View in documentation](configuration_utils.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...ort __version__ from .dynamic_module_utils import custom_object_save from .modeling_gguf_pytorch_utils import load_ggu...

[View in documentation](configuration_utils.py_docs.md)

### `decoder`

Occurrences: 30

Context: ...          Whether the model is used as an encoder/decoder or not.         is_decoder (`bool`, *optional*, d...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_attribute_name`

Occurrences: 3

Context: ...   non_default_generation_parameters = {}         decoder_attribute_name = None          # Some composite models don't hav...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...nfig = self.__class__()         else:             decoder_config = self.get_text_config(decoder=True)             ...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_possible_text_config_names`

Occurrences: 3

Context: ...or both set -> search all possible names          decoder_possible_text_config_names = ("decoder", "generator", "text_config")        ...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...     The id of the _end-of-stream_ token.         decoder_start_token_id (`int`, *optional*):             If an encoder-de...

[View in documentation](configuration_utils.py_docs.md)

### `default_config`

Occurrences: 6

Context: ...s         # If no known pattern is matched, then `default_config = None` -> check against the global generation de...

[View in documentation](configuration_utils.py_docs.md)

### `default_config_dict`

Occurrences: 5

Context: ... (from a fresh PreTrainedConfig instance)         default_config_dict = PreTrainedConfig().to_dict()          # get cla...

[View in documentation](configuration_utils.py_docs.md)

### `default_global_value`

Occurrences: 2

Context: ...oder_attribute_name)          for parameter_name, default_global_value in self._get_global_generation_defaults().items()...

[View in documentation](configuration_utils.py_docs.md)

### `default_value`

Occurrences: 2

Context: ...'t need to load them.         for parameter_name, default_value in self._get_global_generation_defaults().items()...

[View in documentation](configuration_utils.py_docs.md)

### `dict_a`

Occurrences: 3

Context: ...turn configuration_file   def recursive_diff_dict(dict_a, dict_b, config_obj=None):     """     Helper fun...

[View in documentation](configuration_utils.py_docs.md)

### `dict_b`

Occurrences: 7

Context: ...figuration_file   def recursive_diff_dict(dict_a, dict_b, config_obj=None):     """     Helper function to...

[View in documentation](configuration_utils.py_docs.md)

### `dict_dtype_to_str`

Occurrences: 4

Context: ...lf.quantization_config             )         self.dict_dtype_to_str(serializable_config_dict)          return seriali...

[View in documentation](configuration_utils.py_docs.md)

### `diff_value`

Occurrences: 2

Context: ..._b and isinstance(dict_b[key], dict):             diff_value = recursive_diff_dict(value, dict_b[key], config_...

[View in documentation](configuration_utils.py_docs.md)

### `diversity_penalty`

Occurrences: 1

Context: ....0             "num_beam_groups": 1,             "diversity_penalty": 0.0,         }      def _get_non_default_genera...

[View in documentation](configuration_utils.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...h": 20,             "min_length": 0,             "do_sample": False,             "early_stopping": False,    ...

[View in documentation](configuration_utils.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...shToHubMixin,     cached_file,     copy_func,     download_url,     extract_commit_hash,     is_remote_url,     ...

[View in documentation](configuration_utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...g import version  from . import __version__ from .dynamic_module_utils import custom_object_save from .modeling_gguf_pyt...

[View in documentation](configuration_utils.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...: 0,             "do_sample": False,             "early_stopping": False,             "num_beams": 1,             ...

[View in documentation](configuration_utils.py_docs.md)

### `encoder_hidden_act`

Occurrences: 1

Context: ... "num_attention_heads"                     # e.g. encoder_hidden_act -> hidden_act                     else:          ...

[View in documentation](configuration_utils.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 1

Context: ...          "no_repeat_ngram_size": 0,             "encoder_no_repeat_ngram_size": 0,             "bad_words_ids": None,          ...

[View in documentation](configuration_utils.py_docs.md)

### `encoder_possible_text_config_names`

Occurrences: 3

Context: ...= ("decoder", "generator", "text_config")         encoder_possible_text_config_names = ("text_encoder",)         if return_both:      ...

[View in documentation](configuration_utils.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...           The id of the _padding_ token.         eos_token_id (`int`, *optional*):             The id of the _e...

[View in documentation](configuration_utils.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...           )          os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](configuration_utils.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 1

Context: ...     "remove_invalid_values": False,             "exponential_decay_length_penalty": None,             "suppress_tokens": None,     ...

[View in documentation](configuration_utils.py_docs.md)

### `extract_commit_hash`

Occurrences: 2

Context: ...cached_file,     copy_func,     download_url,     extract_commit_hash,     is_remote_url,     is_torch_available,     l...

[View in documentation](configuration_utils.py_docs.md)

### `file_name`

Occurrences: 6

Context: ...     """     configuration_files_map = {}     for file_name in configuration_files:         if file_name.star...

[View in documentation](configuration_utils.py_docs.md)

### `file_type`

Occurrences: 1

Context: ..." ignored."             )          user_agent = {"file_type": "config", "from_auto_class": from_auto_class}  ...

[View in documentation](configuration_utils.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](configuration_utils.py_docs.md)

### `finetuning_task`

Occurrences: 4

Context: ...e used with the model pretrained weights.         finetuning_task (`str`, *optional*):             Name of the task...

[View in documentation](configuration_utils.py_docs.md)

### `force_download`

Occurrences: 8

Context: ...che_dir: str | os.PathLike | None = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](configuration_utils.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...   "return_dict_in_generate": False,             "forced_bos_token_id": None,             "forced_eos_token_id": None, ...

[View in documentation](configuration_utils.py_docs.md)

### `forced_eos_token_id`

Occurrences: 1

Context: ...        "forced_bos_token_id": None,             "forced_eos_token_id": None,             "remove_invalid_values": Fals...

[View in documentation](configuration_utils.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)         commit_...

[View in documentation](configuration_utils.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...ld errors."                 )          return cls.from_dict(config_dict, **kwargs)      @classmethod     def ...

[View in documentation](configuration_utils.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...          return config      @classmethod     def from_json_file(         cls: type[SpecificPreTrainedConfigType],...

[View in documentation](configuration_utils.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ...  subfolder = kwargs.pop("subfolder", "")         from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](configuration_utils.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...e the string that was passed to [`PreTrainedModel.from_pretrained`] as `pretrained_model_name_or_path`             ...

[View in documentation](configuration_utils.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...= PreTrainedConfig   ALLOWED_LAYER_TYPES = (     "full_attention",     "sliding_attention",     "chunked_attention...

[View in documentation](configuration_utils.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...hould go into either a) "                 "`model.generation_config` (as opposed to `model.config`); OR b) a Generati...

[View in documentation](configuration_utils.py_docs.md)

### `generation_strategies`

Occurrences: 1

Context: ...       "(https://huggingface.co/docs/transformers/generation_strategies#save-a-custom-decoding-strategy-with-your-model)....

[View in documentation](configuration_utils.py_docs.md)

### `get_config_dict`

Occurrences: 3

Context: ...n"] = revision          config_dict, kwargs = cls.get_config_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](configuration_utils.py_docs.md)

### `get_configuration_file`

Occurrences: 2

Context: ... in config_dict:             configuration_file = get_configuration_file(config_dict["configuration_files"])             c...

[View in documentation](configuration_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...YPE_CHECKING:     import torch   logger = logging.get_logger(__name__)   # type hinting: specifying the type o...

[View in documentation](configuration_utils.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...)         else:             decoder_config = self.get_text_config(decoder=True)             if decoder_config is no...

[View in documentation](configuration_utils.py_docs.md)

### `gguf_file`

Occurrences: 7

Context: ..._hash = kwargs.pop("_commit_hash", None)          gguf_file = kwargs.get("gguf_file")          if trust_remot...

[View in documentation](configuration_utils.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ith gradient checkpointing         if kwargs.get("gradient_checkpointing", False):             warnings.warn(             ...

[View in documentation](configuration_utils.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ... v5 "                 "Transformers. Using `model.gradient_checkpointing_enable()` instead, or if you are using the "            ...

[View in documentation](configuration_utils.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 4

Context: ...t object in [`~transformers.AutoConfig`].     - **has_no_defaults_at_init** (`bool`) -- Whether the config class can be ini...

[View in documentation](configuration_utils.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...                     # e.g. encoder_hidden_act -> hidden_act                     else:                        ...

[View in documentation](configuration_utils.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...hat don't have a text modality like ViT).     - **hidden_size** (`int`) -- The hidden size of the model.     - ...

[View in documentation](configuration_utils.py_docs.md)

### `huggingface.co`

Occurrences: 6

Context: ...GenerationConfig file "                 "(https://huggingface.co/docs/transformers/generation_strategies#save-a-cu...

[View in documentation](configuration_utils.py_docs.md)

### `index`

Occurrences: 4

Context: ...t[int, str]`, *optional*):             A map from index (for instance prediction index, or target index) ...

[View in documentation](configuration_utils.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `is_default_generation_value`

Occurrences: 3

Context: ...ter_name):                 is_default_in_config = is_default_generation_value = None                 parameter_value = getattr(...

[View in documentation](configuration_utils.py_docs.md)

### `is_default_in_config`

Occurrences: 4

Context: ..._decoder_config, parameter_name):                 is_default_in_config = is_default_generation_value = None             ...

[View in documentation](configuration_utils.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...s.ModelOutput`] instead of a plain tuple.         is_encoder_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `is_local`

Occurrences: 3

Context: ...ath = str(pretrained_model_name_or_path)          is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](configuration_utils.py_docs.md)

### `is_non_default`

Occurrences: 2

Context: ...er_value == default_global_value                  is_non_default = (is_default_in_config is False) or (           ...

[View in documentation](configuration_utils.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ...c,     download_url,     extract_commit_hash,     is_remote_url,     is_torch_available,     logging, ) from .uti...

[View in documentation](configuration_utils.py_docs.md)

### `is_timm_config_dict`

Occurrences: 2

Context: ...ilable,     logging, ) from .utils.generic import is_timm_config_dict   if TYPE_CHECKING:     import torch   logger = l...

[View in documentation](configuration_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...,     extract_commit_hash,     is_remote_url,     is_torch_available,     logging, ) from .utils.generic import is_tim...

[View in documentation](configuration_utils.py_docs.md)

### `json`

Occurrences: 10

Context: ... base class and utilities."""  import copy import json import os import warnings from typing import TYPE...

[View in documentation](configuration_utils.py_docs.md)

### `json_file`

Occurrences: 5

Context: ...         cls: type[SpecificPreTrainedConfigType], json_file: str | os.PathLike     ) -> SpecificPreTrainedCon...

[View in documentation](configuration_utils.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path: str | os.PathLike, use_diff: bool = True):      ...

[View in documentation](configuration_utils.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... type [`~transformers.PreTrainedConfig`].     - **keys_to_ignore_at_inference** (`list[str]`) -- A list of keys to ignore by de...

[View in documentation](configuration_utils.py_docs.md)

### `kwargs`

Occurrences: 74

Context: ...m_type: Optional[str] = None,         # Tokenizer kwargs         tokenizer_class: Optional[str] = None,   ...

[View in documentation](configuration_utils.py_docs.md)

### `label`

Occurrences: 3

Context: ...or instance prediction index, or target index) to label.         label2id (`dict[str, int]`, *optional*):...

[View in documentation](configuration_utils.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...er_types` is correctly defined."""     if not all(layer_type in ALLOWED_LAYER_TYPES for layer_type in layer_ty...

[View in documentation](configuration_utils.py_docs.md)

### `layer_type_validation`

Occurrences: 1

Context: ...   "linear_attention",  # used in minimax )   def layer_type_validation(layer_types: list[str], num_hidden_layers: Option...

[View in documentation](configuration_utils.py_docs.md)

### `layer_types`

Occurrences: 6

Context: ...  # used in minimax )   def layer_type_validation(layer_types: list[str], num_hidden_layers: Optional[int] = No...

[View in documentation](configuration_utils.py_docs.md)

### `length_penalty`

Occurrences: 1

Context: ...          "repetition_penalty": 1.0,             "length_penalty": 1.0,             "no_repeat_ngram_size": 0,    ...

[View in documentation](configuration_utils.py_docs.md)

### `linear_attention`

Occurrences: 1

Context: ...sliding_attention",     "chunked_attention",     "linear_attention",  # used in minimax )   def layer_type_validatio...

[View in documentation](configuration_utils.py_docs.md)

### `load_gguf_checkpoint`

Occurrences: 2

Context: ...ect_save from .modeling_gguf_pytorch_utils import load_gguf_checkpoint from .utils import (     CONFIG_NAME,     PushToH...

[View in documentation](configuration_utils.py_docs.md)

### `local`

Occurrences: 3

Context: ...cial case when pretrained_model_name_or_path is a local file             resolved_config_file = pretraine...

[View in documentation](configuration_utils.py_docs.md)

### `local_files_only`

Occurrences: 7

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: str | bool | None =...

[View in documentation](configuration_utils.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... -> dict[str, Any]:         return {             "max_length": 20,             "min_length": 0,             "d...

[View in documentation](configuration_utils.py_docs.md)

### `method`

Occurrences: 6

Context: ...     if the configuration was created with such a method.         output_hidden_states (`bool`, *optional*...

[View in documentation](configuration_utils.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...turn {             "max_length": 20,             "min_length": 0,             "do_sample": False,             ...

[View in documentation](configuration_utils.py_docs.md)

### `model`

Occurrences: 57

Context: ...tion file and using this file to     initialize a model does **not** load the model weights. It only affe...

[View in documentation](configuration_utils.py_docs.md)

### `model_type`

Occurrences: 23

Context: ...ributes (overridden by derived classes):      - **model_type** (`str`) -- An identifier for the model type, se...

[View in documentation](configuration_utils.py_docs.md)

### `modeling_gguf_pytorch_utils`

Occurrences: 1

Context: ...amic_module_utils import custom_object_save from .modeling_gguf_pytorch_utils import load_gguf_checkpoint from .utils import ( ...

[View in documentation](configuration_utils.py_docs.md)

### `multi_label_classification`

Occurrences: 3

Context: ...             `"single_label_classification"` or `"multi_label_classification"`.          > Parameters linked to the tokenizer ...

[View in documentation](configuration_utils.py_docs.md)

### `my_configuration`

Occurrences: 1

Context: ... = BertConfig.from_pretrained("./test/saved_model/my_configuration.json")         config = BertConfig.from_pretraine...

[View in documentation](configuration_utils.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...eTrainedConfig.save_pretrained`] method, e.g., `./my_model_directory/`.                 - a path or url to a saved con...

[View in documentation](configuration_utils.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...eans use `true` or `false`. For example:         "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summa...

[View in documentation](configuration_utils.py_docs.md)

### `name_or_path`

Occurrences: 6

Context: ...ividual parameters.      </Tip>      Arg:         name_or_path (`str`, *optional*, defaults to `""`):           ...

[View in documentation](configuration_utils.py_docs.md)

### `new_key`

Occurrences: 7

Context: ...efix_to_keep + "_layers":                         new_key = "num_hidden_layers"                     # [enco...

[View in documentation](configuration_utils.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...,             "length_penalty": 1.0,             "no_repeat_ngram_size": 0,             "encoder_no_repeat_ngram_size": ...

[View in documentation](configuration_utils.py_docs.md)

### `non_default_generation_parameters`

Occurrences: 6

Context: ...ry}) should be a directory, not a file")          non_default_generation_parameters = self._get_non_default_generation_parameters()  ...

[View in documentation](configuration_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ... (`int`) -- The hidden size of the model.     - **num_attention_heads** (`int`) -- The number of attention heads used i...

[View in documentation](configuration_utils.py_docs.md)

### `num_beam_groups`

Occurrences: 1

Context: ...TODO joao, manuel: remove in v4.62.0             "num_beam_groups": 1,             "diversity_penalty": 0.0,       ...

[View in documentation](configuration_utils.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...            "early_stopping": False,             "num_beams": 1,             "temperature": 1.0,             ...

[View in documentation](configuration_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...head attention layers of the       model.     - **num_hidden_layers** (`int`) -- The number of blocks in the model.  ...

[View in documentation](configuration_utils.py_docs.md)

### `num_labels`

Occurrences: 24

Context: ... A map from label to index for the model.         num_labels (`int`, *optional*):             Number of labels...

[View in documentation](configuration_utils.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...,             "bad_words_ids": None,             "num_return_sequences": 1,             "output_scores": False,         ...

[View in documentation](configuration_utils.py_docs.md)

### `obj_value`

Occurrences: 3

Context: ... {}     for key, value in dict_a.items():         obj_value = getattr(config_obj, str(key), None)         if ...

[View in documentation](configuration_utils.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...h_to_hub.__doc__.format(         object="config", object_class="AutoConfig", object_files="configuration file"  ...

[View in documentation](configuration_utils.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...      object="config", object_class="AutoConfig", object_files="configuration file"     )   # The alias is only ...

[View in documentation](configuration_utils.py_docs.md)

### `old_v`

Occurrences: 5

Context: ... isn't in the original config dict")              old_v = getattr(self, k)             if isinstance(old_...

[View in documentation](configuration_utils.py_docs.md)

### `original_kwargs`

Occurrences: 3

Context: ...te the configuration object.          """         original_kwargs = copy.deepcopy(kwargs)         # Get config dict...

[View in documentation](configuration_utils.py_docs.md)

### `output_attentions`

Occurrences: 13

Context: ...he model should return all hidden-states.         output_attentions (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `output_config_file`

Occurrences: 3

Context: ...ames, we can load using `from_pretrained`         output_config_file = os.path.join(save_directory, CONFIG_NAME)      ...

[View in documentation](configuration_utils.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...iguration was created with such a method.         output_hidden_states (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ...          "num_return_sequences": 1,             "output_scores": False,             "return_dict_in_generate": F...

[View in documentation](configuration_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...YPE_CHECKING, Any, Optional, TypeVar, Union  from packaging import version  from . import __version__ from .d...

[View in documentation](configuration_utils.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...he id of the _beginning-of-stream_ token.         pad_token_id (`int`, *optional*):             The id of the _p...

[View in documentation](configuration_utils.py_docs.md)

### `parameter_name`

Occurrences: 9

Context: ...t future, we won't need to load them.         for parameter_name, default_value in self._get_global_generation_def...

[View in documentation](configuration_utils.py_docs.md)

### `parameter_value`

Occurrences: 4

Context: ...s_default_generation_value = None                 parameter_value = getattr(self_decoder_config, parameter_name)   ...

[View in documentation](configuration_utils.py_docs.md)

### `possible_text_config_names`

Occurrences: 4

Context: ...xt_encoder",)         if return_both:             possible_text_config_names = encoder_possible_text_config_names + decoder_po...

[View in documentation](configuration_utils.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>              return_u...

[View in documentation](configuration_utils.py_docs.md)

### `prefix_to_discard`

Occurrences: 2

Context: ...urn = copy.deepcopy(config_to_return)             prefix_to_discard = "encoder" if decoder else "decoder"            ...

[View in documentation](configuration_utils.py_docs.md)

### `prefix_to_keep`

Occurrences: 5

Context: ...= "encoder" if decoder else "decoder"             prefix_to_keep = "decoder" if decoder else "encoder"            ...

[View in documentation](configuration_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 22

Context: ...passed to [`PreTrainedModel.from_pretrained`] as `pretrained_model_name_or_path`             if the configuration was created wit...

[View in documentation](configuration_utils.py_docs.md)

### `problem_type`

Occurrences: 8

Context: ... arguments to store for the current task.         problem_type (`str`, *optional*):             Problem type for...

[View in documentation](configuration_utils.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...etrained(self, save_directory: str | os.PathLike, push_to_hub: bool = False, **kwargs):         """         Sav...

[View in documentation](configuration_utils.py_docs.md)

### `quantization_config`

Occurrences: 13

Context: ..._dict["_name_or_path"]          if hasattr(self, "quantization_config"):             serializable_config_dict["quantiza...

[View in documentation](configuration_utils.py_docs.md)

### `recursive_diff_dict`

Occurrences: 3

Context: ...clean the diff recursively                 diff = recursive_diff_dict(value, default_config_dict, config_obj=getattr(se...

[View in documentation](configuration_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...s_not_serialized(value)      @classmethod     def register_for_auto_class(cls, auto_class="AutoConfig"):         """       ...

[View in documentation](configuration_utils.py_docs.md)

### `remove_invalid_values`

Occurrences: 1

Context: ...        "forced_eos_token_id": None,             "remove_invalid_values": False,             "exponential_decay_length_pe...

[View in documentation](configuration_utils.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...: 1.0,             "typical_p": 1.0,             "repetition_penalty": 1.0,             "length_penalty": 1.0,        ...

[View in documentation](configuration_utils.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](configuration_utils.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...true` or `false`. For example:         "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_ind...

[View in documentation](configuration_utils.py_docs.md)

### `resolved_config_file`

Occurrences: 10

Context: ...ed_model_name_or_path is a local file             resolved_config_file = pretrained_model_name_or_path             is_lo...

[View in documentation](configuration_utils.py_docs.md)

### `return_both`

Occurrences: 3

Context: ...rch for encoder config names.         """         return_both = decoder == encoder  # both unset or both set ->...

[View in documentation](configuration_utils.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ... the model should returns all attentions.         return_dict (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...             "output_scores": False,             "return_dict_in_generate": False,             "forced_bos_token_id": None,...

[View in documentation](configuration_utils.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...dict = load_gguf_checkpoint(resolved_config_file, return_tensors=False)["config"]             else:               ...

[View in documentation](configuration_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 8

Context: ...r_number>"`.                  </Tip>              return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...y     def rope_scaling(self):         return self.rope_parameters      @rope_scaling.setter     def rope_scaling(se...

[View in documentation](configuration_utils.py_docs.md)

### `rope_scaling`

Occurrences: 3

Context: ...        self.dtype = value      @property     def rope_scaling(self):         return self.rope_parameters      @...

[View in documentation](configuration_utils.py_docs.md)

### `save_directory`

Occurrences: 12

Context: ...parameters = value      def save_pretrained(self, save_directory: str | os.PathLike, push_to_hub: bool = False, **...

[View in documentation](configuration_utils.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...e):         self.rope_parameters = value      def save_pretrained(self, save_directory: str | os.PathLike, push_to_...

[View in documentation](configuration_utils.py_docs.md)

### `saved_model`

Occurrences: 3

Context: ...= BertConfig.from_pretrained(             "./test/saved_model/"         )  # E.g. config (or model) was saved u...

[View in documentation](configuration_utils.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: .... For example:         "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"          The keys t...

[View in documentation](configuration_utils.py_docs.md)

### `self.__dict__`

Occurrences: 3

Context: ...  return isinstance(other, PreTrainedConfig) and (self.__dict__ == other.__dict__)      def __repr__(self):      ...

[View in documentation](configuration_utils.py_docs.md)

### `self_decoder_config`

Occurrences: 4

Context: ...ubconfig that will be used for generation         self_decoder_config = self if decoder_attribute_name is None else get...

[View in documentation](configuration_utils.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...t token than _bos_, the id of that token.         sep_token_id (`int`, *optional*):             The id of the _s...

[View in documentation](configuration_utils.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...he feed forward layer processes `n` <             sequence_length embeddings at a time. For more information on fee...

[View in documentation](configuration_utils.py_docs.md)

### `serializable_config_dict`

Occurrences: 9

Context: ...not self.has_no_defaults_at_init else {}          serializable_config_dict = {}          # Only serialize values that differ...

[View in documentation](configuration_utils.py_docs.md)

### `single_label_classification`

Occurrences: 3

Context: ...dels. Can be one of `"regression"`,             `"single_label_classification"` or `"multi_label_classification"`.          > P...

[View in documentation](configuration_utils.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...LLOWED_LAYER_TYPES = (     "full_attention",     "sliding_attention",     "chunked_attention",     "linear_attention"...

[View in documentation](configuration_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...         return json.dumps(config_dict, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](configuration_utils.py_docs.md)

### `specific`

Occurrences: 6

Context: ...her express or implied. # See the License for the specific language governing permissions and # limitations ...

[View in documentation](configuration_utils.py_docs.md)

### `sub_config_name`

Occurrences: 1

Context: ...ly, "                 "e.g. `text_config = config.sub_config_name`"             )         elif len(valid_text_confi...

[View in documentation](configuration_utils.py_docs.md)

### `sub_configs`

Occurrences: 2

Context: ..._type: str = ""     base_config_key: str = ""     sub_configs: dict[str, type["PreTrainedConfig"]] = {}     has...

[View in documentation](configuration_utils.py_docs.md)

### `sub_implementation`

Occurrences: 2

Context: ...ig, "_attn_implementation", None)                 sub_implementation = (                     value if not isinstance(v...

[View in documentation](configuration_utils.py_docs.md)

### `subconfig_key`

Occurrences: 3

Context: ... Set it recursively on the subconfigs         for subconfig_key in self.sub_configs:             subconfig = geta...

[View in documentation](configuration_utils.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ..._embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"          The keys to change have to al...

[View in documentation](configuration_utils.py_docs.md)

### `suppress_tokens`

Occurrences: 1

Context: ...nential_decay_length_penalty": None,             "suppress_tokens": None,             "begin_suppress_tokens": None...

[View in documentation](configuration_utils.py_docs.md)

### `task_specific_params`

Occurrences: 4

Context: ...del, typically for a classification task.         task_specific_params (`dict[str, Any]`, *optional*):             Addit...

[View in documentation](configuration_utils.py_docs.md)

### `tensor_parallel`

Occurrences: 1

Context: ...rallel plan applied to the sub-module when `model.tensor_parallel` is called.     - **base_model_pp_plan** (`dict[s...

[View in documentation](configuration_utils.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...ble_text_config_names = ("decoder", "generator", "text_config")         encoder_possible_text_config_names = ("...

[View in documentation](configuration_utils.py_docs.md)

### `text_config_name`

Occurrences: 4

Context: ...         valid_text_config_names = []         for text_config_name in possible_text_config_names:             if has...

[View in documentation](configuration_utils.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...")         encoder_possible_text_config_names = ("text_encoder",)         if return_both:             possible_t...

[View in documentation](configuration_utils.py_docs.md)

### `that`

Occurrences: 37

Context: ...type hinting: specifying the type of config class that inherits from PreTrainedConfig SpecificPreTrained...

[View in documentation](configuration_utils.py_docs.md)

### `this`

Occurrences: 27

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](configuration_utils.py_docs.md)

### `those`

Occurrences: 2

Context: ...fig`]: The configuration object instantiated from those parameters.         """         return_unused_kwa...

[View in documentation](configuration_utils.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 4

Context: ...          in `AUTO_MODELS_FOR_CAUSAL_LM`.         tie_encoder_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ....          > PyTorch specific parameters          tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_utils.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ...g_dict):             config_dict["model_type"] = "timm_wrapper"          return config_dict, kwargs      @classm...

[View in documentation](configuration_utils.py_docs.md)

### `to_dict`

Occurrences: 11

Context: ...              current_attr_updated = current_attr.to_dict()                     current_attr_updated.update...

[View in documentation](configuration_utils.py_docs.md)

### `to_diff_dict`

Occurrences: 2

Context: ...(self):         yield from self.__dict__      def to_diff_dict(self) -> dict[str, Any]:         """         Remo...

[View in documentation](configuration_utils.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ...h.join(save_directory, CONFIG_NAME)          self.to_json_file(output_config_file, use_diff=True)         logger...

[View in documentation](configuration_utils.py_docs.md)

### `to_json_string`

Occurrences: 3

Context: ...         return f"{self.__class__.__name__} {self.to_json_string()}"      def __iter__(self):         yield from s...

[View in documentation](configuration_utils.py_docs.md)

### `to_remove`

Occurrences: 3

Context: ...         "one of them."                 )         to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](configuration_utils.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...    > Parameters linked to the tokenizer          tokenizer_class (`str`, *optional*):             The name of the ...

[View in documentation](configuration_utils.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...: 1,             "temperature": 1.0,             "top_k": 50,             "top_p": 1.0,             "typi...

[View in documentation](configuration_utils.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ture": 1.0,             "top_k": 50,             "top_p": 1.0,             "typical_p": 1.0,             ...

[View in documentation](configuration_utils.py_docs.md)

### `torch`

Occurrences: 8

Context: ...s_timm_config_dict   if TYPE_CHECKING:     import torch   logger = logging.get_logger(__name__)   # type ...

[View in documentation](configuration_utils.py_docs.md)

### `torch_dtype`

Occurrences: 15

Context: ...' are valid."             )         # BC for the `torch_dtype` argument instead of the simpler `dtype`         ...

[View in documentation](configuration_utils.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... auto_class = auto_class.__name__          import transformers.models.auto as auto_module          if not hasattr(auto_modul...

[View in documentation](configuration_utils.py_docs.md)

### `transformers_version`

Occurrences: 7

Context: ...# Drop the transformers version info         self.transformers_version = kwargs.pop("transformers_version", None)       ...

[View in documentation](configuration_utils.py_docs.md)

### `transformers_weights`

Occurrences: 2

Context: ...but should not be serialized on save.         if "transformers_weights" in self:             delattr(self, "transformers...

[View in documentation](configuration_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 4

Context: ...  revision = kwargs.pop("revision", None)         trust_remote_code = kwargs.pop("trust_remote_code", None)         s...

[View in documentation](configuration_utils.py_docs.md)

### `typical_p`

Occurrences: 1

Context: ...op_k": 50,             "top_p": 1.0,             "typical_p": 1.0,             "repetition_penalty": 1.0,    ...

[View in documentation](configuration_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t copy import json import os import warnings from typing import TYPE_CHECKING, Any, Optional, TypeVar, Uni...

[View in documentation](configuration_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 4

Context: ...ue`, then this functions returns a `Tuple(config, unused_kwargs)` where *unused_kwargs* is a                 dict...

[View in documentation](configuration_utils.py_docs.md)

### `update`

Occurrences: 6

Context: ...      part of `kwargs` which has not been used to update `config` and is otherwise ignored.             su...

[View in documentation](configuration_utils.py_docs.md)

### `update_from_string`

Occurrences: 1

Context: ...):             setattr(self, key, value)      def update_from_string(self, update_str: str):         """         Updat...

[View in documentation](configuration_utils.py_docs.md)

### `update_str`

Occurrences: 4

Context: ...lf, key, value)      def update_from_string(self, update_str: str):         """         Updates attributes of ...

[View in documentation](configuration_utils.py_docs.md)

### `use_diff`

Occurrences: 8

Context: ...E)          self.to_json_file(output_config_file, use_diff=True)         logger.info(f"Configuration saved i...

[View in documentation](configuration_utils.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._output_attentions = value      @property     def use_return_dict(self) -> bool:         """         `bool`: Whethe...

[View in documentation](configuration_utils.py_docs.md)

### `user_agent`

Occurrences: 4

Context: ...               " ignored."             )          user_agent = {"file_type": "config", "from_auto_class": from...

[View in documentation](configuration_utils.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          pretrained_model_name_...

[View in documentation](configuration_utils.py_docs.md)

### `valid_text_config_names`

Occurrences: 7

Context: ...mes = encoder_possible_text_config_names          valid_text_config_names = []         for text_config_name in possible_tex...

[View in documentation](configuration_utils.py_docs.md)

### `values`

Occurrences: 16

Context: ... inputs to be defined at init and have no default values, usually these are composite configs,       (but ...

[View in documentation](configuration_utils.py_docs.md)

### `version`

Occurrences: 7

Context: ..., Optional, TypeVar, Union  from packaging import version  from . import __version__ from .dynamic_module_u...

[View in documentation](configuration_utils.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ..."transformers_version"                 or key == "vocab_file"                 or value != default_config_dict[...

[View in documentation](configuration_utils.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... attributes (present in all subclasses):      - **vocab_size** (`int`) -- The number of tokens in the vocabula...

[View in documentation](configuration_utils.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...roperty     def torch_dtype(self):         logger.warning_once("`torch_dtype` is deprecated! Use `dtype` instead...

[View in documentation](configuration_utils.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...ies."""  import copy import json import os import warnings from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](configuration_utils.py_docs.md)

### `which`

Occurrences: 15

Context: ...`int`) -- The number of tokens in the vocabulary, which is also the first dimension of the       embeddin...

[View in documentation](configuration_utils.py_docs.md)

### `with`

Occurrences: 26

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](configuration_utils.py_docs.md)

