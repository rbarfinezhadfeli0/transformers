# Keywords: type_validators.py

**File**: `src/transformers/utils/type_validators.py`
**Keywords extracted**: 47

---

## Keyword Index

### `PILImageResampling`

Occurrences: 3

Context: ...vision_available():     from ..image_utils import PILImageResampling   def positive_any_number(value: int | float | No...

[View in documentation](type_validators.py_docs.md)

### `PaddingStrategy`

Occurrences: 4

Context: ...port Union  from ..tokenization_utils_base import PaddingStrategy, TruncationStrategy from ..video_utils import Vid...

[View in documentation](type_validators.py_docs.md)

### `Sequence`

Occurrences: 5

Context: ...from collections.abc import Sequence from typing import Union  from ..tokenization_uti...

[View in documentation](type_validators.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ils import VideoMetadataType from .generic import TensorType from .import_utils import is_vision_available   i...

[View in documentation](type_validators.py_docs.md)

### `TruncationStrategy`

Occurrences: 4

Context: .....tokenization_utils_base import PaddingStrategy, TruncationStrategy from ..video_utils import VideoMetadataType from ...

[View in documentation](type_validators.py_docs.md)

### `Union`

Occurrences: 2

Context: ...ollections.abc import Sequence from typing import Union  from ..tokenization_utils_base import PaddingStr...

[View in documentation](type_validators.py_docs.md)

### `ValueError`

Occurrences: 16

Context: ..., (int, float)) or not value >= 0):         raise ValueError(f"Value must be a positive integer or floating nu...

[View in documentation](type_validators.py_docs.md)

### `VideoMetadataType`

Occurrences: 2

Context: ...egy, TruncationStrategy from ..video_utils import VideoMetadataType from .generic import TensorType from .import_util...

[View in documentation](type_validators.py_docs.md)

### `check_dict_keys`

Occurrences: 4

Context: ...ion", "video_backend", "frames_indices"]      def check_dict_keys(d: dict) -> bool:         return all(key in valid...

[View in documentation](type_validators.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...from collections.abc import Sequence from typing import Union  from .....

[View in documentation](type_validators.py_docs.md)

### `device_validator`

Occurrences: 1

Context: ...keys {possible_keys} but got size={value}")   def device_validator(value: str | int | None = None):     possible_nam...

[View in documentation](type_validators.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...:     possible_names = ["longest", "max_length", "do_not_pad"]     if value is None:         pass     elif not...

[View in documentation](type_validators.py_docs.md)

### `do_not_truncate`

Occurrences: 1

Context: ...= ["only_first", "only_second", "longest_first", "do_not_truncate"]     if value is None:         pass     elif not...

[View in documentation](type_validators.py_docs.md)

### `frames_indices`

Occurrences: 1

Context: ... "width", "height", "duration", "video_backend", "frames_indices"]      def check_dict_keys(d: dict) -> bool:     ...

[View in documentation](type_validators.py_docs.md)

### `image_size_validator`

Occurrences: 1

Context: ...ng, value must be one of {possible_names}")   def image_size_validator(value: int | Sequence[int] | dict[str, int] | Non...

[View in documentation](type_validators.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._available   if is_vision_available():     from ..image_utils import PILImageResampling   def positive_any_numb...

[View in documentation](type_validators.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...etadataType from .generic import TensorType from .import_utils import is_vision_available   if is_vision_availab...

[View in documentation](type_validators.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...neric import TensorType from .import_utils import is_vision_available   if is_vision_available():     from ..image_util...

[View in documentation](type_validators.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...= None):     possible_keys = ["height", "width", "longest_edge", "shortest_edge", "max_height", "max_width"]    ...

[View in documentation](type_validators.py_docs.md)

### `longest_first`

Occurrences: 1

Context: ...  possible_names = ["only_first", "only_second", "longest_first", "do_not_truncate"]     if value is None:       ...

[View in documentation](type_validators.py_docs.md)

### `max_height`

Occurrences: 1

Context: ...ight", "width", "longest_edge", "shortest_edge", "max_height", "max_width"]     if value is None:         pass...

[View in documentation](type_validators.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...| None = None):     possible_names = ["longest", "max_length", "do_not_pad"]     if value is None:         pas...

[View in documentation](type_validators.py_docs.md)

### `max_width`

Occurrences: 1

Context: ..., "longest_edge", "shortest_edge", "max_height", "max_width"]     if value is None:         pass     elif isi...

[View in documentation](type_validators.py_docs.md)

### `only_first`

Occurrences: 1

Context: ...onStrategy | None = None):     possible_names = ["only_first", "only_second", "longest_first", "do_not_truncat...

[View in documentation](type_validators.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...one = None):     possible_names = ["only_first", "only_second", "longest_first", "do_not_truncate"]     if valu...

[View in documentation](type_validators.py_docs.md)

### `padding_validator`

Occurrences: 1

Context: ...e must be a positive integer, got {value}")   def padding_validator(value: bool | str | PaddingStrategy | None = None...

[View in documentation](type_validators.py_docs.md)

### `positive_any_number`

Occurrences: 1

Context: ...rom ..image_utils import PILImageResampling   def positive_any_number(value: int | float | None = None):     if value i...

[View in documentation](type_validators.py_docs.md)

### `positive_int`

Occurrences: 1

Context: ...e integer or floating number, got {value}")   def positive_int(value: int | None = None):     if value is not No...

[View in documentation](type_validators.py_docs.md)

### `possible_keys`

Occurrences: 3

Context: ...equence[int] | dict[str, int] | None = None):     possible_keys = ["height", "width", "longest_edge", "shortest_e...

[View in documentation](type_validators.py_docs.md)

### `possible_names`

Occurrences: 12

Context: ... bool | str | PaddingStrategy | None = None):     possible_names = ["longest", "max_length", "do_not_pad"]     if ...

[View in documentation](type_validators.py_docs.md)

### `resampling_validator`

Occurrences: 1

Context: ...cuda:0'), but got device={value}"         )   def resampling_validator(value: Union[int, "PILImageResampling"] | None = ...

[View in documentation](type_validators.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...sible_keys = ["height", "width", "longest_edge", "shortest_edge", "max_height", "max_width"]     if value is None...

[View in documentation](type_validators.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...or type should be one of {possible_names} but got tensor_type={value}") ...

[View in documentation](type_validators.py_docs.md)

### `tensor_type_validator`

Occurrences: 1

Context: ...}, got: {list(value.keys())}"             )   def tensor_type_validator(value: str | TensorType | None = None):     possi...

[View in documentation](type_validators.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... import Sequence from typing import Union  from ..tokenization_utils_base import PaddingStrategy, TruncationStrategy from ....

[View in documentation](type_validators.py_docs.md)

### `total_num_frames`

Occurrences: 1

Context: ...value is None:         return      valid_keys = ["total_num_frames", "fps", "width", "height", "duration", "video_ba...

[View in documentation](type_validators.py_docs.md)

### `truncation_validator`

Occurrences: 1

Context: ...the value must be one of {possible_names}")   def truncation_validator(value: bool | str | TruncationStrategy | None = N...

[View in documentation](type_validators.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections.abc import Sequence from typing import Union  from ..tokenization_utils_base impo...

[View in documentation](type_validators.py_docs.md)

### `valid_keys`

Occurrences: 5

Context: ... None):     if value is None:         return      valid_keys = ["total_num_frames", "fps", "width", "height", ...

[View in documentation](type_validators.py_docs.md)

### `video_backend`

Occurrences: 1

Context: ...m_frames", "fps", "width", "height", "duration", "video_backend", "frames_indices"]      def check_dict_keys(d: d...

[View in documentation](type_validators.py_docs.md)

### `video_metadata_validator`

Occurrences: 1

Context: ...e.Resampling`, but got resampling={value}")   def video_metadata_validator(value: VideoMetadataType | None = None):     if v...

[View in documentation](type_validators.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...import PaddingStrategy, TruncationStrategy from ..video_utils import VideoMetadataType from .generic import Ten...

[View in documentation](type_validators.py_docs.md)

