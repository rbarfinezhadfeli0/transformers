# Keywords: feature_extraction_dac.py

**File**: `src/transformers/models/dac/feature_extraction_dac.py`
**Keywords extracted**: 38

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_dac.py_docs.md)

### `DacFeatureExtractor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class DacFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_dac.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Descript and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_dac.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...re extractor class for DAC"""  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](feature_extraction_dac.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_dac.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_dac.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_dac.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_dac.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...gs)         self.hop_length = hop_length      def __call__(         self,         raw_audio: Union[np.ndarra...

[View in documentation](feature_extraction_dac.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...names = ["input_values", "n_quantizers"]      def __init__(         self,         feature_size: int = 1,    ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...added_inputs["padding_mask"] = padded_inputs.pop("attention_mask")         if padding:             padded_inputs.i...

[View in documentation](feature_extraction_dac.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_dac.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_dac.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_dac.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_dac.py_docs.md)

### `feature_size`

Occurrences: 9

Context: ...ation regarding those methods.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](feature_extraction_dac.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   class DacFeatureExtractor(SequenceFea...

[View in documentation](feature_extraction_dac.py_docs.md)

### `hop_length`

Occurrences: 5

Context: ...      The value that is used for padding.         hop_length (`int`, *optional*, defaults to 512):            ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `input_values`

Occurrences: 11

Context: ...ssive windows.     """      model_input_names = ["input_values", "n_quantizers"]      def __init__(         self...

[View in documentation](feature_extraction_dac.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ...ad the inputs             padding = True          is_batched = bool(             isinstance(raw_audio, (list, ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...      truncation: Optional[bool] = False,         max_length: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_dac.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...p length between successive windows.     """      model_input_names = ["input_values", "n_quantizers"]      def __ini...

[View in documentation](feature_extraction_dac.py_docs.md)

### `n_quantizers`

Occurrences: 1

Context: ...   """      model_input_names = ["input_values", "n_quantizers"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_dac.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...he numpy array must be of shape                 `(num_samples,)` for mono audio (`feature_size = 1`), or `(2, n...

[View in documentation](feature_extraction_dac.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...AC"""  from typing import Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...       return_attention_mask=padding,             pad_to_multiple_of=self.hop_length,         )         if padding:   ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `padded_inputs`

Occurrences: 10

Context: ...udio})          # normal padding on batch         padded_inputs = self.pad(             input_values,            ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `padding_mask`

Occurrences: 1

Context: ... )         if padding:             padded_inputs["padding_mask"] = padded_inputs.pop("attention_mask")         i...

[View in documentation](feature_extraction_dac.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ... be digitalized, expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `raw_audio`

Occurrences: 17

Context: ...p_length      def __call__(         self,         raw_audio: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_dac.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ncation,             padding=padding,             return_attention_mask=padding,             pad_to_multiple_of=self.hop_...

[View in documentation](feature_extraction_dac.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        max_length: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `sampling_rate`

Occurrences: 14

Context: ...d features. Use 1 for mono, 2 for stereo.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_dac.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Feature extractor class for DAC"""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_dac.py_docs.md)

