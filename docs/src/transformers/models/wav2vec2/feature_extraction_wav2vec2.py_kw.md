# Keywords: feature_extraction_wav2vec2.py

**File**: `src/transformers/models/wav2vec2/feature_extraction_wav2vec2.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ractor class for Wav2Vec2 """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `PaddingStrategy`

Occurrences: 4

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `Wav2Vec2FeatureExtractor`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class Wav2Vec2FeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...       Whether or not [`~Wav2Vec2FeatureExtractor.__call__`] should return `attention_mask`.              <T...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mes = ["input_values", "attention_mask"]      def __init__(         self,         feature_size=1,         sa...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...av2Vec2FeatureExtractor.__call__`] should return `attention_mask`.              <Tip>              Wav2Vec2 models...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ... that is used to fill the padding values.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...# convert into correct format for padding         encoded_inputs = BatchFeature({"input_values": raw_speech})     ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...            Wav2Vec2 models that have set `config.feat_extract_norm == "group"`, such as             [wav2vec2-base](...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...ation regarding those methods.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   class Wav2Vec2FeatureExtractor(Sequen...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `input_values`

Occurrences: 23

Context: ...g             `attention_mask`. For such models, `input_values` should simply be padded with 0 and no `attention...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...nion[bool, str, PaddingStrategy] = False,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...or batched inference.              </Tip>"""      model_input_names = ["input_values", "attention_mask"]      def __i...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `normed_input_values`

Occurrences: 4

Context: ... = np.array(attention_mask, np.int32)             normed_input_values = []              for vector, length in zip(input...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `normed_slice`

Occurrences: 4

Context: ..._values, attention_mask.sum(-1)):                 normed_slice = (vector - vector[:length].mean()) / np.sqrt(vec...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...2 """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...= None,         truncation: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_attention_m...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `padded_inputs`

Occurrences: 12

Context: ...tchFeature({"input_values": raw_speech})          padded_inputs = self.pad(             encoded_inputs,          ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `padding_value`

Occurrences: 9

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `raw_speech`

Occurrences: 12

Context: ...t_values      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...tps://huggingface.co/models?search=lv60).         return_attention_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rn_attention_mask: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `sampling_rate`

Occurrences: 14

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."" Feature extractor class for Wav2Vec2 """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

### `zero_mean_unit_var_norm`

Occurrences: 2

Context: ...rmalize = do_normalize      @staticmethod     def zero_mean_unit_var_norm(         input_values: list[np.ndarray], attentio...

[View in documentation](feature_extraction_wav2vec2.py_docs.md)

