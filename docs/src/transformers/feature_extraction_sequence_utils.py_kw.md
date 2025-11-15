# Keywords: feature_extraction_sequence_utils.py

**File**: `src/transformers/feature_extraction_sequence_utils.py`
**Keywords extracted**: 50

---

## Keyword Index

### `BatchFeature`

Occurrences: 19

Context: ...umpy as np  from .feature_extraction_utils import BatchFeature, FeatureExtractionMixin from .utils import Paddin...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 2

Context: ...om .feature_extraction_utils import BatchFeature, FeatureExtractionMixin from .utils import PaddingStrategy, TensorType, i...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `Optional`

Occurrences: 11

Context: ... to preprocess sequences. """  from typing import Optional, Union  import numpy as np  from .feature_extract...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `PaddingStrategy`

Occurrences: 24

Context: ...eature, FeatureExtractionMixin from .utils import PaddingStrategy, TensorType, is_torch_tensor, logging, to_numpy  ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `PyTorch`

Occurrences: 8

Context: ...eatures` passed are dictionary of numpy arrays or PyTorch tensors  the         result will use the same typ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 1

Context: ...y   logger = logging.get_logger(__name__)   class SequenceFeatureExtractor(FeatureExtractionMixin):     """     This is a ge...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...tractionMixin from .utils import PaddingStrategy, TensorType, is_torch_tensor, logging, to_numpy   logger = lo...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...s[0] not in processed_features:             raise ValueError(                 "You should supply an instance o...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ll the padding values / vectors.     """      def __init__(self, feature_size: int, sampling_rate: int, padd...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `_get_padding_strategies`

Occurrences: 2

Context: ...n PaddingStrategy         padding_strategy = self._get_padding_strategies(padding=padding, max_length=max_length)          ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `_pad`

Occurrences: 2

Context: ...             # padding             outputs = self._pad(                 truncated_inputs[i],            ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `_truncate`

Occurrences: 2

Context: ...     # truncation             inputs_slice = self._truncate(                 inputs,                 max_leng...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...tention_mask:                 processed_features["attention_mask"] = []             return processed_features     ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `batch_outputs`

Occurrences: 5

Context: ...ng_strategy = PaddingStrategy.MAX_LENGTH          batch_outputs = {}         for i in range(batch_size):         ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...ssed_features[self.model_input_names[0]]          batch_size = len(required_input)         if not all(len(v) =...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `collate_fn`

Occurrences: 1

Context: ...     # We do this to allow using this method as a collate_fn function in PyTorch Dataloader         if isinsta...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `constant_values`

Occurrences: 2

Context: ...       required_input, padding_shape, "constant", constant_values=self.padding_value                 )             ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...import Optional, Union  import numpy as np  from .feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ... class for speech recognition.      Args:         feature_size (`int`):             The feature dimension of the...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `first_element`

Occurrences: 8

Context: ... device the tensor may be on for PyTorch          first_element = required_input[0]         if isinstance(first_e...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...orch_tensor, logging, to_numpy   logger = logging.get_logger(__name__)   class SequenceFeatureExtractor(Featur...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `having`

Occurrences: 3

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `input_slice`

Occurrences: 2

Context: ...truncated length             max_length = max(len(input_slice[self.model_input_names[0]]) for input_slice in tr...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...          # The model's main input name, usually `input_values`, has be passed for padding         if self.model...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `inputs_slice`

Occurrences: 2

Context: ...res.items()}             # truncation             inputs_slice = self._truncate(                 inputs,        ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...n from .utils import PaddingStrategy, TensorType, is_torch_tensor, logging, to_numpy   logger = logging.get_logger(...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `max_length`

Occurrences: 40

Context: ...Union[bool, str, PaddingStrategy] = True,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `model_input_names`

Occurrences: 11

Context: ...alues`, has be passed for padding         if self.model_input_names[0] not in processed_features:             raise V...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `needs_to_be_truncated`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_truncated = len(required_input) > max_length          if ne...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `numpy`

Occurrences: 4

Context: .... """  from typing import Optional, Union  import numpy as np  from .feature_extraction_utils import Batc...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 19

Context: ...= None,         truncation: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_attention_m...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `padding_shape`

Occurrences: 4

Context: ...difference)                     )                 padding_shape = ((0, difference), (0, 0)) if self.feature_size ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `padding_side`

Occurrences: 7

Context: ... self.padding_value = padding_value          self.padding_side = kwargs.pop("padding_side", "right")         sel...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `padding_strategy`

Occurrences: 17

Context: ...= [to_numpy(v) for v in value]          # Convert padding_strategy in PaddingStrategy         padding_strategy = sel...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `padding_value`

Occurrences: 10

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`):             The value that is used to ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `processed_features`

Occurrences: 41

Context: ...t__(**kwargs)      def pad(         self,         processed_features: Union[             BatchFeature,             lis...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `required_input`

Occurrences: 17

Context: ...ocessed_features.keys())}"             )          required_input = processed_features[self.model_input_names[0]]  ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `return_attention_mask`

Occurrences: 16

Context: ... kwargs.pop("padding_side", "right")         self.return_attention_mask = kwargs.pop("return_attention_mask", True)      ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...rn_attention_mask: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,     ) -...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...ture dimension of the extracted features.         sampling_rate (`int`):             The sampling rate at which t...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...alue)          return BatchFeature(batch_outputs, tensor_type=return_tensors)      def _pad(         self,     ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `to_numpy`

Occurrences: 3

Context: ...ngStrategy, TensorType, is_torch_tensor, logging, to_numpy   logger = logging.get_logger(__name__)   class S...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `truncated_inputs`

Occurrences: 4

Context: ...ve a different batch size than others.")          truncated_inputs = []         for i in range(batch_size):         ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ure extractors to preprocess sequences. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_sequence_utils.py_docs.md)

