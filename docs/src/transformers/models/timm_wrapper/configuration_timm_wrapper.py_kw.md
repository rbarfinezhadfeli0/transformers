# Keywords: configuration_timm_wrapper.py

**File**: `src/transformers/models/timm_wrapper/configuration_timm_wrapper.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `ImageNetInfo`

Occurrences: 2

Context: ...if is_timm_available():     from timm.data import ImageNetInfo, infer_imagenet_subset   logger = logging.get_log...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...Any, Optional  from ...configuration_utils import PreTrainedConfig from ...utils import is_timm_available, logging, ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `TimmWrapper`

Occurrences: 2

Context: ...itations under the License.  """Configuration for TimmWrapper models"""  from typing import Any, Optional  from...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 2

Context: ...t   logger = logging.get_logger(__name__)   class TimmWrapperConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `TimmWrapperModel`

Occurrences: 3

Context: ...ether to do pooling for the last_hidden_state in `TimmWrapperModel` or not.         model_args (`dict[str, Any]`, *o...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    """      model_type = "timm_wrapper"      def __init__(         self,         architecture: str = "resne...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `as_dict`

Occurrences: 1

Context: ...el_descriptions = dataset_info.label_descriptions(as_dict=True)                 label_names = [label_descri...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `config_dict`

Occurrences: 9

Context: ...*kwargs)      @classmethod     def from_dict(cls, config_dict: dict[str, Any], **kwargs):         label_names =...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...els"""  from typing import Any, Optional  from ...configuration_utils import PreTrainedConfig from ...utils import is_t...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...Additional keyword arguments to pass to the `timm.create_model` function. e.g. `model_args={"depth": 3}`        ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `dataset_info`

Occurrences: 3

Context: ...)             if imagenet_subset:                 dataset_info = ImageNetInfo(imagenet_subset)                 s...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `do_pooling`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         do_pooling (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...er().__init__(**kwargs)      @classmethod     def from_dict(cls, config_dict: dict[str, Any], **kwargs):     ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ing a timm model     >>> model = TimmWrapperModel.from_pretrained("timm/resnet18.a1_in1k")      >>> # Accessing the...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...NetInfo, infer_imagenet_subset   logger = logging.get_logger(__name__)   class TimmWrapperConfig(PreTrainedCon...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `imagenet_subset`

Occurrences: 3

Context: ...     requires_backends(cls, ["timm"])             imagenet_subset = infer_imagenet_subset(config_dict)             ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `infer_imagenet_subset`

Occurrences: 2

Context: ...ilable():     from timm.data import ImageNetInfo, infer_imagenet_subset   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...           The timm architecture to load.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `is_custom_model`

Occurrences: 3

Context: ...el_names = config_dict.get("label_names")         is_custom_model = "num_labels" in kwargs or "id2label" in kwargs ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import is_timm_available, logging, requires_backends   if is_timm_availabl...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `label_descriptions`

Occurrences: 3

Context: ...sets = dataset_info.label_names()                 label_descriptions = dataset_info.label_descriptions(as_dict=True)  ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `label_names`

Occurrences: 11

Context: ..., config_dict: dict[str, Any], **kwargs):         label_names = config_dict.get("label_names")         is_custo...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...True`):             Whether to do pooling for the last_hidden_state in `TimmWrapperModel` or not.         model_args ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `model_args`

Occurrences: 6

Context: ...idden_state in `TimmWrapperModel` or not.         model_args (`dict[str, Any]`, *optional*):             Addit...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "timm_wrapper"      def __init__(         self,...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `num_classes`

Occurrences: 7

Context: ...el2id"] = None          # timm config stores the `num_classes` attribute in both the root of config and in the ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...ict.get("label_names")         is_custom_model = "num_labels" in kwargs or "id2label" in kwargs          # if ...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `num_labels_in_dict`

Occurrences: 2

Context: ...n_kwargs = kwargs.pop("num_labels", None)         num_labels_in_dict = config_dict.pop("num_classes", None)          #...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `num_labels_in_kwargs`

Occurrences: 2

Context: ...      # and to avoid duplicate attributes         num_labels_in_kwargs = kwargs.pop("num_labels", None)         num_labe...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `pretrained_cfg`

Occurrences: 5

Context: ... attribute in both the root of config and in the "pretrained_cfg" dict.         # We are removing these attributes...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... from ...utils import is_timm_available, logging, requires_backends   if is_timm_available():     from timm.data impo...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `timm.data`

Occurrences: 1

Context: ...uires_backends   if is_timm_available():     from timm.data import ImageNetInfo, infer_imagenet_subset   logg...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ...= model.config     ```     """      model_type = "timm_wrapper"      def __init__(         self,         archite...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...super().from_dict(config_dict, **kwargs)      def to_dict(self) -> dict[str, Any]:         output = super()...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... `None`.      Example:     ```python     >>> from transformers import TimmWrapperModel      >>> # Initializing a...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         do_...

[View in documentation](configuration_timm_wrapper.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Configuration for TimmWrapper models"""  from typing import Any, Optional  from ...configuration_utils...

[View in documentation](configuration_timm_wrapper.py_docs.md)

