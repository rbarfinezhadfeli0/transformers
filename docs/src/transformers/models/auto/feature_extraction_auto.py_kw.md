# Keywords: feature_extraction_auto.py

**File**: `src/transformers/models/auto/feature_extraction_auto.py`
**Keywords extracted**: 100

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...rn getattr(module, class_name)             except AttributeError:                 continue      for extractor in F...

[View in documentation](feature_extraction_auto.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ation_auto import (     CONFIG_MAPPING_NAMES,     AutoConfig,     model_type_to_module_name,     replace_list_...

[View in documentation](feature_extraction_auto.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 15

Context: ...rmissions and # limitations under the License. """AutoFeatureExtractor class."""  import importlib import os from collec...

[View in documentation](feature_extraction_auto.py_docs.md)

### `CONFIG_NAME`

Occurrences: 3

Context: ...mport FeatureExtractionMixin from ...utils import CONFIG_NAME, FEATURE_EXTRACTOR_NAME, PROCESSOR_NAME, cached_f...

[View in documentation](feature_extraction_auto.py_docs.md)

### `ClapFeatureExtractor`

Occurrences: 1

Context: ...ormer", "ASTFeatureExtractor"),         ("clap", "ClapFeatureExtractor"),         ("clvp", "ClvpFeatureExtractor"),     ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `ClvpFeatureExtractor`

Occurrences: 1

Context: ...clap", "ClapFeatureExtractor"),         ("clvp", "ClvpFeatureExtractor"),         ("csm", "EncodecFeatureExtractor"),   ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `DacFeatureExtractor`

Occurrences: 2

Context: ...sm", "EncodecFeatureExtractor"),         ("dac", "DacFeatureExtractor"),         ("data2vec-audio", "Wav2Vec2FeatureExt...

[View in documentation](feature_extraction_auto.py_docs.md)

### `DiaFeatureExtractor`

Occurrences: 1

Context: ...o", "Wav2Vec2FeatureExtractor"),         ("dia", "DiaFeatureExtractor"),         ("encodec", "EncodecFeatureExtractor")...

[View in documentation](feature_extraction_auto.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 5

Context: ..."clvp", "ClvpFeatureExtractor"),         ("csm", "EncodecFeatureExtractor"),         ("dac", "DacFeatureExtractor"),       ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 4

Context: ...mote_code from ...feature_extraction_utils import FeatureExtractionMixin from ...utils import CONFIG_NAME, FEATURE_EXTRACT...

[View in documentation](feature_extraction_auto.py_docs.md)

### `FeatureExtractorMixin`

Occurrences: 1

Context: ... register.             feature_extractor_class ([`FeatureExtractorMixin`]): The feature extractor to register.         ""...

[View in documentation](feature_extraction_auto.py_docs.md)

### `GraniteSpeechFeatureExtractor`

Occurrences: 1

Context: ...ioFeatureExtractor"),         ("granite_speech", "GraniteSpeechFeatureExtractor"),         ("hubert", "Wav2Vec2FeatureExtractor")...

[View in documentation](feature_extraction_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_auto.py_docs.md)

### `KyutaiSpeechToTextFeatureExtractor`

Occurrences: 1

Context: ...reExtractor"),         ("kyutai_speech_to_text", "KyutaiSpeechToTextFeatureExtractor"),         ("markuplm", "MarkupLMFeatureExtractor...

[View in documentation](feature_extraction_auto.py_docs.md)

### `MusicgenMelodyFeatureExtractor`

Occurrences: 1

Context: ...cFeatureExtractor"),         ("musicgen_melody", "MusicgenMelodyFeatureExtractor"),         ("parakeet_ctc", "ParakeetFeatureExtra...

[View in documentation](feature_extraction_auto.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...collections import OrderedDict from typing import Optional, Union  # Build the list of all feature extractor...

[View in documentation](feature_extraction_auto.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...mport importlib import os from collections import OrderedDict from typing import Optional, Union  # Build the l...

[View in documentation](feature_extraction_auto.py_docs.md)

### `ParakeetFeatureExtractor`

Occurrences: 2

Context: ...lodyFeatureExtractor"),         ("parakeet_ctc", "ParakeetFeatureExtractor"),         ("parakeet_encoder", "ParakeetFeatureE...

[View in documentation](feature_extraction_auto.py_docs.md)

### `PathLike`

Occurrences: 6

Context: ...     pretrained_model_name_or_path: Union[str, os.PathLike],     cache_dir: Optional[Union[str, os.PathLike]...

[View in documentation](feature_extraction_auto.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ...ure extractors from ...configuration_utils import PreTrainedConfig from ...dynamic_module_utils import get_class_fro...

[View in documentation](feature_extraction_auto.py_docs.md)

### `UnivNetFeatureExtractor`

Occurrences: 1

Context: ..."Wav2Vec2FeatureExtractor"),         ("univnet", "UnivNetFeatureExtractor"),         ("voxtral", "WhisperFeatureExtractor")...

[View in documentation](feature_extraction_auto.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s.from_dict(config_dict, **kwargs)          raise ValueError(             f"Unrecognized feature extractor in ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 5

Context: ...ianoFeatureExtractor"),         ("qwen2_5_omni", "WhisperFeatureExtractor"),         ("qwen2_audio", "WhisperFeatureExtract...

[View in documentation](feature_extraction_auto.py_docs.md)

### `_LazyAutoMapping`

Occurrences: 2

Context: ...ng, safe_load_json_file from .auto_factory import _LazyAutoMapping from .configuration_auto import (     CONFIG_MAPP...

[View in documentation](feature_extraction_auto.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...This class cannot be instantiated directly using `__init__()` (throws an error).     """      def __init__(s...

[View in documentation](feature_extraction_auto.py_docs.md)

### `auto_factory`

Occurrences: 1

Context: ..., cached_file, logging, safe_load_json_file from .auto_factory import _LazyAutoMapping from .configuration_auto ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `auto_map`

Occurrences: 5

Context: ...    if "AutoFeatureExtractor" in config_dict.get("auto_map", {}):             feature_extractor_auto_map = c...

[View in documentation](feature_extraction_auto.py_docs.md)

### `cache_dir`

Occurrences: 7

Context: ..._model_name_or_path: Union[str, os.PathLike],     cache_dir: Optional[Union[str, os.PathLike]] = None,     fo...

[View in documentation](feature_extraction_auto.py_docs.md)

### `cached_file`

Occurrences: 3

Context: ...FIG_NAME, FEATURE_EXTRACTOR_NAME, PROCESSOR_NAME, cached_file, logging, safe_load_json_file from .auto_factory ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `cannot`

Occurrences: 1

Context: ...r.from_pretrained`] class method.      This class cannot be instantiated directly using `__init__()` (thro...

[View in documentation](feature_extraction_auto.py_docs.md)

### `class_name`

Occurrences: 6

Context: ...NG_NAMES)   def feature_extractor_class_from_name(class_name: str):     for module_name, extractors in FEATURE...

[View in documentation](feature_extraction_auto.py_docs.md)

### `code_revision`

Occurrences: 1

Context: ...*kwargs             )             _ = kwargs.pop("code_revision", None)             feature_extractor_class.regis...

[View in documentation](feature_extraction_auto.py_docs.md)

### `collections`

Occurrences: 1

Context: ...ractor class."""  import importlib import os from collections import OrderedDict from typing import Optional, U...

[View in documentation](feature_extraction_auto.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)}"         )      @staticmethod     def register(config_class, feature_extractor_class, exist_ok=False):       ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `config_dict`

Occurrences: 7

Context: ...one)         kwargs["_from_auto"] = True          config_dict, _ = FeatureExtractionMixin.get_feature_extractor...

[View in documentation](feature_extraction_auto.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ... from .auto_factory import _LazyAutoMapping from .configuration_auto import (     CONFIG_MAPPING_NAMES,     AutoConfig...

[View in documentation](feature_extraction_auto.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... Build the list of all feature extractors from ...configuration_utils import PreTrainedConfig from ...dynamic_module_ut...

[View in documentation](feature_extraction_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...dynamic_module_utils import get_class_from_dynamic_module, resolve_tru...

[View in documentation](feature_extraction_auto.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...f register(config_class, feature_extractor_class, exist_ok=False):         """         Register a new featur...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extraction_utils`

Occurrences: 2

Context: ...dynamic_module, resolve_trust_remote_code from ...feature_extraction_utils import FeatureExtractionMixin from ...utils impor...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor`

Occurrences: 10

Context: ...rom transformers import AutoFeatureExtractor      feature_extractor = AutoFeatureExtractor.from_pretrained("facebook/...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor_auto_map`

Occurrences: 8

Context: ..._dict.get("feature_extractor_type", None)         feature_extractor_auto_map = None         if "AutoFeatureExtractor" in confi...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor_class`

Occurrences: 17

Context: ...(pretrained_model_name_or_path, **kwargs)         feature_extractor_class = config_dict.get("feature_extractor_type", None)...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor_class_from_name`

Occurrences: 2

Context: ...ING_NAMES, FEATURE_EXTRACTOR_MAPPING_NAMES)   def feature_extractor_class_from_name(class_name: str):     for module_name, extractors...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor_config`

Occurrences: 3

Context: ... configuration from huggingface.co and cache.     feature_extractor_config = get_feature_extractor_config("facebook/wav2vec2...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor_dict`

Occurrences: 5

Context: ...d recently as nested or if it is legacy style     feature_extractor_dict = {}     if resolved_processor_file is not None: ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `feature_extractor_type`

Occurrences: 4

Context: ...       feature_extractor_class = config_dict.get("feature_extractor_type", None)         feature_extractor_auto_map = None...

[View in documentation](feature_extraction_auto.py_docs.md)

### `force_download`

Occurrences: 7

Context: ...ir: Optional[Union[str, os.PathLike]] = None,     force_download: bool = False,     proxies: Optional[dict[str, st...

[View in documentation](feature_extraction_auto.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...lass()             return feature_extractor_class.from_dict(config_dict, **kwargs)         elif feature_extra...

[View in documentation](feature_extraction_auto.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...tor      feature_extractor = AutoFeatureExtractor.from_pretrained("facebook/wav2vec2-base-960h")     feature_extrac...

[View in documentation](feature_extraction_auto.py_docs.md)

### `get_class_from_dynamic_module`

Occurrences: 2

Context: ...TrainedConfig from ...dynamic_module_utils import get_class_from_dynamic_module, resolve_trust_remote_code from ...feature_extrac...

[View in documentation](feature_extraction_auto.py_docs.md)

### `get_feature_extractor_config`

Occurrences: 4

Context: ...r(main_module, class_name)      return None   def get_feature_extractor_config(     pretrained_model_name_or_path: Union[str, os...

[View in documentation](feature_extraction_auto.py_docs.md)

### `get_feature_extractor_dict`

Occurrences: 1

Context: ...          config_dict, _ = FeatureExtractionMixin.get_feature_extractor_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e_list_option_in_docstrings, )   logger = logging.get_logger(__name__)  FEATURE_EXTRACTOR_MAPPING_NAMES = Orde...

[View in documentation](feature_extraction_auto.py_docs.md)

### `granite_speech`

Occurrences: 1

Context: ...ma3n", "Gemma3nAudioFeatureExtractor"),         ("granite_speech", "GraniteSpeechFeatureExtractor"),         ("hub...

[View in documentation](feature_extraction_auto.py_docs.md)

### `has_local_code`

Occurrences: 2

Context: ... = feature_extractor_auto_map is not None         has_local_code = feature_extractor_class is not None or type(con...

[View in documentation](feature_extraction_auto.py_docs.md)

### `has_remote_code`

Occurrences: 4

Context: ...class_from_name(feature_extractor_class)          has_remote_code = feature_extractor_auto_map is not None         ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `huggingface.co`

Occurrences: 6

Context: ...ation hosted inside a model repo on               huggingface.co.             - a path to a *directory* containing...

[View in documentation](feature_extraction_auto.py_docs.md)

### `import_module`

Occurrences: 2

Context: ...name(module_name)              module = importlib.import_module(f".{module_name}", "transformers.models")        ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `importlib`

Occurrences: 3

Context: ...icense. """AutoFeatureExtractor class."""  import importlib import os from collections import OrderedDict fro...

[View in documentation](feature_extraction_auto.py_docs.md)

### `kyutai_speech_to_text`

Occurrences: 1

Context: ...("hubert", "Wav2Vec2FeatureExtractor"),         ("kyutai_speech_to_text", "KyutaiSpeechToTextFeatureExtractor"),         ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `local`

Occurrences: 2

Context: ... to load the feature extractor configuration from local files.      <Tip>      Passing `token=True` is re...

[View in documentation](feature_extraction_auto.py_docs.md)

### `local_files_only`

Occurrences: 6

Context: ...] = None,     revision: Optional[str] = None,     local_files_only: bool = False,     **kwargs, ):     """     Loads...

[View in documentation](feature_extraction_auto.py_docs.md)

### `main_module`

Occurrences: 3

Context: ...er dummy to get an appropriate error message.     main_module = importlib.import_module("transformers")     if ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `method`

Occurrences: 4

Context: ...      [`~FeatureExtractionMixin.save_pretrained`] method, e.g., `./my_model_directory/`.          cache_di...

[View in documentation](feature_extraction_auto.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...or class to instantiate is selected based on the `model_type` property of the config object         (either pa...

[View in documentation](feature_extraction_auto.py_docs.md)

### `model_type_to_module_name`

Occurrences: 2

Context: ...t (     CONFIG_MAPPING_NAMES,     AutoConfig,     model_type_to_module_name,     replace_list_option_in_docstrings, )   logge...

[View in documentation](feature_extraction_auto.py_docs.md)

### `module_name`

Occurrences: 4

Context: ...tractor_class_from_name(class_name: str):     for module_name, extractors in FEATURE_EXTRACTOR_MAPPING_NAMES.it...

[View in documentation](feature_extraction_auto.py_docs.md)

### `musicgen_melody`

Occurrences: 1

Context: ..."musicgen", "EncodecFeatureExtractor"),         ("musicgen_melody", "MusicgenMelodyFeatureExtractor"),         ("pa...

[View in documentation](feature_extraction_auto.py_docs.md)

### `my_model_directory`

Occurrences: 3

Context: ...xtractionMixin.save_pretrained`] method, e.g., `./my_model_directory/`.          cache_dir (`str` or `os.PathLike`, *o...

[View in documentation](feature_extraction_auto.py_docs.md)

### `parakeet_ctc`

Occurrences: 1

Context: ...dy", "MusicgenMelodyFeatureExtractor"),         ("parakeet_ctc", "ParakeetFeatureExtractor"),         ("parakeet...

[View in documentation](feature_extraction_auto.py_docs.md)

### `parakeet_encoder`

Occurrences: 1

Context: ...keet_ctc", "ParakeetFeatureExtractor"),         ("parakeet_encoder", "ParakeetFeatureExtractor"),         ("phi4_mul...

[View in documentation](feature_extraction_auto.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ...e*, e.g.,                   `./my_model_directory/preprocessor_config.json`.             cache_dir (`str` or `os.PathLi...

[View in documentation](feature_extraction_auto.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 14

Context: ...turn None   def get_feature_extractor_config(     pretrained_model_name_or_path: Union[str, os.PathLike],     cache_dir: Optional...

[View in documentation](feature_extraction_auto.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...ng both configs because almost all models have a `processor_config.json` but     # not all of these are nested. We n...

[View in documentation](feature_extraction_auto.py_docs.md)

### `processor_dict`

Occurrences: 3

Context: ...  if resolved_processor_file is not None:         processor_dict = safe_load_json_file(resolved_processor_file)   ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `register`

Occurrences: 4

Context: ...ING_NAMES)}"         )      @staticmethod     def register(config_class, feature_extractor_class, exist_ok=F...

[View in documentation](feature_extraction_auto.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...ision", None)             feature_extractor_class.register_for_auto_class()             return feature_extractor_class.from...

[View in documentation](feature_extraction_auto.py_docs.md)

### `replace_list_option_in_docstrings`

Occurrences: 2

Context: ...   AutoConfig,     model_type_to_module_name,     replace_list_option_in_docstrings, )   logger = logging.get_logger(__name__)  FEATU...

[View in documentation](feature_extraction_auto.py_docs.md)

### `resolve_trust_remote_code`

Occurrences: 2

Context: ...odule_utils import get_class_from_dynamic_module, resolve_trust_remote_code from ...feature_extraction_utils import FeatureEx...

[View in documentation](feature_extraction_auto.py_docs.md)

### `resolved_feature_extractor_file`

Occurrences: 4

Context: ...e_exceptions_for_missing_entries=False,     )     resolved_feature_extractor_file = cached_file(         pretrained_model_name_or_p...

[View in documentation](feature_extraction_auto.py_docs.md)

### `resolved_processor_file`

Occurrences: 4

Context: ...nested processor config, if available in repo     resolved_processor_file = cached_file(         pretrained_model_name_or_p...

[View in documentation](feature_extraction_auto.py_docs.md)

### `return_unused_kwargs`

Occurrences: 2

Context: ...           identifier allowed by git.             return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `safe_load_json_file`

Occurrences: 3

Context: ...ACTOR_NAME, PROCESSOR_NAME, cached_file, logging, safe_load_json_file from .auto_factory import _LazyAutoMapping from ....

[View in documentation](feature_extraction_auto.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...using the               [`~FeatureExtractionMixin.save_pretrained`] method, e.g., `./my_model_directory/`.         ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `saved_model`

Occurrences: 2

Context: ...xtractor was saved using *save_pretrained('./test/saved_model/')*)         >>> # feature_extractor = AutoFeatur...

[View in documentation](feature_extraction_auto.py_docs.md)

### `speech_to_text`

Occurrences: 1

Context: ... ("sew-d", "Wav2Vec2FeatureExtractor"),         ("speech_to_text", "Speech2TextFeatureExtractor"),         ("speec...

[View in documentation](feature_extraction_auto.py_docs.md)

### `that`

Occurrences: 2

Context: ...lass, but maybe it's because a dep is missing. In that case, the class will be in the main     # init an...

[View in documentation](feature_extraction_auto.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ule = importlib.import_module(f".{module_name}", "transformers.models")             try:                 return ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 8

Context: ..._extractor` and is otherwise ignored.             trust_remote_code (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport os from collections import OrderedDict from typing import Optional, Union  # Build the list of all f...

[View in documentation](feature_extraction_auto.py_docs.md)

### `unused_kwargs`

Occurrences: 2

Context: ...    functions returns a `Tuple(feature_extractor, unused_kwargs)` where *unused_kwargs* is a dictionary          ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `upstream_repo`

Occurrences: 3

Context: ...-" in feature_extractor_auto_map:                 upstream_repo = feature_extractor_auto_map.split("--")[0]      ...

[View in documentation](feature_extraction_auto.py_docs.md)

### `will`

Occurrences: 8

Context: ...because a dep is missing. In that case, the class will be in the main     # init and we return the prope...

[View in documentation](feature_extraction_auto.py_docs.md)

