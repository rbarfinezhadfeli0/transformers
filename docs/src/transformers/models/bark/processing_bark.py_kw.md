# Keywords: processing_bark.py

**File**: `src/transformers/models/bark/processing_bark.py`
**Keywords extracted**: 78

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: .....utils.hub import cached_file from ..auto import AutoTokenizer   logger = logging.get_logger(__name__)   class B...

[View in documentation](processing_bark.py_docs.md)

### `BarkProcessor`

Occurrences: 5

Context: ...r   logger = logging.get_logger(__name__)   class BarkProcessor(ProcessorMixin):     r"""     Constructs a Bark p...

[View in documentation](processing_bark.py_docs.md)

### `BatchEncoding`

Occurrences: 4

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding from ...utils import logging from ...utils.hub im...

[View in documentation](processing_bark.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_bark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2023 The Suno AI Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_bark.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...Tensor` objects.                 - `'np'`: Return NumPy `np.ndarray` objects.          Returns:          ...

[View in documentation](processing_bark.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...ark """  import json import os from typing import Optional  import numpy as np  from ...feature_extraction_u...

[View in documentation](processing_bark.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...      pretrained_model_name_or_path (`str` or `os.PathLike`):                 This can be either:           ...

[View in documentation](processing_bark.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...single processor.      Args:         tokenizer ([`PreTrainedTokenizer`]):             An instance of [`PreTrainedTokeni...

[View in documentation](processing_bark.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_bark.py_docs.md)

### `PushToHubMixin`

Occurrences: 1

Context: ...l key word arguments passed along to the [`~utils.PushToHubMixin.push_to_hub`] method.         """         if self...

[View in documentation](processing_bark.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](processing_bark.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ..."`.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_bark.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...e_preset[key], np.ndarray):                 raise TypeError(f"{key} voice preset must be a {str(self.preset_s...

[View in documentation](processing_bark.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... not in voice_preset_paths:                 raise ValueError(                     f"Voice preset unrecognized,...

[View in documentation](processing_bark.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...el self.speaker_embeddings[voice_preset]      def __call__(         self,         text=None,         voice_p...

[View in documentation](processing_bark.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pt": 2,  # 2D array of shape (8,X)     }      def __init__(self, tokenizer, speaker_embeddings=None):       ...

[View in documentation](processing_bark.py_docs.md)

### `_load_voice_preset`

Occurrences: 5

Context: ...oice_presets:                 voice_preset = self._load_voice_preset(prompt_key)                  tmp_dict = {}       ...

[View in documentation](processing_bark.py_docs.md)

### `_validate_voice_preset_dict`

Occurrences: 3

Context: ...(path)          return voice_preset_dict      def _validate_voice_preset_dict(self, voice_preset: Optional[dict] = None):      ...

[View in documentation](processing_bark.py_docs.md)

### `_verify_speaker_embeddings`

Occurrences: 1

Context: ...o_or_path")         return voice_presets      def _verify_speaker_embeddings(self, remove_unavailable: bool = True):         #...

[View in documentation](processing_bark.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...urn_tensors="pt",         max_length=256,         add_special_tokens=False,         return_attention_mask=True,       ...

[View in documentation](processing_bark.py_docs.md)

### `allow_pickle`

Occurrences: 1

Context: ...       voice_preset[key],                         allow_pickle=False,                     )                     ...

[View in documentation](processing_bark.py_docs.md)

### `available_voice_presets`

Occurrences: 3

Context: ...ave_directory              for prompt_key in self.available_voice_presets:                 voice_preset = self._load_voice_...

[View in documentation](processing_bark.py_docs.md)

### `cache_dir`

Occurrences: 4

Context: ...er=kwargs.pop("subfolder", None),                 cache_dir=kwargs.pop("cache_dir", None),                 fo...

[View in documentation](processing_bark.py_docs.md)

### `cached_file`

Occurrences: 4

Context: ... ...utils import logging from ...utils.hub import cached_file from ..auto import AutoTokenizer   logger = loggi...

[View in documentation](processing_bark.py_docs.md)

### `coarse_prompt`

Occurrences: 5

Context: ... The second level contains `"semantic_prompt"`, `"coarse_prompt"` and `"fine_prompt"`             embeddings. The...

[View in documentation](processing_bark.py_docs.md)

### `embeddings_dict`

Occurrences: 5

Context: ...ngs_directory, "v2"), exist_ok=True)              embeddings_dict = {}              embeddings_dict["repo_or_path"]...

[View in documentation](processing_bark.py_docs.md)

### `encoded_text`

Occurrences: 3

Context: ...oice_preset, tensor_type=return_tensors)          encoded_text = self.tokenizer(             text,             r...

[View in documentation](processing_bark.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...e_directory, speaker_embeddings_directory, "v2"), exist_ok=True)              embeddings_dict = {}          ...

[View in documentation](processing_bark.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ping import Optional  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_bark.py_docs.md)

### `fine_prompt`

Occurrences: 5

Context: ...ains `"semantic_prompt"`, `"coarse_prompt"` and `"fine_prompt"`             embeddings. The values correspond t...

[View in documentation](processing_bark.py_docs.md)

### `force_download`

Occurrences: 4

Context: ...ir=kwargs.pop("cache_dir", None),                 force_download=kwargs.pop("force_download", False),             ...

[View in documentation](processing_bark.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...gs = speaker_embeddings      @classmethod     def from_pretrained(         cls, pretrained_processor_name_or_path, ...

[View in documentation](processing_bark.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...om ..auto import AutoTokenizer   logger = logging.get_logger(__name__)   class BarkProcessor(ProcessorMixin): ...

[View in documentation](processing_bark.py_docs.md)

### `history_prompt`

Occurrences: 2

Context: ...is provided, the returned object will include a `"history_prompt"` key             containing a [`BatchFeature`], ...

[View in documentation](processing_bark.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_bark.py_docs.md)

### `json`

Occurrences: 10

Context: ...License. """ Processor class for Bark """  import json import os from typing import Optional  import num...

[View in documentation](processing_bark.py_docs.md)

### `local_files_only`

Occurrences: 4

Context: ...xies=kwargs.pop("proxies", None),                 local_files_only=kwargs.pop("local_files_only", False),           ...

[View in documentation](processing_bark.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ls_base import BatchEncoding from ...utils import logging from ...utils.hub import cached_file from ..auto ...

[View in documentation](processing_bark.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...preset=None,         return_tensors="pt",         max_length=256,         add_special_tokens=False,         re...

[View in documentation](processing_bark.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...e_pretrained`]                   method, e.g., `./my_model_directory/`.             speaker_embeddings_dict_path (`str...

[View in documentation](processing_bark.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...son import os from typing import Optional  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_bark.py_docs.md)

### `preset_shape`

Occurrences: 4

Context: ...    a list of `voice_preset_names`.      """      preset_shape = {         "semantic_prompt": 1,  # 1D array of ...

[View in documentation](processing_bark.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 3

Context: ...th a pretrained model.          Args:             pretrained_model_name_or_path (`str` or `os.PathLike`):                 This ca...

[View in documentation](processing_bark.py_docs.md)

### `pretrained_processor_name_or_path`

Occurrences: 5

Context: ...classmethod     def from_pretrained(         cls, pretrained_processor_name_or_path, speaker_embeddings_dict_path="speaker_embeddings...

[View in documentation](processing_bark.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_bark.py_docs.md)

### `prompt_key`

Occurrences: 6

Context: ..."repo_or_path"] = save_directory              for prompt_key in self.available_voice_presets:                 ...

[View in documentation](processing_bark.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...mbeddings_directory="speaker_embeddings",         push_to_hub: bool = False,         **kwargs,     ):         "...

[View in documentation](processing_bark.py_docs.md)

### `remove_unavailable`

Occurrences: 2

Context: ...presets      def _verify_speaker_embeddings(self, remove_unavailable: bool = True):         # check which actually dow...

[View in documentation](processing_bark.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](processing_bark.py_docs.md)

### `repo_or_path`

Occurrences: 8

Context: ...f speaker_embeddings is not None:             if "repo_or_path" in speaker_embeddings:                 speaker_e...

[View in documentation](processing_bark.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...th=256,         add_special_tokens=False,         return_attention_mask=True,         return_token_type_ids=False,       ...

[View in documentation](processing_bark.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...    text=None,         voice_preset=None,         return_tensors="pt",         max_length=256,         add_special...

[View in documentation](processing_bark.py_docs.md)

### `return_token_type_ids`

Occurrences: 3

Context: ...alse,         return_attention_mask=True,         return_token_type_ids=False,         **kwargs,     ) -> BatchEncoding: ...

[View in documentation](processing_bark.py_docs.md)

### `save_directory`

Occurrences: 7

Context: ...)      def save_pretrained(         self,         save_directory,         speaker_embeddings_dict_path="speaker_em...

[View in documentation](processing_bark.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ning a processor saved using the [`~BarkProcessor.save_pretrained`]                   method, e.g., `./my_model_dir...

[View in documentation](processing_bark.py_docs.md)

### `semantic_prompt`

Occurrences: 5

Context: ...   `"en_speaker_4"`). The second level contains `"semantic_prompt"`, `"coarse_prompt"` and `"fine_prompt"`         ...

[View in documentation](processing_bark.py_docs.md)

### `speaker_embeddings`

Occurrences: 30

Context: ...  An instance of [`PreTrainedTokenizer`].         speaker_embeddings (`dict[dict[str]]`, *optional*):             Opti...

[View in documentation](processing_bark.py_docs.md)

### `speaker_embeddings_dict_path`

Occurrences: 9

Context: ...(         cls, pretrained_processor_name_or_path, speaker_embeddings_dict_path="speaker_embeddings_path.json", **kwargs     ):  ...

[View in documentation](processing_bark.py_docs.md)

### `speaker_embeddings_directory`

Occurrences: 6

Context: ...dict_path="speaker_embeddings_path.json",         speaker_embeddings_directory="speaker_embeddings",         push_to_hub: bool =...

[View in documentation](processing_bark.py_docs.md)

### `speaker_embeddings_json`

Occurrences: 2

Context: ...            with open(speaker_embeddings_path) as speaker_embeddings_json:                     speaker_embeddings = json.lo...

[View in documentation](processing_bark.py_docs.md)

### `speaker_embeddings_path`

Occurrences: 7

Context: ...essor_name_or_path, speaker_embeddings_dict_path="speaker_embeddings_path.json", **kwargs     ):         r"""         Insta...

[View in documentation](processing_bark.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...   voice_preset = BatchFeature(data=voice_preset, tensor_type=return_tensors)          encoded_text = self.toke...

[View in documentation](processing_bark.py_docs.md)

### `tmp_dict`

Occurrences: 3

Context: ...f._load_voice_preset(prompt_key)                  tmp_dict = {}                 for key in self.speaker_embe...

[View in documentation](processing_bark.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncoding from ...utils import logging...

[View in documentation](processing_bark.py_docs.md)

### `typing`

Occurrences: 1

Context: ...or class for Bark """  import json import os from typing import Optional  import numpy as np  from ...feat...

[View in documentation](processing_bark.py_docs.md)

### `unavailable_keys`

Occurrences: 6

Context: ...ually downloaded properly / are available         unavailable_keys = []         if self.speaker_embeddings is not No...

[View in documentation](processing_bark.py_docs.md)

### `voice_preset`

Occurrences: 37

Context: ... in self.available_voice_presets:                 voice_preset = self._load_voice_preset(prompt_key)            ...

[View in documentation](processing_bark.py_docs.md)

### `voice_preset_dict`

Occurrences: 5

Context: ... = self.speaker_embeddings[voice_preset]          voice_preset_dict = {}         token = kwargs.get("token")         ...

[View in documentation](processing_bark.py_docs.md)

### `voice_preset_names`

Occurrences: 1

Context: ...04b50b3ceb756fd05f68c) for             a list of `voice_preset_names`.      """      preset_shape = {         "semanti...

[View in documentation](processing_bark.py_docs.md)

### `voice_preset_paths`

Occurrences: 4

Context: ..._preset: Optional[str] = None, **kwargs):         voice_preset_paths = self.speaker_embeddings[voice_preset]          ...

[View in documentation](processing_bark.py_docs.md)

### `voice_presets`

Occurrences: 4

Context: ...mbeddings is None:             return []          voice_presets = list(self.speaker_embeddings.keys())         if...

[View in documentation](processing_bark.py_docs.md)

