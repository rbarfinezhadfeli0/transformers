# Keywords: configuration_utils.py

**File**: `src/transformers/generation/configuration_utils.py`
**Keywords extracted**: 282

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...os.path.isfile(save_directory):             raise AssertionError(f"Provided path ({save_directory}) should be a di...

[View in documentation](configuration_utils.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ... setattr(self, key, value)                 except AttributeError as err:                     logger.error(f"Can't ...

[View in documentation](configuration_utils.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 4

Context: ...s:     ```python     >>> from transformers import AutoModelForCausalLM, AutoTokenizer, SynthIDTextWatermarkingConfig    ...

[View in documentation](configuration_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...>> from transformers import AutoModelForCausalLM, AutoTokenizer, SynthIDTextWatermarkingConfig      >>> tokenizer...

[View in documentation](configuration_utils.py_docs.md)

### `BaseWatermarkingConfig`

Occurrences: 8

Context: ... of poorer quality.         watermarking_config (`BaseWatermarkingConfig` or `dict`, *optional*):             Arguments us...

[View in documentation](configuration_utils.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...t ABC, abstractmethod from collections.abc import Callable from dataclasses import dataclass, is_dataclass f...

[View in documentation](configuration_utils.py_docs.md)

### `CompileConfig`

Occurrences: 6

Context: ...ormances and compilation          compile_config (CompileConfig, *optional*):             If using a compilable c...

[View in documentation](configuration_utils.py_docs.md)

### `DoLa`

Occurrences: 3

Context: ...gs will be ignored."                 )          # DoLa generation may extend some generation modes      ...

[View in documentation](configuration_utils.py_docs.md)

### `Dynamic`

Occurrences: 1

Context: ...he dynamic speculation lookahead             from Dynamic Speculation Lookahead Accelerates Speculative Dec...

[View in documentation](configuration_utils.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...ossible values are:              - `"dynamic"`: [`DynamicCache`]             - `"static"`: [`StaticCache`]      ...

[View in documentation](configuration_utils.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ... ..utils import (     GENERATION_CONFIG_NAME,     ExplicitEnum,     PushToHubMixin,     cached_file,     downloa...

[View in documentation](configuration_utils.py_docs.md)

### `GenerationConfig`

Occurrences: 30

Context: ...  GROUP_BEAM_SEARCH = "group_beam_search"   class GenerationConfig(PushToHubMixin):     # no-format     """     Clas...

[View in documentation](configuration_utils.py_docs.md)

### `GenerationMixin`

Occurrences: 1

Context: ...generation modes, downstream of the [`~generation.GenerationMixin.generate`] method.     """      # Non-beam method...

[View in documentation](configuration_utils.py_docs.md)

### `GenerationMode`

Occurrences: 12

Context: ...LogitsProcessor, WatermarkLogitsProcessor   class GenerationMode(ExplicitEnum):     """     Possible generation mo...

[View in documentation](configuration_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_utils.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`], as opposed to returning exclusively the genera...

[View in documentation](configuration_utils.py_docs.md)

### `NoBadWordsLogitsProcessor`

Occurrences: 1

Context: ... to be generated. Check             [`~generation.NoBadWordsLogitsProcessor`] for further documentation and examples.        ...

[View in documentation](configuration_utils.py_docs.md)

### `PathLike`

Occurrences: 15

Context: ...      self,         save_directory: Union[str, os.PathLike],         config_file_name: Optional[Union[str, o...

[View in documentation](configuration_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...ort __version__ from ..configuration_utils import PreTrainedConfig from ..utils import (     GENERATION_CONFIG_NAME,...

[View in documentation](configuration_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel   logger = logging.get_logger(__name__) METADATA_...

[View in documentation](configuration_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 3

Context: ...    GENERATION_CONFIG_NAME,     ExplicitEnum,     PushToHubMixin,     cached_file,     download_url,     extract_c...

[View in documentation](configuration_utils.py_docs.md)

### `QuantizedCache`

Occurrences: 1

Context: ...(offloaded=True)`]             - `"quantized"`: [`QuantizedCache`]              If none is specified, we will use ...

[View in documentation](configuration_utils.py_docs.md)

### `SequenceBiasLogitsProcessor`

Occurrences: 1

Context: ... do the opposite. Check             [`~generation.SequenceBiasLogitsProcessor`] for further documentation and examples.        ...

[View in documentation](configuration_utils.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...c"`: [`DynamicCache`]             - `"static"`: [`StaticCache`]             - `"offloaded"`: [`DynamicCache(off...

[View in documentation](configuration_utils.py_docs.md)

### `SuppressBeginTokens`

Occurrences: 1

Context: ...ppressed at the beginning of the generation. The `SuppressBeginTokens` logit             processor will set their log p...

[View in documentation](configuration_utils.py_docs.md)

### `SuppressTokens`

Occurrences: 1

Context: ...okens that will be suppressed at generation. The `SuppressTokens` logit processor will set their             log p...

[View in documentation](configuration_utils.py_docs.md)

### `SynthIDTextWatermarkLogitsProcessor`

Occurrences: 2

Context: ...orch_available():     from .logits_process import SynthIDTextWatermarkLogitsProcessor, WatermarkLogitsProcessor   class GenerationMode(...

[View in documentation](configuration_utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...import dataclass, is_dataclass from typing import TYPE_CHECKING, Any, Optional, Union  from .. import __version__...

[View in documentation](configuration_utils.py_docs.md)

### `UnicodeDecodeError`

Occurrences: 1

Context: ...commit_hash         except (json.JSONDecodeError, UnicodeDecodeError):             raise OSError(f"It looks like the c...

[View in documentation](configuration_utils.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ... not in {True, False, "never"}:             raise ValueError(f"`early_stopping` must be a boolean or 'never', ...

[View in documentation](configuration_utils.py_docs.md)

### `WatermarkLogitsProcessor`

Occurrences: 4

Context: ...ocess import SynthIDTextWatermarkLogitsProcessor, WatermarkLogitsProcessor   class GenerationMode(ExplicitEnum):     """    ...

[View in documentation](configuration_utils.py_docs.md)

### `WatermarkingConfig`

Occurrences: 4

Context: ...e docs of [`SynthIDTextWatermarkingConfig`] and [`WatermarkingConfig`] for more             details. If passed as `Dic...

[View in documentation](configuration_utils.py_docs.md)

### `__eq__`

Occurrences: 1

Context: ...lf.to_json_string(ignore_metadata=True))      def __eq__(self, other):         if not isinstance(other, Ge...

[View in documentation](configuration_utils.py_docs.md)

### `__hash__`

Occurrences: 1

Context: ...f the attributes         self.validate()      def __hash__(self):         return hash(self.to_json_string(ig...

[View in documentation](configuration_utils.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ates", "output_scores", "output_logits")      def __init__(self, **kwargs):         # Parameters that contro...

[View in documentation](configuration_utils.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...opy(self.__dict__)         return output      def __iter__(self):         for attr, value in copy.deepcopy(s...

[View in documentation](configuration_utils.py_docs.md)

### `__repr__`

Occurrences: 3

Context: ...thout_metadata == other_without_metadata      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](configuration_utils.py_docs.md)

### `__version__`

Occurrences: 3

Context: ...PE_CHECKING, Any, Optional, Union  from .. import __version__ from ..configuration_utils import PreTrainedConfi...

[View in documentation](configuration_utils.py_docs.md)

### `_dict_from_json_file`

Occurrences: 2

Context: ... # Load config dict             config_dict = cls._dict_from_json_file(resolved_config_file)             config_dict["_c...

[View in documentation](configuration_utils.py_docs.md)

### `arg_name`

Occurrences: 5

Context: ...  "have no effect."             )             for arg_name in ("cache_implementation", "cache_config"):     ...

[View in documentation](configuration_utils.py_docs.md)

### `assistant_confidence_threshold`

Occurrences: 4

Context: ...tokens` stays unchanged during generation         assistant_confidence_threshold (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_utils.py_docs.md)

### `assistant_early_exit`

Occurrences: 4

Context: ...the prompt. Default to 2 if not provided.         assistant_early_exit(`int`, *optional*):             If set to a posit...

[View in documentation](configuration_utils.py_docs.md)

### `assistant_lookbehind`

Occurrences: 4

Context: ...ayers can be interpreted by the LM head).         assistant_lookbehind(`int`, *optional*, defaults to 10):             I...

[View in documentation](configuration_utils.py_docs.md)

### `assistant_model`

Occurrences: 7

Context: ...do_sample=True`         - *assisted decoding* if `assistant_model` or `prompt_lookup_num_tokens` is passed to `.gen...

[View in documentation](configuration_utils.py_docs.md)

### `assisted_generation`

Occurrences: 1

Context: ...     SAMPLE = "sample"     ASSISTED_GENERATION = "assisted_generation"     DOLA_GENERATION = "dola_generation"     # Be...

[View in documentation](configuration_utils.py_docs.md)

### `attribute_name`

Occurrences: 3

Context: ...        """         minor_issues = {}  # format: {attribute_name: issue_description}          # 1. Validation of i...

[View in documentation](configuration_utils.py_docs.md)

### `attributes_with_issues`

Occurrences: 2

Context: ...+ info_message)             else:                 attributes_with_issues = list(minor_issues.keys())                 warni...

[View in documentation](configuration_utils.py_docs.md)

### `bad_words_ids`

Occurrences: 3

Context: ... ngrams of that size can only occur once.         bad_words_ids (`list[list[int]]`, *optional*):             List...

[View in documentation](configuration_utils.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...10     ... )     >>> watermarked_text = tokenizer.batch_decode(output_sequences, skip_special_tokens=True)     `...

[View in documentation](configuration_utils.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...id of that token or a list of length             `batch_size`. Indicating a list enables different start ids f...

[View in documentation](configuration_utils.py_docs.md)

### `beam_sample`

Occurrences: 1

Context: ...   BEAM_SEARCH = "beam_search"     BEAM_SAMPLE = "beam_sample"     CONSTRAINED_BEAM_SEARCH = "constrained_beam_...

[View in documentation](configuration_utils.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ...generation"     # Beam methods     BEAM_SEARCH = "beam_search"     BEAM_SAMPLE = "beam_sample"     CONSTRAINED_...

[View in documentation](configuration_utils.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 3

Context: ...s to `-inf` so that they are not sampled.         begin_suppress_tokens  (`list[int]`, *optional*):             A list of...

[View in documentation](configuration_utils.py_docs.md)

### `being`

Occurrences: 3

Context: ...ses increase the odds of the             sequence being selected, while negative biases do the opposite. ...

[View in documentation](configuration_utils.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...           The id of the *padding* token.         bos_token_id (`int`, *optional*):             The id of the *b...

[View in documentation](configuration_utils.py_docs.md)

### `cache`

Occurrences: 20

Context: ...am search.          > Parameters that control the cache          use_cache (`bool`, *optional*, defaults ...

[View in documentation](configuration_utils.py_docs.md)

### `cache_arg`

Occurrences: 3

Context: ...       "You have set `use_cache` to `False`, but {cache_arg} is set to {cache_arg_value}. {cache_arg} will " ...

[View in documentation](configuration_utils.py_docs.md)

### `cache_arg_value`

Occurrences: 2

Context: ...use_cache` to `False`, but {cache_arg} is set to {cache_arg_value}. {cache_arg} will "                 "have no eff...

[View in documentation](configuration_utils.py_docs.md)

### `cache_config`

Occurrences: 5

Context: ...ers/en/kv_cache) for further information.         cache_config (`dict`, *optional*, default to `None`):         ...

[View in documentation](configuration_utils.py_docs.md)

### `cache_dir`

Occurrences: 4

Context: ...Optional[Union[str, os.PathLike]] = None,         cache_dir: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](configuration_utils.py_docs.md)

### `cache_implementation`

Occurrences: 9

Context: ... model) to             speed up decoding.         cache_implementation (`str`, *optional*, default to `None`):          ...

[View in documentation](configuration_utils.py_docs.md)

### `cached_file`

Occurrences: 3

Context: ...G_NAME,     ExplicitEnum,     PushToHubMixin,     cached_file,     download_url,     extract_commit_hash,     i...

[View in documentation](configuration_utils.py_docs.md)

### `class`

Occurrences: 12

Context: ...ns under the License. """Generation configuration class and utilities."""  import copy import json import...

[View in documentation](configuration_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mport os from abc import ABC, abstractmethod from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](configuration_utils.py_docs.md)

### `commit_hash`

Occurrences: 5

Context: ...o_class = kwargs.pop("_from_auto", False)         commit_hash = kwargs.pop("_commit_hash", None)          user_...

[View in documentation](configuration_utils.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](configuration_utils.py_docs.md)

### `compile_config`

Occurrences: 12

Context: ... related to performances and compilation          compile_config (CompileConfig, *optional*):             If using...

[View in documentation](configuration_utils.py_docs.md)

### `config`

Occurrences: 44

Context: ...s_token_id (`int`, *optional*, defaults to `model.config.forced_bos_token_id`):             The id of the ...

[View in documentation](configuration_utils.py_docs.md)

### `config_dict`

Occurrences: 30

Context: ...  try:             # Load config dict             config_dict = cls._dict_from_json_file(resolved_config_file) ...

[View in documentation](configuration_utils.py_docs.md)

### `config_file_name`

Occurrences: 14

Context: ... save_directory: Union[str, os.PathLike],         config_file_name: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](configuration_utils.py_docs.md)

### `config_path`

Occurrences: 10

Context: ..._agent["using_pipeline"] = from_pipeline          config_path = os.path.join(pretrained_model_name, config_file...

[View in documentation](configuration_utils.py_docs.md)

### `configuration_file`

Occurrences: 5

Context: ...     elif is_remote_url(config_path):             configuration_file = config_path             resolved_config_file = ...

[View in documentation](configuration_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ptional, Union  from .. import __version__ from ..configuration_utils import PreTrainedConfig from ..utils import (    ...

[View in documentation](configuration_utils.py_docs.md)

### `constrained_beam_search`

Occurrences: 1

Context: ...LE = "beam_sample"     CONSTRAINED_BEAM_SEARCH = "constrained_beam_search"     GROUP_BEAM_SEARCH = "group_beam_search"   cl...

[View in documentation](configuration_utils.py_docs.md)

### `construct_processor`

Occurrences: 3

Context: ... validate(self): ...      @abstractmethod     def construct_processor(self, vocab_size): ...   @dataclass class Waterma...

[View in documentation](configuration_utils.py_docs.md)

### `context_history_size`

Occurrences: 6

Context: ...of watermarking keys, one for each depth.         context_history_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_utils.py_docs.md)

### `context_width`

Occurrences: 9

Context: ...kens and can be slower than "lefthash".         - context_width(`int`):             The context length of previou...

[View in documentation](configuration_utils.py_docs.md)

### `contrastive_search`

Occurrences: 1

Context: ...     # Non-beam methods     CONTRASTIVE_SEARCH = "contrastive_search"     GREEDY_SEARCH = "greedy_search"     SAMPLE =...

[View in documentation](configuration_utils.py_docs.md)

### `convert_dataclass_to_dict`

Occurrences: 3

Context: ...    else:                 return obj          def convert_dataclass_to_dict(obj):             if isinstance(obj, dict):      ...

[View in documentation](configuration_utils.py_docs.md)

### `convert_keys_to_string`

Occurrences: 4

Context: ...onfig_dict.pop(metadata_field, None)          def convert_keys_to_string(obj):             if isinstance(obj, dict):      ...

[View in documentation](configuration_utils.py_docs.md)

### `copy`

Occurrences: 7

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](configuration_utils.py_docs.md)

### `correct_value`

Occurrences: 6

Context: ...nfig` are defined incorrectly. `{key}` should be {correct_value}` "             "but found {found_value}"        ...

[View in documentation](configuration_utils.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...tions.abc import Callable from dataclasses import dataclass, is_dataclass from typing import TYPE_CHECKING, A...

[View in documentation](configuration_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...tmethod from collections.abc import Callable from dataclasses import dataclass, is_dataclass from typing import...

[View in documentation](configuration_utils.py_docs.md)

### `debug_mode`

Occurrences: 6

Context: ...       Whether to skip first ngram calls.         debug_mode (`bool`, optional, *optional*, defaults to `False...

[View in documentation](configuration_utils.py_docs.md)

### `decay_factor`

Occurrences: 2

Context: ...rated. The tuple shall consist of: `(start_index, decay_factor)` where `start_index` indicates where            ...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...om the outer attributes of model config).         decoder_config = model_config.get_text_config(decoder=True)     ...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_config_dict`

Occurrences: 3

Context: ...eneration_config = GenerationConfig()             decoder_config_dict = decoder_config.to_dict()             for attr i...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...coder_input_ids` cannot occur in the             `decoder_input_ids`.         decoder_start_token_id (`int` or `list[...

[View in documentation](configuration_utils.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ... to force as the first generated token after the `decoder_start_token_id`. Useful for             multilingual models like...

[View in documentation](configuration_utils.py_docs.md)

### `default_config_dict`

Occurrences: 3

Context: ...()          # get the default config dict         default_config_dict = GenerationConfig().to_dict()          serializa...

[View in documentation](configuration_utils.py_docs.md)

### `default_generation_config`

Occurrences: 2

Context: ...f decoder_config is not model_config:             default_generation_config = GenerationConfig()             decoder_config_d...

[View in documentation](configuration_utils.py_docs.md)

### `dict_dtype_to_str`

Occurrences: 4

Context: ...         else:             return config      def dict_dtype_to_str(self, d: dict[str, Any]) -> None:         """    ...

[View in documentation](configuration_utils.py_docs.md)

### `disable_compile`

Occurrences: 3

Context: ...rd pass for faster             inference.         disable_compile (`bool`, *optional*):             Whether to disa...

[View in documentation](configuration_utils.py_docs.md)

### `diversity_penalty`

Occurrences: 2

Context: ...rs = kwargs.pop("dola_layers", None)         self.diversity_penalty = kwargs.pop("diversity_penalty", 0.0)         se...

[View in documentation](configuration_utils.py_docs.md)

### `do_sample`

Occurrences: 16

Context: ...        - *greedy decoding* if `num_beams=1` and `do_sample=False`         - *multinomial sampling* if `num_b...

[View in documentation](configuration_utils.py_docs.md)

### `dola_generation`

Occurrences: 1

Context: ...ON = "assisted_generation"     DOLA_GENERATION = "dola_generation"     # Beam methods     BEAM_SEARCH = "beam_searc...

[View in documentation](configuration_utils.py_docs.md)

### `dola_layers`

Occurrences: 4

Context: ... = kwargs.pop("penalty_alpha", None)         self.dola_layers = kwargs.pop("dola_layers", None)         self.di...

[View in documentation](configuration_utils.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...citEnum,     PushToHubMixin,     cached_file,     download_url,     extract_commit_hash,     is_remote_url,     ...

[View in documentation](configuration_utils.py_docs.md)

### `dynamic_full`

Occurrences: 1

Context: ...ic") DYNAMIC_CACHE_IMPLEMENTATIONS = ("dynamic", "dynamic_full", "offloaded", "quantized") # All the following a...

[View in documentation](configuration_utils.py_docs.md)

### `early_stopping`

Occurrences: 10

Context: ...oring the number of tokens in the prompt.         early_stopping (`bool` or `str`, *optional*, defaults to `False`...

[View in documentation](configuration_utils.py_docs.md)

### `encoder_input_ids`

Occurrences: 1

Context: ...t > 0, all ngrams of that size that occur in the `encoder_input_ids` cannot occur in the             `decoder_input_i...

[View in documentation](configuration_utils.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 3

Context: ...ters exclusive to encoder-decoder models          encoder_no_repeat_ngram_size (`int`, *optional*, defaults to 0):             I...

[View in documentation](configuration_utils.py_docs.md)

### `encoder_repetition_penalty`

Occurrences: 4

Context: ...e.co/papers/1909.05858) for more details.         encoder_repetition_penalty (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ... id of the *beginning-of-sequence* token.         eos_token_id (`Union[int, list[int]]`, *optional*):           ...

[View in documentation](configuration_utils.py_docs.md)

### `epsilon_cutoff`

Occurrences: 9

Context: ...e.co/papers/2202.00666) for more details.         epsilon_cutoff (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `eta_cutoff`

Occurrences: 11

Context: ...e.co/papers/2210.15191) for more details.         eta_cutoff (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...not a file")          os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](configuration_utils.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 3

Context: ...invalid_values` can slow down generation.         exponential_decay_length_penalty (`tuple(int, float)`, *optional*):             Th...

[View in documentation](configuration_utils.py_docs.md)

### `extra_output_flag`

Occurrences: 7

Context: ...urn_dict_in_generate is not True:             for extra_output_flag in self.extra_output_flags:                 if ge...

[View in documentation](configuration_utils.py_docs.md)

### `extra_output_flags`

Occurrences: 3

Context: ...e             need to use this flag.     """      extra_output_flags = ("output_attentions", "output_hidden_states", "...

[View in documentation](configuration_utils.py_docs.md)

### `extract_commit_hash`

Occurrences: 2

Context: ...oHubMixin,     cached_file,     download_url,     extract_commit_hash,     is_remote_url,     is_torch_available,     l...

[View in documentation](configuration_utils.py_docs.md)

### `file_type`

Occurrences: 1

Context: ...pop("_commit_hash", None)          user_agent = {"file_type": "config", "from_auto_class": from_auto_class}  ...

[View in documentation](configuration_utils.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](configuration_utils.py_docs.md)

### `flag_name`

Occurrences: 14

Context: ...       "`do_sample` is set to `False`. However, `{flag_name}` is set to `{flag_value}` -- this flag is only "...

[View in documentation](configuration_utils.py_docs.md)

### `flag_value`

Occurrences: 12

Context: ...et to `False`. However, `{flag_name}` is set to `{flag_value}` -- this flag is only "                 "used in...

[View in documentation](configuration_utils.py_docs.md)

### `force_download`

Occurrences: 4

Context: ...Optional[Union[str, os.PathLike]] = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](configuration_utils.py_docs.md)

### `force_words_ids`

Occurrences: 3

Context: ...ts = kwargs.pop("constraints", None)         self.force_words_ids = kwargs.pop("force_words_ids", None)          # ...

[View in documentation](configuration_utils.py_docs.md)

### `forced_bos_token_id`

Occurrences: 4

Context: ...logit processors break the normalization.         forced_bos_token_id (`int`, *optional*, defaults to `model.config.for...

[View in documentation](configuration_utils.py_docs.md)

### `forced_eos_token_id`

Occurrences: 4

Context: ...be the target             language token.         forced_eos_token_id (`int` or list[int]`, *optional*, defaults to `mo...

[View in documentation](configuration_utils.py_docs.md)

### `found_value`

Occurrences: 6

Context: ...uld be {correct_value}` "             "but found {found_value}"         )         if self.seeding_scheme not in...

[View in documentation](configuration_utils.py_docs.md)

### `from`

Occurrences: 43

Context: ... utilities."""  import copy import json import os from abc import ABC, abstractmethod from collections.a...

[View in documentation](configuration_utils.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)         commit_...

[View in documentation](configuration_utils.py_docs.md)

### `from_dict`

Occurrences: 6

Context: ...    self.watermarking_config = WatermarkingConfig.from_dict(watermarking_config)          # Parameters that d...

[View in documentation](configuration_utils.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...ing(use_diff=use_diff))      @classmethod     def from_model_config(cls, model_config: PreTrainedConfig) -> "Generati...

[View in documentation](configuration_utils.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ...  subfolder = kwargs.pop("subfolder", "")         from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](configuration_utils.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...e re-loaded using the         [`~GenerationConfig.from_pretrained`] class method.          Args:             save_d...

[View in documentation](configuration_utils.py_docs.md)

### `generate_arguments`

Occurrences: 2

Context: ...e` arguments inside the generation config         generate_arguments = (             "logits_processor",             "...

[View in documentation](configuration_utils.py_docs.md)

### `generation_config`

Occurrences: 25

Context: ...en probabilities. This value is set in a model's `generation_config.json` file. If it isn't set, the default value is...

[View in documentation](configuration_utils.py_docs.md)

### `generation_mode`

Occurrences: 14

Context: ... or self.force_words_ids is not None:             generation_mode = GenerationMode.CONSTRAINED_BEAM_SEARCH         ...

[View in documentation](configuration_utils.py_docs.md)

### `generation_strategies`

Occurrences: 1

Context: ...efer to the [text generation strategies guide](../generation_strategies).      <Tip>      A large number of these flags c...

[View in documentation](configuration_utils.py_docs.md)

### `generation_utils`

Occurrences: 1

Context: ...https://huggingface.co/docs/transformers/internal/generation_utils) for a full     description of the possible manip...

[View in documentation](configuration_utils.py_docs.md)

### `get_generation_mode`

Occurrences: 1

Context: ...f.to_json_string(ignore_metadata=True)}"      def get_generation_mode(self, assistant_model: Optional["PreTrainedModel"...

[View in documentation](configuration_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g_utils import PreTrainedModel   logger = logging.get_logger(__name__) METADATA_FIELDS = ("_from_model_config"...

[View in documentation](configuration_utils.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...el config).         decoder_config = model_config.get_text_config(decoder=True)         if decoder_config is not mo...

[View in documentation](configuration_utils.py_docs.md)

### `get_verbosity`

Occurrences: 1

Context: ...s}."                 )                 if logging.get_verbosity() >= logging.WARNING:                     warning...

[View in documentation](configuration_utils.py_docs.md)

### `greedy_search`

Occurrences: 3

Context: ...EARCH = "contrastive_search"     GREEDY_SEARCH = "greedy_search"     SAMPLE = "sample"     ASSISTED_GENERATION = ...

[View in documentation](configuration_utils.py_docs.md)

### `greedy_wrong_parameter_msg`

Occurrences: 9

Context: ...e         if self.do_sample is False:             greedy_wrong_parameter_msg = (                 "`do_sample` is set to `False...

[View in documentation](configuration_utils.py_docs.md)

### `greenlist_ratio`

Occurrences: 8

Context: ...ments.      Accepts the following keys:         - greenlist_ratio (`float`):             Used for watermarking. The...

[View in documentation](configuration_utils.py_docs.md)

### `group_beam_search`

Occurrences: 1

Context: ...constrained_beam_search"     GROUP_BEAM_SEARCH = "group_beam_search"   class GenerationConfig(PushToHubMixin):     # ...

[View in documentation](configuration_utils.py_docs.md)

### `guidance_scale`

Occurrences: 4

Context: ...pts affected by greedy tokenization bias.         guidance_scale (`float`, *optional*):             The guidance s...

[View in documentation](configuration_utils.py_docs.md)

### `hashing_key`

Occurrences: 6

Context: ...green" tokens' logits. Defaults to 2.0.         - hashing_key (`int`):             Hashing key used for waterma...

[View in documentation](configuration_utils.py_docs.md)

### `heuristic_transient`

Occurrences: 1

Context: ...ls with the same assistant model.             - `"heuristic_transient"`: Same as `"heuristic"` but `num_assistant_token...

[View in documentation](configuration_utils.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors for             more deta...

[View in documentation](configuration_utils.py_docs.md)

### `huggingface.co`

Occurrences: 15

Context: ... check     the [generate-related classes](https://huggingface.co/docs/transformers/internal/generation_utils) for ...

[View in documentation](configuration_utils.py_docs.md)

### `hybrid_chunked`

Occurrences: 1

Context: ...IONS = (     "sliding_window",     "hybrid",     "hybrid_chunked",     "offloaded_hybrid",     "offloaded_hybrid_c...

[View in documentation](configuration_utils.py_docs.md)

### `ignore_metadata`

Occurrences: 7

Context: ...__(self):         return hash(self.to_json_string(ignore_metadata=True))      def __eq__(self, other):         if n...

[View in documentation](configuration_utils.py_docs.md)

### `info_message`

Occurrences: 7

Context: ...l list of issues with potential fixes             info_message = []             for attribute_name, issue_descri...

[View in documentation](configuration_utils.py_docs.md)

### `info_once`

Occurrences: 1

Context: ...ning_once(warning_message)                 logger.info_once(info_message)      def save_pretrained(         s...

[View in documentation](configuration_utils.py_docs.md)

### `instance`

Occurrences: 32

Context: ...ration mode triggered by the [`GenerationConfig`] instance.          Arg:             assistant_model (`PreT...

[View in documentation](configuration_utils.py_docs.md)

### `intermediate`

Occurrences: 1

Context: ...support early exit (i.e. models where logits from intermediate layers can be interpreted by the LM head).       ...

[View in documentation](configuration_utils.py_docs.md)

### `is_assistant`

Occurrences: 2

Context: ...ameters exclusive to assistant generation         is_assistant (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `is_dataclass`

Occurrences: 2

Context: ...mport Callable from dataclasses import dataclass, is_dataclass from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](configuration_utils.py_docs.md)

### `is_local`

Occurrences: 3

Context: ...)         config_path = str(config_path)          is_local = os.path.exists(config_path)         if os.path....

[View in documentation](configuration_utils.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ...e,     download_url,     extract_commit_hash,     is_remote_url,     is_torch_available,     logging, )   if TYPE...

[View in documentation](configuration_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...,     extract_commit_hash,     is_remote_url,     is_torch_available,     logging, )   if TYPE_CHECKING:     from ..mo...

[View in documentation](configuration_utils.py_docs.md)

### `is_unset`

Occurrences: 2

Context: ...r in generation_config.to_dict():                 is_unset = getattr(generation_config, attr) == getattr(def...

[View in documentation](configuration_utils.py_docs.md)

### `issue_description`

Occurrences: 3

Context: ...    minor_issues = {}  # format: {attribute_name: issue_description}          # 1. Validation of individual attribute...

[View in documentation](configuration_utils.py_docs.md)

### `json`

Occurrences: 15

Context: ...ation class and utilities."""  import copy import json import os from abc import ABC, abstractmethod fro...

[View in documentation](configuration_utils.py_docs.md)

### `json_file`

Occurrences: 2

Context: ...   @classmethod     def _dict_from_json_file(cls, json_file: Union[str, os.PathLike]):         with open(json...

[View in documentation](configuration_utils.py_docs.md)

### `json_file_path`

Occurrences: 6

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path: Union[str, os.PathLike], use_diff: bool = True):...

[View in documentation](configuration_utils.py_docs.md)

### `json_string`

Occurrences: 2

Context: ...         config_dict = self.to_dict()             json_string = json.dumps(config_dict, indent=2, sort_keys=Tru...

[View in documentation](configuration_utils.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...tion](https://huggingface.co/docs/transformers/en/kv_cache) for further information.         cache_config (`...

[View in documentation](configuration_utils.py_docs.md)

### `length_penalty`

Occurrences: 10

Context: ...    original input. 1.0 means no penalty.         length_penalty (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `local`

Occurrences: 3

Context: ...             # Special case when config_path is a local file             resolved_config_file = config_pa...

[View in documentation](configuration_utils.py_docs.md)

### `local_files_only`

Occurrences: 3

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: Optional[Union[str,...

[View in documentation](configuration_utils.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...LEMENTATIONS   if is_torch_available():     from .logits_process import SynthIDTextWatermarkLogitsProcessor, Water...

[View in documentation](configuration_utils.py_docs.md)

### `logits_processor`

Occurrences: 1

Context: ...onfig         generate_arguments = (             "logits_processor",             "stopping_criteria",             "p...

[View in documentation](configuration_utils.py_docs.md)

### `low_memory`

Occurrences: 2

Context: ...TODO joao, manuel: remove in v4.62.0         self.low_memory = kwargs.pop("low_memory", None)         self.pen...

[View in documentation](configuration_utils.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...rs that control the length of the output          max_length (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_utils.py_docs.md)

### `max_matching_ngram_size`

Occurrences: 3

Context: ... tokens to be output as candidate tokens.         max_matching_ngram_size (`int`, *optional*):             The maximum ngra...

[View in documentation](configuration_utils.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ... to the length of the input prompt +             `max_new_tokens`. Its effect is overridden by `max_new_tokens`, i...

[View in documentation](configuration_utils.py_docs.md)

### `max_time`

Occurrences: 3

Context: ...nical             beam search algorithm).         max_time (`float`, *optional*):             The maximum am...

[View in documentation](configuration_utils.py_docs.md)

### `metadata_field`

Occurrences: 2

Context: ...ct()          if ignore_metadata:             for metadata_field in METADATA_FIELDS:                 config_dict.p...

[View in documentation](configuration_utils.py_docs.md)

### `method`

Occurrences: 5

Context: ...m of the [`~generation.GenerationMixin.generate`] method.     """      # Non-beam methods     CONTRASTIVE_...

[View in documentation](configuration_utils.py_docs.md)

### `min_length`

Occurrences: 3

Context: ...oring the number of tokens in the prompt.         min_length (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_utils.py_docs.md)

### `min_new_tokens`

Occurrences: 5

Context: ... to the length of the input prompt +             `min_new_tokens`. Its effect is overridden by `min_new_tokens`, i...

[View in documentation](configuration_utils.py_docs.md)

### `min_p`

Occurrences: 7

Context: ...If it isn't set, the default value is 1.0         min_p (`float`, *optional*):             Minimum token ...

[View in documentation](configuration_utils.py_docs.md)

### `minor_issues`

Occurrences: 17

Context: ...d. If False, only log issues.         """         minor_issues = {}  # format: {attribute_name: issue_descriptio...

[View in documentation](configuration_utils.py_docs.md)

### `model`

Occurrences: 56

Context: ...f strings that should terminate generation if the model outputs them.          > Parameters that control ...

[View in documentation](configuration_utils.py_docs.md)

### `model_config`

Occurrences: 5

Context: ...      @classmethod     def from_model_config(cls, model_config: PreTrainedConfig) -> "GenerationConfig":        ...

[View in documentation](configuration_utils.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...r             multilingual models like [mBART](../model_doc/mbart) where the first generated token needs to b...

[View in documentation](configuration_utils.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...le,     logging, )   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel   logger = logging.get_log...

[View in documentation](configuration_utils.py_docs.md)

### `my_configuration`

Occurrences: 2

Context: ...etrained("./test/saved_model/", config_file_name="my_configuration.json")         >>> generation_config = Generation...

[View in documentation](configuration_utils.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...nerationConfig.save_pretrained`] method, e.g., `./my_model_directory/`.             config_file_name (`str` or `os.Pat...

[View in documentation](configuration_utils.py_docs.md)

### `negative_prompt_attention_mask`

Occurrences: 1

Context: ...,             "negative_prompt_ids",             "negative_prompt_attention_mask",             "use_model_defaults",         )    ...

[View in documentation](configuration_utils.py_docs.md)

### `negative_prompt_ids`

Occurrences: 1

Context: ...tant_model",             "streamer",             "negative_prompt_ids",             "negative_prompt_attention_mask",  ...

[View in documentation](configuration_utils.py_docs.md)

### `next_token_logits`

Occurrences: 1

Context: ...rt(eta_cutoff) *             exp(-entropy(softmax(next_token_logits)))`. The latter term is intuitively the expected ...

[View in documentation](configuration_utils.py_docs.md)

### `ngram_len`

Occurrences: 7

Context: ...more details on the arguments.      Args:         ngram_len (`int`):             Ngram length.         keys (...

[View in documentation](configuration_utils.py_docs.md)

### `no_cache_warning`

Occurrences: 2

Context: ...eed to overwrite several parameters).             no_cache_warning = (                 "You have set `use_cache` to ...

[View in documentation](configuration_utils.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 3

Context: ...alty` < 0.0 encourages shorter sequences.         no_repeat_ngram_size (`int`, *optional*, defaults to 0):             I...

[View in documentation](configuration_utils.py_docs.md)

### `num_assistant_tokens`

Occurrences: 9

Context: ... the model is an assistant (draft) model.         num_assistant_tokens (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_utils.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 3

Context: ...corrections, lower speed-ups are reached.         num_assistant_tokens_schedule (`str`, *optional*, defaults to `"constant"`):   ...

[View in documentation](configuration_utils.py_docs.md)

### `num_beam_groups`

Occurrences: 3

Context: ...kwargs.pop("diversity_penalty", 0.0)         self.num_beam_groups = kwargs.pop("num_beam_groups", 1)         self.c...

[View in documentation](configuration_utils.py_docs.md)

### `num_beams`

Occurrences: 16

Context: ...-to-text models:          - *greedy decoding* if `num_beams=1` and `do_sample=False`         - *multinomial s...

[View in documentation](configuration_utils.py_docs.md)

### `num_return_sequences`

Occurrences: 10

Context: ... define the output variables of generate          num_return_sequences (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_utils.py_docs.md)

### `offloaded_hybrid`

Occurrences: 1

Context: ...window",     "hybrid",     "hybrid_chunked",     "offloaded_hybrid",     "offloaded_hybrid_chunked", ) ALL_STATIC_CA...

[View in documentation](configuration_utils.py_docs.md)

### `offloaded_hybrid_chunked`

Occurrences: 1

Context: ...   "hybrid_chunked",     "offloaded_hybrid",     "offloaded_hybrid_chunked", ) ALL_STATIC_CACHE_IMPLEMENTATIONS = STATIC_CAC...

[View in documentation](configuration_utils.py_docs.md)

### `offloaded_static`

Occurrences: 2

Context: ...sion") STATIC_CACHE_IMPLEMENTATIONS = ("static", "offloaded_static") DYNAMIC_CACHE_IMPLEMENTATIONS = ("dynamic", "dy...

[View in documentation](configuration_utils.py_docs.md)

### `other_without_metadata`

Occurrences: 2

Context: ...ing(use_diff=False, ignore_metadata=True)         other_without_metadata = other.to_json_string(use_diff=False, ignore_met...

[View in documentation](configuration_utils.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ... sequences for each element in the batch.         output_attentions (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `output_config_file`

Occurrences: 3

Context: ...lf._get_files_timestamps(save_directory)          output_config_file = os.path.join(save_directory, config_file_name) ...

[View in documentation](configuration_utils.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...ned             tensors for more details.         output_hidden_states (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `output_logits`

Occurrences: 4

Context: ... under returned tensors for more details.         output_logits (`bool`, *optional*):             Whether or not ...

[View in documentation](configuration_utils.py_docs.md)

### `output_scores`

Occurrences: 4

Context: ...ned tensors for             more details.         output_scores (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `output_sequences`

Occurrences: 2

Context: ...e, "], return_tensors="pt", padding=True)     >>> output_sequences = model.generate(     ...     **tokenized_prompts...

[View in documentation](configuration_utils.py_docs.md)

### `output_text`

Occurrences: 1

Context: ..., compile_config=compile_config     ... )     >>> output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](configuration_utils.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ...kens that can be used at generation time          pad_token_id (`int`, *optional*):             The id of the *p...

[View in documentation](configuration_utils.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...utoTokenizer.from_pretrained('google/gemma-2-2b', padding_side="left")     >>> model = AutoModelForCausalLM.from...

[View in documentation](configuration_utils.py_docs.md)

### `penalty_alpha`

Occurrences: 4

Context: ...ory = kwargs.pop("low_memory", None)         self.penalty_alpha = kwargs.pop("penalty_alpha", None)         self....

[View in documentation](configuration_utils.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>              return_u...

[View in documentation](configuration_utils.py_docs.md)

### `prefill_chunk_size`

Occurrences: 2

Context: ... = kwargs.pop("cache_config", None)          self.prefill_chunk_size = kwargs.pop("prefill_chunk_size", None)         ...

[View in documentation](configuration_utils.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 1

Context: ...r",             "stopping_criteria",             "prefix_allowed_tokens_fn",             "synced_gpus",             "assista...

[View in documentation](configuration_utils.py_docs.md)

### `pretrained_model_name`

Occurrences: 7

Context: ...hod     def from_pretrained(         cls,         pretrained_model_name: Union[str, os.PathLike],         config_file_nam...

[View in documentation](configuration_utils.py_docs.md)

### `prompt_lookup_num_tokens`

Occurrences: 5

Context: ...   - *assisted decoding* if `assistant_model` or `prompt_lookup_num_tokens` is passed to `.generate()`      To learn more ab...

[View in documentation](configuration_utils.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...Optional[Union[str, os.PathLike]] = None,         push_to_hub: bool = False,         **kwargs,     ):         r...

[View in documentation](configuration_utils.py_docs.md)

### `remove_invalid_values`

Occurrences: 5

Context: ...to set multiple *end-of-sequence* tokens.         remove_invalid_values (`bool`, *optional*, defaults to `model.config.re...

[View in documentation](configuration_utils.py_docs.md)

### `renormalize_logits`

Occurrences: 3

Context: ...] for further documentation and examples.         renormalize_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `repetition_penalty`

Occurrences: 3

Context: ...e.co/papers/2210.15191) for more details.         repetition_penalty (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](configuration_utils.py_docs.md)

### `resolved_config_file`

Occurrences: 8

Context: ...case when config_path is a local file             resolved_config_file = config_path             is_local = True        ...

[View in documentation](configuration_utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 9

Context: ...ned tensors for             more details.         return_dict_in_generate (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nized_prompts = tokenizer(["Once upon a time, "], return_tensors="pt", padding=True)     >>> output_sequences = mo...

[View in documentation](configuration_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 9

Context: ...r_number>"`.                  </Tip>              return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `sampling_table_seed`

Occurrences: 6

Context: ...he tensor to keep track of seen contexts.         sampling_table_seed (`int`, *optional*, defaults to 0):             R...

[View in documentation](configuration_utils.py_docs.md)

### `sampling_table_size`

Occurrences: 9

Context: ...ndom seed to generate the sampling table.         sampling_table_size (`int`, *optional*, defaults to 65536):          ...

[View in documentation](configuration_utils.py_docs.md)

### `save_directory`

Occurrences: 12

Context: ...)      def save_pretrained(         self,         save_directory: Union[str, os.PathLike],         config_file_nam...

[View in documentation](configuration_utils.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...          logger.info_once(info_message)      def save_pretrained(         self,         save_directory: Union[str,...

[View in documentation](configuration_utils.py_docs.md)

### `saved_model`

Occurrences: 5

Context: .... config was saved using *save_pretrained('./test/saved_model/')*         >>> generation_config.save_pretrained...

[View in documentation](configuration_utils.py_docs.md)

### `seeding_scheme`

Occurrences: 10

Context: ...ults to 15485863 (the millionth prime).         - seeding_scheme (`str`):             Algorithm to use for waterma...

[View in documentation](configuration_utils.py_docs.md)

### `self_without_metadata`

Occurrences: 2

Context: ...erationConfig):             return False          self_without_metadata = self.to_json_string(use_diff=False, ignore_meta...

[View in documentation](configuration_utils.py_docs.md)

### `sequence_bias`

Occurrences: 3

Context: ...s to `-inf` so that they are not sampled.         sequence_bias (`dict[tuple[int], float]`, *optional*)):        ...

[View in documentation](configuration_utils.py_docs.md)

### `serializable_config_dict`

Occurrences: 4

Context: ...nfig_dict = GenerationConfig().to_dict()          serializable_config_dict = {}          # only serialize values that differ...

[View in documentation](configuration_utils.py_docs.md)

### `single_beam_wrong_parameter_msg`

Occurrences: 3

Context: ... mode         if self.num_beams == 1:             single_beam_wrong_parameter_msg = (                 "`num_beams` is set to 1. How...

[View in documentation](configuration_utils.py_docs.md)

### `skip_first_ngram_calls`

Occurrences: 6

Context: ...:             Size of the sampling table.         skip_first_ngram_calls (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...d_text = tokenizer.batch_decode(output_sequences, skip_special_tokens=True)     ```     """      def __init__(         ...

[View in documentation](configuration_utils.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ... DEPRECATED_STATIC_CACHE_IMPLEMENTATIONS = (     "sliding_window",     "hybrid",     "hybrid_chunked",     "offloa...

[View in documentation](configuration_utils.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...         return json.dumps(config_dict, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](configuration_utils.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...         generated. The tuple shall consist of: `(start_index, decay_factor)` where `start_index` indicates whe...

[View in documentation](configuration_utils.py_docs.md)

### `stop_strings`

Occurrences: 3

Context: ...ass after allocated time has been passed.         stop_strings (`str or list[str]`, *optional*):             A s...

[View in documentation](configuration_utils.py_docs.md)

### `stopping_criteria`

Occurrences: 1

Context: ... = (             "logits_processor",             "stopping_criteria",             "prefix_allowed_tokens_fn",        ...

[View in documentation](configuration_utils.py_docs.md)

### `suppress_tokens`

Occurrences: 3

Context: ...epresents the factor of exponential decay         suppress_tokens (`list[int]`, *optional*):             A list of ...

[View in documentation](configuration_utils.py_docs.md)

### `synced_gpus`

Occurrences: 1

Context: ...         "prefix_allowed_tokens_fn",             "synced_gpus",             "assistant_model",             "str...

[View in documentation](configuration_utils.py_docs.md)

### `target_lookbehind`

Occurrences: 4

Context: ...al_assisted_generation) for more details.         target_lookbehind(`int`, *optional*, defaults to 10):             I...

[View in documentation](configuration_utils.py_docs.md)

### `that`

Occurrences: 54

Context: ...ushToHubMixin):     # no-format     """     Class that holds a configuration for a generation task. A `g...

[View in documentation](configuration_utils.py_docs.md)

### `this`

Occurrences: 38

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](configuration_utils.py_docs.md)

### `those`

Occurrences: 2

Context: ...fig`]: The configuration object instantiated from those parameters.         """         return_unused_kwa...

[View in documentation](configuration_utils.py_docs.md)

### `to_dict`

Occurrences: 11

Context: ... instance,         """         config_dict = self.to_dict()          # get the default config dict         ...

[View in documentation](configuration_utils.py_docs.md)

### `to_diff_dict`

Occurrences: 2

Context: ...           self.dict_dtype_to_str(value)      def to_diff_dict(self) -> dict[str, Any]:         """         Remo...

[View in documentation](configuration_utils.py_docs.md)

### `to_json_file`

Occurrences: 3

Context: ...n(save_directory, config_file_name)          self.to_json_file(output_config_file, use_diff=True)         logger...

[View in documentation](configuration_utils.py_docs.md)

### `to_json_string`

Occurrences: 8

Context: ...     def __hash__(self):         return hash(self.to_json_string(ignore_metadata=True))      def __eq__(self, othe...

[View in documentation](configuration_utils.py_docs.md)

### `to_remove`

Occurrences: 6

Context: ... used to update the instance.         """         to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](configuration_utils.py_docs.md)

### `token_healing`

Occurrences: 3

Context: ...] for further documentation and examples.         token_healing (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_utils.py_docs.md)

### `tokenized_prompts`

Occurrences: 2

Context: ...)      >>> # Generation with watermarking     >>> tokenized_prompts = tokenizer(["Once upon a time, "], return_tensor...

[View in documentation](configuration_utils.py_docs.md)

### `top_h`

Occurrences: 8

Context: ...e the opposite of normal `top_p` values).         top_h (`float`, *optional*):             Entropy budget...

[View in documentation](configuration_utils.py_docs.md)

### `top_k`

Occurrences: 12

Context: ...If it isn't set, the default value is 1.0         top_k (`int`, *optional*, defaults to 50):             ...

[View in documentation](configuration_utils.py_docs.md)

### `top_p`

Occurrences: 11

Context: ...If it isn't set, the default value is 50.         top_p (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...rate-related classes](https://huggingface.co/docs/transformers/internal/generation_utils) for a full     descrip...

[View in documentation](configuration_utils.py_docs.md)

### `transformers_version`

Occurrences: 5

Context: ...onfig", "_commit_hash", "_original_object_hash", "transformers_version") STATIC_CACHE_IMPLEMENTATIONS = ("static", "offl...

[View in documentation](configuration_utils.py_docs.md)

### `typical_p`

Occurrences: 9

Context: ... Typical values are in the 0.3–0.6 range.         typical_p (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...m dataclasses import dataclass, is_dataclass from typing import TYPE_CHECKING, Any, Optional, Union  from ...

[View in documentation](configuration_utils.py_docs.md)

### `universal_assisted_generation`

Occurrences: 2

Context: ...      See this [blog](https://huggingface.co/blog/universal_assisted_generation) for more details.         target_lookbehind(`int...

[View in documentation](configuration_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 10

Context: ...ue`, then this functions returns a `Tuple(config, unused_kwargs)` where *unused_kwargs* is a                 dict...

[View in documentation](configuration_utils.py_docs.md)

### `update`

Occurrences: 7

Context: ...      part of `kwargs` which has not been used to update `config` and is otherwise ignored.             su...

[View in documentation](configuration_utils.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...     > Parameters that control the cache          use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_utils.py_docs.md)

### `use_diff`

Occurrences: 10

Context: ...      self_without_metadata = self.to_json_string(use_diff=False, ignore_metadata=True)         other_withou...

[View in documentation](configuration_utils.py_docs.md)

### `use_model_defaults`

Occurrences: 1

Context: ...   "negative_prompt_attention_mask",             "use_model_defaults",         )         for arg in generate_arguments...

[View in documentation](configuration_utils.py_docs.md)

### `user_agent`

Occurrences: 4

Context: ..._hash = kwargs.pop("_commit_hash", None)          user_agent = {"file_type": "config", "from_auto_class": from...

[View in documentation](configuration_utils.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          config_path = os.path....

[View in documentation](configuration_utils.py_docs.md)

### `valid_cache_implementations`

Occurrences: 3

Context: ...annot add it to ALL_CACHE_IMPLEMENTATIONS         valid_cache_implementations = ALL_CACHE_IMPLEMENTATIONS + ("paged",)         ...

[View in documentation](configuration_utils.py_docs.md)

### `validate`

Occurrences: 9

Context: ...alidate the values of the attributes         self.validate()      def __hash__(self):         return hash(se...

[View in documentation](configuration_utils.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...@abstractmethod     def construct_processor(self, vocab_size): ...   @dataclass class WatermarkingConfig(BaseW...

[View in documentation](configuration_utils.py_docs.md)

### `warning_message`

Occurrences: 3

Context: ...ssues = list(minor_issues.keys())                 warning_message = (                     f"The following generatio...

[View in documentation](configuration_utils.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...Y=info` for more details."                 logger.warning_once(warning_message)                 logger.info_once...

[View in documentation](configuration_utils.py_docs.md)

### `watermark_missing_arg_msg`

Occurrences: 6

Context: ... = context_width      def validate(self):         watermark_missing_arg_msg = (             "Some of the keys in `watermarkin...

[View in documentation](configuration_utils.py_docs.md)

### `watermarked_text`

Occurrences: 1

Context: ..._sample=True, max_new_tokens=10     ... )     >>> watermarked_text = tokenizer.batch_decode(output_sequences, skip_s...

[View in documentation](configuration_utils.py_docs.md)

### `watermarking_config`

Occurrences: 17

Context: ...usually at the expense of poorer quality.         watermarking_config (`BaseWatermarkingConfig` or `dict`, *optional*):...

[View in documentation](configuration_utils.py_docs.md)

### `which`

Occurrences: 17

Context: ...ied, we will use the default cache for the model (which is often [`DynamicCache`]). See             our [...

[View in documentation](configuration_utils.py_docs.md)

