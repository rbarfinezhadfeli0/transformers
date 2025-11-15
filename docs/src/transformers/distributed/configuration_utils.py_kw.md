# Keywords: configuration_utils.py

**File**: `src/transformers/distributed/configuration_utils.py`
**Keywords extracted**: 35

---

## Keyword Index

### `DistributedConfig`

Occurrences: 4

Context: ...taclass from typing import Any   @dataclass class DistributedConfig:     """     Base class for distributed configs  ...

[View in documentation](configuration_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_utils.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...  def to_json_file(self, json_file_path: str | os.PathLike):         """         Save this instance to a JSO...

[View in documentation](configuration_utils.py_docs.md)

### `QuantizationConfig`

Occurrences: 1

Context: ... config instance and the default                 `QuantizationConfig()` is serialized to JSON file.         """       ...

[View in documentation](configuration_utils.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 4

Context: ...opied from transformers.utils.quantization_config.QuantizationConfigMixin.to_json_file     def to_json_file(self, json_file...

[View in documentation](configuration_utils.py_docs.md)

### `__iter__`

Occurrences: 2

Context: ...utils.quantization_config.QuantizationConfigMixin.__iter__     def __iter__(self):         """allows `dict(o...

[View in documentation](configuration_utils.py_docs.md)

### `__repr__`

Occurrences: 2

Context: ...utils.quantization_config.QuantizationConfigMixin.__repr__     def __repr__(self):         return f"{self.__...

[View in documentation](configuration_utils.py_docs.md)

### `class`

Occurrences: 4

Context: ...ort dataclass from typing import Any   @dataclass class DistributedConfig:     """     Base class for dis...

[View in documentation](configuration_utils.py_docs.md)

### `config_dict`

Occurrences: 5

Context: ...sh etc..      @classmethod     def from_dict(cls, config_dict, **kwargs):         """         Constructs a Dist...

[View in documentation](configuration_utils.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](configuration_utils.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...opy import json import os from dataclasses import dataclass from typing import Any   @dataclass class Distrib...

[View in documentation](configuration_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... License.  import copy import json import os from dataclasses import dataclass from typing import Any   @datacl...

[View in documentation](configuration_utils.py_docs.md)

### `device_mesh`

Occurrences: 1

Context: ...l: bool = False     # TODO: add tp_plan, pp_plan, device_mesh etc..      @classmethod     def from_dict(cls, co...

[View in documentation](configuration_utils.py_docs.md)

### `enable_expert_parallel`

Occurrences: 1

Context: ...  Base class for distributed configs     """      enable_expert_parallel: bool = False     # TODO: add tp_plan, pp_plan, d...

[View in documentation](configuration_utils.py_docs.md)

### `from`

Occurrences: 8

Context: ...r the License.  import copy import json import os from dataclasses import dataclass from typing import A...

[View in documentation](configuration_utils.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...plan, device_mesh etc..      @classmethod     def from_dict(cls, config_dict, **kwargs):         """         ...

[View in documentation](configuration_utils.py_docs.md)

### `instance`

Occurrences: 10

Context: ...       """         Constructs a DistributedConfig instance from a dictionary of parameters.         Args:   ...

[View in documentation](configuration_utils.py_docs.md)

### `json`

Occurrences: 3

Context: ...imitations under the License.  import copy import json import os from dataclasses import dataclass from ...

[View in documentation](configuration_utils.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...nfigMixin.to_json_file     def to_json_file(self, json_file_path: str | os.PathLike):         """         Save thi...

[View in documentation](configuration_utils.py_docs.md)

### `json_string`

Occurrences: 2

Context: ...         config_dict = self.to_dict()             json_string = json.dumps(config_dict, indent=2, sort_keys=Tru...

[View in documentation](configuration_utils.py_docs.md)

### `pp_plan`

Occurrences: 1

Context: ...t_parallel: bool = False     # TODO: add tp_plan, pp_plan, device_mesh etc..      @classmethod     def from...

[View in documentation](configuration_utils.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...turn config      # Copied from transformers.utils.quantization_config.QuantizationConfigMixin.to_json_file     def to_j...

[View in documentation](configuration_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...  json_string = json.dumps(config_dict, indent=2, sort_keys=True) + "\n"              writer.write(json_strin...

[View in documentation](configuration_utils.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...utf-8") as writer:             config_dict = self.to_dict()             json_string = json.dumps(config_dic...

[View in documentation](configuration_utils.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ...utils.quantization_config.QuantizationConfigMixin.to_json_file     def to_json_file(self, json_file_path: str | ...

[View in documentation](configuration_utils.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...         return f"{self.__class__.__name__} {self.to_json_string()}"      def to_json_string(self):         """   ...

[View in documentation](configuration_utils.py_docs.md)

### `to_remove`

Occurrences: 6

Context: ...  """         config = cls(**config_dict)         to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](configuration_utils.py_docs.md)

### `tp_plan`

Occurrences: 1

Context: ...ble_expert_parallel: bool = False     # TODO: add tp_plan, pp_plan, device_mesh etc..      @classmethod    ...

[View in documentation](configuration_utils.py_docs.md)

### `transformers.utils.quantization_config.QuantizationConfigMixin.__iter__`

Occurrences: 1

Context: ...n copy.deepcopy(self.__dict__)      # Copied from transformers.utils.quantization_config.QuantizationConfigMixin.__iter__     def __iter__(self):         """allows `dict(o...

[View in documentation](configuration_utils.py_docs.md)

### `transformers.utils.quantization_config.QuantizationConfigMixin.__repr__`

Occurrences: 1

Context: ...             yield attr, value      # Copied from transformers.utils.quantization_config.QuantizationConfigMixin.__repr__     def __repr__(self):         return f"{self.__...

[View in documentation](configuration_utils.py_docs.md)

### `transformers.utils.quantization_config.QuantizationConfigMixin.to_json_file`

Occurrences: 1

Context: ...y, None)         return config      # Copied from transformers.utils.quantization_config.QuantizationConfigMixin.to_json_file     def to_json_file(self, json_file_path: str | ...

[View in documentation](configuration_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import os from dataclasses import dataclass from typing import Any   @dataclass class DistributedConfig: ...

[View in documentation](configuration_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 2

Context: ...updated, without modifying the input dict         unused_kwargs = {key: value for key, value in kwargs.items() if...

[View in documentation](configuration_utils.py_docs.md)

### `update`

Occurrences: 3

Context: ...on.dumps(self.__dict__, indent=2) + "\n"      def update(self, **kwargs):         """         Updates attr...

[View in documentation](configuration_utils.py_docs.md)

### `use_diff`

Occurrences: 1

Context: ... instance's parameters will be saved.             use_diff (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_utils.py_docs.md)

