# Keywords: configuration_superpoint.py

**File**: `src/transformers/models/superpoint/configuration_superpoint.py`
**Keywords extracted**: 23

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_superpoint.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_superpoint.py_docs.md)

### `SuperPoint`

Occurrences: 3

Context: ...pointDetection`]. It is used to instantiate a     SuperPoint model according to the specified arguments, defin...

[View in documentation](configuration_superpoint.py_docs.md)

### `SuperPointConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SuperPointConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_superpoint.py_docs.md)

### `SuperPointForKeypointDetection`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SuperPointForKeypointDetection`]. It is used to instantiate a     SuperPoint mod...

[View in documentation](configuration_superpoint.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "superpoint"      def __init__(         self,         encoder_hidden_sizes: list...

[View in documentation](configuration_superpoint.py_docs.md)

### `border_removal_distance`

Occurrences: 4

Context: ...  The radius for non-maximum suppression.         border_removal_distance (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_superpoint.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_superpoint.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ... each convolutional layer in the encoder.         decoder_hidden_size (`int`, *optional*, defaults to 256): The hidden ...

[View in documentation](configuration_superpoint.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 4

Context: ...output dimension of the keypoint decoder.         descriptor_decoder_dim (`int`, *optional*, defaults to 256): The output ...

[View in documentation](configuration_superpoint.py_docs.md)

### `encoder_hidden_sizes`

Occurrences: 4

Context: ...Config`] for more information.      Args:         encoder_hidden_sizes (`List`, *optional*, defaults to `[64, 64, 128, 1...

[View in documentation](configuration_superpoint.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SuperPointConfig(PreTrainedConf...

[View in documentation](configuration_superpoint.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ance from the border to remove keypoints.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_superpoint.py_docs.md)

### `keypoint_decoder_dim`

Occurrences: 4

Context: ... to 256): The hidden size of the decoder.         keypoint_decoder_dim (`int`, *optional*, defaults to 65): The output d...

[View in documentation](configuration_superpoint.py_docs.md)

### `keypoint_threshold`

Occurrences: 4

Context: ...tput dimension of the descriptor decoder.         keypoint_threshold (`float`, *optional*, defaults to 0.005):        ...

[View in documentation](configuration_superpoint.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_superpoint.py_docs.md)

### `max_keypoints`

Occurrences: 4

Context: ...hreshold to use for extracting keypoints.         max_keypoints (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_superpoint.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "superpoint"      def __init__(         self,  ...

[View in documentation](configuration_superpoint.py_docs.md)

### `nms_radius`

Occurrences: 4

Context: ...act. If `-1`, will extract all keypoints.         nms_radius (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_superpoint.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...atrices.      Example:     ```python     >>> from transformers import SuperPointConfig, SuperPointForKeypointDet...

[View in documentation](configuration_superpoint.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_superpoint.py_docs.md)

