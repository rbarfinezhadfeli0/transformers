# Keywords: trainer_seq2seq.py

**File**: `src/transformers/trainer_seq2seq.py`
**Keywords extracted**: 113

---

## Keyword Index

### `.utils`

Occurrences: 2

Context: ...ed.fsdp import FullyShardedDataParallel from torch.utils.data import Dataset  from .generation.configurati...

[View in documentation](trainer_seq2seq.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...tionMixin     from .image_processing_utils import BaseImageProcessor     from .modeling_utils import PreTrainedModel  ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...e.  import contextlib from collections.abc import Callable from copy import deepcopy from pathlib import Pat...

[View in documentation](trainer_seq2seq.py_docs.md)

### `DataCollator`

Occurrences: 2

Context: ...rableDataset      from .data.data_collator import DataCollator     from .feature_extraction_utils import Feature...

[View in documentation](trainer_seq2seq.py_docs.md)

### `Dataset`

Occurrences: 12

Context: ...yShardedDataParallel from torch.utils.data import Dataset  from .generation.configuration_utils import Gene...

[View in documentation](trainer_seq2seq.py_docs.md)

### `EvalPrediction`

Occurrences: 2

Context: ...rt TrainerCallback     from .trainer_utils import EvalPrediction, PredictionOutput     from .training_args import ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 2

Context: ...ollator     from .feature_extraction_utils import FeatureExtractionMixin     from .image_processing_utils import BaseImage...

[View in documentation](trainer_seq2seq.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 3

Context: ...orch import nn from torch.distributed.fsdp import FullyShardedDataParallel from torch.utils.data import Dataset  from .gener...

[View in documentation](trainer_seq2seq.py_docs.md)

### `GenerationConfig`

Occurrences: 14

Context: ...aset  from .generation.configuration_utils import GenerationConfig from .integrations.deepspeed import is_deepspeed_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](trainer_seq2seq.py_docs.md)

### `IterableDataset`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from torch.utils.data import IterableDataset      from .data.data_collator import DataCollator...

[View in documentation](trainer_seq2seq.py_docs.md)

### `NamedTuple`

Occurrences: 1

Context: ...index is -100.          </Tip>          Returns: *NamedTuple* A namedtuple with the following keys:           ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ble from copy import deepcopy from pathlib import Path from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...aseImageProcessor     from .modeling_utils import PreTrainedModel     from .processing_utils import ProcessorMixin ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...sorMixin     from .tokenization_utils_base import PreTrainedTokenizerBase     from .trainer_callback import TrainerCallback...

[View in documentation](trainer_seq2seq.py_docs.md)

### `PredictionOutput`

Occurrences: 2

Context: ...ck     from .trainer_utils import EvalPrediction, PredictionOutput     from .training_args import TrainingArguments ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...PreTrainedModel     from .processing_utils import ProcessorMixin     from .tokenization_utils_base import PreTrain...

[View in documentation](trainer_seq2seq.py_docs.md)

### `Seq2SeqTrainer`

Occurrences: 1

Context: ...s   logger = logging.get_logger(__name__)   class Seq2SeqTrainer(Trainer):     def __init__(         self,        ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...pcopy from pathlib import Path from typing import TYPE_CHECKING, Any, Optional, Union  import torch from torch im...

[View in documentation](trainer_seq2seq.py_docs.md)

### `Trainer`

Occurrences: 2

Context: ...mport is_fsdp_managed_module from .trainer import Trainer from .utils import is_datasets_available, logging...

[View in documentation](trainer_seq2seq.py_docs.md)

### `TrainerCallback`

Occurrences: 2

Context: ...edTokenizerBase     from .trainer_callback import TrainerCallback     from .trainer_utils import EvalPrediction, Pr...

[View in documentation](trainer_seq2seq.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ..., PredictionOutput     from .training_args import TrainingArguments   logger = logging.get_logger(__name__)   class S...

[View in documentation](trainer_seq2seq.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...  gen_config.validate(strict=True)         except ValueError as exc:             raise ValueError(str(exc) + "...

[View in documentation](trainer_seq2seq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._name__)   class Seq2SeqTrainer(Trainer):     def __init__(         self,         model: Optional[Union["Pre...

[View in documentation](trainer_seq2seq.py_docs.md)

### `_pad_tensors_to_max_len`

Occurrences: 5

Context: ...g.max_length:             generated_tokens = self._pad_tensors_to_max_len(generated_tokens, gen_config.max_length)         ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ations under the License.  import contextlib from collections.abc import Callable from copy import deepcopy from pa...

[View in documentation](trainer_seq2seq.py_docs.md)

### `compute_loss_context_manager`

Occurrences: 1

Context: ...         if has_labels:                 with self.compute_loss_context_manager():                     outputs = model(**inputs) ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `compute_loss_func`

Occurrences: 3

Context: ...[Callable[[], "PreTrainedModel"]] = None,         compute_loss_func: Optional[Callable] = None,         compute_metri...

[View in documentation](trainer_seq2seq.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...ute_loss_func: Optional[Callable] = None,         compute_metrics: Optional[Callable[["EvalPrediction"], dict]] = N...

[View in documentation](trainer_seq2seq.py_docs.md)

### `config_file_name`

Occurrences: 4

Context: ..._config_arg, str) else gen_config_arg             config_file_name = None              # Figuring if it is path poin...

[View in documentation](trainer_seq2seq.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...torch.utils.data import Dataset  from .generation.configuration_utils import GenerationConfig from .integrations.deepsp...

[View in documentation](trainer_seq2seq.py_docs.md)

### `contextlib`

Occurrences: 2

Context: ...ions and # limitations under the License.  import contextlib from collections.abc import Callable from copy im...

[View in documentation](trainer_seq2seq.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](trainer_seq2seq.py_docs.md)

### `data_collator`

Occurrences: 4

Context: ...utils.data import IterableDataset      from .data.data_collator import DataCollator     from .feature_extraction_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `datasets`

Occurrences: 4

Context: ... logging   if is_datasets_available():     import datasets  if TYPE_CHECKING:     from torch.utils.data impo...

[View in documentation](trainer_seq2seq.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...inputs.items() if k not in ("decoder_input_ids", "decoder_attention_mask")             }          summon_full_params_conte...

[View in documentation](trainer_seq2seq.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...neration_inputs = inputs.copy()         # If the `decoder_input_ids` was created from `labels`, evict the former, so ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... collections.abc import Callable from copy import deepcopy from pathlib import Path from typing import TYPE_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `default_synced_gpus`

Occurrences: 2

Context: ...            gen_kwargs.pop("max_length")          default_synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](trainer_seq2seq.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...t None                 else self.processing_class.eos_token_id             )         else:             if self.m...

[View in documentation](trainer_seq2seq.py_docs.md)

### `eval_bleu`

Occurrences: 2

Context: ...the metrics "bleu" will be named                 "eval_bleu" if the prefix is `"eval"` (default)             ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `eval_dataset`

Occurrences: 7

Context: ...bleDataset", "datasets.Dataset"]] = None,         eval_dataset: Optional[Union[Dataset, dict[str, Dataset]]] = N...

[View in documentation](trainer_seq2seq.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...your model.")          return gen_config      def evaluate(         self,         eval_dataset: Optional[Dat...

[View in documentation](trainer_seq2seq.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ....data.data_collator import DataCollator     from .feature_extraction_utils import FeatureExtractionMixin     from .image_pro...

[View in documentation](trainer_seq2seq.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ig_arg              gen_config = GenerationConfig.from_pretrained(pretrained_model_name, config_file_name)         ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `gather_function`

Occurrences: 2

Context: ...on't want to drop samples in general         self.gather_function = self.accelerator.gather         self._gen_kwarg...

[View in documentation](trainer_seq2seq.py_docs.md)

### `gen_config`

Occurrences: 17

Context: ...f.args.generation_config is not None:             gen_config = self.load_generation_config(self.args.generatio...

[View in documentation](trainer_seq2seq.py_docs.md)

### `gen_config_arg`

Occurrences: 8

Context: ...     @staticmethod     def load_generation_config(gen_config_arg: Union[str, GenerationConfig]) -> GenerationConfi...

[View in documentation](trainer_seq2seq.py_docs.md)

### `gen_kwargs`

Occurrences: 34

Context: ...       metric_key_prefix: str = "eval",         **gen_kwargs,     ) -> dict[str, float]:         """         R...

[View in documentation](trainer_seq2seq.py_docs.md)

### `generated_tokens`

Occurrences: 8

Context: ...     with summon_full_params_context:             generated_tokens = self.model.generate(**generation_inputs, **gen_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `generation_config`

Occurrences: 14

Context: ...metrics,         )          # Override self.model.generation_config if a GenerationConfig is specified in args.      ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `generation_inputs`

Occurrences: 7

Context: ....get("synced_gpus", default_synced_gpus)          generation_inputs = inputs.copy()         # If the `decoder_input_i...

[View in documentation](trainer_seq2seq.py_docs.md)

### `generation_max_length`

Occurrences: 4

Context: ...ax_new_tokens") is None             and self.args.generation_max_length is not None         ):             gen_kwargs["ma...

[View in documentation](trainer_seq2seq.py_docs.md)

### `generation_num_beams`

Occurrences: 4

Context: ...gen_kwargs.get("num_beams") is None and self.args.generation_num_beams is not None:             gen_kwargs["num_beams"] ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._args import TrainingArguments   logger = logging.get_logger(__name__)   class Seq2SeqTrainer(Trainer):     de...

[View in documentation](trainer_seq2seq.py_docs.md)

### `has_labels`

Occurrences: 3

Context: ...y, ignore_keys=ignore_keys             )          has_labels = "labels" in inputs         inputs = self._prepa...

[View in documentation](trainer_seq2seq.py_docs.md)

### `ignore_keys`

Occurrences: 11

Context: ...  eval_dataset: Optional[Dataset] = None,         ignore_keys: Optional[list[str]] = None,         metric_key_p...

[View in documentation](trainer_seq2seq.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion_utils import FeatureExtractionMixin     from .image_processing_utils import BaseImageProcessor     from .modeling_util...

[View in documentation](trainer_seq2seq.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...e from .trainer import Trainer from .utils import is_datasets_available, logging   if is_datasets_available():     import...

[View in documentation](trainer_seq2seq.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...erationConfig from .integrations.deepspeed import is_deepspeed_zero3_enabled from .integrations.fsdp import is_fsdp_managed_mo...

[View in documentation](trainer_seq2seq.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...# dir path             elif pretrained_model_name.is_dir():                 pass             # model id or...

[View in documentation](trainer_seq2seq.py_docs.md)

### `is_file`

Occurrences: 1

Context: ...ig_file_name             if pretrained_model_name.is_file():                 config_file_name = pretrained_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...peed_zero3_enabled from .integrations.fsdp import is_fsdp_managed_module from .trainer import Trainer from .utils import i...

[View in documentation](trainer_seq2seq.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ... The predictions on `test_dataset`.             - label_ids (`np.ndarray`, *optional*): The labels (if the da...

[View in documentation](trainer_seq2seq.py_docs.md)

### `label_smoother`

Occurrences: 2

Context: ...outputs = model(**inputs)                 if self.label_smoother is not None:                     loss = self.labe...

[View in documentation](trainer_seq2seq.py_docs.md)

### `load_generation_config`

Occurrences: 2

Context: ...config is not None:             gen_config = self.load_generation_config(self.args.generation_config)             self.mod...

[View in documentation](trainer_seq2seq.py_docs.md)

### `lr_scheduler`

Occurrences: 1

Context: ...onal[torch.optim.Optimizer], Optional[torch.optim.lr_scheduler.LambdaLR]] = (None, None),         preprocess_log...

[View in documentation](trainer_seq2seq.py_docs.md)

### `max_length`

Occurrences: 15

Context: ..." if the prefix is `"eval"` (default)             max_length (`int`, *optional*):                 The maximum ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ..._length") is None             and gen_kwargs.get("max_new_tokens") is None             and self.args.generation_ma...

[View in documentation](trainer_seq2seq.py_docs.md)

### `metric_key_prefix`

Occurrences: 8

Context: ... ignore_keys: Optional[list[str]] = None,         metric_key_prefix: str = "eval",         **gen_kwargs,     ) -> dic...

[View in documentation](trainer_seq2seq.py_docs.md)

### `model.generation_config`

Occurrences: 8

Context: ...s_for_metrics,         )          # Override self.model.generation_config if a GenerationConfig is specified in args.      ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `model_init`

Occurrences: 3

Context: ...xin", "ProcessorMixin"]         ] = None,         model_init: Optional[Callable[[], "PreTrainedModel"]] = None...

[View in documentation](trainer_seq2seq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...cessing_utils import BaseImageProcessor     from .modeling_utils import PreTrainedModel     from .processing_utils...

[View in documentation](trainer_seq2seq.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...en_config.max_new_tokens + 1)          with torch.no_grad():             if has_labels:                 wit...

[View in documentation](trainer_seq2seq.py_docs.md)

### `num_beams`

Occurrences: 9

Context: ... predicting with the generate method.             num_beams (`int`, *optional*):                 Number of be...

[View in documentation](trainer_seq2seq.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...s is not None and hasattr(self.processing_class, "pad_token_id"):             # If PAD token is not defined at l...

[View in documentation](trainer_seq2seq.py_docs.md)

### `padded_tensor`

Occurrences: 3

Context: ... of the model, in order to pad tensors")          padded_tensor = pad_token_id * torch.ones(             (tensor....

[View in documentation](trainer_seq2seq.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...bc import Callable from copy import deepcopy from pathlib import Path from typing import TYPE_CHECKING, Any...

[View in documentation](trainer_seq2seq.py_docs.md)

### `predict`

Occurrences: 2

Context: ...ys, metric_key_prefix=metric_key_prefix)      def predict(         self,         test_dataset: Dataset,    ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `predict_with_generate`

Occurrences: 1

Context: ... optional).         """          if not self.args.predict_with_generate or prediction_loss_only:             return super...

[View in documentation](trainer_seq2seq.py_docs.md)

### `prediction_loss_only`

Occurrences: 6

Context: ...uts: dict[str, Union[torch.Tensor, Any]],         prediction_loss_only: bool,         ignore_keys: Optional[list[str]] =...

[View in documentation](trainer_seq2seq.py_docs.md)

### `prediction_step`

Occurrences: 2

Context: ...ys, metric_key_prefix=metric_key_prefix)      def prediction_step(         self,         model: nn.Module,         ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 3

Context: ...m.lr_scheduler.LambdaLR]] = (None, None),         preprocess_logits_for_metrics: Optional[Callable[[torch.Tensor, torch.Tensor], ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `pretrained_model_name`

Occurrences: 8

Context: ...      else:             # str or Path             pretrained_model_name = Path(gen_config_arg) if isinstance(gen_config_a...

[View in documentation](trainer_seq2seq.py_docs.md)

### `processing_class`

Occurrences: 8

Context: ...ion[Dataset, dict[str, Dataset]]] = None,         processing_class: Optional[             Union["PreTrainedTokenizer...

[View in documentation](trainer_seq2seq.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... .modeling_utils import PreTrainedModel     from .processing_utils import ProcessorMixin     from .tokenization_util...

[View in documentation](trainer_seq2seq.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...trict validation to fail early. `GenerationConfig.save_pretrained()`, run at the end of training, throws         # ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `summon_full_params`

Occurrences: 1

Context: ..._context = (             FullyShardedDataParallel.summon_full_params(self.model)             if isinstance(self.model,...

[View in documentation](trainer_seq2seq.py_docs.md)

### `summon_full_params_context`

Occurrences: 2

Context: ... "decoder_attention_mask")             }          summon_full_params_context = (             FullyShardedDataParallel.summon_f...

[View in documentation](trainer_seq2seq.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...dp_managed_module(self.model)         gen_kwargs["synced_gpus"] = gen_kwargs.get("synced_gpus", default_synced_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `test_dataset`

Occurrences: 4

Context: ...y_prefix)      def predict(         self,         test_dataset: Dataset,         ignore_keys: Optional[list[str]...

[View in documentation](trainer_seq2seq.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ....processing_utils import ProcessorMixin     from .tokenization_utils_base import PreTrainedTokenizerBase     from .trainer_...

[View in documentation](trainer_seq2seq.py_docs.md)

### `torch`

Occurrences: 18

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch from torch import nn from torch.distributed.fsdp ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `torch.distributed.fsdp`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.distributed.fsdp import FullyShardedDataParallel from torch.utils....

[View in documentation](trainer_seq2seq.py_docs.md)

### `torch.utils.data`

Occurrences: 2

Context: ...ributed.fsdp import FullyShardedDataParallel from torch.utils.data import Dataset  from .generation.configuration_ut...

[View in documentation](trainer_seq2seq.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...ollator: Optional["DataCollator"] = None,         train_dataset: Optional[Union[Dataset, "IterableDataset", "data...

[View in documentation](trainer_seq2seq.py_docs.md)

### `trainer_callback`

Occurrences: 1

Context: ...ils_base import PreTrainedTokenizerBase     from .trainer_callback import TrainerCallback     from .trainer_utils im...

[View in documentation](trainer_seq2seq.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...trainer_callback import TrainerCallback     from .trainer_utils import EvalPrediction, PredictionOutput     from ...

[View in documentation](trainer_seq2seq.py_docs.md)

### `training_args`

Occurrences: 1

Context: ...import EvalPrediction, PredictionOutput     from .training_args import TrainingArguments   logger = logging.get_l...

[View in documentation](trainer_seq2seq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...opy import deepcopy from pathlib import Path from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](trainer_seq2seq.py_docs.md)

