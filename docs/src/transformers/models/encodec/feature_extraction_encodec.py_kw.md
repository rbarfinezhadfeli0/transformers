# Keywords: feature_extraction_encodec.py

**File**: `src/transformers/models/encodec/feature_extraction_encodec.py`
**Keywords extracted**: 40

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `EnCodec`

Occurrences: 2

Context: ...under the License. """Feature extractor class for EnCodec."""  from typing import Optional, Union  import n...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class EncodecFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...tractor class for EnCodec."""  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `__call__`

Occurrences: 1

Context: ....0 - self.overlap) * self.chunk_length))      def __call__(         self,         raw_audio: Union[np.ndarra...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...names = ["input_values", "padding_mask"]      def __init__(         self,         feature_size: int = 1,    ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...added_inputs["padding_mask"] = padded_inputs.pop("attention_mask")          input_values = []         for example ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `chunk_length`

Occurrences: 6

Context: ...      formulae : `int((1.0 - self.overlap) * self.chunk_length)`.     """      model_input_names = ["input_value...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `chunk_length_s`

Occurrences: 10

Context: ... that is used to fill the padding values.         chunk_length_s (`float`, *optional*):             If defined the...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `chunk_stride`

Occurrences: 7

Context: ...ap between each chunk. It is used to compute the `chunk_stride` using the following             formulae : `int(...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `feature_size`

Occurrences: 9

Context: ...k/encodec_24khz) architecture.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   class EncodecFeatureExtractor(Sequenc...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `input_values`

Occurrences: 10

Context: ...hunk_length)`.     """      model_input_names = ["input_values", "padding_mask"]      def __init__(         self...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ...ad the inputs             padding = True          is_batched = bool(             isinstance(raw_audio, (list, ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `max_length`

Occurrences: 16

Context: ...      truncation: Optional[bool] = False,         max_length: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...self.overlap) * self.chunk_length)`.     """      model_input_names = ["input_values", "padding_mask"]      def __ini...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `nb_step`

Occurrences: 4

Context: ....shape[0] for array in raw_audio)                 nb_step = int(np.floor(max_length / self.chunk_stride))  ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...he numpy array must be of shape                 `(num_samples,)` for mono audio (`feature_size = 1`), or `(2, n...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...c."""  from typing import Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `padded_inputs`

Occurrences: 11

Context: ...ample has {example.shape[-1]} channels")          padded_inputs = None         input_values = BatchFeature({"inpu...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...   """      model_input_names = ["input_values", "padding_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `raw_audio`

Occurrences: 19

Context: ...length))      def __call__(         self,         raw_audio: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...                 padding=padding,                 return_attention_mask=padding,             )             if padding:   ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        max_length: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `sampling_rate`

Occurrences: 15

Context: ...d features. Use 1 for mono, 2 for stereo.         sampling_rate (`int`, *optional*, defaults to 24000):          ...

[View in documentation](feature_extraction_encodec.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Feature extractor class for EnCodec."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_encodec.py_docs.md)

