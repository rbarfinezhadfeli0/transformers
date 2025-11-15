# Keywords: hyperparameter_search.py

**File**: `src/transformers/hyperparameter_search.py`
**Keywords extracted**: 32

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023-present the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](hyperparameter_search.py_docs.md)

### `HyperParamSearchBackendBase`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class HyperParamSearchBackendBase:     name: str     pip_package: Optional[str] = N...

[View in documentation](hyperparameter_search.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...taticmethod     def is_available():         raise NotImplementedError      def run(self, trainer, n_trials: int, direct...

[View in documentation](hyperparameter_search.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...limitations under the License. from typing import Optional  from .integrations import (     is_optuna_availa...

[View in documentation](hyperparameter_search.py_docs.md)

### `OptunaBackend`

Occurrences: 2

Context: ...p install {cls.pip_package or cls.name}`"   class OptunaBackend(HyperParamSearchBackendBase):     name = "optuna"...

[View in documentation](hyperparameter_search.py_docs.md)

### `RayTuneBackend`

Occurrences: 2

Context: ...    return default_hp_space_optuna(trial)   class RayTuneBackend(HyperParamSearchBackendBase):     name = "ray"   ...

[View in documentation](hyperparameter_search.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...    if not self.is_available():             raise RuntimeError(                 f"You picked the {self.name} bac...

[View in documentation](hyperparameter_search.py_docs.md)

### `WandbBackend`

Occurrences: 2

Context: ...       return default_hp_space_ray(trial)   class WandbBackend(HyperParamSearchBackendBase):     name = "wandb" ...

[View in documentation](hyperparameter_search.py_docs.md)

### `available_backends`

Occurrences: 5

Context: ...] }   def default_hp_search_backend() -> str:     available_backends = [backend for backend in ALL_HYPERPARAMETER_SEAR...

[View in documentation](hyperparameter_search.py_docs.md)

### `default_hp_search_backend`

Occurrences: 1

Context: ...unaBackend, RayTuneBackend, WandbBackend] }   def default_hp_search_backend() -> str:     available_backends = [backend for b...

[View in documentation](hyperparameter_search.py_docs.md)

### `default_hp_space`

Occurrences: 4

Context: ...args):         raise NotImplementedError      def default_hp_space(self, trial):         raise NotImplementedError  ...

[View in documentation](hyperparameter_search.py_docs.md)

### `default_hp_space_optuna`

Occurrences: 2

Context: ... .trainer_utils import (     HPSearchBackend,     default_hp_space_optuna,     default_hp_space_ray,     default_hp_space_w...

[View in documentation](hyperparameter_search.py_docs.md)

### `default_hp_space_ray`

Occurrences: 2

Context: ...HPSearchBackend,     default_hp_space_optuna,     default_hp_space_ray,     default_hp_space_wandb, ) from .utils import...

[View in documentation](hyperparameter_search.py_docs.md)

### `default_hp_space_wandb`

Occurrences: 2

Context: ...lt_hp_space_optuna,     default_hp_space_ray,     default_hp_space_wandb, ) from .utils import logging   logger = logging....

[View in documentation](hyperparameter_search.py_docs.md)

### `ensure_available`

Occurrences: 1

Context: ...rial):         raise NotImplementedError      def ensure_available(self):         if not self.is_available():       ...

[View in documentation](hyperparameter_search.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., ) from .utils import logging   logger = logging.get_logger(__name__)   class HyperParamSearchBackendBase:   ...

[View in documentation](hyperparameter_search.py_docs.md)

### `is_available`

Occurrences: 6

Context: ...: Optional[str] = None      @staticmethod     def is_available():         raise NotImplementedError      def run...

[View in documentation](hyperparameter_search.py_docs.md)

### `is_optuna_available`

Occurrences: 2

Context: ... import Optional  from .integrations import (     is_optuna_available,     is_ray_tune_available,     is_wandb_availabl...

[View in documentation](hyperparameter_search.py_docs.md)

### `is_ray_tune_available`

Occurrences: 2

Context: ...ntegrations import (     is_optuna_available,     is_ray_tune_available,     is_wandb_available,     run_hp_search_optuna...

[View in documentation](hyperparameter_search.py_docs.md)

### `is_wandb_available`

Occurrences: 2

Context: ..._optuna_available,     is_ray_tune_available,     is_wandb_available,     run_hp_search_optuna,     run_hp_search_ray,...

[View in documentation](hyperparameter_search.py_docs.md)

### `logging`

Occurrences: 2

Context: ...     default_hp_space_wandb, ) from .utils import logging   logger = logging.get_logger(__name__)   class H...

[View in documentation](hyperparameter_search.py_docs.md)

### `n_trials`

Occurrences: 7

Context: ...e NotImplementedError      def run(self, trainer, n_trials: int, direction: str, **kwargs):         raise No...

[View in documentation](hyperparameter_search.py_docs.md)

### `pip_install`

Occurrences: 3

Context: ...name} backend, but it is not installed. Run {self.pip_install()}."             )      @classmethod     def pip_...

[View in documentation](hyperparameter_search.py_docs.md)

### `pip_package`

Occurrences: 3

Context: ...ss HyperParamSearchBackendBase:     name: str     pip_package: Optional[str] = None      @staticmethod     def ...

[View in documentation](hyperparameter_search.py_docs.md)

### `run_hp_search_optuna`

Occurrences: 2

Context: ...s_ray_tune_available,     is_wandb_available,     run_hp_search_optuna,     run_hp_search_ray,     run_hp_search_wandb, ...

[View in documentation](hyperparameter_search.py_docs.md)

### `run_hp_search_ray`

Occurrences: 2

Context: ...is_wandb_available,     run_hp_search_optuna,     run_hp_search_ray,     run_hp_search_wandb, ) from .trainer_utils i...

[View in documentation](hyperparameter_search.py_docs.md)

### `run_hp_search_wandb`

Occurrences: 2

Context: ... run_hp_search_optuna,     run_hp_search_ray,     run_hp_search_wandb, ) from .trainer_utils import (     HPSearchBacke...

[View in documentation](hyperparameter_search.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...n_hp_search_ray,     run_hp_search_wandb, ) from .trainer_utils import (     HPSearchBackend,     default_hp_spac...

[View in documentation](hyperparameter_search.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from .integrations import (     ...

[View in documentation](hyperparameter_search.py_docs.md)

