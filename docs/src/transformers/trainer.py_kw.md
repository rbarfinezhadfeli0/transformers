# Keywords: trainer.py

**File**: `src/transformers/trainer.py`
**Keywords extracted**: 1000

---

## Keyword Index

### `.integrations`

Occurrences: 2

Context: ...ort DeepSpeedPlugin              from transformers.integrations.deepspeed import HfTrainerDeepSpeedConfig        ...

[View in documentation](trainer.py_docs.md)

### `.integrations.deepspeed`

Occurrences: 2

Context: ...ort DeepSpeedPlugin              from transformers.integrations.deepspeed import HfTrainerDeepSpeedConfig              self...

[View in documentation](trainer.py_docs.md)

### `.training_args`

Occurrences: 1

Context: ...ts.          Args:             args (`transformers.training_args.TrainingArguments`):                 The training...

[View in documentation](trainer.py_docs.md)

### `.utils`

Occurrences: 27

Context: ...acks, )  # ruff: isort: on  import huggingface_hub.utils as hf_hub_utils import numpy as np import safeten...

[View in documentation](trainer.py_docs.md)

### `ALL_HYPERPARAMETER_SEARCH_BACKENDS`

Occurrences: 2

Context: ...xtractionMixin from .hyperparameter_search import ALL_HYPERPARAMETER_SEARCH_BACKENDS, default_hp_search_backend from .image_processing...

[View in documentation](trainer.py_docs.md)

### `APOLLOAdamW`

Occurrences: 3

Context: ...           )             from apollo_torch import APOLLOAdamW              optimizer_mapping = {               ...

[View in documentation](trainer.py_docs.md)

### `Accelerator`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import Accelerator, skip_first_batches     from accelerate.state imp...

[View in documentation](trainer.py_docs.md)

### `AcceleratorConfig`

Occurrences: 2

Context: ...      raise ValueError(                     "The `AcceleratorConfig`'s `num_steps` is set but `gradient_accumulation_...

[View in documentation](trainer.py_docs.md)

### `AcceleratorState`

Occurrences: 2

Context: ...ip_first_batches     from accelerate.state import AcceleratorState     from accelerate.utils import (         DataLo...

[View in documentation](trainer.py_docs.md)

### `AdEMAMix`

Occurrences: 2

Context: ...m:                 from bitsandbytes.optim import AdEMAMix                  optimizer_cls = AdEMAMix        ...

[View in documentation](trainer.py_docs.md)

### `AdaLomo`

Occurrences: 2

Context: ... optimizer.")              from lomo_optim import AdaLomo, Lomo              if "ada" in args.optim:       ...

[View in documentation](trainer.py_docs.md)

### `Adafactor`

Occurrences: 2

Context: ... MODEL_MAPPING_NAMES, ) from .optimization import Adafactor, get_scheduler from .processing_utils import Proc...

[View in documentation](trainer.py_docs.md)

### `AdamW`

Occurrences: 8

Context: ...cheduler to use. Will default to an instance of [`AdamW`] on your             model and a scheduler given...

[View in documentation](trainer.py_docs.md)

### `AdamW4bit`

Occurrences: 3

Context: ...ll/2159                 from torchao.optim import AdamW4bit, AdamW8bit             else:                 from...

[View in documentation](trainer.py_docs.md)

### `AdamWScheduleFree`

Occurrences: 2

Context: ...           )             from schedulefree import AdamWScheduleFree, SGDScheduleFree              additional_optim_kw...

[View in documentation](trainer.py_docs.md)

### `AnyPrecisionAdamW`

Occurrences: 2

Context: ...                from torchdistx.optimizers import AnyPrecisionAdamW                  optimizer_cls = AnyPrecisionAdam...

[View in documentation](trainer.py_docs.md)

### `AttributeError`

Occurrences: 4

Context: ...del.model             else:                 raise AttributeError("Cannot extract base model safely from this PEFT ...

[View in documentation](trainer.py_docs.md)

### `AutoModelForXxx`

Occurrences: 1

Context: ...         "suitable for your task like any of the `AutoModelForXxx` listed at "                 "https://huggingface...

[View in documentation](trainer.py_docs.md)

### `BaseImageProcessor`

Occurrences: 3

Context: ...earch_backend from .image_processing_utils import BaseImageProcessor from .integrations.deepspeed import deepspeed_ini...

[View in documentation](trainer.py_docs.md)

### `BestRun`

Occurrences: 5

Context: ...ner_utils import (     PREFIX_CHECKPOINT_DIR,     BestRun,     EvalLoopOutput,     EvalPrediction,     HPSe...

[View in documentation](trainer.py_docs.md)

### `Callable`

Occurrences: 18

Context: ... time import warnings from collections.abc import Callable, Iterator, Mapping from functools import partial ...

[View in documentation](trainer.py_docs.md)

### `CallbackHandler`

Occurrences: 2

Context: ...TokenizerBase from .trainer_callback import (     CallbackHandler,     DefaultFlowCallback,     ExportableState,   ...

[View in documentation](trainer.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...                    from .modeling_outputs import CausalLMOutputWithPast                      real_output = None          ...

[View in documentation](trainer.py_docs.md)

### `CommitInfo`

Occurrences: 2

Context: ...h.distributed as dist from huggingface_hub import CommitInfo, ModelCard, create_repo, upload_folder from packa...

[View in documentation](trainer.py_docs.md)

### `DataCollator`

Occurrences: 3

Context: ... PreTrainedConfig from .data.data_collator import DataCollator, DataCollatorWithPadding, default_data_collator f...

[View in documentation](trainer.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...fig from .data.data_collator import DataCollator, DataCollatorWithPadding, default_data_collator from .debug_utils import D...

[View in documentation](trainer.py_docs.md)

### `DataLoader`

Occurrences: 16

Context: ...from torch import nn from torch.utils.data import DataLoader, Dataset, IterableDataset, RandomSampler, Sequent...

[View in documentation](trainer.py_docs.md)

### `DataLoaderConfiguration`

Occurrences: 2

Context: ...rState     from accelerate.utils import (         DataLoaderConfiguration,         DistributedDataParallelKwargs,         D...

[View in documentation](trainer.py_docs.md)

### `DataParallel`

Occurrences: 7

Context: ...args.device)          # Force n_gpu to 1 to avoid DataParallel as MP will manage the GPUs         if self.is_mod...

[View in documentation](trainer.py_docs.md)

### `DebugOption`

Occurrences: 4

Context: ...g, default_data_collator from .debug_utils import DebugOption, DebugUnderflowOverflow from .feature_extraction_...

[View in documentation](trainer.py_docs.md)

### `DebugUnderflowOverflow`

Occurrences: 2

Context: ...ta_collator from .debug_utils import DebugOption, DebugUnderflowOverflow from .feature_extraction_sequence_utils import Se...

[View in documentation](trainer.py_docs.md)

### `DeepSpeed`

Occurrences: 12

Context: ...be used for the forward pass. For example, under `DeepSpeed`,           the inner model is wrapped in `DeepSp...

[View in documentation](trainer.py_docs.md)

### `DeepSpeedPlugin`

Occurrences: 2

Context: ...rameters             from accelerate.utils import DeepSpeedPlugin              from transformers.integrations.deeps...

[View in documentation](trainer.py_docs.md)

### `DeepSpeedSchedulerWrapper`

Occurrences: 3

Context: ...available():         from accelerate.utils import DeepSpeedSchedulerWrapper   def _is_peft_model(model):     if is_peft_avail...

[View in documentation](trainer.py_docs.md)

### `DefaultFlowCallback`

Occurrences: 2

Context: ...rainer_callback import (     CallbackHandler,     DefaultFlowCallback,     ExportableState,     PrinterCallback,     Pr...

[View in documentation](trainer.py_docs.md)

### `DistributedDataParallel`

Occurrences: 3

Context: ...rapped in `DeepSpeed` and then again in `torch.nn.DistributedDataParallel`. If the inner           model hasn't been wrappe...

[View in documentation](trainer.py_docs.md)

### `DistributedDataParallelKwargs`

Occurrences: 2

Context: ...import (         DataLoaderConfiguration,         DistributedDataParallelKwargs,         DistributedType,         load_fsdp_model...

[View in documentation](trainer.py_docs.md)

### `DistributedModel`

Occurrences: 3

Context: ...             # Wrapping the base model twice in a DistributedModel will raise an error.             if isinstance(se...

[View in documentation](trainer.py_docs.md)

### `DistributedOptimizer`

Occurrences: 1

Context: ...er_mp_enabled():             self.optimizer = smp.DistributedOptimizer(self.optimizer)          return self.optimizer   ...

[View in documentation](trainer.py_docs.md)

### `DistributedType`

Occurrences: 4

Context: ...n,         DistributedDataParallelKwargs,         DistributedType,         load_fsdp_model,         load_fsdp_optim...

[View in documentation](trainer.py_docs.md)

### `DummyScheduler`

Occurrences: 1

Context: ...               # to handle cases wherein we pass "DummyScheduler" such as when it is specified in DeepSpeed config...

[View in documentation](trainer.py_docs.md)

### `EvalLoopContainer`

Occurrences: 5

Context: ...ainerState, ) from .trainer_pt_utils import (     EvalLoopContainer,     IterableDatasetShard,     LabelSmoother,    ...

[View in documentation](trainer.py_docs.md)

### `EvalLoopOutput`

Occurrences: 3

Context: ...ort (     PREFIX_CHECKPOINT_DIR,     BestRun,     EvalLoopOutput,     EvalPrediction,     HPSearchBackend,     Hub...

[View in documentation](trainer.py_docs.md)

### `EvalPrediction`

Occurrences: 6

Context: ...CKPOINT_DIR,     BestRun,     EvalLoopOutput,     EvalPrediction,     HPSearchBackend,     HubStrategy,     Predic...

[View in documentation](trainer.py_docs.md)

### `ExitStack`

Occurrences: 1

Context: ...agers.         """         ctx_stack = contextlib.ExitStack()          autocast_ctx = self.autocast_smart_con...

[View in documentation](trainer.py_docs.md)

### `ExportableState`

Occurrences: 5

Context: ...    CallbackHandler,     DefaultFlowCallback,     ExportableState,     PrinterCallback,     ProgressCallback,     T...

[View in documentation](trainer.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 3

Context: ...reExtractor from .feature_extraction_utils import FeatureExtractionMixin from .hyperparameter_search import ALL_HYPERPARAM...

[View in documentation](trainer.py_docs.md)

### `FullyShardedDataParallelPlugin`

Occurrences: 2

Context: ...ot None:             from accelerate.utils import FullyShardedDataParallelPlugin              fsdp_plugin = FullyShardedDataParall...

[View in documentation](trainer.py_docs.md)

### `FusedAdam`

Occurrences: 3

Context: ... try:                 from apex.optimizers import FusedAdam                  optimizer_cls = FusedAdam       ...

[View in documentation](trainer.py_docs.md)

### `FusedAdamW`

Occurrences: 1

Context: ...       raise ValueError("Trainer failed to import FusedAdamW from torch_npu.")         elif args.optim == Opti...

[View in documentation](trainer.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...                 " release.",                     FutureWarning,                 )             self.model_init = ...

[View in documentation](trainer.py_docs.md)

### `GaLore`

Occurrences: 4

Context: ..._optimizer_cls_and_kwargs`             # e.g. for GaLore optimizer.             if "params" in optimizer_k...

[View in documentation](trainer.py_docs.md)

### `GaLoreAdafactor`

Occurrences: 3

Context: ...           )             from galore_torch import GaLoreAdafactor, GaLoreAdamW, GaLoreAdamW8bit              optimi...

[View in documentation](trainer.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ... do not support training. Please open an issue on GitHub: https://github.com/huggingface/transformers"    ...

[View in documentation](trainer.py_docs.md)

### `GlobalOptimManager`

Occurrences: 1

Context: ...tes                  manager = bitsandbytes.optim.GlobalOptimManager.get_instance()                  skipped = 0      ...

[View in documentation](trainer.py_docs.md)

### `GrokAdamW`

Occurrences: 2

Context: ...l grokadamw`")              from grokadamw import GrokAdamW              optimizer_cls = GrokAdamW           ...

[View in documentation](trainer.py_docs.md)

### `HfTrainerDeepSpeedConfig`

Occurrences: 4

Context: ...  from transformers.integrations.deepspeed import HfTrainerDeepSpeedConfig              self.args.hf_deepspeed_config = HfTr...

[View in documentation](trainer.py_docs.md)

### `HubStrategy`

Occurrences: 5

Context: ...put,     EvalPrediction,     HPSearchBackend,     HubStrategy,     PredictionOutput,     RemoveColumnsCollator,...

[View in documentation](trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020-present the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](trainer.py_docs.md)

### `ImportError`

Occurrences: 17

Context: ...        )             else:                 raise ImportError(                     "You have set `use_liger_ker...

[View in documentation](trainer.py_docs.md)

### `IterableDataset`

Occurrences: 8

Context: ...from torch.utils.data import DataLoader, Dataset, IterableDataset, RandomSampler, SequentialSampler  from . import ...

[View in documentation](trainer.py_docs.md)

### `IterableDatasetShard`

Occurrences: 4

Context: ...iner_pt_utils import (     EvalLoopContainer,     IterableDatasetShard,     LabelSmoother,     LayerWiseDummyOptimizer, ...

[View in documentation](trainer.py_docs.md)

### `KeyError`

Occurrences: 5

Context: ...            train_tokens += tokens         except KeyError:             logger.warning("Cannot get num_token...

[View in documentation](trainer.py_docs.md)

### `LabelSmoother`

Occurrences: 2

Context: ... EvalLoopContainer,     IterableDatasetShard,     LabelSmoother,     LayerWiseDummyOptimizer,     LengthGroupedSa...

[View in documentation](trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay_parameters = get_parameter_names(model, [nn.LayerNorm], forbidden_name_patterns)         return decay_p...

[View in documentation](trainer.py_docs.md)

### `LayerWiseDummyOptimizer`

Occurrences: 2

Context: ...     IterableDatasetShard,     LabelSmoother,     LayerWiseDummyOptimizer,     LengthGroupedSampler,     distributed_broadc...

[View in documentation](trainer.py_docs.md)

### `LengthGroupedSampler`

Occurrences: 3

Context: ...  LabelSmoother,     LayerWiseDummyOptimizer,     LengthGroupedSampler,     distributed_broadcast_scalars,     distribut...

[View in documentation](trainer.py_docs.md)

### `ModelCard`

Occurrences: 3

Context: ...d as dist from huggingface_hub import CommitInfo, ModelCard, create_repo, upload_folder from packaging import...

[View in documentation](trainer.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...here since the model may return tuples instead of ModelOutput.             loss = outputs["loss"] if isinstance...

[View in documentation](trainer.py_docs.md)

### `ModelParallel`

Occurrences: 1

Context: ...         """         # Special case for SageMaker ModelParallel since there process_index is dp_process_index, no...

[View in documentation](trainer.py_docs.md)

### `NameError`

Occurrences: 1

Context: ...   return len(dataloader.dataset)         except (NameError, AttributeError, TypeError):  # no dataset or len...

[View in documentation](trainer.py_docs.md)

### `NamedTuple`

Occurrences: 1

Context: ...index is -100.          </Tip>          Returns: *NamedTuple* A namedtuple with the following keys:           ...

[View in documentation](trainer.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...and is_layerwise_supported:                 raise NotImplementedError(f"Layer-wise {optimizer_name} does not support DD...

[View in documentation](trainer.py_docs.md)

### `NotebookProgressCallback`

Occurrences: 2

Context: ...is_in_notebook():     from .utils.notebook import NotebookProgressCallback      DEFAULT_PROGRESS_CALLBACK = NotebookProgress...

[View in documentation](trainer.py_docs.md)

### `NpuFusedAdamW`

Occurrences: 2

Context: ... try:                 from torch_npu.optim import NpuFusedAdamW                  optimizer_cls = NpuFusedAdamW   ...

[View in documentation](trainer.py_docs.md)

### `OptimizerNames`

Occurrences: 60

Context: ...,     speed_metrics, ) from .training_args import OptimizerNames, ParallelMode, TrainingArguments from .utils impo...

[View in documentation](trainer.py_docs.md)

### `ParallelMode`

Occurrences: 14

Context: ...ics, ) from .training_args import OptimizerNames, ParallelMode, TrainingArguments from .utils import (     ADAPT...

[View in documentation](trainer.py_docs.md)

### `ParallelismConfig`

Occurrences: 3

Context: ...          raise ImportError(                     "ParallelismConfig requires accelerate v1.10.1 and above. Please upg...

[View in documentation](trainer.py_docs.md)

### `Path`

Occurrences: 8

Context: ...from functools import partial from pathlib import Path from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](trainer.py_docs.md)

### `PeftConfig`

Occurrences: 2

Context: ...t_model(self.model):             from peft import PeftConfig             from peft.utils.other import fsdp_aut...

[View in documentation](trainer.py_docs.md)

### `PeftMixedModel`

Occurrences: 5

Context: ...ere we also check if the model is an instance of `PeftMixedModel` introduced in peft>=0.7.0: https://github.com/hu...

[View in documentation](trainer.py_docs.md)

### `PeftModel`

Occurrences: 5

Context: ...cat  if is_peft_available():     from peft import PeftModel  if is_accelerate_available():     from accelerat...

[View in documentation](trainer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...port __version__ from .configuration_utils import PreTrainedConfig from .data.data_collator import DataCollator, Dat...

[View in documentation](trainer.py_docs.md)

### `PreTrainedModel`

Occurrences: 18

Context: ...mport TrainingSummary from .modeling_utils import PreTrainedModel, unwrap_model from .models.auto.modeling_auto imp...

[View in documentation](trainer.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 6

Context: ..._than_2_3, ) from .tokenization_utils_base import PreTrainedTokenizerBase from .trainer_callback import (     CallbackHandl...

[View in documentation](trainer.py_docs.md)

### `PredictionOutput`

Occurrences: 3

Context: ...iction,     HPSearchBackend,     HubStrategy,     PredictionOutput,     RemoveColumnsCollator,     SaveStrategy,    ...

[View in documentation](trainer.py_docs.md)

### `PrinterCallback`

Occurrences: 2

Context: ...    DefaultFlowCallback,     ExportableState,     PrinterCallback,     ProgressCallback,     TrainerCallback,     T...

[View in documentation](trainer.py_docs.md)

### `ProcessorMixin`

Occurrences: 5

Context: ...ctor, get_scheduler from .processing_utils import ProcessorMixin from .pytorch_utils import (     is_torch_greater...

[View in documentation](trainer.py_docs.md)

### `ProgressCallback`

Occurrences: 2

Context: ...ck,     ExportableState,     PrinterCallback,     ProgressCallback,     TrainerCallback,     TrainerControl,     Tra...

[View in documentation](trainer.py_docs.md)

### `PushInProgress`

Occurrences: 2

Context: ...    WEIGHTS_NAME,     XLA_FSDPV2_MIN_VERSION,     PushInProgress,     PushToHubMixin,     can_return_loss,     che...

[View in documentation](trainer.py_docs.md)

### `PushToHubMixin`

Occurrences: 2

Context: ...  XLA_FSDPV2_MIN_VERSION,     PushInProgress,     PushToHubMixin,     can_return_loss,     check_torch_load_is_saf...

[View in documentation](trainer.py_docs.md)

### `PyTorch`

Occurrences: 9

Context: ...f safe_globals():     # Starting from version 2.4 PyTorch introduces a check for the objects loaded     # w...

[View in documentation](trainer.py_docs.md)

### `QuantizationMethod`

Occurrences: 3

Context: ...t requires from .utils.quantization_config import QuantizationMethod   DEFAULT_CALLBACKS = [DefaultFlowCallback] DEFAU...

[View in documentation](trainer.py_docs.md)

### `RAdamScheduleFree`

Occurrences: 3

Context: ... to install `schedulefree>=1.4.0` in order to use RAdamScheduleFree optimizer. "                         "Install it ...

[View in documentation](trainer.py_docs.md)

### `RandomSampler`

Occurrences: 2

Context: ...data import DataLoader, Dataset, IterableDataset, RandomSampler, SequentialSampler  from . import __version__ fro...

[View in documentation](trainer.py_docs.md)

### `RemoveColumnsCollator`

Occurrences: 2

Context: ...ckend,     HubStrategy,     PredictionOutput,     RemoveColumnsCollator,     SaveStrategy,     TrainerMemoryTracker,     ...

[View in documentation](trainer.py_docs.md)

### `RuntimeError`

Occurrences: 9

Context: ...el_init()             else:                 raise RuntimeError("`Trainer` requires either a `model` or `model_in...

[View in documentation](trainer.py_docs.md)

### `SageMaker`

Occurrences: 6

Context: ...lumns = None          # Mixed precision setup for SageMaker Model Parallel         if is_sagemaker_mp_enabled...

[View in documentation](trainer.py_docs.md)

### `SaveStrategy`

Occurrences: 8

Context: ... PredictionOutput,     RemoveColumnsCollator,     SaveStrategy,     TrainerMemoryTracker,     TrainOutput,     c...

[View in documentation](trainer.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ...ow from .feature_extraction_sequence_utils import SequenceFeatureExtractor from .feature_extraction_utils import FeatureExtr...

[View in documentation](trainer.py_docs.md)

### `SequentialSampler`

Occurrences: 2

Context: ...aLoader, Dataset, IterableDataset, RandomSampler, SequentialSampler  from . import __version__ from .configuration_ut...

[View in documentation](trainer.py_docs.md)

### `SpmdFullyShardedDataParallel`

Occurrences: 1

Context: ...ed_data_parallel import (                         SpmdFullyShardedDataParallel as FSDPv2,                     )             exce...

[View in documentation](trainer.py_docs.md)

### `StableAdamW`

Occurrences: 2

Context: ...                 )             from optimi import StableAdamW              max_lr = optim_args.pop("max_lr", No...

[View in documentation](trainer.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...s.append(next(epoch_iterator))             except StopIteration:                 break          num_items_in_batc...

[View in documentation](trainer.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...rtial from pathlib import Path from typing import TYPE_CHECKING, Any, Optional, Union   # Integrations must be im...

[View in documentation](trainer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...       import ray.tune              with tempfile.TemporaryDirectory() as temp_checkpoint_dir:                 checkpo...

[View in documentation](trainer.py_docs.md)

### `TorchDynamoPlugin`

Occurrences: 2

Context: ...rguments             from accelerate.utils import TorchDynamoPlugin              dynamo_plugin = TorchDynamoPlugin(  ...

[View in documentation](trainer.py_docs.md)

### `TrainOutput`

Occurrences: 2

Context: ...,     SaveStrategy,     TrainerMemoryTracker,     TrainOutput,     check_target_module_exists,     default_comp...

[View in documentation](trainer.py_docs.md)

### `Trainer`

Occurrences: 50

Context: ...ions and # limitations under the License. """ The Trainer class, to easily train a 🤗 Transformers from scra...

[View in documentation](trainer.py_docs.md)

### `TrainerCallback`

Occurrences: 16

Context: ...e,     PrinterCallback,     ProgressCallback,     TrainerCallback,     TrainerControl,     TrainerState, ) from .tr...

[View in documentation](trainer.py_docs.md)

### `TrainerControl`

Occurrences: 6

Context: ...k,     ProgressCallback,     TrainerCallback,     TrainerControl,     TrainerState, ) from .trainer_pt_utils impor...

[View in documentation](trainer.py_docs.md)

### `TrainerMemoryTracker`

Occurrences: 2

Context: ...     RemoveColumnsCollator,     SaveStrategy,     TrainerMemoryTracker,     TrainOutput,     check_target_module_exists,...

[View in documentation](trainer.py_docs.md)

### `TrainerState`

Occurrences: 5

Context: ...ack,     TrainerCallback,     TrainerControl,     TrainerState, ) from .trainer_pt_utils import (     EvalLoopCo...

[View in documentation](trainer.py_docs.md)

### `TrainingArgs`

Occurrences: 1

Context: ...nary string to metric values. *Note* When passing TrainingArgs with `batch_eval_metrics` set to             `Tru...

[View in documentation](trainer.py_docs.md)

### `TrainingArguments`

Occurrences: 17

Context: ...raining_args import OptimizerNames, ParallelMode, TrainingArguments from .utils import (     ADAPTER_CONFIG_NAME,    ...

[View in documentation](trainer.py_docs.md)

### `TrainingSummary`

Occurrences: 2

Context: ...import tpu_spmd_dataloader from .modelcard import TrainingSummary from .modeling_utils import PreTrainedModel, unwr...

[View in documentation](trainer.py_docs.md)

### `TrialPruned`

Occurrences: 1

Context: ...e, self.control)                     raise optuna.TrialPruned()         elif self.hp_search_backend == HPSearch...

[View in documentation](trainer.py_docs.md)

### `TypeError`

Occurrences: 4

Context: ...lator, "collate_batch", None)):             raise TypeError("The `data_collator` should be a simple callable ...

[View in documentation](trainer.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...hing for this training run.",                     UserWarning,                 )                 self.label_smo...

[View in documentation](trainer.py_docs.md)

### `ValueError`

Occurrences: 53

Context: ...ompute_metrics).parameters:                 raise ValueError(                     "When using `batch_eval_metr...

[View in documentation](trainer.py_docs.md)

### `XlaFullyShardedDataParallel`

Occurrences: 1

Context: ...           from torch_xla.distributed.fsdp import XlaFullyShardedDataParallel as FSDP                 from torch_xla.distribute...

[View in documentation](trainer.py_docs.md)

### `ZeroDivisionError`

Occurrences: 1

Context: ...tep = max(self.state.global_step, 0.001)  # Avoid ZeroDivisionError         train_loss = self._total_loss_scalar / ef...

[View in documentation](trainer.py_docs.md)

### `_IncompatibleKeys`

Occurrences: 2

Context: ...              from torch.nn.modules.module import _IncompatibleKeys                              load_result = _Incom...

[View in documentation](trainer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...metrics_format, save_metrics, save_state      def __init__(         self,         model: Union[PreTrainedMod...

[View in documentation](trainer.py_docs.md)

### `__version__`

Occurrences: 7

Context: ..., RandomSampler, SequentialSampler  from . import __version__ from .configuration_utils import PreTrainedConfig...

[View in documentation](trainer.py_docs.md)

### `_activate_neftune`

Occurrences: 4

Context: ...bled and not self.is_fsdp_xla_v2_enabled      def _activate_neftune(self, model):         r"""         Activates the ...

[View in documentation](trainer.py_docs.md)

### `_add_sm_patterns_to_gitignore`

Occurrences: 1

Context: ...            revision=revision,         )      def _add_sm_patterns_to_gitignore(self) -> None:         """Add SageMaker Checkpoin...

[View in documentation](trainer.py_docs.md)

### `_align_special_tokens`

Occurrences: 2

Context: ...ights"):             model.tie_weights()      def _align_special_tokens(self):         """         Aligns the special tok...

[View in documentation](trainer.py_docs.md)

### `_apply_liger_kernel_to_instance`

Occurrences: 3

Context: ...            from liger_kernel.transformers import _apply_liger_kernel_to_instance                  # Prepare kernel config - use pr...

[View in documentation](trainer.py_docs.md)

### `_deactivate_neftune`

Occurrences: 2

Context: ...andle = hook_handle         return model      def _deactivate_neftune(self, model):         """         Deactivates the...

[View in documentation](trainer.py_docs.md)

### `_determine_best_metric`

Occurrences: 2

Context: ...s_for_eval)             is_new_best_metric = self._determine_best_metric(metrics=metrics, trial=trial)              if sel...

[View in documentation](trainer.py_docs.md)

### `_evaluate`

Occurrences: 3

Context: ...          if args.eval_on_start:             self._evaluate(trial, ignore_keys_for_eval, skip_scheduler=True)...

[View in documentation](trainer.py_docs.md)

### `_finish_current_push`

Occurrences: 3

Context: ...t for the checkpoint to be uploaded.         self._finish_current_push()          # After training we make sure to retri...

[View in documentation](trainer.py_docs.md)

### `_fsdp_qlora_plugin_updates`

Occurrences: 2

Context: ...fsdp plugin for qlora if any                 self._fsdp_qlora_plugin_updates()                 if self.accelerator.mixed_preci...

[View in documentation](trainer.py_docs.md)

### `_get_collator_with_removed_columns`

Occurrences: 2

Context: ... dataset.remove_columns(ignored_columns)      def _get_collator_with_removed_columns(         self, data_collator: Callable, descripti...

[View in documentation](trainer.py_docs.md)

### `_get_dataloader`

Occurrences: 4

Context: ...     return RandomSampler(train_dataset)      def _get_dataloader(         self,         dataset: Dataset,         ...

[View in documentation](trainer.py_docs.md)

### `_get_eval_sampler`

Occurrences: 3

Context: ...             is_training=True,         )      def _get_eval_sampler(self, eval_dataset: Dataset) -> Optional[torch.ut...

[View in documentation](trainer.py_docs.md)

### `_get_fsdp_ckpt_kwargs`

Occurrences: 5

Context: ...e(model, classes_to_check)     return False   def _get_fsdp_ckpt_kwargs():     if "adapter_only" in list(inspect.signatur...

[View in documentation](trainer.py_docs.md)

### `_get_learning_rate`

Occurrences: 4

Context: ...er in examples.     from .trainer_pt_utils import _get_learning_rate, log_metrics, metrics_format, save_metrics, save_...

[View in documentation](trainer.py_docs.md)

### `_get_num_items_in_batch`

Occurrences: 3

Context: ...                        num_items_in_batch = self._get_num_items_in_batch([inputs], self.args.device)                      ...

[View in documentation](trainer.py_docs.md)

### `_get_output_dir`

Occurrences: 3

Context: ...        self.log(metrics)          run_dir = self._get_output_dir(trial)         checkpoints_sorted = self._sorted_...

[View in documentation](trainer.py_docs.md)

### `_get_train_sampler`

Occurrences: 2

Context: ...)         return remove_columns_collator      def _get_train_sampler(self, train_dataset: Optional[Dataset] = None) ->...

[View in documentation](trainer.py_docs.md)

### `_hp_search_setup`

Occurrences: 2

Context: ...dataloader")         return train_tokens      def _hp_search_setup(self, trial: Union["optuna.Trial", dict[str, Any]...

[View in documentation](trainer.py_docs.md)

### `_inner_training_loop`

Occurrences: 2

Context: ...op = find_executable_batch_size(             self._inner_training_loop, self._train_batch_size, args.auto_find_batch_siz...

[View in documentation](trainer.py_docs.md)

### `_is_attention_mask_causal`

Occurrences: 2

Context: ...}."             )          return inputs      def _is_attention_mask_causal(self, attention_mask):         """         Check ...

[View in documentation](trainer.py_docs.md)

### `_is_peft_model`

Occurrences: 14

Context: ...rate.utils import DeepSpeedSchedulerWrapper   def _is_peft_model(model):     if is_peft_available():         class...

[View in documentation](trainer.py_docs.md)

### `_issue_warnings_after_load`

Occurrences: 5

Context: ...              del state_dict                 self._issue_warnings_after_load(load_result)          # Load adapters following P...

[View in documentation](trainer.py_docs.md)

### `_load_best_model`

Occurrences: 2

Context: ...st_model_checkpoint is not None:             self._load_best_model()          # add remaining tr_loss         self._...

[View in documentation](trainer.py_docs.md)

### `_load_callback_state`

Occurrences: 2

Context: ...oint_args(self.args, self.state)             self._load_callback_state()             epochs_trained = int(self.state.glo...

[View in documentation](trainer.py_docs.md)

### `_load_from_checkpoint`

Occurrences: 3

Context: ...nd not self.is_fsdp_enabled:                 self._load_from_checkpoint(resume_from_checkpoint)             # In case of ...

[View in documentation](trainer.py_docs.md)

### `_load_optimizer_and_scheduler`

Occurrences: 2

Context: ... optimizer or scheduler states exist         self._load_optimizer_and_scheduler(resume_from_checkpoint)         self._load_scaler...

[View in documentation](trainer.py_docs.md)

### `_load_rng_state`

Occurrences: 3

Context: ...d_in_current_epoch == 0:                     self._load_rng_state(resume_from_checkpoint)              epoch_iterat...

[View in documentation](trainer.py_docs.md)

### `_load_scaler`

Occurrences: 2

Context: ...nd_scheduler(resume_from_checkpoint)         self._load_scaler(resume_from_checkpoint)          # important: at ...

[View in documentation](trainer.py_docs.md)

### `_maybe_log_save_evaluate`

Occurrences: 3

Context: ...state, self.control)                         self._maybe_log_save_evaluate(                             tr_loss,            ...

[View in documentation](trainer.py_docs.md)

### `_move_model_to_device`

Occurrences: 4

Context: ...Method.BITS_AND_BYTES         ):             self._move_model_to_device(model, args.device)          # Force n_gpu to 1 t...

[View in documentation](trainer.py_docs.md)

### `_nested_gather`

Occurrences: 2

Context: ...r all processes             tr_loss_scalar = self._nested_gather(tr_loss).mean().item()              # reset tr_lo...

[View in documentation](trainer.py_docs.md)

### `_prepare_context_parallel_inputs`

Occurrences: 2

Context: ...ervative and reject         return False      def _prepare_context_parallel_inputs(self, model, inputs: dict[str, Union[torch.Tensor...

[View in documentation](trainer.py_docs.md)

### `_prepare_input`

Occurrences: 5

Context: ...lf.args, self.state, self.control, logs)      def _prepare_input(self, data: Union[torch.Tensor, Any]) -> Union[to...

[View in documentation](trainer.py_docs.md)

### `_prepare_inputs`

Occurrences: 3

Context: ...rn data.to(**kwargs)         return data      def _prepare_inputs(self, inputs: dict[str, Union[torch.Tensor, Any]]...

[View in documentation](trainer.py_docs.md)

### `_push_from_checkpoint`

Occurrences: 2

Context: ...       if self.args.push_to_hub:             self._push_from_checkpoint(output_dir)          # Maybe delete some older ch...

[View in documentation](trainer.py_docs.md)

### `_remove_unused_columns`

Occurrences: 2

Context: ...abel", "label_ids"] + self.label_names))      def _remove_unused_columns(self, dataset: "datasets.Dataset", description: O...

[View in documentation](trainer.py_docs.md)

### `_report_to_hp_search`

Occurrences: 2

Context: ...elf.create_accelerator_and_postprocess()      def _report_to_hp_search(self, trial: Union["optuna.Trial", dict[str, Any]...

[View in documentation](trainer.py_docs.md)

### `_rotate_checkpoints`

Occurrences: 2

Context: ...etected in `_sorted_checkpoints`             self._rotate_checkpoints(use_mtime=True, output_dir=run_dir)      def _sav...

[View in documentation](trainer.py_docs.md)

### `_save`

Occurrences: 8

Context: ...   if self.args.should_save:                 self._save(output_dir, state_dict=state_dict)             Pa...

[View in documentation](trainer.py_docs.md)

### `_save_checkpoint`

Occurrences: 2

Context: ...    if self.control.should_save:             self._save_checkpoint(model, trial)             self.control = self.cal...

[View in documentation](trainer.py_docs.md)

### `_save_optimizer_and_scheduler`

Occurrences: 2

Context: ...  # Save optimizer and scheduler             self._save_optimizer_and_scheduler(output_dir)             self._save_scaler(output_...

[View in documentation](trainer.py_docs.md)

### `_save_rng_state`

Occurrences: 2

Context: ...ir)             # Save RNG state             self._save_rng_state(output_dir)          # Save the Trainer state    ...

[View in documentation](trainer.py_docs.md)

### `_save_scaler`

Occurrences: 2

Context: ...imizer_and_scheduler(output_dir)             self._save_scaler(output_dir)             # Save RNG state         ...

[View in documentation](trainer.py_docs.md)

### `_save_tpu`

Occurrences: 2

Context: ...    if is_torch_xla_available():             self._save_tpu(output_dir)         elif is_sagemaker_mp_enabled(...

[View in documentation](trainer.py_docs.md)

### `_set_signature_columns_if_needed`

Occurrences: 3

Context: ...tokens: {updated_tokens}."             )      def _set_signature_columns_if_needed(self):         if self._signature_columns is None...

[View in documentation](trainer.py_docs.md)

### `_sorted_checkpoints`

Occurrences: 5

Context: ...tput_dir(trial)         checkpoints_sorted = self._sorted_checkpoints(use_mtime=False, output_dir=run_dir)          # D...

[View in documentation](trainer.py_docs.md)

### `_tune_save_checkpoint`

Occurrences: 2

Context: ...elf.control.should_save:                     self._tune_save_checkpoint(checkpoint_dir=temp_checkpoint_dir)              ...

[View in documentation](trainer.py_docs.md)

### `_wrap_model`

Occurrences: 3

Context: ...        logger.warning_once(warning_str)      def _wrap_model(self, model, training=True, dataloader=None):    ...

[View in documentation](trainer.py_docs.md)

### `accelerate`

Occurrences: 21

Context: ...PeftModel  if is_accelerate_available():     from accelerate import Accelerator, skip_first_batches     from a...

[View in documentation](trainer.py_docs.md)

### `accelerate.state`

Occurrences: 1

Context: ...e import Accelerator, skip_first_batches     from accelerate.state import AcceleratorState     from accelerate.utils...

[View in documentation](trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 6

Context: ...accelerate.state import AcceleratorState     from accelerate.utils import (         DataLoaderConfiguration,        ...

[View in documentation](trainer.py_docs.md)

### `accelerate.utils.memory`

Occurrences: 1

Context: ...odel,         save_fsdp_optimizer,     )     from accelerate.utils.memory import clear_device_cache      if is_deepspeed_av...

[View in documentation](trainer.py_docs.md)

### `accelerator`

Occurrences: 86

Context: ...e of the `Trainer`         unwrapped_model = self.accelerator.unwrap_model(model)         # We also unwrap peft...

[View in documentation](trainer.py_docs.md)

### `accelerator_config`

Occurrences: 7

Context: ...        grad_acc_kwargs = {}         if self.args.accelerator_config.gradient_accumulation_kwargs is not None:        ...

[View in documentation](trainer.py_docs.md)

### `accept_exclude_frozen_parameters`

Occurrences: 2

Context: ..._16bit_weights_on_model_save` is True             accept_exclude_frozen_parameters = "exclude_frozen_parameters" in set(            ...

[View in documentation](trainer.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...odel.forward         if hasattr(unwrapped_model, "accepts_loss_kwargs"):             self.model_accepts_loss_kwargs = u...

[View in documentation](trainer.py_docs.md)

### `activation_checkpointing`

Occurrences: 4

Context: ...n             for param in ["limit_all_gathers", "activation_checkpointing"]:                 setattr(fsdp_plugin, param, se...

[View in documentation](trainer.py_docs.md)

### `active_adapter`

Occurrences: 14

Context: ...min PEFT versions             if (hasattr(model, "active_adapter") or hasattr(model, "active_adapters")) and hasat...

[View in documentation](trainer.py_docs.md)

### `active_adapters`

Occurrences: 10

Context: ...sattr(model, "active_adapter") or hasattr(model, "active_adapters")) and hasattr(                 model, "load_adap...

[View in documentation](trainer.py_docs.md)

### `active_peft_config`

Occurrences: 1

Context: ...wrap_policy              if isinstance(self.model.active_peft_config, PeftConfig):                 self.accelerator.st...

[View in documentation](trainer.py_docs.md)

### `adam_epsilon`

Occurrences: 2

Context: ..._beta1, args.adam_beta2),             "eps": args.adam_epsilon,         }          def setup_low_rank_optimizer(...

[View in documentation](trainer.py_docs.md)

### `adam_kwargs`

Occurrences: 14

Context: ...izer_kwargs = {"lr": args.learning_rate}          adam_kwargs = {             "betas": (args.adam_beta1, args.a...

[View in documentation](trainer.py_docs.md)

### `adapter_only`

Occurrences: 2

Context: ...turn False   def _get_fsdp_ckpt_kwargs():     if "adapter_only" in list(inspect.signature(save_fsdp_model).param...

[View in documentation](trainer.py_docs.md)

### `adapter_safe_weights_file`

Occurrences: 2

Context: ...me_from_checkpoint, ADAPTER_WEIGHTS_NAME)         adapter_safe_weights_file = os.path.join(resume_from_checkpoint, ADAPTER_SA...

[View in documentation](trainer.py_docs.md)

### `adapter_subdirs`

Occurrences: 4

Context: ... exist, they get saved in sub directories         adapter_subdirs = (             [                 folder_name    ...

[View in documentation](trainer.py_docs.md)

### `adapter_weights_file`

Occurrences: 2

Context: ...join(resume_from_checkpoint, CONFIG_NAME)         adapter_weights_file = os.path.join(resume_from_checkpoint, ADAPTER_WE...

[View in documentation](trainer.py_docs.md)

### `add_callback`

Occurrences: 4

Context: ...timizer, self.lr_scheduler         )         self.add_callback(PrinterCallback if self.args.disable_tqdm else DE...

[View in documentation](trainer.py_docs.md)

### `add_safe_globals`

Occurrences: 1

Context: ...able/notes/serialization.html#torch.serialization.add_safe_globals     # See: https://github.com/huggingface/acceler...

[View in documentation](trainer.py_docs.md)

### `additional_optim_kwargs`

Occurrences: 14

Context: ...= 32             optimizer_cls = None             additional_optim_kwargs = adam_kwargs             if "paged" in args.opti...

[View in documentation](trainer.py_docs.md)

### `all_eos_tokens`

Occurrences: 3

Context: ...  if model_has_generation_config:                 all_eos_tokens = [tokenizer.eos_token_id]                 if sel...

[View in documentation](trainer.py_docs.md)

### `all_gather`

Occurrences: 1

Context: ...       logs: dict[str, float] = {}              # all_gather + mean() to get average loss over all processes  ...

[View in documentation](trainer.py_docs.md)

### `all_inputs`

Occurrences: 6

Context: ...al_do_concat_batches, padding_index=-100)         all_inputs = EvalLoopContainer(self.args.eval_do_concat_batc...

[View in documentation](trainer.py_docs.md)

### `all_labels`

Occurrences: 8

Context: ...al_do_concat_batches, padding_index=-100)         all_labels = EvalLoopContainer(self.args.eval_do_concat_batc...

[View in documentation](trainer.py_docs.md)

### `all_linear`

Occurrences: 2

Context: ...ialize {optimizer_name} optimizer.")              all_linear = (                 isinstance(args.optim_target_...

[View in documentation](trainer.py_docs.md)

### `all_losses`

Occurrences: 11

Context: ...", None)          # Initialize containers         all_losses = EvalLoopContainer(self.args.eval_do_concat_batc...

[View in documentation](trainer.py_docs.md)

### `all_preds`

Occurrences: 8

Context: ...al_do_concat_batches, padding_index=-100)         all_preds = EvalLoopContainer(self.args.eval_do_concat_batc...

[View in documentation](trainer.py_docs.md)

### `alpha_init`

Occurrences: 2

Context: ...gs.update(                 {                     "alpha_init": float(optim_args.get("alpha_init", 0.98)),     ...

[View in documentation](trainer.py_docs.md)

### `apex.optimizers`

Occurrences: 1

Context: ...APEX_FUSED:             try:                 from apex.optimizers import FusedAdam                  optimizer_cls =...

[View in documentation](trainer.py_docs.md)

### `api_docs`

Occurrences: 1

Context: ...rom [tune.run](https://docs.ray.io/en/latest/tune/api_docs/execution.html#tune-run).                   If `r...

[View in documentation](trainer.py_docs.md)

### `apollo_optim_kwargs`

Occurrences: 3

Context: ...AYERWISE: APOLLOAdamW,             }              apollo_optim_kwargs = {                 "rank": int(optim_args.pop("r...

[View in documentation](trainer.py_docs.md)

### `apollo_torch`

Occurrences: 2

Context: ...tError(                     "You need to install `apollo_torch` in order to use APOLLO optimizers"              ...

[View in documentation](trainer.py_docs.md)

### `arg_attr`

Occurrences: 3

Context: ...n` within the checkpoint directory: "         for arg_attr, state_attr in attributes_map.items():           ...

[View in documentation](trainer.py_docs.md)

### `arg_value`

Occurrences: 4

Context: ...state_attr in attributes_map.items():             arg_value = getattr(training_args, arg_attr, None)         ...

[View in documentation](trainer.py_docs.md)

### `args`

Occurrences: 483

Context: ...             models.              </Tip>          args ([`TrainingArguments`], *optional*):             ...

[View in documentation](trainer.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...non_padding":                                 if "attention_mask" in inputs:                                     i...

[View in documentation](trainer.py_docs.md)

### `attributes_map`

Occurrences: 2

Context: ...args(self, training_args, trainer_state):         attributes_map = {             "logging_steps": "logging_steps",...

[View in documentation](trainer.py_docs.md)

### `auto_find_batch_size`

Occurrences: 8

Context: ...inner_training_loop, self._train_batch_size, args.auto_find_batch_size         )         if args.push_to_hub:           ...

[View in documentation](trainer.py_docs.md)

### `auto_wrap_policy`

Occurrences: 8

Context: ... make sure to use torch-xla >= 2.0.")             auto_wrap_policy = None             auto_wrapper_callable = None  ...

[View in documentation](trainer.py_docs.md)

### `auto_wrapper_callable`

Occurrences: 6

Context: ...)             auto_wrap_policy = None             auto_wrapper_callable = None             default_transformer_cls_names_...

[View in documentation](trainer.py_docs.md)

### `autocast_ctx`

Occurrences: 3

Context: ...      ctx_stack = contextlib.ExitStack()          autocast_ctx = self.autocast_smart_context_manager()         i...

[View in documentation](trainer.py_docs.md)

### `autocast_smart_context_manager`

Occurrences: 2

Context: ...ntextlib.ExitStack()          autocast_ctx = self.autocast_smart_context_manager()         if not isinstance(autocast_ctx, context...

[View in documentation](trainer.py_docs.md)

### `autotp_size`

Occurrences: 1

Context: ...eed_config.config.get("tensor_parallel", {}).get("autotp_size", 1)          # 3. Default fallback         retur...

[View in documentation](trainer.py_docs.md)

### `average_tokens_across_devices`

Occurrences: 2

Context: ...se outputs[0]          if (             self.args.average_tokens_across_devices             and (self.model_accepts_loss_kwargs o...

[View in documentation](trainer.py_docs.md)

### `axis_names`

Occurrences: 1

Context: ...h(np.array(range(num_devices)), (num_devices, 1), axis_names=("fsdp", "tensor")))         self.is_fsdp_xla_v1_...

[View in documentation](trainer.py_docs.md)

### `backend_obj`

Occurrences: 4

Context: ...       backend = HPSearchBackend(backend)         backend_obj = ALL_HYPERPARAMETER_SEARCH_BACKENDS[backend]()  ...

[View in documentation](trainer.py_docs.md)

### `backward_passes_per_step`

Occurrences: 1

Context: ...ed             return smp.DistributedModel(model, backward_passes_per_step=self.args.gradient_accumulation_steps)          #...

[View in documentation](trainer.py_docs.md)

### `base_model`

Occurrences: 9

Context: ...odel()             elif hasattr(unwrapped_model, "base_model") and hasattr(unwrapped_model.base_model, "model"...

[View in documentation](trainer.py_docs.md)

### `batch_eval_metrics`

Occurrences: 8

Context: ...ic values. *Note* When passing TrainingArgs with `batch_eval_metrics` set to             `True`, your compute_metrics ...

[View in documentation](trainer.py_docs.md)

### `batch_kwargs`

Occurrences: 4

Context: ...dient_state.end_of_dataloader                     batch_kwargs = {}                     batch_kwargs["losses"] =...

[View in documentation](trainer.py_docs.md)

### `batch_samples`

Occurrences: 13

Context: ...total_updates - 1) else remainder                 batch_samples, num_items_in_batch = self.get_batch_samples(epoc...

[View in documentation](trainer.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...tems in the entire accumulated             batch (batch_size * gradient_accumulation_steps) and returns the lo...

[View in documentation](trainer.py_docs.md)

### `best_adapter_model_path`

Occurrences: 3

Context: ...best_model_checkpoint, SAFE_WEIGHTS_NAME)         best_adapter_model_path = os.path.join(self.state.best_model_checkpoint, ...

[View in documentation](trainer.py_docs.md)

### `best_checkpoint_dir`

Occurrences: 4

Context: ...by process 0             # before we check if the best_checkpoint_dir exists             if is_torch_xla_available():  ...

[View in documentation](trainer.py_docs.md)

### `best_checkpoint_folder`

Occurrences: 2

Context: ...led():                 smp.barrier()              best_checkpoint_folder = f"{PREFIX_CHECKPOINT_DIR}-{self.state.best_glob...

[View in documentation](trainer.py_docs.md)

### `best_global_step`

Occurrences: 3

Context: ...veStrategy.EPOCH]:                     self.state.best_global_step = self.state.global_step                  is_new_...

[View in documentation](trainer.py_docs.md)

### `best_metric`

Occurrences: 5

Context: ....state.best_model_checkpoint} (score: {self.state.best_metric}).")         best_model_path = os.path.join(self....

[View in documentation](trainer.py_docs.md)

### `best_model_checkpoint`

Occurrences: 21

Context: ...    if args.load_best_model_at_end and self.state.best_model_checkpoint is not None:             self._load_best_model() ...

[View in documentation](trainer.py_docs.md)

### `best_model_index`

Occurrences: 2

Context: ...nt)) in checkpoints_sorted         ):             best_model_index = checkpoints_sorted.index(str(Path(self.state.be...

[View in documentation](trainer.py_docs.md)

### `best_model_path`

Occurrences: 4

Context: ...int} (score: {self.state.best_metric}).")         best_model_path = os.path.join(self.state.best_model_checkpoint, ...

[View in documentation](trainer.py_docs.md)

### `best_run`

Occurrences: 2

Context: ...objective is None else compute_objective          best_run = backend_obj.run(self, n_trials, direction, **kw...

[View in documentation](trainer.py_docs.md)

### `best_safe_adapter_model_path`

Occurrences: 3

Context: ...t_model_checkpoint, ADAPTER_WEIGHTS_NAME)         best_safe_adapter_model_path = os.path.join(self.state.best_model_checkpoint, ...

[View in documentation](trainer.py_docs.md)

### `best_safe_model_path`

Occurrences: 4

Context: ...tate.best_model_checkpoint, WEIGHTS_NAME)         best_safe_model_path = os.path.join(self.state.best_model_checkpoint, ...

[View in documentation](trainer.py_docs.md)

### `bitsandbytes`

Occurrences: 9

Context: ..._parameters, **optimizer_kwargs)              if "bitsandbytes" in str(optimizer_cls) and optimizer_kwargs.get("...

[View in documentation](trainer.py_docs.md)

### `bitsandbytes.optim`

Occurrences: 3

Context: ...   import bitsandbytes                  manager = bitsandbytes.optim.GlobalOptimManager.get_instance()                ...

[View in documentation](trainer.py_docs.md)

### `bnb_kwargs`

Occurrences: 3

Context: ...beta3"] = int(optim_args["t_beta3"])              bnb_kwargs = {"optim_bits": optim_bits}             if "rmsp...

[View in documentation](trainer.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...ign BOS         tokenizer_has_new_bos = tokenizer.bos_token_id != self.model.config.bos_token_id         if mode...

[View in documentation](trainer.py_docs.md)

### `broadcast_buffers`

Occurrences: 1

Context: ...cast_buffers is not None:                 kwargs["broadcast_buffers"] = self.args.ddp_broadcast_buffers              ...

[View in documentation](trainer.py_docs.md)

### `bucket_cap_mb`

Occurrences: 1

Context: ...ucket_cap_mb is not None:                 kwargs["bucket_cap_mb"] = self.args.ddp_bucket_cap_mb              if s...

[View in documentation](trainer.py_docs.md)

### `buffer_seq_dims`

Occurrences: 8

Context: ...ontiguous()              buffers = []             buffer_seq_dims = []              if "input_ids" in inputs:      ...

[View in documentation](trainer.py_docs.md)

### `cache_enabled`

Occurrences: 1

Context: ...ack      def autocast_smart_context_manager(self, cache_enabled: Optional[bool] = True):         """         A he...

[View in documentation](trainer.py_docs.md)

### `call_model_init`

Occurrences: 3

Context: ...el_init = model_init                 model = self.call_model_init()             else:                 raise Runtime...

[View in documentation](trainer.py_docs.md)

### `callback_data`

Occurrences: 3

Context: ...k                 ]                 for callback, callback_data in zip(duplicates, data):                     arg...

[View in documentation](trainer.py_docs.md)

### `callback_handler`

Occurrences: 29

Context: ...e else default_callbacks + callbacks         self.callback_handler = CallbackHandler(             callbacks, self.mo...

[View in documentation](trainer.py_docs.md)

### `can_return_loss`

Occurrences: 4

Context: ...SION,     PushInProgress,     PushToHubMixin,     can_return_loss,     check_torch_load_is_safe,     find_labels,  ...

[View in documentation](trainer.py_docs.md)

### `catch_warnings`

Occurrences: 9

Context: ...t_dir, OPTIMIZER_NAME))             with warnings.catch_warnings(record=True) as caught_warnings:                 ...

[View in documentation](trainer.py_docs.md)

### `caught_warnings`

Occurrences: 18

Context: ...     with warnings.catch_warnings(record=True) as caught_warnings:                 xm.save(self.lr_scheduler.state_...

[View in documentation](trainer.py_docs.md)

### `cb_name`

Occurrences: 4

Context: ..., ExportableState)             ]:                 cb_name = cb.__class__.__name__                 cb_state ...

[View in documentation](trainer.py_docs.md)

### `cb_state`

Occurrences: 3

Context: ...  cb_name = cb.__class__.__name__                 cb_state = cb.state()                 if isinstance(self.s...

[View in documentation](trainer.py_docs.md)

### `check_target_module_exists`

Occurrences: 2

Context: ...y,     TrainerMemoryTracker,     TrainOutput,     check_target_module_exists,     default_compute_objective,     denumpify_det...

[View in documentation](trainer.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 11

Context: ...ess,     PushToHubMixin,     can_return_loss,     check_torch_load_is_safe,     find_labels,     is_accelerate_available,   ...

[View in documentation](trainer.py_docs.md)

### `checkpoint`

Occurrences: 74

Context: ...rectory() as temp_checkpoint_dir:                 checkpoint = None                 if self.control.should_sav...

[View in documentation](trainer.py_docs.md)

### `checkpoint_dir`

Occurrences: 3

Context: ...e:                     self._tune_save_checkpoint(checkpoint_dir=temp_checkpoint_dir)                     checkpoi...

[View in documentation](trainer.py_docs.md)

### `checkpoint_file_exists`

Occurrences: 6

Context: ...ings(caught_warnings)             return          checkpoint_file_exists = (             glob.glob(os.path.join(checkpoint...

[View in documentation](trainer.py_docs.md)

### `checkpoint_folder`

Occurrences: 8

Context: ...f.model"          # Save model checkpoint         checkpoint_folder = f"{PREFIX_CHECKPOINT_DIR}-{self.state.global_st...

[View in documentation](trainer.py_docs.md)

### `checkpoint_module`

Occurrences: 2

Context: ...           from torch_xla.distributed.fsdp import checkpoint_module                 from torch_xla.distributed.fsdp.w...

[View in documentation](trainer.py_docs.md)

### `checkpoint_prefix`

Occurrences: 5

Context: ...orted_checkpoints(         self, output_dir=None, checkpoint_prefix=PREFIX_CHECKPOINT_DIR, use_mtime=False     ) -> l...

[View in documentation](trainer.py_docs.md)

### `checkpoint_push`

Occurrences: 2

Context: ...checkpoint_folder).name             )             checkpoint_push = upload_folder(                 repo_id=self.hub...

[View in documentation](trainer.py_docs.md)

### `checkpoint_rng_state`

Occurrences: 10

Context: ... return          with safe_globals():             checkpoint_rng_state = torch.load(rng_file)         random.setstate(ch...

[View in documentation](trainer.py_docs.md)

### `checkpoint_version`

Occurrences: 4

Context: ...nedConfig.from_json_file(config_file)             checkpoint_version = config.transformers_version             if chec...

[View in documentation](trainer.py_docs.md)

### `checkpoints_sorted`

Occurrences: 20

Context: ...    run_dir = self._get_output_dir(trial)         checkpoints_sorted = self._sorted_checkpoints(use_mtime=False, outpu...

[View in documentation](trainer.py_docs.md)

### `checkpoints_to_be_deleted`

Occurrences: 2

Context: ...n(checkpoints_sorted) - save_total_limit)         checkpoints_to_be_deleted = checkpoints_sorted[:number_of_checkpoints_to_de...

[View in documentation](trainer.py_docs.md)

### `ckpt`

Occurrences: 5

Context: ...   self.deepspeed = self.model_wrapped          # ckpt loading         if resume_from_checkpoint is not ...

[View in documentation](trainer.py_docs.md)

### `ckpt_path`

Occurrences: 2

Context: ...l.get_shard_metadata(),             }             ckpt_path = os.path.join(                 output_dir, f"ran...

[View in documentation](trainer.py_docs.md)

### `ckpt_prefix`

Occurrences: 1

Context: ...te_sharded_model_checkpoints(                     ckpt_prefix=os.path.join(output_dir, ""),                    ...

[View in documentation](trainer.py_docs.md)

### `ckpt_suffix`

Occurrences: 1

Context: ...os.path.join(output_dir, ""),                     ckpt_suffix=f"rank*-of-*-{WEIGHTS_NAME}",                    ...

[View in documentation](trainer.py_docs.md)

### `classes_to_check`

Occurrences: 4

Context: ...model(model):     if is_peft_available():         classes_to_check = (PeftModel,)         # Here we also check if th...

[View in documentation](trainer.py_docs.md)

### `clear_device_cache`

Occurrences: 2

Context: ...er,     )     from accelerate.utils.memory import clear_device_cache      if is_deepspeed_available():         from ac...

[View in documentation](trainer.py_docs.md)

### `clip_grad_norm_`

Occurrences: 1

Context: ...                    _grad_norm = self.accelerator.clip_grad_norm_(                                         model.pa...

[View in documentation](trainer.py_docs.md)

### `clip_master_grads`

Occurrences: 1

Context: ...                      _grad_norm = self.optimizer.clip_master_grads(args.max_grad_norm)                             e...

[View in documentation](trainer.py_docs.md)

### `collate_batch`

Occurrences: 1

Context: ...llator) and callable(getattr(self.data_collator, "collate_batch", None)):             raise TypeError("The `data_...

[View in documentation](trainer.py_docs.md)

### `collate_fn`

Occurrences: 1

Context: ...           "batch_size": batch_size,             "collate_fn": data_collator,             "num_workers": self....

[View in documentation](trainer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... import tempfile import time import warnings from collections.abc import Callable, Iterator, Mapping from functools...

[View in documentation](trainer.py_docs.md)

### `column_names`

Occurrences: 4

Context: ...lumns          ignored_columns = list(set(dataset.column_names) - set(signature_columns))         if len(ignored...

[View in documentation](trainer.py_docs.md)

### `commit_message`

Occurrences: 11

Context: ... not _internal_call:             self.push_to_hub(commit_message="Model save", revision=self.args.hub_revision)   ...

[View in documentation](trainer.py_docs.md)

### `compare_trainer_and_checkpoint_args`

Occurrences: 2

Context: ...not return None.")          return model      def compare_trainer_and_checkpoint_args(self, training_args, trainer_state):         attr...

[View in documentation](trainer.py_docs.md)

### `compensation_buffer_dtype`

Occurrences: 2

Context: ...nce_dtype", "float32")),                         "compensation_buffer_dtype": getattr(                             torch, opt...

[View in documentation](trainer.py_docs.md)

### `compute_loss`

Occurrences: 4

Context: ...ss_context_manager():                 loss = self.compute_loss(model, inputs, num_items_in_batch=num_items_in_ba...

[View in documentation](trainer.py_docs.md)

### `compute_loss_context_manager`

Occurrences: 4

Context: ...   return contextlib.nullcontext, inputs      def compute_loss_context_manager(self):         """         A helper wrapper to gr...

[View in documentation](trainer.py_docs.md)

### `compute_loss_func`

Occurrences: 13

Context: ...inner layers, dropout probabilities etc).         compute_loss_func (`Callable`, *optional*):             A function ...

[View in documentation](trainer.py_docs.md)

### `compute_metrics`

Occurrences: 16

Context: ...rs/trainer.py#L3618) used by [`Trainer`].         compute_metrics (`Callable[[EvalPrediction], Dict]`, *optional*):...

[View in documentation](trainer.py_docs.md)

### `compute_objective`

Occurrences: 7

Context: ...cs = metrics.copy()         self.objective = self.compute_objective(metrics)         if self.hp_search_backend == HPS...

[View in documentation](trainer.py_docs.md)

### `compute_result`

Occurrences: 4

Context: ...our compute_metrics function must take a boolean `compute_result` argument. This will be triggered             aft...

[View in documentation](trainer.py_docs.md)

### `compute_steps`

Occurrences: 1

Context: ...al, and save if given as ratio         self.state.compute_steps(args, max_steps)          # Activate gradient che...

[View in documentation](trainer.py_docs.md)

### `config_file`

Occurrences: 3

Context: ... is None:             model = self.model          config_file = os.path.join(resume_from_checkpoint, CONFIG_NAM...

[View in documentation](trainer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...equentialSampler  from . import __version__ from .configuration_utils import PreTrainedConfig from .data.data_collator ...

[View in documentation](trainer.py_docs.md)

### `consolidate_sharded_model_checkpoints`

Occurrences: 2

Context: ...           from torch_xla.distributed.fsdp import consolidate_sharded_model_checkpoints                  full_state_dict, _ = consolidate...

[View in documentation](trainer.py_docs.md)

### `context_manager`

Occurrences: 2

Context: ... to prepare          Returns:             tuple: (context_manager, prepared_inputs) where context_manager is either...

[View in documentation](trainer.py_docs.md)

### `contextlib`

Occurrences: 9

Context: ...scratch or finetune it on a new task. """  import contextlib import functools import glob import importlib.met...

[View in documentation](trainer.py_docs.md)

### `count_num_items_in_batch`

Occurrences: 2

Context: ...    """         num_items_in_batch = None         count_num_items_in_batch = (             len(batch_samples) > 0           ...

[View in documentation](trainer.py_docs.md)

### `cp_context`

Occurrences: 2

Context: ... Prepare buffers for context parallelism          cp_context, inputs = self._prepare_context_parallel_inputs(m...

[View in documentation](trainer.py_docs.md)

### `cp_enabled`

Occurrences: 1

Context: ...          and self.accelerator.parallelism_config.cp_enabled         ):             if hasattr(model, "config"...

[View in documentation](trainer.py_docs.md)

### `create_accelerator_and_postprocess`

Occurrences: 3

Context: ...n = False         self.model = model         self.create_accelerator_and_postprocess()          # memory metrics - must set up as earl...

[View in documentation](trainer.py_docs.md)

### `create_model_card`

Occurrences: 3

Context: ..._id         self.push_in_progress = None      def create_model_card(         self,         language: Optional[str] = ...

[View in documentation](trainer.py_docs.md)

### `create_optimizer`

Occurrences: 3

Context: ...izers`, or subclass and override this method (or `create_optimizer` and/or         `create_scheduler`) in a subclass...

[View in documentation](trainer.py_docs.md)

### `create_optimizer_and_scheduler`

Occurrences: 6

Context: ... "You should subclass `Trainer` and override the `create_optimizer_and_scheduler` method."             )         if is_torch_xla_a...

[View in documentation](trainer.py_docs.md)

### `create_or_update_model_card`

Occurrences: 1

Context: ...        self.accelerator.unwrap_model(self.model).create_or_update_model_card(self.args.output_dir)      def _push_from_checkpo...

[View in documentation](trainer.py_docs.md)

### `create_repo`

Occurrences: 2

Context: ...rom huggingface_hub import CommitInfo, ModelCard, create_repo, upload_folder from packaging import version from...

[View in documentation](trainer.py_docs.md)

### `create_scheduler`

Occurrences: 3

Context: ...his method (or `create_optimizer` and/or         `create_scheduler`) in a subclass.         """         self.create_...

[View in documentation](trainer.py_docs.md)

### `create_study`

Occurrences: 2

Context: ...: parameters from                   [optuna.study.create_study](https://optuna.readthedocs.io/en/stable/referenc...

[View in documentation](trainer.py_docs.md)

### `ctx_stack`

Occurrences: 3

Context: ...up together context managers.         """         ctx_stack = contextlib.ExitStack()          autocast_ctx = ...

[View in documentation](trainer.py_docs.md)

### `current_content`

Occurrences: 4

Context: ...o.local_dir, ".gitignore")) as f:                 current_content = f.read()         else:             current_cont...

[View in documentation](trainer.py_docs.md)

### `current_flos`

Occurrences: 6

Context: ... 0 every time flos need to be logged         self.current_flos = 0         self.hp_search_backend = None        ...

[View in documentation](trainer.py_docs.md)

### `current_gradient_accumulation_steps`

Occurrences: 2

Context: ...ation step has fewer batches                 self.current_gradient_accumulation_steps = len(batch_samples)                 for i, input...

[View in documentation](trainer.py_docs.md)

### `current_session_num_tokens`

Occurrences: 2

Context: ...       if start_time is not None:                 current_session_num_tokens = (                     self.state.num_input_toke...

[View in documentation](trainer.py_docs.md)

### `data`

Occurrences: 48

Context: ...ort version from torch import nn from torch.utils.data import DataLoader, Dataset, IterableDataset, Rand...

[View in documentation](trainer.py_docs.md)

### `data_collator`

Occurrences: 23

Context: ...guration_utils import PreTrainedConfig from .data.data_collator import DataCollator, DataCollatorWithPadding, def...

[View in documentation](trainer.py_docs.md)

### `data_ptr`

Occurrences: 1

Context: ...dding):                         skipped += sum({p.data_ptr(): p.numel() for p in module.parameters()}.values...

[View in documentation](trainer.py_docs.md)

### `data_seed`

Occurrences: 2

Context: ...oader_params}         )         dataloader_config.data_seed = self.args.data_seed          non_blocking = acc...

[View in documentation](trainer.py_docs.md)

### `dataloader`

Occurrences: 38

Context: ...elf.args.process_index                 )          dataloader = self.accelerator.prepare(DataLoader(dataset, **...

[View in documentation](trainer.py_docs.md)

### `dataloader_config`

Occurrences: 5

Context: ..., "even_batches", "use_seedable_sampler"]         dataloader_config = DataLoaderConfiguration(             **{param: ...

[View in documentation](trainer.py_docs.md)

### `dataloader_drop_last`

Occurrences: 1

Context: ...       dataloader_params["drop_last"] = self.args.dataloader_drop_last             dataloader_params["prefetch_factor"] ...

[View in documentation](trainer.py_docs.md)

### `dataloader_key`

Occurrences: 9

Context: ... None,         is_training: bool = False,         dataloader_key: Optional[str] = None,     ) -> DataLoader:      ...

[View in documentation](trainer.py_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...ta_collator,             "num_workers": self.args.dataloader_num_workers,             "pin_memory": self.args.dataloader_p...

[View in documentation](trainer.py_docs.md)

### `dataloader_params`

Occurrences: 8

Context: ....data_collator, description=description)          dataloader_params = {             "batch_size": batch_size,        ...

[View in documentation](trainer.py_docs.md)

### `dataloader_persistent_workers`

Occurrences: 3

Context: ...mory,             "persistent_workers": self.args.dataloader_persistent_workers,         }          if not isinstance(dataset, to...

[View in documentation](trainer.py_docs.md)

### `dataloader_pin_memory`

Occurrences: 3

Context: ..._num_workers,             "pin_memory": self.args.dataloader_pin_memory,             "persistent_workers": self.args.data...

[View in documentation](trainer.py_docs.md)

### `dataloader_prefetch_factor`

Occurrences: 1

Context: ... dataloader_params["prefetch_factor"] = self.args.dataloader_prefetch_factor             if is_training:                 datal...

[View in documentation](trainer.py_docs.md)

### `dataset_args`

Occurrences: 4

Context: ...aset: Union[str, list[str], None] = None,         dataset_args: Union[str, list[str], None] = None,     ):      ...

[View in documentation](trainer.py_docs.md)

### `dataset_metrics`

Occurrences: 2

Context: ..._dataset in eval_dataset.items():                 dataset_metrics = self.evaluate(                     eval_dataset...

[View in documentation](trainer.py_docs.md)

### `dataset_tags`

Occurrences: 4

Context: ...asks: Union[str, list[str], None] = None,         dataset_tags: Union[str, list[str], None] = None,         data...

[View in documentation](trainer.py_docs.md)

### `datasets`

Occurrences: 23

Context: ...sCallback  if is_datasets_available():     import datasets  if is_torch_xla_available():     import torch_xl...

[View in documentation](trainer.py_docs.md)

### `ddp_broadcast_buffers`

Occurrences: 2

Context: ....args.ddp_bucket_cap_mb              if self.args.ddp_broadcast_buffers is not None:                 kwargs["broadcast_bu...

[View in documentation](trainer.py_docs.md)

### `ddp_bucket_cap_mb`

Occurrences: 2

Context: ...sed_parameters"] = True              if self.args.ddp_bucket_cap_mb is not None:                 kwargs["bucket_cap_m...

[View in documentation](trainer.py_docs.md)

### `ddp_find_unused_parameters`

Occurrences: 2

Context: ...             kwargs = {}             if self.args.ddp_find_unused_parameters is not None:                 kwargs["find_unused_...

[View in documentation](trainer.py_docs.md)

### `ddp_handler`

Occurrences: 1

Context: ...p_broadcast_buffers              self.accelerator.ddp_handler = DistributedDataParallelKwargs(**kwargs)        ...

[View in documentation](trainer.py_docs.md)

### `debug_utils`

Occurrences: 1

Context: ...aCollatorWithPadding, default_data_collator from .debug_utils import DebugOption, DebugUnderflowOverflow from ....

[View in documentation](trainer.py_docs.md)

### `decay_parameters`

Occurrences: 5

Context: ..."(?:^|\.)norm(?:$|\.)", r"_norm(?:$|\.)"]         decay_parameters = get_parameter_names(model, [nn.LayerNorm], forb...

[View in documentation](trainer.py_docs.md)

### `decouple_lr`

Occurrences: 2

Context: ...         stable_adamw_kwargs = {                 "decouple_lr": bool(optim_args.pop("decouple_lr", False)),    ...

[View in documentation](trainer.py_docs.md)

### `deepspeed_config`

Occurrences: 3

Context: ...enabled         if self.is_deepspeed_enabled and (deepspeed_config := getattr(self.args, "hf_deepspeed_config", None...

[View in documentation](trainer.py_docs.md)

### `deepspeed_init`

Occurrences: 4

Context: ...mageProcessor from .integrations.deepspeed import deepspeed_init, deepspeed_load_checkpoint, is_deepspeed_availabl...

[View in documentation](trainer.py_docs.md)

### `deepspeed_load_checkpoint`

Occurrences: 3

Context: ...om .integrations.deepspeed import deepspeed_init, deepspeed_load_checkpoint, is_deepspeed_available from .integrations.tpu im...

[View in documentation](trainer.py_docs.md)

### `deepspeed_plugin`

Occurrences: 7

Context: ...r_config_process(self.args)             self.args.deepspeed_plugin = DeepSpeedPlugin(hf_ds_config=self.args.hf_deeps...

[View in documentation](trainer.py_docs.md)

### `default_callbacks`

Occurrences: 3

Context: ...zer_and_scheduler` method."             )         default_callbacks = DEFAULT_CALLBACKS + get_reporting_integration_c...

[View in documentation](trainer.py_docs.md)

### `default_collator`

Occurrences: 2

Context: ...      self.place_model_on_device = False          default_collator = (             DataCollatorWithPadding(processin...

[View in documentation](trainer.py_docs.md)

### `default_compute_objective`

Occurrences: 3

Context: ... TrainOutput,     check_target_module_exists,     default_compute_objective,     denumpify_detensorize,     enable_full_deter...

[View in documentation](trainer.py_docs.md)

### `default_data_collator`

Occurrences: 3

Context: ...tor import DataCollator, DataCollatorWithPadding, default_data_collator from .debug_utils import DebugOption, DebugUnderf...

[View in documentation](trainer.py_docs.md)

### `default_hp_search_backend`

Occurrences: 2

Context: ...search import ALL_HYPERPARAMETER_SEARCH_BACKENDS, default_hp_search_backend from .image_processing_utils import BaseImageProc...

[View in documentation](trainer.py_docs.md)

### `default_hp_space`

Occurrences: 1

Context: ...           )          self.hp_space = backend_obj.default_hp_space if hp_space is None else hp_space         self.hp...

[View in documentation](trainer.py_docs.md)

### `default_hp_space_optuna`

Occurrences: 1

Context: ... Will default to                 [`~trainer_utils.default_hp_space_optuna`] or [`~trainer_utils.default_hp_space_ray`]     ...

[View in documentation](trainer.py_docs.md)

### `default_hp_space_ray`

Occurrences: 1

Context: ...ils.default_hp_space_optuna`] or [`~trainer_utils.default_hp_space_ray`]                 depending on your backend.     ...

[View in documentation](trainer.py_docs.md)

### `default_label_names`

Occurrences: 2

Context: ..._to_inspect = self.model.base_model.model         default_label_names = find_labels(model_to_inspect.__class__)        ...

[View in documentation](trainer.py_docs.md)

### `default_transformer_cls_names_to_wrap`

Occurrences: 2

Context: ...         auto_wrapper_callable = None             default_transformer_cls_names_to_wrap = getattr(model, "_no_split_modules", None)      ...

[View in documentation](trainer.py_docs.md)

### `delay_optimizer_creation`

Occurrences: 4

Context: ...      DebugUnderflowOverflow(self.model)          delay_optimizer_creation = is_sagemaker_mp_enabled() or self.is_fsdp_xla_e...

[View in documentation](trainer.py_docs.md)

### `denumpify_detensorize`

Occurrences: 2

Context: ...module_exists,     default_compute_objective,     denumpify_detensorize,     enable_full_determinism,     find_executable...

[View in documentation](trainer.py_docs.md)

### `device_ids`

Occurrences: 1

Context: ...l.DistributedDataParallel(                 model, device_ids=[int(os.getenv("SMDATAPARALLEL_LOCAL_RANK"))]    ...

[View in documentation](trainer.py_docs.md)

### `disable_progress_bars`

Occurrences: 1

Context: ...oid polluting stdout                 hf_hub_utils.disable_progress_bars()                 return inner_training_loop(    ...

[View in documentation](trainer.py_docs.md)

### `disable_tqdm`

Occurrences: 1

Context: ...   self.add_callback(PrinterCallback if self.args.disable_tqdm else DEFAULT_PROGRESS_CALLBACK)          # Will b...

[View in documentation](trainer.py_docs.md)

### `dispatch_batches`

Occurrences: 1

Context: ...ig         dataloader_params = ["split_batches", "dispatch_batches", "even_batches", "use_seedable_sampler"]        ...

[View in documentation](trainer.py_docs.md)

### `distributed_broadcast_scalars`

Occurrences: 2

Context: ...WiseDummyOptimizer,     LengthGroupedSampler,     distributed_broadcast_scalars,     distributed_concat,     find_batch_size,    ...

[View in documentation](trainer.py_docs.md)

### `distributed_concat`

Occurrences: 2

Context: ...edSampler,     distributed_broadcast_scalars,     distributed_concat,     find_batch_size,     get_model_param_count, ...

[View in documentation](trainer.py_docs.md)

### `distributed_type`

Occurrences: 3

Context: ... - 1                         and self.accelerator.distributed_type != DistributedType.DEEPSPEED                     ...

[View in documentation](trainer.py_docs.md)

### `do_sync_step`

Occurrences: 3

Context: ...                    step += 1                     do_sync_step = (step + 1) % args.gradient_accumulation_steps =...

[View in documentation](trainer.py_docs.md)

### `do_train`

Occurrences: 3

Context: ...16_full_eval or args.bf16_full_eval) and not args.do_train)             or self.is_fsdp_xla_enabled         ...

[View in documentation](trainer.py_docs.md)

### `dp_process_index`

Occurrences: 1

Context: ...eMaker ModelParallel since there process_index is dp_process_index, not the global         # process index.         ...

[View in documentation](trainer.py_docs.md)

### `dp_world_size`

Occurrences: 4

Context: ...ates total batch size (micro_batch * grad_accum * dp_world_size).          Note: Only considers DP and TP (dp_wor...

[View in documentation](trainer.py_docs.md)

### `drop_last`

Occurrences: 1

Context: ...ampler_fn(dataset)             dataloader_params["drop_last"] = self.args.dataloader_drop_last             da...

[View in documentation](trainer.py_docs.md)

### `ds_plugin`

Occurrences: 6

Context: ...eepspeed import HfTrainerDeepSpeedConfig          ds_plugin = self.accelerator.state.deepspeed_plugin        ...

[View in documentation](trainer.py_docs.md)

### `dset_description`

Occurrences: 2

Context: ...         if len(ignored_columns) > 0:             dset_description = "" if description is None else f"in the {descri...

[View in documentation](trainer.py_docs.md)

### `dynamo_plugin`

Occurrences: 3

Context: ...erate.utils import TorchDynamoPlugin              dynamo_plugin = TorchDynamoPlugin(                 backend=self...

[View in documentation](trainer.py_docs.md)

### `effective_global_step`

Occurrences: 2

Context: ...self._total_loss_scalar += tr_loss.item()         effective_global_step = max(self.state.global_step, 0.001)  # Avoid Zer...

[View in documentation](trainer.py_docs.md)

### `either`

Occurrences: 8

Context: ..., # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. # See the License for the spe...

[View in documentation](trainer.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ...logits, labels, inputs                 torch.cuda.empty_cache()              # Gather all tensors and put them ...

[View in documentation](trainer.py_docs.md)

### `enable_full_determinism`

Occurrences: 3

Context: ...compute_objective,     denumpify_detensorize,     enable_full_determinism,     find_executable_batch_size,     get_last_che...

[View in documentation](trainer.py_docs.md)

### `enable_progress_bars`

Occurrences: 1

Context: ...            finally:                 hf_hub_utils.enable_progress_bars()         else:             return inner_training...

[View in documentation](trainer.py_docs.md)

### `end_of_dataloader`

Occurrences: 1

Context: ...   is_last_step = self.accelerator.gradient_state.end_of_dataloader                     batch_kwargs = {}            ...

[View in documentation](trainer.py_docs.md)

### `ensure_available`

Occurrences: 1

Context: ...ER_SEARCH_BACKENDS[backend]()         backend_obj.ensure_available()         self.hp_search_backend = backend       ...

[View in documentation](trainer.py_docs.md)

### `enter_context`

Occurrences: 1

Context: ...x, contextlib.nullcontext):             ctx_stack.enter_context(autocast_ctx)          return ctx_stack      def ...

[View in documentation](trainer.py_docs.md)

### `eos_token_id`

Occurrences: 21

Context: ... token.         tokenizer_has_new_eos = tokenizer.eos_token_id != self.model.config.eos_token_id         if mode...

[View in documentation](trainer.py_docs.md)

### `epoch`

Occurrences: 21

Context: ...manually set the seed of this `generator` at each epoch) or have a `set_epoch()` method that internally  ...

[View in documentation](trainer.py_docs.md)

### `epoch_based`

Occurrences: 5

Context: ...mples,             num_train_samples,             epoch_based,             len_dataloader,             max_step...

[View in documentation](trainer.py_docs.md)

### `epoch_dataloader`

Occurrences: 7

Context: ...ge(epochs_trained, num_train_epochs):             epoch_dataloader = train_dataloader             if hasattr(epoch_d...

[View in documentation](trainer.py_docs.md)

### `epoch_iterator`

Occurrences: 5

Context: ...ad_rng_state(resume_from_checkpoint)              epoch_iterator = iter(epoch_dataloader)             # We chunkif...

[View in documentation](trainer.py_docs.md)

### `epochs_trained`

Occurrences: 6

Context: ...ession = self.state.num_input_tokens_seen         epochs_trained = 0         steps_trained_in_current_epoch = 0   ...

[View in documentation](trainer.py_docs.md)

### `eval_accumulation_steps`

Occurrences: 2

Context: ... enough accumulation steps.             elif args.eval_accumulation_steps is not None and (step + 1) % args.eval_accumulati...

[View in documentation](trainer.py_docs.md)

### `eval_batch_size`

Occurrences: 6

Context: ...n LengthGroupedSampler(                 self.args.eval_batch_size,                 dataset=eval_dataset,           ...

[View in documentation](trainer.py_docs.md)

### `eval_bleu`

Occurrences: 1

Context: ...the metrics "bleu" will be named                 "eval_bleu" if the prefix is "eval" (default)          Retur...

[View in documentation](trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 5

Context: ...ble         self._memory_tracker.start()          eval_dataloader = self.get_eval_dataloader(eval_dataset)         ...

[View in documentation](trainer.py_docs.md)

### `eval_dataset`

Occurrences: 51

Context: ...ch from a list of elements of `train_dataset` or `eval_dataset`. Will             default to [`default_data_coll...

[View in documentation](trainer.py_docs.md)

### `eval_dataset_name`

Occurrences: 3

Context: ..., dict):             metrics = {}             for eval_dataset_name, _eval_dataset in eval_dataset.items():          ...

[View in documentation](trainer.py_docs.md)

### `eval_do_concat_batches`

Occurrences: 4

Context: ...         all_losses = EvalLoopContainer(self.args.eval_do_concat_batches, padding_index=-100)         all_preds = EvalLoop...

[View in documentation](trainer.py_docs.md)

### `eval_on_start`

Occurrences: 1

Context: ...(args, self.state, self.control)          if args.eval_on_start:             self._evaluate(trial, ignore_keys_fo...

[View in documentation](trainer.py_docs.md)

### `eval_set_kwargs`

Occurrences: 4

Context: ...dding_index=-100)          metrics = None         eval_set_kwargs = {}          # Will be useful when we have an it...

[View in documentation](trainer.py_docs.md)

### `eval_steps`

Occurrences: 2

Context: ...   "logging_steps": "logging_steps",             "eval_steps": "eval_steps",             "save_steps": "save_s...

[View in documentation](trainer.py_docs.md)

### `eval_strategy`

Occurrences: 5

Context: ... the function."                 )         if args.eval_strategy is not None and args.eval_strategy != "no" and ev...

[View in documentation](trainer.py_docs.md)

### `eval_use_gather_object`

Occurrences: 1

Context: ...self.gather_function, use_gather_object=self.args.eval_use_gather_object             )          # deepspeed and accelerate...

[View in documentation](trainer.py_docs.md)

### `evaluate`

Occurrences: 12

Context: ...le`, *optional*):             The model to train, evaluate or use for predictions. If not provided, a `model...

[View in documentation](trainer.py_docs.md)

### `evaluation_loop`

Occurrences: 3

Context: ...  start_time = time.time()          output = self.evaluation_loop(             eval_dataloader,             descrip...

[View in documentation](trainer.py_docs.md)

### `evaluation_mode`

Occurrences: 1

Context: ...       else self.accelerator.prepare_model(model, evaluation_mode=True)             )             self.model_prepar...

[View in documentation](trainer.py_docs.md)

### `even_batches`

Occurrences: 1

Context: ...r_params = ["split_batches", "dispatch_batches", "even_batches", "use_seedable_sampler"]         dataloader_conf...

[View in documentation](trainer.py_docs.md)

### `exclude_frozen_parameters`

Occurrences: 2

Context: ...e             accept_exclude_frozen_parameters = "exclude_frozen_parameters" in set(                 inspect.signature(self.m...

[View in documentation](trainer.py_docs.md)

### `exist_ok`

Occurrences: 6

Context: ...ve:             os.makedirs(self.args.output_dir, exist_ok=True)          if not callable(self.data_collator...

[View in documentation](trainer.py_docs.md)

### `existing_tags`

Occurrences: 3

Context: ...     # Append existing tags in `tags`             existing_tags = ModelCard.load(model_card_filepath).data.tags  ...

[View in documentation](trainer.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ... import DebugOption, DebugUnderflowOverflow from .feature_extraction_sequence_utils import SequenceFeatureExtractor from .feature_ext...

[View in documentation](trainer.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...uence_utils import SequenceFeatureExtractor from .feature_extraction_utils import FeatureExtractionMixin from .hyperparamete...

[View in documentation](trainer.py_docs.md)

### `find_batch_size`

Occurrences: 2

Context: ...ed_broadcast_scalars,     distributed_concat,     find_batch_size,     get_model_param_count,     get_module_class_...

[View in documentation](trainer.py_docs.md)

### `find_executable_batch_size`

Occurrences: 3

Context: ...ify_detensorize,     enable_full_determinism,     find_executable_batch_size,     get_last_checkpoint,     has_length,     loa...

[View in documentation](trainer.py_docs.md)

### `find_labels`

Occurrences: 2

Context: ...an_return_loss,     check_torch_load_is_safe,     find_labels,     is_accelerate_available,     is_apollo_torch...

[View in documentation](trainer.py_docs.md)

### `find_unused_parameters`

Occurrences: 4

Context: ...d_parameters is not None:                 kwargs["find_unused_parameters"] = self.args.ddp_find_unused_parameters         ...

[View in documentation](trainer.py_docs.md)

### `finetuned_from`

Occurrences: 4

Context: ...        model_name: Optional[str] = None,         finetuned_from: Optional[str] = None,         tasks: Union[str, ...

[View in documentation](trainer.py_docs.md)

### `floating_point_ops`

Occurrences: 4

Context: ...                  self.current_flos += float(self.floating_point_ops(inputs))                      if do_sync_step:   ...

[View in documentation](trainer.py_docs.md)

### `folder_name`

Occurrences: 11

Context: ...          any(                 FSDP_MODEL_NAME in folder_name                 for folder_name in os.listdir(res...

[View in documentation](trainer.py_docs.md)

### `folder_path`

Occurrences: 3

Context: ...           repo_id=self.hub_model_id,             folder_path=output_dir,             commit_message=commit_mes...

[View in documentation](trainer.py_docs.md)

### `forbidden_name_patterns`

Occurrences: 2

Context: ...ias', or variation of 'norm')         """         forbidden_name_patterns = [r"bias", r"layernorm", r"rmsnorm", r"(?:^|\.)n...

[View in documentation](trainer.py_docs.md)

### `format_kwargs`

Occurrences: 2

Context: ...    type=dataset.format["type"], columns=columns, format_kwargs=dataset.format["format_kwargs"]             )    ...

[View in documentation](trainer.py_docs.md)

### `forward_params`

Occurrences: 2

Context: ...del.accepts_loss_kwargs         else:             forward_params = inspect.signature(unwrapped_model.forward).para...

[View in documentation](trainer.py_docs.md)

### `found`

Occurrences: 13

Context: ...] and returns it.          If the callback is not found, returns `None` (and no error is raised).        ...

[View in documentation](trainer.py_docs.md)

### `free_memory`

Occurrences: 2

Context: ...peed` must be set")              self.accelerator.free_memory()              # Rebuild the deepspeed config to ...

[View in documentation](trainer.py_docs.md)

### `from_directory`

Occurrences: 1

Context: ...                 checkpoint = ray.tune.Checkpoint.from_directory(temp_checkpoint_dir)                 metrics["obj...

[View in documentation](trainer.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...nfig_file):             config = PreTrainedConfig.from_json_file(config_file)             checkpoint_version = con...

[View in documentation](trainer.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ... we dont need it as it is handled by transformers from_pretrained and also it goes into DDP based preparation.     ...

[View in documentation](trainer.py_docs.md)

### `from_trainer`

Occurrences: 1

Context: ...(tag)          training_summary = TrainingSummary.from_trainer(             self,             language=language,...

[View in documentation](trainer.py_docs.md)

### `fsdp_auto_wrap_policy`

Occurrences: 2

Context: ...ftConfig             from peft.utils.other import fsdp_auto_wrap_policy              if isinstance(self.model.active_peft...

[View in documentation](trainer.py_docs.md)

### `fsdp_config`

Occurrences: 8

Context: ...       )          self.is_fsdp_xla_enabled = args.fsdp_config["xla"]         if len(args.fsdp) > 0:            ...

[View in documentation](trainer.py_docs.md)

### `fsdp_kwargs`

Occurrences: 2

Context: ...former_cls_to_wrap,                 )             fsdp_kwargs = self.args.xla_fsdp_config             if self.a...

[View in documentation](trainer.py_docs.md)

### `fsdp_plugin`

Occurrences: 20

Context: ..._fsdp_enabled and (getattr(self.accelerator.state.fsdp_plugin, "fsdp_version", 1) == 2)         if is_fsdp2:   ...

[View in documentation](trainer.py_docs.md)

### `fsdp_plugin_args`

Occurrences: 2

Context: ...          fsdp_plugin = None         if self.args.fsdp_plugin_args is not None:             from accelerate.utils im...

[View in documentation](trainer.py_docs.md)

### `fsdp_transformer_layer_cls_to_wrap`

Occurrences: 3

Context: ...ttr(model, "_no_split_modules", None)             fsdp_transformer_layer_cls_to_wrap = self.args.fsdp_config.get(                 "tra...

[View in documentation](trainer.py_docs.md)

### `fsdp_version`

Occurrences: 1

Context: ...and (getattr(self.accelerator.state.fsdp_plugin, "fsdp_version", 1) == 2)         if is_fsdp2:             delay...

[View in documentation](trainer.py_docs.md)

### `full_determinism`

Occurrences: 2

Context: ...ble_full_determinism(self.args.seed) if self.args.full_determinism else set_seed(self.args.seed)          self.hp_na...

[View in documentation](trainer.py_docs.md)

### `full_state_dict`

Occurrences: 3

Context: ...lidate_sharded_model_checkpoints                  full_state_dict, _ = consolidate_sharded_model_checkpoints(      ...

[View in documentation](trainer.py_docs.md)

### `functools`

Occurrences: 6

Context: ...e it on a new task. """  import contextlib import functools import glob import importlib.metadata import insp...

[View in documentation](trainer.py_docs.md)

### `galore_optim_kwargs`

Occurrences: 2

Context: ...WISE: GaLoreAdafactor,             }              galore_optim_kwargs = {                 "rank": int(optim_args.pop("r...

[View in documentation](trainer.py_docs.md)

### `galore_torch`

Occurrences: 2

Context: ...tError(                     "You need to install `galore_torch` in order to use GaLore optimizers"              ...

[View in documentation](trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 4

Context: ... After all calls to `.gather_function`, reset to `gather_for_metrics`:         self.gather_function = self.accelerator...

[View in documentation](trainer.py_docs.md)

### `gather_function`

Occurrences: 10

Context: ...losses is not None:                 losses = self.gather_function(losses.repeat(batch_size))                 all_lo...

[View in documentation](trainer.py_docs.md)

### `gather_if_shard`

Occurrences: 1

Context: ... opt_state_dict = self.optimizer.local_state_dict(gather_if_shard=False)             smp.barrier()             if s...

[View in documentation](trainer.py_docs.md)

### `gc_after_trial`

Occurrences: 1

Context: ... and also the parameters `timeout`, `n_jobs` and `gc_after_trial` from                   [optuna.study.Study.optim...

[View in documentation](trainer.py_docs.md)

### `generation_config`

Occurrences: 19

Context: ...ation_config = (             hasattr(self.model, "generation_config") and self.model.generation_config is not None   ...

[View in documentation](trainer.py_docs.md)

### `get_arrays`

Occurrences: 4

Context: ...m back on the CPU         all_losses = all_losses.get_arrays()         all_preds = all_preds.get_arrays()     ...

[View in documentation](trainer.py_docs.md)

### `get_base_model`

Occurrences: 11

Context: ...rnel_config)                 elif hasattr(model, "get_base_model") and isinstance(model.get_base_model(), PreTrain...

[View in documentation](trainer.py_docs.md)

### `get_batch_samples`

Occurrences: 2

Context: ...         batch_samples, num_items_in_batch = self.get_batch_samples(epoch_iterator, num_batches, args.device)        ...

[View in documentation](trainer.py_docs.md)

### `get_context`

Occurrences: 1

Context: ...mport ray.tune                  run_id = ray.tune.get_context().get_trial_id()             elif self.hp_search_...

[View in documentation](trainer.py_docs.md)

### `get_decay_parameter_names`

Occurrences: 2

Context: ...num_training_steps, optimizer=optimizer)      def get_decay_parameter_names(self, model) -> list[str]:         """         Ge...

[View in documentation](trainer.py_docs.md)

### `get_eval_dataloader`

Occurrences: 2

Context: ...t)         else:             return None      def get_eval_dataloader(self, eval_dataset: Optional[Union[str, Dataset]]...

[View in documentation](trainer.py_docs.md)

### `get_global_grad_norm`

Occurrences: 1

Context: ...                                grad_norm = model.get_global_grad_norm()                                 # In some cases...

[View in documentation](trainer.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...    embeddings = unwrapped_model.base_model.model.get_input_embeddings()         else:             embeddings = unwrappe...

[View in documentation](trainer.py_docs.md)

### `get_instance`

Occurrences: 1

Context: ...  manager = bitsandbytes.optim.GlobalOptimManager.get_instance()                  skipped = 0                 fo...

[View in documentation](trainer.py_docs.md)

### `get_last_checkpoint`

Occurrences: 2

Context: ..._determinism,     find_executable_batch_size,     get_last_checkpoint,     has_length,     load_sharded_checkpoint,    ...

[View in documentation](trainer.py_docs.md)

### `get_learning_rates`

Occurrences: 1

Context: ...f.model.parameters() if p.requires_grad)      def get_learning_rates(self):         """         Returns the learning r...

[View in documentation](trainer.py_docs.md)

### `get_linear_schedule_with_warmup`

Occurrences: 1

Context: ...your             model and a scheduler given by [`get_linear_schedule_with_warmup`] controlled by `args`.         optimizer_cls_and...

[View in documentation](trainer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...YPE_CHECKING:     import optuna  logger = logging.get_logger(__name__)   # Name of the files used for checkpoi...

[View in documentation](trainer.py_docs.md)

### `get_model_param_count`

Occurrences: 2

Context: ...     distributed_concat,     find_batch_size,     get_model_param_count,     get_module_class_from_name,     get_paramete...

[View in documentation](trainer.py_docs.md)

### `get_module_class_from_name`

Occurrences: 2

Context: ...  find_batch_size,     get_model_param_count,     get_module_class_from_name,     get_parameter_names,     nested_detach,     ...

[View in documentation](trainer.py_docs.md)

### `get_num_trainable_parameters`

Occurrences: 1

Context: ...ptimizer)          return self.optimizer      def get_num_trainable_parameters(self):         """         Get the number of trai...

[View in documentation](trainer.py_docs.md)

### `get_optimizer_cls_and_kwargs`

Occurrences: 4

Context: ...           optimizer_cls, optimizer_kwargs = self.get_optimizer_cls_and_kwargs(self.args, opt_model)              # Overwrite `p...

[View in documentation](trainer.py_docs.md)

### `get_optimizer_group`

Occurrences: 1

Context: ...or group in self.optimizer.param_groups]      def get_optimizer_group(self, param: Optional[Union[str, torch.nn.paramet...

[View in documentation](trainer.py_docs.md)

### `get_parameter_names`

Occurrences: 2

Context: ..._param_count,     get_module_class_from_name,     get_parameter_names,     nested_detach,     nested_xla_mesh_reduce,  ...

[View in documentation](trainer.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...el depending on the node         log_level = args.get_process_log_level()         logging.set_verbosity(log_level)       ...

[View in documentation](trainer.py_docs.md)

### `get_reporting_integration_callbacks`

Occurrences: 2

Context: ... ruff: isort: off from .integrations import (     get_reporting_integration_callbacks, )  # ruff: isort: on  import huggingface_hub.uti...

[View in documentation](trainer.py_docs.md)

### `get_rng_state`

Occurrences: 7

Context: ...ndom.get_state(),             "cpu": torch.random.get_rng_state(),         }         if torch.cuda.is_available()...

[View in documentation](trainer.py_docs.md)

### `get_rng_state_all`

Occurrences: 5

Context: ...           rng_states["cuda"] = torch.cuda.random.get_rng_state_all()             else:                 rng_states["c...

[View in documentation](trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...ING_NAMES, ) from .optimization import Adafactor, get_scheduler from .processing_utils import ProcessorMixin from...

[View in documentation](trainer.py_docs.md)

### `get_shard_metadata`

Occurrences: 2

Context: ...                     "shard_metadata": self.model.get_shard_metadata(),                 }                 xm.save(    ...

[View in documentation](trainer.py_docs.md)

### `get_state`

Occurrences: 1

Context: ...random.getstate(),             "numpy": np.random.get_state(),             "cpu": torch.random.get_rng_state(...

[View in documentation](trainer.py_docs.md)

### `get_state_dict`

Occurrences: 2

Context: ...e):                 state_dict = self.accelerator.get_state_dict(self.model)                 if self.args.should_s...

[View in documentation](trainer.py_docs.md)

### `get_test_dataloader`

Occurrences: 2

Context: ...dataloader_key=dataloader_key,         )      def get_test_dataloader(self, test_dataset: Dataset) -> DataLoader:      ...

[View in documentation](trainer.py_docs.md)

### `get_total_train_batch_size`

Occurrences: 2

Context: ...  # 3. Default fallback         return 1      def get_total_train_batch_size(self, args) -> int:         """Calculates total b...

[View in documentation](trainer.py_docs.md)

### `get_tp_size`

Occurrences: 2

Context: ...eval=ignore_keys_for_eval,             )      def get_tp_size(self) -> int:         """Get the tensor parallel ...

[View in documentation](trainer.py_docs.md)

### `get_train_dataloader`

Occurrences: 2

Context: ...: dataloader}          return dataloader      def get_train_dataloader(self) -> DataLoader:         """         Returns ...

[View in documentation](trainer.py_docs.md)

### `get_trial_id`

Occurrences: 1

Context: ...                  run_id = ray.tune.get_context().get_trial_id()             elif self.hp_search_backend == HPSe...

[View in documentation](trainer.py_docs.md)

### `get_warmup_steps`

Occurrences: 1

Context: ...mizer,                 num_warmup_steps=self.args.get_warmup_steps(num_training_steps),                 num_training...

[View in documentation](trainer.py_docs.md)

### `git_add`

Occurrences: 1

Context: ...              f.write(content)          self.repo.git_add(".gitignore")          # avoid race condition wit...

[View in documentation](trainer.py_docs.md)

### `git_commit`

Occurrences: 1

Context: ... self.repo.is_repo_clean():             self.repo.git_commit("Add *.sagemaker patterns to .gitignore.")       ...

[View in documentation](trainer.py_docs.md)

### `git_push`

Occurrences: 1

Context: ...r patterns to .gitignore.")             self.repo.git_push()      def create_accelerator_and_postprocess(sel...

[View in documentation](trainer.py_docs.md)

### `glob`

Occurrences: 6

Context: ...k. """  import contextlib import functools import glob import importlib.metadata import inspect import j...

[View in documentation](trainer.py_docs.md)

### `glob_checkpoints`

Occurrences: 2

Context: ...       ordering_and_checkpoint_path = []          glob_checkpoints = [str(x) for x in Path(output_dir).glob(f"{check...

[View in documentation](trainer.py_docs.md)

### `global`

Occurrences: 5

Context: ...at the function needs to calculate and return the global summary             statistics rather than accumu...

[View in documentation](trainer.py_docs.md)

### `global_runtime_device_count`

Occurrences: 1

Context: ...t be used in FSDPv2.             num_devices = xr.global_runtime_device_count()             xs.set_global_mesh(xs.Mesh(np.array...

[View in documentation](trainer.py_docs.md)

### `global_step`

Occurrences: 20

Context: ...kpoint_dir, f"{PREFIX_CHECKPOINT_DIR}-{self.state.global_step}")         self.save_model(output_dir, _internal_...

[View in documentation](trainer.py_docs.md)

### `grad_acc_kwargs`

Occurrences: 4

Context: ...`Accelerator` to do gradient accumulation         grad_acc_kwargs = {}         if self.args.accelerator_config.grad...

[View in documentation](trainer.py_docs.md)

### `grad_accum`

Occurrences: 1

Context: ...    """Calculates total batch size (micro_batch * grad_accum * dp_world_size).          Note: Only considers D...

[View in documentation](trainer.py_docs.md)

### `grad_norm`

Occurrences: 14

Context: ...ate.global_step         model.zero_grad()         grad_norm: Optional[float] = None         learning_rate = N...

[View in documentation](trainer.py_docs.md)

### `grad_norm_context`

Occurrences: 3

Context: ...            else:                                 grad_norm_context = contextlib.nullcontext                         ...

[View in documentation](trainer.py_docs.md)

### `gradient_accumulation_kwargs`

Occurrences: 4

Context: ...args = {}         if self.args.accelerator_config.gradient_accumulation_kwargs is not None:             grad_acc_kwargs = self.a...

[View in documentation](trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 22

Context: ...ntire accumulated             batch (batch_size * gradient_accumulation_steps) and returns the loss. For example, see the defau...

[View in documentation](trainer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ... gradient checkpointing if needed         if args.gradient_checkpointing:             self.model.gradient_checkpointing_en...

[View in documentation](trainer.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...gs.gradient_checkpointing:             self.model.gradient_checkpointing_enable(gradient_checkpointing_kwargs=args.gradient_check...

[View in documentation](trainer.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 2

Context: ...         self.model.gradient_checkpointing_enable(gradient_checkpointing_kwargs=args.gradient_checkpointing_kwargs)          mode...

[View in documentation](trainer.py_docs.md)

### `gradient_clipping`

Occurrences: 2

Context: ...g_signal_decay_rate", 0.1)),                     "gradient_clipping": float(optim_args.get("gradient_clipping", 1.0))...

[View in documentation](trainer.py_docs.md)

### `gradient_state`

Occurrences: 3

Context: ...nc_gradients                     self.accelerator.gradient_state._set_sync_gradients(do_sync_step)                ...

[View in documentation](trainer.py_docs.md)

### `greater_is_better`

Occurrences: 2

Context: ...c              operator = np.greater if self.args.greater_is_better else np.less              if self.state.best_metr...

[View in documentation](trainer.py_docs.md)

### `grokadamw`

Occurrences: 3

Context: ...                 raise ValueError("Please install grokadamw with `pip install grokadamw`")              from ...

[View in documentation](trainer.py_docs.md)

### `grokking_signal_decay_rate`

Occurrences: 2

Context: ...tim_args.get("gamma", 0.1)),                     "grokking_signal_decay_rate": float(optim_args.get("grokking_signal_decay_rat...

[View in documentation](trainer.py_docs.md)

### `group_by_length`

Occurrences: 4

Context: ....utils.data.IterableDataset)             and args.group_by_length         ):             raise ValueError("the `--g...

[View in documentation](trainer.py_docs.md)

### `has_been_loaded`

Occurrences: 4

Context: ...t_safe_adapter_model_path)         ):             has_been_loaded = True             if is_sagemaker_mp_enabled(): ...

[View in documentation](trainer.py_docs.md)

### `has_labels`

Occurrences: 4

Context: ...labels (each being optional).         """         has_labels = False if len(self.label_names) == 0 else all(in...

[View in documentation](trainer.py_docs.md)

### `has_length`

Occurrences: 8

Context: ...ecutable_batch_size,     get_last_checkpoint,     has_length,     load_sharded_checkpoint,     neftune_post_fo...

[View in documentation](trainer.py_docs.md)

### `has_warning`

Occurrences: 4

Context: ...   "save_steps": "save_steps",         }          has_warning = False         warning_str = "Warning: The follo...

[View in documentation](trainer.py_docs.md)

### `hf_deepspeed_config`

Occurrences: 5

Context: ...t HfTrainerDeepSpeedConfig              self.args.hf_deepspeed_config = HfTrainerDeepSpeedConfig(self.args.deepspeed)  ...

[View in documentation](trainer.py_docs.md)

### `hf_device_map`

Occurrences: 3

Context: ...model_parallel = False         if getattr(model, "hf_device_map", None) is not None:             devices = [devic...

[View in documentation](trainer.py_docs.md)

### `hf_ds_config`

Occurrences: 6

Context: ...     self.args.deepspeed_plugin = DeepSpeedPlugin(hf_ds_config=self.args.hf_deepspeed_config)              # Fro...

[View in documentation](trainer.py_docs.md)

### `hf_hub_utils`

Occurrences: 3

Context: ... ruff: isort: on  import huggingface_hub.utils as hf_hub_utils import numpy as np import safetensors.torch impor...

[View in documentation](trainer.py_docs.md)

### `hf_quantizer`

Occurrences: 8

Context: ...supports_training = (             getattr(model, "hf_quantizer", None) is not None and model.hf_quantizer.is_tra...

[View in documentation](trainer.py_docs.md)

### `hook_handle`

Occurrences: 2

Context: ...ne_noise_alpha = self.neftune_noise_alpha         hook_handle = embeddings.register_forward_hook(neftune_post_f...

[View in documentation](trainer.py_docs.md)

### `hp_name`

Occurrences: 7

Context: ...inism else set_seed(self.args.seed)          self.hp_name = None         self.deepspeed = None         self...

[View in documentation](trainer.py_docs.md)

### `hp_search_backend`

Occurrences: 17

Context: ...logged         self.current_flos = 0         self.hp_search_backend = None          model_to_inspect = self.model    ...

[View in documentation](trainer.py_docs.md)

### `hp_space`

Occurrences: 6

Context: ...HPSearchBackend.OPTUNA:             params = self.hp_space(trial)         elif self.hp_search_backend == HPS...

[View in documentation](trainer.py_docs.md)

### `hub_always_push`

Occurrences: 2

Context: ...d the last push, we don't do this one unless args.hub_always_push=True.         if not self.args.hub_always_push an...

[View in documentation](trainer.py_docs.md)

### `hub_model_id`

Occurrences: 12

Context: ... repo and output directory if needed         self.hub_model_id = None         if self.args.push_to_hub:         ...

[View in documentation](trainer.py_docs.md)

### `hub_private_repo`

Occurrences: 1

Context: ...te_repo(repo_name, token=token, private=self.args.hub_private_repo, exist_ok=True)         self.hub_model_id = repo_...

[View in documentation](trainer.py_docs.md)

### `hub_revision`

Occurrences: 4

Context: ...b(commit_message="Model save", revision=self.args.hub_revision)      def _save_tpu(self, output_dir: Optional[st...

[View in documentation](trainer.py_docs.md)

### `hub_strategy`

Occurrences: 3

Context: ... if not self.is_world_process_zero() or self.args.hub_strategy == HubStrategy.END:             return         # ...

[View in documentation](trainer.py_docs.md)

### `hub_token`

Occurrences: 4

Context: ...token = token if token is not None else self.args.hub_token         repo_url = create_repo(repo_name, token=t...

[View in documentation](trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...tegration_callbacks, )  # ruff: isort: on  import huggingface_hub.utils as hf_hub_utils import numpy as np import s...

[View in documentation](trainer.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...tegration_callbacks, )  # ruff: isort: on  import huggingface_hub.utils as hf_hub_utils import numpy as np import safeten...

[View in documentation](trainer.py_docs.md)

### `hyperparameter_search`

Occurrences: 2

Context: ...raction_utils import FeatureExtractionMixin from .hyperparameter_search import ALL_HYPERPARAMETER_SEARCH_BACKENDS, defaul...

[View in documentation](trainer.py_docs.md)

### `ignore_data_skip`

Occurrences: 3

Context: ...m_update_steps_per_epoch)             if not args.ignore_data_skip:                 steps_trained_in_current_epoch =...

[View in documentation](trainer.py_docs.md)

### `ignore_errors`

Occurrences: 2

Context: ...t")                     shutil.rmtree(checkpoint, ignore_errors=True)          self.control = self.callback_handl...

[View in documentation](trainer.py_docs.md)

### `ignore_keys`

Occurrences: 23

Context: ...scheduler=False):         metrics = self.evaluate(ignore_keys=ignore_keys_for_eval)         self._report_to_hp_...

[View in documentation](trainer.py_docs.md)

### `ignore_keys_for_eval`

Occurrences: 14

Context: ...una.Trial", dict[str, Any], None] = None,         ignore_keys_for_eval: Optional[list[str]] = None,     ):         """  ...

[View in documentation](trainer.py_docs.md)

### `ignore_patterns`

Occurrences: 2

Context: ...oken,             run_as_future=True,             ignore_patterns=["_*", f"{PREFIX_CHECKPOINT_DIR}-*"],            ...

[View in documentation](trainer.py_docs.md)

### `ignored_columns`

Occurrences: 6

Context: ...nature_columns = self._signature_columns          ignored_columns = list(set(dataset.column_names) - set(signature_...

[View in documentation](trainer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..._SEARCH_BACKENDS, default_hp_search_backend from .image_processing_utils import BaseImageProcessor from .integrations.deep...

[View in documentation](trainer.py_docs.md)

### `implicit_replication`

Occurrences: 4

Context: ...rom torch.distributed._tensor.experimental import implicit_replication                                      grad_norm_co...

[View in documentation](trainer.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ilable,     logging,     strtobool, ) from .utils.import_utils import requires from .utils.quantization_config i...

[View in documentation](trainer.py_docs.md)

### `importlib.metadata`

Occurrences: 5

Context: ...rt contextlib import functools import glob import importlib.metadata import inspect import json import math import os ...

[View in documentation](trainer.py_docs.md)

### `include_for_metrics`

Occurrences: 5

Context: ...nput(inputs[main_input_name]) if "inputs" in args.include_for_metrics else None             )              if is_torch_...

[View in documentation](trainer.py_docs.md)

### `include_num_input_tokens_seen`

Occurrences: 3

Context: ...s(do_sync_step)                      if self.args.include_num_input_tokens_seen != "no":                         main_input_name ...

[View in documentation](trainer.py_docs.md)

### `index_file`

Occurrences: 3

Context: ...arded checkpoints if we have an index         for index_file in [WEIGHTS_INDEX_NAME, SAFE_WEIGHTS_INDEX_NAME]:...

[View in documentation](trainer.py_docs.md)

### `index_path`

Occurrences: 3

Context: ...INDEX_NAME, SAFE_WEIGHTS_INDEX_NAME]:             index_path = os.path.join(checkpoint_folder, index_file)    ...

[View in documentation](trainer.py_docs.md)

### `init_hf_repo`

Occurrences: 3

Context: ...       if self.args.push_to_hub:             self.init_hf_repo()         if self.args.should_save:             o...

[View in documentation](trainer.py_docs.md)

### `init_training_references`

Occurrences: 1

Context: ...dataloader = train_dataloader          self.state.init_training_references(self, max_steps, num_train_epochs, trial)        ...

[View in documentation](trainer.py_docs.md)

### `initial_num_input_tokens_seen_for_session`

Occurrences: 2

Context: ...= 0         start_time = time.time()         self.initial_num_input_tokens_seen_for_session = self.state.num_input_tokens_seen         epochs...

[View in documentation](trainer.py_docs.md)

### `inner_training_loop`

Occurrences: 3

Context: ...         self.model_wrapped = self.model          inner_training_loop = find_executable_batch_size(             self._i...

[View in documentation](trainer.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...atch in train_dl:                 tokens = batch["input_ids"].numel()                 if max_steps is not Non...

[View in documentation](trainer.py_docs.md)

### `input_tokens`

Occurrences: 7

Context: ...k" in inputs:                                     input_tokens = inputs["attention_mask"].sum()                 ...

[View in documentation](trainer.py_docs.md)

### `inputs_decode`

Occurrences: 7

Context: ...odel, "main_input_name", "input_ids")             inputs_decode = (                 self._prepare_input(inputs[ma...

[View in documentation](trainer.py_docs.md)

### `inspect`

Occurrences: 8

Context: ...ools import glob import importlib.metadata import inspect import json import math import os import random i...

[View in documentation](trainer.py_docs.md)

### `is_accelerate_available`

Occurrences: 5

Context: ...   check_torch_load_is_safe,     find_labels,     is_accelerate_available,     is_apollo_torch_available,     is_bitsandbyt...

[View in documentation](trainer.py_docs.md)

### `is_apollo_torch_available`

Occurrences: 2

Context: ...    find_labels,     is_accelerate_available,     is_apollo_torch_available,     is_bitsandbytes_available,     is_datasets_a...

[View in documentation](trainer.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...== ParallelMode.DISTRIBUTED         if torch.cuda.is_available():             set_rng_state_for_device("CUDA", t...

[View in documentation](trainer.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...ate_available,     is_apollo_torch_available,     is_bitsandbytes_available,     is_datasets_available,     is_galore_torch_a...

[View in documentation](trainer.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...hold to handle float precision issues             is_causal = torch.all(upper_triangular <= 1e-6) or torch.al...

[View in documentation](trainer.py_docs.md)

### `is_complex`

Occurrences: 1

Context: ...abled and (torch.is_floating_point(data) or torch.is_complex(data)):                 # NLP models inputs are i...

[View in documentation](trainer.py_docs.md)

### `is_datasets_available`

Occurrences: 5

Context: ...rch_available,     is_bitsandbytes_available,     is_datasets_available,     is_galore_torch_available,     is_grokadamw_...

[View in documentation](trainer.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ...import deepspeed_init, deepspeed_load_checkpoint, is_deepspeed_available from .integrations.tpu import tpu_spmd_dataloader...

[View in documentation](trainer.py_docs.md)

### `is_deepspeed_custom_scheduler`

Occurrences: 2

Context: ...NAME))          # Save SCHEDULER & SCALER         is_deepspeed_custom_scheduler = self.is_deepspeed_enabled and not isinstance(  ...

[View in documentation](trainer.py_docs.md)

### `is_deepspeed_enabled`

Occurrences: 24

Context: ...       if len(args.fsdp) > 0:             if self.is_deepspeed_enabled:                 raise ValueError(               ...

[View in documentation](trainer.py_docs.md)

### `is_distributed`

Occurrences: 6

Context: ...t_rng_state(checkpoint_rng_state["xla"])          is_distributed = self.args.parallel_mode == ParallelMode.DISTRIB...

[View in documentation](trainer.py_docs.md)

### `is_done`

Occurrences: 3

Context: ...rogress is not None and not self.push_in_progress.is_done():             return          output_dir = self....

[View in documentation](trainer.py_docs.md)

### `is_floating_point`

Occurrences: 2

Context: ...          if self.is_deepspeed_enabled and (torch.is_floating_point(data) or torch.is_complex(data)):                ...

[View in documentation](trainer.py_docs.md)

### `is_fsdp_ckpt`

Occurrences: 4

Context: ...from_checkpoint, SAFE_WEIGHTS_INDEX_NAME)         is_fsdp_ckpt = os.path.isdir(resume_from_checkpoint) and (    ...

[View in documentation](trainer.py_docs.md)

### `is_fsdp_enabled`

Occurrences: 21

Context: ...  or self.is_fsdp_xla_enabled             or self.is_fsdp_enabled         ):             self.place_model_on_device...

[View in documentation](trainer.py_docs.md)

### `is_fsdp_xla_enabled`

Occurrences: 6

Context: ...config.quant_method}"             )          self.is_fsdp_xla_enabled = args.fsdp_config["xla"]         if len(args.fsd...

[View in documentation](trainer.py_docs.md)

### `is_galore_torch_available`

Occurrences: 2

Context: ...ndbytes_available,     is_datasets_available,     is_galore_torch_available,     is_grokadamw_available,     is_in_notebook, ...

[View in documentation](trainer.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ...     kwargs["find_unused_parameters"] = not model.is_gradient_checkpointing             else:                 kwargs["find_un...

[View in documentation](trainer.py_docs.md)

### `is_grokadamw_available`

Occurrences: 2

Context: ...ets_available,     is_galore_torch_available,     is_grokadamw_available,     is_in_notebook,     is_liger_kernel_availabl...

[View in documentation](trainer.py_docs.md)

### `is_hyper_param_search`

Occurrences: 1

Context: ...State)             ]         )         self.state.is_hyper_param_search = trial is not None         self.state.train_batc...

[View in documentation](trainer.py_docs.md)

### `is_in_notebook`

Occurrences: 2

Context: ..._torch_available,     is_grokadamw_available,     is_in_notebook,     is_liger_kernel_available,     is_lomo_avail...

[View in documentation](trainer.py_docs.md)

### `is_in_train`

Occurrences: 5

Context: ...ce` is overridden to return `False` .         - **is_in_train** -- Whether or not a model is currently running ...

[View in documentation](trainer.py_docs.md)

### `is_last_step`

Occurrences: 2

Context: ... None and labels is not None:                     is_last_step = self.accelerator.gradient_state.end_of_dataload...

[View in documentation](trainer.py_docs.md)

### `is_layerwise`

Occurrences: 3

Context: ...ted optimizer kwargs.             """             is_layerwise = optimizer_name.lower().endswith("layerwise")   ...

[View in documentation](trainer.py_docs.md)

### `is_layerwise_supported`

Occurrences: 3

Context: ...        optim_kwargs: dict[str, Any],             is_layerwise_supported: bool = True,         ) -> tuple[Any, Any]:      ...

[View in documentation](trainer.py_docs.md)

### `is_liger_kernel_available`

Occurrences: 2

Context: ...  is_grokadamw_available,     is_in_notebook,     is_liger_kernel_available,     is_lomo_available,     is_peft_available,   ...

[View in documentation](trainer.py_docs.md)

### `is_local_process_zero`

Occurrences: 3

Context: ...)          self.state = TrainerState(             is_local_process_zero=self.is_local_process_zero(),             is_worl...

[View in documentation](trainer.py_docs.md)

### `is_lomo_available`

Occurrences: 2

Context: ...s_in_notebook,     is_liger_kernel_available,     is_lomo_available,     is_peft_available,     is_sagemaker_dp_enabl...

[View in documentation](trainer.py_docs.md)

### `is_main_process`

Occurrences: 2

Context: ...                  output_dir,                     is_main_process=self.args.should_save,                     state_...

[View in documentation](trainer.py_docs.md)

### `is_master_ordinal`

Occurrences: 1

Context: ... self.model         xm.mark_step()          if xm.is_master_ordinal(local=False):             os.makedirs(output_dir,...

[View in documentation](trainer.py_docs.md)

### `is_model_parallel`

Occurrences: 7

Context: ...wrapped` is the same as `self.model`.         - **is_model_parallel** -- Whether or not a model has been switched to ...

[View in documentation](trainer.py_docs.md)

### `is_new_best_metric`

Occurrences: 5

Context: ...evaluate(trial, ignore_keys_for_eval)             is_new_best_metric = self._determine_best_metric(metrics=metrics, tr...

[View in documentation](trainer.py_docs.md)

### `is_paged`

Occurrences: 4

Context: ...es.optim import AdamW, Lion, RMSprop              is_paged = False             optim_bits = 32             o...

[View in documentation](trainer.py_docs.md)

### `is_peft_available`

Occurrences: 5

Context: ...iger_kernel_available,     is_lomo_available,     is_peft_available,     is_sagemaker_dp_enabled,     is_sagemaker_mp...

[View in documentation](trainer.py_docs.md)

### `is_peft_library`

Occurrences: 3

Context: ...h.join(self.args.output_dir, "README.md")         is_peft_library = False         if os.path.exists(model_card_file...

[View in documentation](trainer.py_docs.md)

### `is_prompt_learning`

Occurrences: 1

Context: ...             if model.peft_config[active_adapter].is_prompt_learning:                                     # for contex...

[View in documentation](trainer.py_docs.md)

### `is_qat_trainable`

Occurrences: 1

Context: ...one and getattr(             model.hf_quantizer, "is_qat_trainable", False         )          # Filter out quantized...

[View in documentation](trainer.py_docs.md)

### `is_quantized`

Occurrences: 1

Context: ...   _is_quantized_and_base_model = getattr(model, "is_quantized", False) and not getattr(             model, "_hf...

[View in documentation](trainer.py_docs.md)

### `is_regex`

Occurrences: 2

Context: ..._modules():                 target_module_exists, is_regex = check_target_module_exists(                    ...

[View in documentation](trainer.py_docs.md)

### `is_repo_clean`

Occurrences: 1

Context: ...        time.sleep(0.5)          if not self.repo.is_repo_clean():             self.repo.git_commit("Add *.sagema...

[View in documentation](trainer.py_docs.md)

### `is_sagemaker_dp_enabled`

Occurrences: 2

Context: ...    is_lomo_available,     is_peft_available,     is_sagemaker_dp_enabled,     is_sagemaker_mp_enabled,     is_schedulefree...

[View in documentation](trainer.py_docs.md)

### `is_sagemaker_mp_enabled`

Occurrences: 28

Context: ..._peft_available,     is_sagemaker_dp_enabled,     is_sagemaker_mp_enabled,     is_schedulefree_available,     is_torch_hpu_...

[View in documentation](trainer.py_docs.md)

### `is_schedulefree_available`

Occurrences: 3

Context: ...aker_dp_enabled,     is_sagemaker_mp_enabled,     is_schedulefree_available,     is_torch_hpu_available,     is_torch_mlu_ava...

[View in documentation](trainer.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...in_batch // self.args.n_gpu              if torch.is_tensor(num_items_in_batch):                 num_items_in...

[View in documentation](trainer.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 3

Context: ...er_mp_enabled,     is_schedulefree_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_musa_av...

[View in documentation](trainer.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 3

Context: ...lefree_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_musa_available,     is_torch_neuron...

[View in documentation](trainer.py_docs.md)

### `is_torch_musa_available`

Occurrences: 3

Context: ...ch_hpu_available,     is_torch_mlu_available,     is_torch_musa_available,     is_torch_neuroncore_available,     is_torch_...

[View in documentation](trainer.py_docs.md)

### `is_torch_neuroncore_available`

Occurrences: 2

Context: ...h_mlu_available,     is_torch_musa_available,     is_torch_neuroncore_available,     is_torch_npu_available,     is_torch_optimi_...

[View in documentation](trainer.py_docs.md)

### `is_torch_npu_available`

Occurrences: 3

Context: ...available,     is_torch_neuroncore_available,     is_torch_npu_available,     is_torch_optimi_available,     is_torch_xla_...

[View in documentation](trainer.py_docs.md)

### `is_torch_optimi_available`

Occurrences: 2

Context: ...oncore_available,     is_torch_npu_available,     is_torch_optimi_available,     is_torch_xla_available,     is_torchao_avail...

[View in documentation](trainer.py_docs.md)

### `is_torch_xla_available`

Occurrences: 20

Context: ...npu_available,     is_torch_optimi_available,     is_torch_xla_available,     is_torchao_available,     logging,     strto...

[View in documentation](trainer.py_docs.md)

### `is_torchao_available`

Occurrences: 2

Context: ...optimi_available,     is_torch_xla_available,     is_torchao_available,     logging,     strtobool, ) from .utils.import...

[View in documentation](trainer.py_docs.md)

### `is_tp_enabled`

Occurrences: 5

Context: ...to DDP based preparation.                 if self.is_tp_enabled:                     self.optimizer = self.accele...

[View in documentation](trainer.py_docs.md)

### `is_trainable`

Occurrences: 3

Context: ...ntizer", None) is not None and model.hf_quantizer.is_trainable         )          _is_model_quantized_and_qat_tr...

[View in documentation](trainer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...aset], torch.utils.data.Sampler]] = None,         is_training: bool = False,         dataloader_key: Optional[s...

[View in documentation](trainer.py_docs.md)

### `is_world_process_zero`

Occurrences: 8

Context: ...ss_zero=self.is_local_process_zero(),             is_world_process_zero=self.is_world_process_zero(),             statefu...

[View in documentation](trainer.py_docs.md)

### `json`

Occurrences: 6

Context: ...b import importlib.metadata import inspect import json import math import os import random import re imp...

[View in documentation](trainer.py_docs.md)

### `kahan_sum`

Occurrences: 7

Context: ...              max_lr = float(max_lr)              kahan_sum = optim_args.pop("kahan_sum", None)             i...

[View in documentation](trainer.py_docs.md)

### `keep_torch_compile`

Occurrences: 3

Context: ...n         if self.accelerator.unwrap_model(model, keep_torch_compile=False) is not model:             return model    ...

[View in documentation](trainer.py_docs.md)

### `kernel_config`

Occurrences: 3

Context: ...(empty dict for default behavior)                 kernel_config = self.args.liger_kernel_config if self.args.lige...

[View in documentation](trainer.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...        ignore_keys = getattr(self.model.config, "keys_to_ignore_at_inference", ["past_key_values"])             else:         ...

[View in documentation](trainer.py_docs.md)

### `label_ids`

Occurrences: 8

Context: ...eys())             # Labels may be named label or label_ids, the default data collator handles that.         ...

[View in documentation](trainer.py_docs.md)

### `label_names`

Occurrences: 8

Context: ...d_labels(model_to_inspect.__class__)         self.label_names = default_label_names if self.args.label_names is...

[View in documentation](trainer.py_docs.md)

### `label_smoother`

Occurrences: 6

Context: ...rgs.label_smoothing_factor != 0:             self.label_smoother = LabelSmoother(epsilon=self.args.label_smoothing...

[View in documentation](trainer.py_docs.md)

### `label_smoothing_factor`

Occurrences: 3

Context: ...)          # Label smoothing         if self.args.label_smoothing_factor != 0:             self.label_smoother = LabelSmoo...

[View in documentation](trainer.py_docs.md)

### `layer_class`

Occurrences: 2

Context: ...ansformer_cls_to_wrap = set()                 for layer_class in fsdp_transformer_layer_cls_to_wrap:           ...

[View in documentation](trainer.py_docs.md)

### `learning_rate`

Occurrences: 13

Context: ...] = value          optimizer_kwargs = {"lr": args.learning_rate}          adam_kwargs = {             "betas": (a...

[View in documentation](trainer.py_docs.md)

### `len_dataloader`

Occurrences: 9

Context: ...ain_samples,             epoch_based,             len_dataloader,             max_steps,         ) = self.set_init...

[View in documentation](trainer.py_docs.md)

### `length_column_name`

Occurrences: 4

Context: ...s = (                     train_dataset[self.args.length_column_name]                     if self.args.length_column_n...

[View in documentation](trainer.py_docs.md)

### `library_name`

Occurrences: 3

Context: ... os.path.exists(model_card_filepath):             library_name = ModelCard.load(model_card_filepath).data.get("l...

[View in documentation](trainer.py_docs.md)

### `liger_kernel`

Occurrences: 1

Context: ...is_liger_kernel_available():                 from liger_kernel.transformers import _apply_liger_kernel_to_instan...

[View in documentation](trainer.py_docs.md)

### `liger_kernel.transformers`

Occurrences: 1

Context: ...is_liger_kernel_available():                 from liger_kernel.transformers import _apply_liger_kernel_to_instance           ...

[View in documentation](trainer.py_docs.md)

### `liger_kernel_config`

Occurrences: 2

Context: ...havior)                 kernel_config = self.args.liger_kernel_config if self.args.liger_kernel_config is not None else...

[View in documentation](trainer.py_docs.md)

### `limit_all_gathers`

Occurrences: 1

Context: ...ator.state.fsdp_plugin             for param in ["limit_all_gathers", "activation_checkpointing"]:                 se...

[View in documentation](trainer.py_docs.md)

### `load_adapter`

Occurrences: 5

Context: ..._adapters")) and hasattr(                 model, "load_adapter"             ):                 if os.path.exists...

[View in documentation](trainer.py_docs.md)

### `load_best_model_at_end`

Occurrences: 10

Context: ...f args.save_strategy == SaveStrategy.BEST or args.load_best_model_at_end:             if args.metric_for_best_model is Non...

[View in documentation](trainer.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...                   state_dict = safetensors.torch.load_file(safe_weights_file, device="cpu")                 ...

[View in documentation](trainer.py_docs.md)

### `load_from_json`

Occurrences: 2

Context: ...h_size` properly             state = TrainerState.load_from_json(os.path.join(resume_from_checkpoint, TRAINER_STAT...

[View in documentation](trainer.py_docs.md)

### `load_fsdp_model`

Occurrences: 3

Context: ...aParallelKwargs,         DistributedType,         load_fsdp_model,         load_fsdp_optimizer,         release_mem...

[View in documentation](trainer.py_docs.md)

### `load_fsdp_optimizer`

Occurrences: 2

Context: ...DistributedType,         load_fsdp_model,         load_fsdp_optimizer,         release_memory,         save_fsdp_model,...

[View in documentation](trainer.py_docs.md)

### `load_module_strict`

Occurrences: 2

Context: ...      self.model_wrapped, resume_from_checkpoint, load_module_strict=not _is_peft_model(self.model)                 ) ...

[View in documentation](trainer.py_docs.md)

### `load_optimizer`

Occurrences: 2

Context: ...from_checkpoint, tag=WEIGHTS_NAME, partial=False, load_optimizer=False                 )             elif self.is_...

[View in documentation](trainer.py_docs.md)

### `load_result`

Occurrences: 16

Context: ...h takes *args instead of **kwargs                 load_result = model.load_state_dict(state_dict, False)       ...

[View in documentation](trainer.py_docs.md)

### `load_sharded_checkpoint`

Occurrences: 3

Context: ...ize,     get_last_checkpoint,     has_length,     load_sharded_checkpoint,     neftune_post_forward_hook,     number_of_arg...

[View in documentation](trainer.py_docs.md)

### `load_state_dict`

Occurrences: 10

Context: ...d of **kwargs                 load_result = model.load_state_dict(state_dict, False)                 # release memo...

[View in documentation](trainer.py_docs.md)

### `local_dir`

Occurrences: 3

Context: ...         if os.path.exists(os.path.join(self.repo.local_dir, ".gitignore")):             with open(os.path.jo...

[View in documentation](trainer.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...ain process.         """         return self.args.local_process_index == 0      def is_world_process_zero(self) -> bool...

[View in documentation](trainer.py_docs.md)

### `local_state_dict`

Occurrences: 1

Context: ...ed():             opt_state_dict = self.optimizer.local_state_dict(gather_if_shard=False)             smp.barrier() ...

[View in documentation](trainer.py_docs.md)

### `log_history`

Occurrences: 1

Context: ...step": self.state.global_step}         self.state.log_history.append(output)         self.control = self.callba...

[View in documentation](trainer.py_docs.md)

### `log_level`

Occurrences: 2

Context: ...e correct log level depending on the node         log_level = args.get_process_log_level()         logging.se...

[View in documentation](trainer.py_docs.md)

### `log_metrics`

Occurrences: 1

Context: ...from .trainer_pt_utils import _get_learning_rate, log_metrics, metrics_format, save_metrics, save_state      de...

[View in documentation](trainer.py_docs.md)

### `logging_nan_inf_filter`

Occurrences: 1

Context: ...                if (                         args.logging_nan_inf_filter                         and not is_torch_xla_avai...

[View in documentation](trainer.py_docs.md)

### `logging_steps`

Occurrences: 2

Context: ...r_state):         attributes_map = {             "logging_steps": "logging_steps",             "eval_steps": "eva...

[View in documentation](trainer.py_docs.md)

### `logits_mb`

Occurrences: 6

Context: ..._mb = raw_outputs["loss"]                         logits_mb = tuple(v for k, v in raw_outputs.items() if k no...

[View in documentation](trainer.py_docs.md)

### `lomo_optim`

Occurrences: 2

Context: ...tError(                     "You need to install `lomo_optim` in order to use LOMO optimizers"                ...

[View in documentation](trainer.py_docs.md)

### `loss_mb`

Occurrences: 5

Context: ...    if is_sagemaker_mp_enabled():                 loss_mb = smp_forward_backward(model, inputs, self.args.g...

[View in documentation](trainer.py_docs.md)

### `loss_without_labels`

Occurrences: 4

Context: ...       return_loss = self.can_return_loss         loss_without_labels = len(self.label_names) == 0 and return_loss     ...

[View in documentation](trainer.py_docs.md)

### `low_bit_optim`

Occurrences: 1

Context: ...     else:                 from torchao.prototype.low_bit_optim import AdamW4bit, AdamW8bit             if args.o...

[View in documentation](trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 31

Context: ...mizers (`tuple[torch.optim.Optimizer, torch.optim.lr_scheduler.LambdaLR]`, *optional*, defaults to `(None, None)...

[View in documentation](trainer.py_docs.md)

### `lr_scheduler_kwargs`

Occurrences: 1

Context: ...              scheduler_specific_kwargs=self.args.lr_scheduler_kwargs,             )             self._created_lr_sched...

[View in documentation](trainer.py_docs.md)

### `lr_scheduler_state`

Occurrences: 3

Context: ...   check_torch_load_is_safe()                     lr_scheduler_state = torch.load(                         os.path.joi...

[View in documentation](trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 1

Context: ...eduler = get_scheduler(                 self.args.lr_scheduler_type,                 optimizer=self.optimizer if opti...

[View in documentation](trainer.py_docs.md)

### `main_input_name`

Occurrences: 10

Context: ...nput_tokens_seen != "no":                         main_input_name = getattr(self.model, "main_input_name", "input_i...

[View in documentation](trainer.py_docs.md)

### `map_location`

Occurrences: 9

Context: ...            state_dict = torch.load(weights_file, map_location="cpu", weights_only=True)                  # work...

[View in documentation](trainer.py_docs.md)

### `mark_sharding`

Occurrences: 1

Context: ...odel shouldn't be `None`")                     xs.mark_sharding(real_output, mesh, ("fsdp", None, None))         ...

[View in documentation](trainer.py_docs.md)

### `mark_step`

Occurrences: 8

Context: ...               if barrier:                     xm.mark_step()                 return loss              xm.opt...

[View in documentation](trainer.py_docs.md)

### `master_only`

Occurrences: 2

Context: ...NAME}"                     ),                     master_only=False,                 )             else:       ...

[View in documentation](trainer.py_docs.md)

### `master_print`

Occurrences: 2

Context: ... execute times, ops, etc.)                     xm.master_print(met.metrics_report())                 else:      ...

[View in documentation](trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...ortlib.metadata import inspect import json import math import os import random import re import shutil i...

[View in documentation](trainer.py_docs.md)

### `max_grad_norm`

Occurrences: 4

Context: ...Gradient clipping                         if args.max_grad_norm is not None and args.max_grad_norm > 0:          ...

[View in documentation](trainer.py_docs.md)

### `max_lr`

Occurrences: 7

Context: ...      from optimi import StableAdamW              max_lr = optim_args.pop("max_lr", None)             if m...

[View in documentation](trainer.py_docs.md)

### `max_steps`

Occurrences: 37

Context: ...ction, class with `__call__`).")          if args.max_steps > 0 and args.num_train_epochs > 0:             lo...

[View in documentation](trainer.py_docs.md)

### `maybe_context_parallel`

Occurrences: 1

Context: ... return partial(                 self.accelerator.maybe_context_parallel,                 buffers=buffers,                ...

[View in documentation](trainer.py_docs.md)

### `metric_for_best_model`

Occurrences: 12

Context: ... args.load_best_model_at_end:             if args.metric_for_best_model is None:                 raise ValueError(       ...

[View in documentation](trainer.py_docs.md)

### `metric_key_prefix`

Occurrences: 23

Context: ... ignore_keys: Optional[list[str]] = None,         metric_key_prefix: str = "eval",     ) -> dict[str, float]:        ...

[View in documentation](trainer.py_docs.md)

### `metric_to_check`

Occurrences: 13

Context: ...eLROnPlateau) and not skip_scheduler:             metric_to_check = self.args.metric_for_best_model             if ...

[View in documentation](trainer.py_docs.md)

### `metric_value`

Occurrences: 3

Context: ...tric_to_check}"              try:                 metric_value = metrics[metric_to_check]             except Key...

[View in documentation](trainer.py_docs.md)

### `metrics_format`

Occurrences: 1

Context: ..._pt_utils import _get_learning_rate, log_metrics, metrics_format, save_metrics, save_state      def __init__(     ...

[View in documentation](trainer.py_docs.md)

### `metrics_report`

Occurrences: 2

Context: ...ps, etc.)                     xm.master_print(met.metrics_report())                 else:                     logg...

[View in documentation](trainer.py_docs.md)

### `micro_batch`

Occurrences: 1

Context: ...) -> int:         """Calculates total batch size (micro_batch * grad_accum * dp_world_size).          Note: Onl...

[View in documentation](trainer.py_docs.md)

### `min_num_params`

Occurrences: 3

Context: ...         )              if self.args.fsdp_config["min_num_params"] > 0:                 auto_wrap_policy = functoo...

[View in documentation](trainer.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...ad(self, load_result):         if len(load_result.missing_keys) != 0:             if self.model._keys_to_ignore_...

[View in documentation](trainer.py_docs.md)

### `mixed_precision`

Occurrences: 4

Context: ...gin_updates()                 if self.accelerator.mixed_precision != "fp8":                     self.model = self.a...

[View in documentation](trainer.py_docs.md)

### `model_accepts_loss_kwargs`

Occurrences: 8

Context: ...d_model, "accepts_loss_kwargs"):             self.model_accepts_loss_kwargs = unwrapped_model.accepts_loss_kwargs         els...

[View in documentation](trainer.py_docs.md)

### `model_card`

Occurrences: 2

Context: ...     dataset_args=dataset_args,         )         model_card = training_summary.to_model_card()         with o...

[View in documentation](trainer.py_docs.md)

### `model_card_filepath`

Occurrences: 5

Context: ...world_process_zero():             return          model_card_filepath = os.path.join(self.args.output_dir, "README.md")...

[View in documentation](trainer.py_docs.md)

### `model_device`

Occurrences: 2

Context: ...param in self.model.parameters():                 model_device = param.device                 break             ...

[View in documentation](trainer.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...        "https://huggingface.co/docs/transformers/model_doc/auto"             )          self.is_model_parall...

[View in documentation](trainer.py_docs.md)

### `model_has_generation_config`

Occurrences: 7

Context: ...        tokenizer = self.processing_class         model_has_generation_config = (             hasattr(self.model, "generation_c...

[View in documentation](trainer.py_docs.md)

### `model_init`

Occurrences: 25

Context: ...luate or use for predictions. If not provided, a `model_init` must be passed.              <Tip>              ...

[View in documentation](trainer.py_docs.md)

### `model_init_argcount`

Occurrences: 3

Context: ...   def call_model_init(self, trial=None):         model_init_argcount = number_of_arguments(self.model_init)         if...

[View in documentation](trainer.py_docs.md)

### `model_input_name`

Occurrences: 6

Context: ... else:                 lengths = None             model_input_name = (                 self.processing_class.model_i...

[View in documentation](trainer.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...ut_name = (                 self.processing_class.model_input_names[0] if self.processing_class is not None else None...

[View in documentation](trainer.py_docs.md)

### `model_name`

Occurrences: 14

Context: ...             description=description,             model_name=self.model.__class__.__name__,         )         ...

[View in documentation](trainer.py_docs.md)

### `model_preparation_time`

Occurrences: 3

Context: ...luation_mode=True)             )             self.model_preparation_time = round(time.time() - start_time, 4)             ...

[View in documentation](trainer.py_docs.md)

### `model_push_job`

Occurrences: 2

Context: ...progress, epoch {int(self.state.epoch)}"          model_push_job = upload_folder(             repo_id=self.hub_mod...

[View in documentation](trainer.py_docs.md)

### `model_reloaded`

Occurrences: 3

Context: ...train_batch_size          # Model re-init         model_reloaded = False         if self.model_init is not None:  ...

[View in documentation](trainer.py_docs.md)

### `model_tag`

Occurrences: 3

Context: ...wargs["tags"] = [kwargs["tags"]]              for model_tag in self.model.model_tags:                 if mode...

[View in documentation](trainer.py_docs.md)

### `model_tags`

Occurrences: 2

Context: ...del.push_to_hub`.         if getattr(self.model, "model_tags", None) is not None:             if "tags" not in...

[View in documentation](trainer.py_docs.md)

### `model_to_inspect`

Occurrences: 9

Context: ... 0         self.hp_search_backend = None          model_to_inspect = self.model         if _is_peft_model(self.model...

[View in documentation](trainer.py_docs.md)

### `model_tp`

Occurrences: 2

Context: ...       # 1. Check model.tp_size first         if (model_tp := getattr(self.model, "_tp_size", None)) is not ...

[View in documentation](trainer.py_docs.md)

### `model_wrapped`

Occurrences: 28

Context: ...PreTrainedModel`]           subclass.         - **model_wrapped** -- Always points to the most external model in ...

[View in documentation](trainer.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...t PreTrainedModel, unwrap_model from .models.auto.modeling_auto import (     MODEL_FOR_CAUSAL_LM_MAPPING_NAMES,  ...

[View in documentation](trainer.py_docs.md)

### `modeling_file`

Occurrences: 4

Context: ...HTS_NAME, ADAPTER_SAFE_WEIGHTS_NAME])         for modeling_file in modeling_files:             if os.path.isfile(...

[View in documentation](trainer.py_docs.md)

### `modeling_files`

Occurrences: 5

Context: ... copy the file from the checkpoint folder         modeling_files = [CONFIG_NAME, GENERATION_CONFIG_NAME, WEIGHTS_N...

[View in documentation](trainer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...d_output(output, mesh):                     from .modeling_outputs import CausalLMOutputWithPast                    ...

[View in documentation](trainer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ader from .modelcard import TrainingSummary from .modeling_utils import PreTrainedModel, unwrap_model from .models...

[View in documentation](trainer.py_docs.md)

### `module_name`

Occurrences: 4

Context: ...         target_params_names = []             for module_name, module in model.named_modules():                ...

[View in documentation](trainer.py_docs.md)

### `momentum_dtype`

Occurrences: 2

Context: ...n_summation", "False")),                         "momentum_dtype": getattr(torch, optim_args.get("momentum_dtype",...

[View in documentation](trainer.py_docs.md)

### `mtime_diff`

Occurrences: 2

Context: ...en(ordering_and_checkpoint_path) > 1:             mtime_diff = checkpoints_sorted[-1][0] - checkpoints_sorted[...

[View in documentation](trainer.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...attr(self.model.config, "problem_type", None) == "multi_label_classification":                 warnings.warn(                 ...

[View in documentation](trainer.py_docs.md)

### `multiple`

Occurrences: 7

Context: ...warning(                 "The model is already on multiple devices. Skipping the move to device specified in...

[View in documentation](trainer.py_docs.md)

### `n_gpu`

Occurrences: 12

Context: ...el_to_device(model, args.device)          # Force n_gpu to 1 to avoid DataParallel as MP will manage the ...

[View in documentation](trainer.py_docs.md)

### `n_jobs`

Occurrences: 1

Context: ...              and also the parameters `timeout`, `n_jobs` and `gc_after_trial` from                   [opt...

[View in documentation](trainer.py_docs.md)

### `n_trials`

Occurrences: 3

Context: ...lable[[dict[str, float]], float]] = None,         n_trials: int = 20,         direction: Union[str, list[str...

[View in documentation](trainer.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...= []             for module_name, module in model.named_modules():                 target_module_exists, is_regex...

[View in documentation](trainer.py_docs.md)

### `named_parameters`

Occurrences: 4

Context: ...[                         p for n, p in opt_model.named_parameters() if (n in decay_parameters and p.requires_grad) ...

[View in documentation](trainer.py_docs.md)

### `neftune_hook_handle`

Occurrences: 3

Context: ...ward_hook(neftune_post_forward_hook)         self.neftune_hook_handle = hook_handle         return model      def _deac...

[View in documentation](trainer.py_docs.md)

### `neftune_noise_alpha`

Occurrences: 7

Context: ...rward_params.values()             )          self.neftune_noise_alpha = args.neftune_noise_alpha          self.compute_...

[View in documentation](trainer.py_docs.md)

### `neftune_post_forward_hook`

Occurrences: 2

Context: ...     has_length,     load_sharded_checkpoint,     neftune_post_forward_hook,     number_of_arguments,     seed_worker,     se...

[View in documentation](trainer.py_docs.md)

### `nested_detach`

Occurrences: 3

Context: ...ule_class_from_name,     get_parameter_names,     nested_detach,     nested_xla_mesh_reduce,     reissue_pt_warni...

[View in documentation](trainer.py_docs.md)

### `nested_gather`

Occurrences: 1

Context: ...         if name is None:                 name = "nested_gather"             tensors = nested_xla_mesh_reduce(ten...

[View in documentation](trainer.py_docs.md)

### `nested_xla_mesh_reduce`

Occurrences: 2

Context: ...,     get_parameter_names,     nested_detach,     nested_xla_mesh_reduce,     reissue_pt_warnings,     remove_dummy_checkp...

[View in documentation](trainer.py_docs.md)

### `new_callback`

Occurrences: 5

Context: ...ck_data.get("attributes", {})                     new_callback = type(callback)(**args)                     for ...

[View in documentation](trainer.py_docs.md)

### `new_callbacks`

Occurrences: 3

Context: ...stateful_callbacks         not_found = []         new_callbacks = []         original_callbacks = self.callback_h...

[View in documentation](trainer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...side a DistributedDataParallel as we'll be under `no_grad` anyways.         if not training:             re...

[View in documentation](trainer.py_docs.md)

### `no_restore_buffers`

Occurrences: 1

Context: ... buffer_seq_dims=buffer_seq_dims,                 no_restore_buffers=set(buffers),             ), inputs          retu...

[View in documentation](trainer.py_docs.md)

### `no_sync`

Occurrences: 1

Context: ...               functools.partial(self.accelerator.no_sync, model=model)                         if i != len...

[View in documentation](trainer.py_docs.md)

### `non_blocking`

Occurrences: 6

Context: ...r_config.data_seed = self.args.data_seed          non_blocking = accelerator_config.pop("non_blocking")         ...

[View in documentation](trainer.py_docs.md)

### `non_data_parallel_size`

Occurrences: 1

Context: ...    num_items_in_batch = num_items_in_batch // pc.non_data_parallel_size          return num_items_in_batch      def get_b...

[View in documentation](trainer.py_docs.md)

### `non_padding`

Occurrences: 1

Context: ...   if self.args.include_num_input_tokens_seen == "non_padding":                                 if "attention_m...

[View in documentation](trainer.py_docs.md)

### `non_target_params`

Occurrences: 3

Context: ...meters() if n in target_params_names]             non_target_params = [p for n, p in model.named_parameters() if n no...

[View in documentation](trainer.py_docs.md)

### `not_found`

Occurrences: 4

Context: ...k states are stored in stateful_callbacks         not_found = []         new_callbacks = []         original_...

[View in documentation](trainer.py_docs.md)

### `np_core`

Occurrences: 2

Context: ...ase:         return contextlib.nullcontext()      np_core = np._core if version.parse(np.__version__) >= ve...

[View in documentation](trainer.py_docs.md)

### `num_batches`

Occurrences: 4

Context: ...                 update_step += 1                 num_batches = args.gradient_accumulation_steps if update_step...

[View in documentation](trainer.py_docs.md)

### `num_devices`

Occurrences: 3

Context: ... where it will not be used in FSDPv2.             num_devices = xr.global_runtime_device_count()             xs...

[View in documentation](trainer.py_docs.md)

### `num_examples`

Occurrences: 14

Context: ... = True         return self.lr_scheduler      def num_examples(self, dataloader: DataLoader) -> int:         """...

[View in documentation](trainer.py_docs.md)

### `num_gpu`

Occurrences: 1

Context: ...        # likely to get OOM on CPU (since we load num_gpu times the optimizer state                     map...

[View in documentation](trainer.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ... # (batch_size, seq_len, seq_len) or (batch_size, num_heads, seq_len, seq_len)             # Check if it's lo...

[View in documentation](trainer.py_docs.md)

### `num_input_tokens_seen`

Occurrences: 5

Context: ...al_num_input_tokens_seen_for_session = self.state.num_input_tokens_seen         epochs_trained = 0         steps_trained_...

[View in documentation](trainer.py_docs.md)

### `num_items_in_batch`

Occurrences: 41

Context: ... 1) else remainder                 batch_samples, num_items_in_batch = self.get_batch_samples(epoch_iterator, num_batc...

[View in documentation](trainer.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...e         ):             loss *= self.accelerator.num_processes if self.args.n_gpu <= 1 else self.args.n_gpu     ...

[View in documentation](trainer.py_docs.md)

### `num_samples`

Occurrences: 15

Context: ...     "train",             start_time,             num_samples=num_train_samples,             num_steps=self.sta...

[View in documentation](trainer.py_docs.md)

### `num_steps`

Occurrences: 8

Context: ...n IterableDataset and set"                     f" num_steps ({max_steps}) higher than the number of available...

[View in documentation](trainer.py_docs.md)

### `num_tokens`

Occurrences: 3

Context: ...evice_train_batch_size      @staticmethod     def num_tokens(train_dl: DataLoader, max_steps: Optional[int] = ...

[View in documentation](trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 16

Context: ...ll__`).")          if args.max_steps > 0 and args.num_train_epochs > 0:             logger.info("max_steps is given,...

[View in documentation](trainer.py_docs.md)

### `num_train_samples`

Occurrences: 7

Context: ..._per_epoch,             num_examples,             num_train_samples,             epoch_based,             len_dataloa...

[View in documentation](trainer.py_docs.md)

### `num_training_steps`

Occurrences: 12

Context: ...  )      def create_optimizer_and_scheduler(self, num_training_steps: int):         """         Setup the optimizer an...

[View in documentation](trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 11

Context: ...chs         # number of training steps per epoch: num_update_steps_per_epoch         # total number of training steps to execu...

[View in documentation](trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 1

Context: ...optimizer is None else optimizer,                 num_warmup_steps=self.args.get_warmup_steps(num_training_steps),  ...

[View in documentation](trainer.py_docs.md)

### `num_workers`

Occurrences: 2

Context: ...        "collate_fn": data_collator,             "num_workers": self.args.dataloader_num_workers,             "...

[View in documentation](trainer.py_docs.md)

### `number_of_arguments`

Occurrences: 2

Context: ...ed_checkpoint,     neftune_post_forward_hook,     number_of_arguments,     seed_worker,     set_seed,     speed_metrics...

[View in documentation](trainer.py_docs.md)

### `number_of_checkpoints_to_delete`

Occurrences: 2

Context: ...     ):             save_total_limit = 2          number_of_checkpoints_to_delete = max(0, len(checkpoints_sorted) - save_total_lim...

[View in documentation](trainer.py_docs.md)

### `numpy`

Occurrences: 8

Context: ...port huggingface_hub.utils as hf_hub_utils import numpy as np import safetensors.torch import torch impor...

[View in documentation](trainer.py_docs.md)

### `observed_batch_size`

Occurrences: 4

Context: ...   # Update the observed num examples             observed_batch_size = find_batch_size(inputs)             if observed...

[View in documentation](trainer.py_docs.md)

### `observed_num_examples`

Occurrences: 5

Context: ...terable dataset so don't know its length.         observed_num_examples = 0          # Main evaluation loop         for s...

[View in documentation](trainer.py_docs.md)

### `old_attr`

Occurrences: 3

Context: ...           )                 continue             old_attr = getattr(self.args, key, None)             # Cas...

[View in documentation](trainer.py_docs.md)

### `on_epoch_begin`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_epoch_begin(args, self.state, self.control)              step...

[View in documentation](trainer.py_docs.md)

### `on_epoch_end`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_epoch_end(args, self.state, self.control)             self....

[View in documentation](trainer.py_docs.md)

### `on_evaluate`

Occurrences: 1

Context: ...())          self.control = self.callback_handler.on_evaluate(self.args, self.state, self.control, output.metri...

[View in documentation](trainer.py_docs.md)

### `on_init_end`

Occurrences: 1

Context: ...s__)         self.control = self.callback_handler.on_init_end(self.args, self.state, self.control)          # I...

[View in documentation](trainer.py_docs.md)

### `on_log`

Occurrences: 1

Context: ...put)         self.control = self.callback_handler.on_log(self.args, self.state, self.control, logs)      d...

[View in documentation](trainer.py_docs.md)

### `on_optimizer_step`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_optimizer_step(args, self.state, self.control)                  ...

[View in documentation](trainer.py_docs.md)

### `on_pre_optimizer_step`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_pre_optimizer_step(args, self.state, self.control)                  ...

[View in documentation](trainer.py_docs.md)

### `on_predict`

Occurrences: 1

Context: ...  )          self.control = self.callback_handler.on_predict(self.args, self.state, self.control, output.metri...

[View in documentation](trainer.py_docs.md)

### `on_prediction_step`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_prediction_step(args, self.state, self.control)              if s...

[View in documentation](trainer.py_docs.md)

### `on_save`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_save(self.args, self.state, self.control)      def _lo...

[View in documentation](trainer.py_docs.md)

### `on_step_begin`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_step_begin(args, self.state, self.control)                  ...

[View in documentation](trainer.py_docs.md)

### `on_step_end`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_step_end(args, self.state, self.control)                  ...

[View in documentation](trainer.py_docs.md)

### `on_substep_end`

Occurrences: 1

Context: ...             self.control = self.callback_handler.on_substep_end(args, self.state, self.control)                  ...

[View in documentation](trainer.py_docs.md)

### `on_train_begin`

Occurrences: 1

Context: ...None         self.control = self.callback_handler.on_train_begin(args, self.state, self.control)          if args....

[View in documentation](trainer.py_docs.md)

### `on_train_end`

Occurrences: 2

Context: ...rune():                     self.callback_handler.on_train_end(self.args, self.state, self.control)             ...

[View in documentation](trainer.py_docs.md)

### `opt_load_hook`

Occurrences: 2

Context: ..._sagemaker_mp_enabled():                      def opt_load_hook(mod, opt):                         opt.load_state...

[View in documentation](trainer.py_docs.md)

### `opt_model`

Occurrences: 6

Context: ...de this method in a subclass.         """         opt_model = self.model_wrapped if is_sagemaker_mp_enabled()...

[View in documentation](trainer.py_docs.md)

### `opt_state_dict`

Occurrences: 2

Context: ...      elif is_sagemaker_mp_enabled():             opt_state_dict = self.optimizer.local_state_dict(gather_if_shard...

[View in documentation](trainer.py_docs.md)

### `optim_args`

Occurrences: 42

Context: ...uments to use.             Overrides `optim` and `optim_args` in `args`. Incompatible with the `optimizers` ar...

[View in documentation](trainer.py_docs.md)

### `optim_bits`

Occurrences: 6

Context: ..." in str(optimizer_cls) and optimizer_kwargs.get("optim_bits", None) == 8:                 import bitsandbytes...

[View in documentation](trainer.py_docs.md)

### `optim_kwargs`

Occurrences: 5

Context: ...   optimizer_mapping: dict[str, Any],             optim_kwargs: dict[str, Any],             is_layerwise_support...

[View in documentation](trainer.py_docs.md)

### `optim_target_modules`

Occurrences: 9

Context: ...izer_mapping[optimizer_name]              if args.optim_target_modules is None:                 raise ValueError(f"You n...

[View in documentation](trainer.py_docs.md)

### `optimi`

Occurrences: 3

Context: ...(                     "You need to install `torch-optimi` in order to use stable_adamw optimizers. "      ...

[View in documentation](trainer.py_docs.md)

### `optimizer_args`

Occurrences: 2

Context: ... patched_optimizer_step(optimizer, barrier=False, optimizer_args={}):                 loss = optimizer.step(**opti...

[View in documentation](trainer.py_docs.md)

### `optimizer_cls`

Occurrences: 35

Context: ...mizer_cls_and_kwargs is not None:                 optimizer_cls, optimizer_kwargs = self.optimizer_cls_and_kwargs...

[View in documentation](trainer.py_docs.md)

### `optimizer_cls_and_kwargs`

Occurrences: 8

Context: ...edule_with_warmup`] controlled by `args`.         optimizer_cls_and_kwargs (`tuple[Type[torch.optim.Optimizer], dict[str, An...

[View in documentation](trainer.py_docs.md)

### `optimizer_device`

Occurrences: 2

Context: ...n(param_group["params"]) > 0:                     optimizer_device = param_group["params"][0].device                ...

[View in documentation](trainer.py_docs.md)

### `optimizer_dict`

Occurrences: 10

Context: ...s we overwrite optimizer_grouped_parameters with `optimizer_dict`             # to avoid arguments conflicts.     ...

[View in documentation](trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 6

Context: ....get_decay_parameter_names(opt_model)             optimizer_grouped_parameters = [                 {                     "params...

[View in documentation](trainer.py_docs.md)

### `optimizer_hook`

Occurrences: 2

Context: ...wargs}], **optimizer_kwargs)                  def optimizer_hook(param):                     if param.grad is not ...

[View in documentation](trainer.py_docs.md)

### `optimizer_kwargs`

Occurrences: 36

Context: ...wargs is not None:                 optimizer_cls, optimizer_kwargs = self.optimizer_cls_and_kwargs             else:...

[View in documentation](trainer.py_docs.md)

### `optimizer_mapping`

Occurrences: 7

Context: ...zer(             optimizer_name: str,             optimizer_mapping: dict[str, Any],             optim_kwargs: dict[s...

[View in documentation](trainer.py_docs.md)

### `optimizer_name`

Occurrences: 10

Context: ...        def setup_low_rank_optimizer(             optimizer_name: str,             optimizer_mapping: dict[str, An...

[View in documentation](trainer.py_docs.md)

### `optimizer_state`

Occurrences: 6

Context: ...   check_torch_load_is_safe()                     optimizer_state = torch.load(                         os.path.joi...

[View in documentation](trainer.py_docs.md)

### `optimizer_step`

Occurrences: 2

Context: ...wargs,                 )              # Patch `xm.optimizer_step` should not reduce gradients in this case,       ...

[View in documentation](trainer.py_docs.md)

### `optimizer_step_was_skipped`

Occurrences: 1

Context: ...                          if not self.accelerator.optimizer_step_was_skipped:                             # Delay optimizer sc...

[View in documentation](trainer.py_docs.md)

### `optuna`

Occurrences: 23

Context: ...globals(allowlist)   if TYPE_CHECKING:     import optuna  logger = logging.get_logger(__name__)   # Name o...

[View in documentation](trainer.py_docs.md)

### `ordering_and_checkpoint_path`

Occurrences: 5

Context: ..._DIR, use_mtime=False     ) -> list[str]:         ordering_and_checkpoint_path = []          glob_checkpoints = [str(x) for x in...

[View in documentation](trainer.py_docs.md)

### `original_bs`

Occurrences: 2

Context: ... `self.args.train_batch_size`                     original_bs = self.args.per_device_train_batch_size          ...

[View in documentation](trainer.py_docs.md)

### `original_callbacks`

Occurrences: 3

Context: ...not_found = []         new_callbacks = []         original_callbacks = self.callback_handler.callbacks + [self.control...

[View in documentation](trainer.py_docs.md)

### `output_dir`

Occurrences: 109

Context: ...ce of [`TrainingArguments`] with the             `output_dir` set to a directory named *tmp_trainer* in the cu...

[View in documentation](trainer.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...tInfo, ModelCard, create_repo, upload_folder from packaging import version from torch import nn from torch.ut...

[View in documentation](trainer.py_docs.md)

### `pad_across_processes`

Occurrences: 3

Context: ...                 inputs_decode = self.accelerator.pad_across_processes(inputs_decode, dim=1, pad_index=-100)            ...

[View in documentation](trainer.py_docs.md)

### `pad_index`

Occurrences: 3

Context: ...erator.pad_across_processes(inputs_decode, dim=1, pad_index=-100)                 inputs_decode = self.gather...

[View in documentation](trainer.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...ign PAD         tokenizer_has_new_pad = tokenizer.pad_token_id != self.model.config.pad_token_id         if mode...

[View in documentation](trainer.py_docs.md)

### `padding_index`

Occurrences: 4

Context: ...alLoopContainer(self.args.eval_do_concat_batches, padding_index=-100)         all_preds = EvalLoopContainer(self....

[View in documentation](trainer.py_docs.md)

### `parallel_mode`

Occurrences: 13

Context: ...          if not args.fsdp_config["xla"] and args.parallel_mode != ParallelMode.DISTRIBUTED:                 rais...

[View in documentation](trainer.py_docs.md)

### `parallelism_config`

Occurrences: 11

Context: ...      if (             getattr(self.accelerator, "parallelism_config", None) is not None             and self.accelera...

[View in documentation](trainer.py_docs.md)

### `param_group`

Occurrences: 3

Context: ...aram.device                 break             for param_group in self.optimizer.param_groups:                 i...

[View in documentation](trainer.py_docs.md)

### `param_groups`

Occurrences: 6

Context: ...eak             for param_group in self.optimizer.param_groups:                 if len(param_group["params"]) > ...

[View in documentation](trainer.py_docs.md)

### `partial`

Occurrences: 11

Context: ...Callable, Iterator, Mapping from functools import partial from pathlib import Path from typing import TYPE_...

[View in documentation](trainer.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...lf.model.config, "keys_to_ignore_at_inference", ["past_key_values"])             else:                 ignore_keys ...

[View in documentation](trainer.py_docs.md)

### `patched_optimizer_step`

Occurrences: 2

Context: ...eduction over sharded parameters.             def patched_optimizer_step(optimizer, barrier=False, optimizer_args={}):    ...

[View in documentation](trainer.py_docs.md)

### `path_in_repo`

Occurrences: 3

Context: ...KPOINT, HubStrategy.ALL_CHECKPOINTS]:             path_in_repo = (                 "last-checkpoint" if self.arg...

[View in documentation](trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...rator, Mapping from functools import partial from pathlib import Path from typing import TYPE_CHECKING, Any...

[View in documentation](trainer.py_docs.md)

### `peft`

Occurrences: 14

Context: ...p_nested_concat  if is_peft_available():     from peft import PeftModel  if is_accelerate_available():  ...

[View in documentation](trainer.py_docs.md)

### `peft.utils.other`

Occurrences: 1

Context: ...     from peft import PeftConfig             from peft.utils.other import fsdp_auto_wrap_policy              if isin...

[View in documentation](trainer.py_docs.md)

### `peft_config`

Occurrences: 2

Context: ... as exc:                                 if model.peft_config[active_adapter].is_prompt_learning:              ...

[View in documentation](trainer.py_docs.md)

### `peft_id`

Occurrences: 2

Context: ...e in adapter_subdirs:                             peft_id = os.path.join(resume_from_checkpoint, subdir_nam...

[View in documentation](trainer.py_docs.md)

### `peft_type`

Occurrences: 1

Context: ...             f"{model.peft_config[active_adapter].peft_type.value}, setting "                                ...

[View in documentation](trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 7

Context: ...er             return len(dataloader) * self.args.per_device_train_batch_size      @staticmethod     def num_tokens(train_dl: D...

[View in documentation](trainer.py_docs.md)

### `persistent_workers`

Occurrences: 1

Context: ...y": self.args.dataloader_pin_memory,             "persistent_workers": self.args.dataloader_persistent_workers,       ...

[View in documentation](trainer.py_docs.md)

### `pin_memory`

Occurrences: 1

Context: ...": self.args.dataloader_num_workers,             "pin_memory": self.args.dataloader_pin_memory,             "p...

[View in documentation](trainer.py_docs.md)

### `place_model_on_device`

Occurrences: 7

Context: ... layers are split on different GPUs).         - **place_model_on_device** -- Whether or not to automatically place the mo...

[View in documentation](trainer.py_docs.md)

### `pop_callback`

Occurrences: 2

Context: ....callback_handler.add_callback(callback)      def pop_callback(self, callback):         """         Remove a cal...

[View in documentation](trainer.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...ntation}."                     )              if "position_ids" not in inputs:                 logger.warning_on...

[View in documentation](trainer.py_docs.md)

### `predict`

Occurrences: 3

Context: ....metrics)          return output.metrics      def predict(         self, test_dataset: Dataset, ignore_keys...

[View in documentation](trainer.py_docs.md)

### `prediction_loss_only`

Occurrences: 11

Context: ...cs, otherwise we defer to             # self.args.prediction_loss_only             prediction_loss_only=True if self.com...

[View in documentation](trainer.py_docs.md)

### `prediction_step`

Occurrences: 2

Context: ...on step             losses, logits, labels = self.prediction_step(model, inputs, prediction_loss_only, ignore_keys=...

[View in documentation](trainer.py_docs.md)

### `prefer_safe`

Occurrences: 1

Context: ...rom_checkpoint, strict=is_sagemaker_mp_enabled(), prefer_safe=self.args.save_safetensors             )         ...

[View in documentation](trainer.py_docs.md)

### `prefetch_factor`

Occurrences: 1

Context: ...taloader_drop_last             dataloader_params["prefetch_factor"] = self.args.dataloader_prefetch_factor         ...

[View in documentation](trainer.py_docs.md)

### `prepare_model`

Occurrences: 1

Context: ...ch_compile)                 else self.accelerator.prepare_model(model, evaluation_mode=True)             )       ...

[View in documentation](trainer.py_docs.md)

### `prepared_inputs`

Occurrences: 1

Context: ...    Returns:             tuple: (context_manager, prepared_inputs) where context_manager is either                 ...

[View in documentation](trainer.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 7

Context: ... devices before initializing the Trainer.         preprocess_logits_for_metrics (`Callable[[torch.Tensor, torch.Tensor], torch.Te...

[View in documentation](trainer.py_docs.md)

### `problem_type`

Occurrences: 1

Context: ...r > 0:             if getattr(self.model.config, "problem_type", None) == "multi_label_classification":         ...

[View in documentation](trainer.py_docs.md)

### `process_index`

Occurrences: 11

Context: ...=self.args.dataloader_num_workers, rank=self.args.process_index                 )          dataloader = self.acce...

[View in documentation](trainer.py_docs.md)

### `processing_class`

Occurrences: 30

Context: ...      default to [`default_data_collator`] if no `processing_class` is provided, an instance of             [`DataCo...

[View in documentation](trainer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ptimization import Adafactor, get_scheduler from .processing_utils import ProcessorMixin from .pytorch_utils import ...

[View in documentation](trainer.py_docs.md)

### `progress_reporter`

Occurrences: 1

Context: ...e and 1 GPU (if available).                   If `progress_reporter` is not set in the `kwargs`,                   [r...

[View in documentation](trainer.py_docs.md)

### `proj_type`

Occurrences: 4

Context: ...(optim_args.pop("scale", 0.25)),                 "proj_type": optim_args.pop("proj_type", "std"),            ...

[View in documentation](trainer.py_docs.md)

### `propagate_args_to_deepspeed`

Occurrences: 3

Context: ... max(1, self.args.n_gpu)                     self.propagate_args_to_deepspeed(True)                     self.args.per_device_tr...

[View in documentation](trainer.py_docs.md)

### `push_in_progress`

Occurrences: 11

Context: ...self.hub_model_id = repo_url.repo_id         self.push_in_progress = None      def create_model_card(         self, ...

[View in documentation](trainer.py_docs.md)

### `push_jobs`

Occurrences: 4

Context: ...vision=self.args.hub_revision,         )          push_jobs = [model_push_job]          if self.args.hub_stra...

[View in documentation](trainer.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...    self.hub_model_id = None         if self.args.push_to_hub:             self.init_hf_repo()         if self....

[View in documentation](trainer.py_docs.md)

### `pytorch_model_fsdp`

Occurrences: 1

Context: ...CHEDULER_NAME = "scheduler.pt" FSDP_MODEL_NAME = "pytorch_model_fsdp"   @requires(     backends=(         "torch",    ...

[View in documentation](trainer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...rom .processing_utils import ProcessorMixin from .pytorch_utils import (     is_torch_greater_or_equal_than_2_3, ...

[View in documentation](trainer.py_docs.md)

### `quant_method`

Occurrences: 2

Context: ...ized with {model.hf_quantizer.quantization_config.quant_method}"                 " but that quantization method ...

[View in documentation](trainer.py_docs.md)

### `quantization_config`

Occurrences: 5

Context: ...m .utils.import_utils import requires from .utils.quantization_config import QuantizationMethod   DEFAULT_CALLBACKS = [...

[View in documentation](trainer.py_docs.md)

### `quantization_method`

Occurrences: 2

Context: ...e_model_on_device             and getattr(model, "quantization_method", None) != QuantizationMethod.BITS_AND_BYTES     ...

[View in documentation](trainer.py_docs.md)

### `random`

Occurrences: 17

Context: ... inspect import json import math import os import random import re import shutil import sys import tempfil...

[View in documentation](trainer.py_docs.md)

### `raw_outputs`

Occurrences: 9

Context: ...    if is_sagemaker_mp_enabled():                 raw_outputs = smp_forward_only(model, inputs)                ...

[View in documentation](trainer.py_docs.md)

### `ray.tune`

Occurrences: 7

Context: ...ackend == HPSearchBackend.RAY:             import ray.tune              with tempfile.TemporaryDirectory() a...

[View in documentation](trainer.py_docs.md)

### `rdp_rank`

Occurrences: 1

Context: ...lse)             smp.barrier()             if smp.rdp_rank() == 0 or smp.state.cfg.shard_optimizer_state:   ...

[View in documentation](trainer.py_docs.md)

### `real_output`

Occurrences: 6

Context: ...mport CausalLMOutputWithPast                      real_output = None                     if isinstance(output, ...

[View in documentation](trainer.py_docs.md)

### `reduce_mean`

Occurrences: 2

Context: ...ccumulation_steps)                 return loss_mb.reduce_mean().detach().to(self.args.device)              with...

[View in documentation](trainer.py_docs.md)

### `regex_match`

Occurrences: 4

Context: ...e(path), path))             else:                 regex_match = re.match(f".*{checkpoint_prefix}-([0-9]+)", pat...

[View in documentation](trainer.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...tune_noise_alpha         hook_handle = embeddings.register_forward_hook(neftune_post_forward_hook)         self.neftune_h...

[View in documentation](trainer.py_docs.md)

### `register_module_override`

Occurrences: 1

Context: ... 2**20}M params")                         manager.register_module_override(module, "weight", {"optim_bits": 32})            ...

[View in documentation](trainer.py_docs.md)

### `register_post_accumulate_grad_hook`

Occurrences: 1

Context: ...aram.requires_grad:                         param.register_post_accumulate_grad_hook(optimizer_hook)                  optimizer_cls = ...

[View in documentation](trainer.py_docs.md)

### `register_post_step_hook`

Occurrences: 1

Context: ...al=True))                      self.model_wrapped.register_post_step_hook(opt_load_hook)                 else:             ...

[View in documentation](trainer.py_docs.md)

### `reissue_pt_warnings`

Occurrences: 10

Context: ...   nested_detach,     nested_xla_mesh_reduce,     reissue_pt_warnings,     remove_dummy_checkpoint,     set_rng_state_f...

[View in documentation](trainer.py_docs.md)

### `relative_step`

Occurrences: 2

Context: ...timizer_kwargs.update({"scale_parameter": False, "relative_step": False})         elif args.optim in [OptimizerNa...

[View in documentation](trainer.py_docs.md)

### `release_memory`

Occurrences: 2

Context: ..._fsdp_model,         load_fsdp_optimizer,         release_memory,         save_fsdp_model,         save_fsdp_optim...

[View in documentation](trainer.py_docs.md)

### `remove_callback`

Occurrences: 4

Context: ... of the default callbacks used, use the [`Trainer.remove_callback`] method.         optimizers (`tuple[torch.optim....

[View in documentation](trainer.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ... dataset         else:             return dataset.remove_columns(ignored_columns)      def _get_collator_with_remo...

[View in documentation](trainer.py_docs.md)

### `remove_columns_collator`

Occurrences: 2

Context: ...nature_columns = self._signature_columns          remove_columns_collator = RemoveColumnsCollator(             data_collato...

[View in documentation](trainer.py_docs.md)

### `remove_dummy_checkpoint`

Occurrences: 2

Context: ...ted_xla_mesh_reduce,     reissue_pt_warnings,     remove_dummy_checkpoint,     set_rng_state_for_device, ) from .trainer_ut...

[View in documentation](trainer.py_docs.md)

### `remove_unused_columns`

Occurrences: 3

Context: ...: Optional[str] = None):         if not self.args.remove_unused_columns:             return dataset         self._set_sig...

[View in documentation](trainer.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...ist_ok=True)         self.hub_model_id = repo_url.repo_id         self.push_in_progress = None      def cre...

[View in documentation](trainer.py_docs.md)

### `repo_name`

Occurrences: 3

Context: ...   if self.args.hub_model_id is None:             repo_name = Path(self.args.output_dir).absolute().name     ...

[View in documentation](trainer.py_docs.md)

### `repo_url`

Occurrences: 2

Context: ...oken is not None else self.args.hub_token         repo_url = create_repo(repo_name, token=token, private=sel...

[View in documentation](trainer.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...S + get_reporting_integration_callbacks(self.args.report_to)         callbacks = default_callbacks if callbac...

[View in documentation](trainer.py_docs.md)

### `require_warmup`

Occurrences: 3

Context: ...         additional_optim_kwargs = {}             require_warmup = True              if args.optim == OptimizerNam...

[View in documentation](trainer.py_docs.md)

### `requires`

Occurrences: 9

Context: ...     strtobool, ) from .utils.import_utils import requires from .utils.quantization_config import Quantizati...

[View in documentation](trainer.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...amed_parameters() if (n in decay_parameters and p.requires_grad)                     ],                     "weig...

[View in documentation](trainer.py_docs.md)

### `resources_per_trial`

Occurrences: 1

Context: ...s/execution.html#tune-run).                   If `resources_per_trial` is not set in the `kwargs`, it defaults to 1 CPU...

[View in documentation](trainer.py_docs.md)

### `restore_callback_states_from_checkpoint`

Occurrences: 1

Context: ...eir states if enabled"""         if not self.args.restore_callback_states_from_checkpoint:             return         # Callback states are...

[View in documentation](trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 55

Context: ...eturn model      def train(         self,         resume_from_checkpoint: Optional[Union[str, bool]] = None,         trial...

[View in documentation](trainer.py_docs.md)

### `return_is_regex`

Occurrences: 1

Context: ...          args.optim_target_modules, module_name, return_is_regex=True                 )                  if not is...

[View in documentation](trainer.py_docs.md)

### `return_loss`

Occurrences: 7

Context: ...s capable of returning loss values.         # If `return_loss` is not specified or being `None` in `inputs`, we...

[View in documentation](trainer.py_docs.md)

### `return_outputs`

Occurrences: 5

Context: ...uts: dict[str, Union[torch.Tensor, Any]],         return_outputs: bool = False,         num_items_in_batch: Option...

[View in documentation](trainer.py_docs.md)

### `rng_file`

Occurrences: 5

Context: ...ocess_index = self.args.process_index             rng_file = os.path.join(checkpoint, f"rng_state_{process_i...

[View in documentation](trainer.py_docs.md)

### `rng_state`

Occurrences: 2

Context: ...             rng_file = os.path.join(checkpoint, "rng_state.pth")             if not os.path.isfile(rng_file)...

[View in documentation](trainer.py_docs.md)

### `rng_state_`

Occurrences: 2

Context: ...            rng_file = os.path.join(checkpoint, f"rng_state_{process_index}.pth")             if not os.path.i...

[View in documentation](trainer.py_docs.md)

### `rng_states`

Occurrences: 14

Context: ...ave RNG state in non-distributed training         rng_states = {             "python": random.getstate(),     ...

[View in documentation](trainer.py_docs.md)

### `rng_to_sync`

Occurrences: 4

Context: ... self.control)              step = -1             rng_to_sync = False              # Handle resumption from che...

[View in documentation](trainer.py_docs.md)

### `run_as_future`

Occurrences: 3

Context: ...           token=self.args.hub_token,             run_as_future=True,             ignore_patterns=["_*", f"{PREFI...

[View in documentation](trainer.py_docs.md)

### `run_dir`

Occurrences: 9

Context: ...rics(metrics)          self.log(metrics)          run_dir = self._get_output_dir(trial)         checkpoints...

[View in documentation](trainer.py_docs.md)

### `run_id`

Occurrences: 4

Context: ...ackend == HPSearchBackend.OPTUNA:                 run_id = trial.number             elif self.hp_search_ba...

[View in documentation](trainer.py_docs.md)

### `run_name`

Occurrences: 2

Context: ...                run_id = wandb.run.id             run_name = self.hp_name(trial) if self.hp_name is not None...

[View in documentation](trainer.py_docs.md)

### `run_summary`

Occurrences: 1

Context: ...optimization. Experiment summary can be found in `run_summary` attribute for Ray             backend.         "...

[View in documentation](trainer.py_docs.md)

### `safe_globals`

Occurrences: 3

Context: ...er_only": True}     else:         return {}   def safe_globals():     # Starting from version 2.4 PyTorch introd...

[View in documentation](trainer.py_docs.md)

### `safe_serialization`

Occurrences: 5

Context: ...   save_function=xm.save,                         safe_serialization=self.args.save_safetensors,                     )...

[View in documentation](trainer.py_docs.md)

### `safe_weights_file`

Occurrences: 5

Context: ...sume_from_checkpoint, WEIGHTS_INDEX_NAME)         safe_weights_file = os.path.join(resume_from_checkpoint, SAFE_WEIGH...

[View in documentation](trainer.py_docs.md)

### `safe_weights_index_file`

Occurrences: 2

Context: ...esume_from_checkpoint, SAFE_WEIGHTS_NAME)         safe_weights_index_file = os.path.join(resume_from_checkpoint, SAFE_WEIGH...

[View in documentation](trainer.py_docs.md)

### `safetensors.torch`

Occurrences: 4

Context: ...b.utils as hf_hub_utils import numpy as np import safetensors.torch import torch import torch.distributed as dist fro...

[View in documentation](trainer.py_docs.md)

### `sampler_fn`

Occurrences: 6

Context: ...escription: str,         batch_size: int,         sampler_fn: Optional[Callable[[Dataset], torch.utils.data.Sa...

[View in documentation](trainer.py_docs.md)

### `save_checkpoint`

Occurrences: 5

Context: ...             inspect.signature(self.model_wrapped.save_checkpoint).parameters.keys()             )             if a...

[View in documentation](trainer.py_docs.md)

### `save_file`

Occurrences: 1

Context: ...afetensors:                     safetensors.torch.save_file(                         state_dict, os.path.join...

[View in documentation](trainer.py_docs.md)

### `save_fsdp_model`

Occurrences: 3

Context: ...d_fsdp_optimizer,         release_memory,         save_fsdp_model,         save_fsdp_optimizer,     )     from acce...

[View in documentation](trainer.py_docs.md)

### `save_fsdp_optimizer`

Occurrences: 2

Context: ... release_memory,         save_fsdp_model,         save_fsdp_optimizer,     )     from accelerate.utils.memory import cl...

[View in documentation](trainer.py_docs.md)

### `save_full_checkpoints`

Occurrences: 1

Context: ...have saved checkpoints             xm.rendezvous("save_full_checkpoints")             # Master save full checkpoint      ...

[View in documentation](trainer.py_docs.md)

### `save_function`

Occurrences: 3

Context: ...ate_dict=full_state_dict,                         save_function=xm.save,                         safe_serializati...

[View in documentation](trainer.py_docs.md)

### `save_metrics`

Occurrences: 1

Context: ... _get_learning_rate, log_metrics, metrics_format, save_metrics, save_state      def __init__(         self,     ...

[View in documentation](trainer.py_docs.md)

### `save_model`

Occurrences: 6

Context: ...OINT_DIR}-{self.state.global_step}")         self.save_model(output_dir, _internal_call=True)         if self....

[View in documentation](trainer.py_docs.md)

### `save_on_each_node`

Occurrences: 1

Context: ...       "on multiple nodes, you should activate `--save_on_each_node`."             )      def _issue_warnings_after_l...

[View in documentation](trainer.py_docs.md)

### `save_only_model`

Occurrences: 6

Context: ...t = best_checkpoint_dir          if not self.args.save_only_model:             # Save optimizer and scheduler      ...

[View in documentation](trainer.py_docs.md)

### `save_pretrained`

Occurrences: 12

Context: ...re in 1D parallelism, so all ranks need to go to `save_pretrained`         elif (tp_size := getattr(self.model, "_t...

[View in documentation](trainer.py_docs.md)

### `save_safetensors`

Occurrences: 9

Context: ... avoid an OOM error.                 if self.args.save_safetensors and os.path.isfile(safe_weights_file):           ...

[View in documentation](trainer.py_docs.md)

### `save_state`

Occurrences: 1

Context: ..._rate, log_metrics, metrics_format, save_metrics, save_state      def __init__(         self,         model: U...

[View in documentation](trainer.py_docs.md)

### `save_steps`

Occurrences: 2

Context: ...         "eval_steps": "eval_steps",             "save_steps": "save_steps",         }          has_warning = ...

[View in documentation](trainer.py_docs.md)

### `save_strategy`

Occurrences: 6

Context: ...n `eval_dataset`. "             )         if args.save_strategy == SaveStrategy.BEST or args.load_best_model_at_e...

[View in documentation](trainer.py_docs.md)

### `save_to_json`

Occurrences: 2

Context: ...l"] = self.control.state()             self.state.save_to_json(os.path.join(output_dir, TRAINER_STATE_NAME))    ...

[View in documentation](trainer.py_docs.md)

### `save_total_limit`

Occurrences: 13

Context: ...n_dir)          # Delete the last checkpoint when save_total_limit=1 if it's different from the best checkpoint and ...

[View in documentation](trainer.py_docs.md)

### `saving_checkpoint`

Occurrences: 1

Context: ...lasses = (PushToHubMixin,)         xm.rendezvous("saving_checkpoint")         if self.is_fsdp_xla_v1_enabled:        ...

[View in documentation](trainer.py_docs.md)

### `saving_optimizer_states`

Occurrences: 1

Context: ...torch_xla_available():             xm.rendezvous("saving_optimizer_states")             if self.is_fsdp_xla_v1_enabled:    ...

[View in documentation](trainer.py_docs.md)

### `saving_scaler_state`

Occurrences: 1

Context: ...torch_xla_available():             xm.rendezvous("saving_scaler_state")             with warnings.catch_warnings(record...

[View in documentation](trainer.py_docs.md)

### `scale_parameter`

Occurrences: 2

Context: ...= Adafactor             optimizer_kwargs.update({"scale_parameter": False, "relative_step": False})         elif ar...

[View in documentation](trainer.py_docs.md)

### `scale_type`

Occurrences: 2

Context: ...ptim_args.pop("proj", "random"),                 "scale_type": optim_args.pop("scale_type", "channel"),       ...

[View in documentation](trainer.py_docs.md)

### `scale_wrt_gas`

Occurrences: 1

Context: ...istributedType.DEEPSPEED:                 kwargs["scale_wrt_gas"] = False              self.accelerator.backward(...

[View in documentation](trainer.py_docs.md)

### `scaler_state`

Occurrences: 3

Context: ...   check_torch_load_is_safe()                     scaler_state = torch.load(                         os.path.joi...

[View in documentation](trainer.py_docs.md)

### `schedulefree`

Occurrences: 8

Context: ...tError(                     "You need to install `schedulefree` in order to use schedulefree optimizers. "      ...

[View in documentation](trainer.py_docs.md)

### `scheduler_specific_kwargs`

Occurrences: 1

Context: ...raining_steps=num_training_steps,                 scheduler_specific_kwargs=self.args.lr_scheduler_kwargs,             )     ...

[View in documentation](trainer.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...iner class, to easily train a 🤗 Transformers from scratch or finetune it on a new task. """  import context...

[View in documentation](trainer.py_docs.md)

### `seed_worker`

Occurrences: 2

Context: ...e_post_forward_hook,     number_of_arguments,     seed_worker,     set_seed,     speed_metrics, ) from .trainin...

[View in documentation](trainer.py_docs.md)

### `self.optimizer.`

Occurrences: 18

Context: ...             break             for param_group in self.optimizer.param_groups:                 if len(param_group["...

[View in documentation](trainer.py_docs.md)

### `send_cpu_data_to_device`

Occurrences: 3

Context: ..._pt_warnings(caught_warnings)                  xm.send_cpu_data_to_device(optimizer_state, self.args.device)               ...

[View in documentation](trainer.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...ntion_mask.dim() == 2:             # (batch_size, seq_len) - standard padding mask, compatible with causal ...

[View in documentation](trainer.py_docs.md)

### `set_adapter`

Occurrences: 1

Context: ...== active_adapter))                         model.set_adapter(active_adapter)                     else:        ...

[View in documentation](trainer.py_docs.md)

### `set_epoch`

Occurrences: 3

Context: ...eed of this `generator` at each epoch) or have a `set_epoch()` method that internally             sets the se...

[View in documentation](trainer.py_docs.md)

### `set_format`

Occurrences: 1

Context: ...__) < version.parse("1.4.0"):             dataset.set_format(                 type=dataset.format["type"], col...

[View in documentation](trainer.py_docs.md)

### `set_global_mesh`

Occurrences: 1

Context: ...= xr.global_runtime_device_count()             xs.set_global_mesh(xs.Mesh(np.array(range(num_devices)), (num_device...

[View in documentation](trainer.py_docs.md)

### `set_initial_training_values`

Occurrences: 2

Context: ...taloader,             max_steps,         ) = self.set_initial_training_values(args, train_dataloader, total_train_batch_size)  ...

[View in documentation](trainer.py_docs.md)

### `set_mixed_precision`

Occurrences: 1

Context: ...               self.accelerator.state.fsdp_plugin.set_mixed_precision(                     self.model.hf_quantizer.quan...

[View in documentation](trainer.py_docs.md)

### `set_rng_state`

Occurrences: 2

Context: ...eckpoint_rng_state["numpy"])         torch.random.set_rng_state(checkpoint_rng_state["cpu"])         if is_torch_...

[View in documentation](trainer.py_docs.md)

### `set_rng_state_for_device`

Occurrences: 6

Context: ...sue_pt_warnings,     remove_dummy_checkpoint,     set_rng_state_for_device, ) from .trainer_utils import (     PREFIX_CHECKP...

[View in documentation](trainer.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...ok,     number_of_arguments,     seed_worker,     set_seed,     speed_metrics, ) from .training_args import ...

[View in documentation](trainer.py_docs.md)

### `set_state`

Occurrences: 1

Context: ...checkpoint_rng_state["python"])         np.random.set_state(checkpoint_rng_state["numpy"])         torch.rand...

[View in documentation](trainer.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...el = args.get_process_log_level()         logging.set_verbosity(log_level)          # force device and distribute...

[View in documentation](trainer.py_docs.md)

### `setup_low_rank_optimizer`

Occurrences: 3

Context: ... "eps": args.adam_epsilon,         }          def setup_low_rank_optimizer(             optimizer_name: str,             opt...

[View in documentation](trainer.py_docs.md)

### `shard_files`

Occurrences: 2

Context: ...     index = json.loads(f.read())                 shard_files = list(set(index["weight_map"].values()))        ...

[View in documentation](trainer.py_docs.md)

### `shard_metadata`

Occurrences: 2

Context: ...self.optimizer.state_dict(),                     "shard_metadata": self.model.get_shard_metadata(),               ...

[View in documentation](trainer.py_docs.md)

### `shard_optimizer_state`

Occurrences: 2

Context: ...          if smp.rdp_rank() == 0 or smp.state.cfg.shard_optimizer_state:                 smp.save(                     op...

[View in documentation](trainer.py_docs.md)

### `shard_output`

Occurrences: 3

Context: ...self.is_fsdp_xla_v2_enabled:                  def shard_output(output, mesh):                     from .modeling...

[View in documentation](trainer.py_docs.md)

### `shift_labels`

Occurrences: 5

Context: ...(inputs["input_ids"].size(0), -1)             if "shift_labels" not in inputs:                 logger.warning_on...

[View in documentation](trainer.py_docs.md)

### `should_epoch_stop`

Occurrences: 2

Context: ...rk_step here.                     if self.control.should_epoch_stop or self.control.should_training_stop:            ...

[View in documentation](trainer.py_docs.md)

### `should_evaluate`

Occurrences: 1

Context: ...)          metrics = None         if self.control.should_evaluate:             metrics = self._evaluate(trial, igno...

[View in documentation](trainer.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...learning_rate=None     ):         if self.control.should_log and self.state.global_step > self._globalstep_las...

[View in documentation](trainer.py_docs.md)

### `should_prune`

Occurrences: 1

Context: ...rt(self.objective, step)                 if trial.should_prune():                     self.callback_handler.on_t...

[View in documentation](trainer.py_docs.md)

### `should_save`

Occurrences: 23

Context: ...         self.init_hf_repo()         if self.args.should_save:             os.makedirs(self.args.output_dir, ex...

[View in documentation](trainer.py_docs.md)

### `should_save_model`

Occurrences: 1

Context: ...one) is not None:             if self.accelerator.should_save_model:                 self._save(output_dir)         #...

[View in documentation](trainer.py_docs.md)

### `should_training_stop`

Occurrences: 4

Context: ...if self.control.should_epoch_stop or self.control.should_training_stop:                         if is_torch_xla_availabl...

[View in documentation](trainer.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...ort math import os import random import re import shutil import sys import tempfile import time import war...

[View in documentation](trainer.py_docs.md)

### `signature_columns`

Occurrences: 7

Context: ...  self._set_signature_columns_if_needed()         signature_columns = self._signature_columns          ignored_column...

[View in documentation](trainer.py_docs.md)

### `size_based_auto_wrap_policy`

Occurrences: 2

Context: ...istributed.fsdp.wrap import (                     size_based_auto_wrap_policy,                     transformer_auto_wrap_policy...

[View in documentation](trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 2

Context: ...ilable():     from accelerate import Accelerator, skip_first_batches     from accelerate.state import AcceleratorState...

[View in documentation](trainer.py_docs.md)

### `skip_memory_metrics`

Occurrences: 1

Context: ...._memory_tracker = TrainerMemoryTracker(self.args.skip_memory_metrics)         self._memory_tracker.start()          # ...

[View in documentation](trainer.py_docs.md)

### `skip_scheduler`

Occurrences: 3

Context: ...      self._evaluate(trial, ignore_keys_for_eval, skip_scheduler=True)          for epoch in range(epochs_trained,...

[View in documentation](trainer.py_docs.md)

### `smdistributed.modelparallel.torch`

Occurrences: 1

Context: ... False   if is_sagemaker_mp_enabled():     import smdistributed.modelparallel.torch as smp      from .trainer_pt_utils import smp_for...

[View in documentation](trainer.py_docs.md)

### `smp_forward_backward`

Occurrences: 2

Context: ...l.torch as smp      from .trainer_pt_utils import smp_forward_backward, smp_forward_only, smp_gather, smp_nested_concat ...

[View in documentation](trainer.py_docs.md)

### `smp_forward_only`

Occurrences: 2

Context: ...om .trainer_pt_utils import smp_forward_backward, smp_forward_only, smp_gather, smp_nested_concat  if is_peft_availa...

[View in documentation](trainer.py_docs.md)

### `smp_gather`

Occurrences: 2

Context: ...ls import smp_forward_backward, smp_forward_only, smp_gather, smp_nested_concat  if is_peft_available():     f...

[View in documentation](trainer.py_docs.md)

### `smp_nested_concat`

Occurrences: 3

Context: ...p_forward_backward, smp_forward_only, smp_gather, smp_nested_concat  if is_peft_available():     from peft import Pef...

[View in documentation](trainer.py_docs.md)

### `speed_metrics`

Occurrences: 5

Context: ..._of_arguments,     seed_worker,     set_seed,     speed_metrics, ) from .training_args import OptimizerNames, Par...

[View in documentation](trainer.py_docs.md)

### `split_batches`

Occurrences: 1

Context: ... accelerator config         dataloader_params = ["split_batches", "dispatch_batches", "even_batches", "use_seedab...

[View in documentation](trainer.py_docs.md)

### `spmd_fully_sharded_data_parallel`

Occurrences: 1

Context: ...:                     from torch_xla.experimental.spmd_fully_sharded_data_parallel import (                         SpmdFullySharded...

[View in documentation](trainer.py_docs.md)

### `stable_adamw`

Occurrences: 1

Context: ...ou need to install `torch-optimi` in order to use stable_adamw optimizers. "                     "Install it wit...

[View in documentation](trainer.py_docs.md)

### `stable_adamw_kwargs`

Occurrences: 2

Context: ...s["weight_decay"] = args.weight_decay             stable_adamw_kwargs = {                 "decouple_lr": bool(optim_arg...

[View in documentation](trainer.py_docs.md)

### `start_time`

Occurrences: 18

Context: ...=True):,}")          self.state.epoch = 0         start_time = time.time()         self.initial_num_input_toke...

[View in documentation](trainer.py_docs.md)

### `state_attr`

Occurrences: 2

Context: ...the checkpoint directory: "         for arg_attr, state_attr in attributes_map.items():             arg_value ...

[View in documentation](trainer.py_docs.md)

### `state_dict`

Occurrences: 48

Context: ...TATE_NAME))             torch.save(self.optimizer.state_dict(), os.path.join(output_dir, OPTIMIZER_NAME))     ...

[View in documentation](trainer.py_docs.md)

### `state_dict_type`

Occurrences: 2

Context: ...E_DICT" in str(self.accelerator.state.fsdp_plugin.state_dict_type):                 state_dict = self.accelerator.g...

[View in documentation](trainer.py_docs.md)

### `state_value`

Occurrences: 4

Context: ...etattr(training_args, arg_attr, None)             state_value = getattr(trainer_state, state_attr, None)       ...

[View in documentation](trainer.py_docs.md)

### `stateful_callbacks`

Occurrences: 8

Context: ...ss_zero=self.is_world_process_zero(),             stateful_callbacks=[                 cb for cb in self.callback_hand...

[View in documentation](trainer.py_docs.md)

### `steps_in_epoch`

Occurrences: 5

Context: ...   epoch_dataloader.set_epoch(epoch)              steps_in_epoch = (                 len(epoch_dataloader)        ...

[View in documentation](trainer.py_docs.md)

### `steps_trained_in_current_epoch`

Occurrences: 9

Context: ...ut_tokens_seen         epochs_trained = 0         steps_trained_in_current_epoch = 0          # Check if continuing training from ...

[View in documentation](trainer.py_docs.md)

### `stop_and_update_metrics`

Occurrences: 4

Context: ...         # very last         self._memory_tracker.stop_and_update_metrics()          self.is_fsdp_xla_v2_enabled = args.fsd...

[View in documentation](trainer.py_docs.md)

### `store_flos`

Occurrences: 4

Context: ...teps=self.state.max_steps,         )         self.store_flos()         metrics["total_flos"] = self.state.tota...

[View in documentation](trainer.py_docs.md)

### `stored_callback`

Occurrences: 4

Context: ...ck_handler.callbacks + [self.control]         for stored_callback, data in self.state.stateful_callbacks.items():  ...

[View in documentation](trainer.py_docs.md)

### `subdir_name`

Occurrences: 4

Context: ...  if adapter_subdirs:                         for subdir_name in adapter_subdirs:                             p...

[View in documentation](trainer.py_docs.md)

### `supported_classes`

Occurrences: 7

Context: ...hen be reloaded using `from_pretrained()`         supported_classes = (PushToHubMixin,)         xm.rendezvous("saving...

[View in documentation](trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...e we perform prefetching, we need to manually set sync_gradients                     self.accelerator.gradient_sta...

[View in documentation](trainer.py_docs.md)

### `syncfree`

Occurrences: 2

Context: ...          try:                 from torch_xla.amp.syncfree import AdamW                  optimizer_cls = Ada...

[View in documentation](trainer.py_docs.md)

### `t_alpha`

Occurrences: 3

Context: ...epsilon)),                 }                  if "t_alpha" in optim_args:                     additional_op...

[View in documentation](trainer.py_docs.md)

### `target_cls`

Occurrences: 2

Context: ...callable(m, *args, **kwargs):                     target_cls = FSDP if not self.is_fsdp_xla_v2_enabled else FS...

[View in documentation](trainer.py_docs.md)

### `target_module_exists`

Occurrences: 3

Context: ... module in model.named_modules():                 target_module_exists, is_regex = check_target_module_exists(          ...

[View in documentation](trainer.py_docs.md)

### `target_params`

Occurrences: 3

Context: ...me} ({args.optim_target_modules}).")              target_params = [p for n, p in model.named_parameters() if n in...

[View in documentation](trainer.py_docs.md)

### `target_params_names`

Occurrences: 5

Context: ..., "-") == "all-linear"             )              target_params_names = []             for module_name, module in model...

[View in documentation](trainer.py_docs.md)

### `temp_checkpoint_dir`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as temp_checkpoint_dir:                 checkpoint = None               ...

[View in documentation](trainer.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... random import re import shutil import sys import tempfile import time import warnings from collections.abc ...

[View in documentation](trainer.py_docs.md)

### `tensor_parallel`

Occurrences: 1

Context: ...:             return deepspeed_config.config.get("tensor_parallel", {}).get("autotp_size", 1)          # 3. Default...

[View in documentation](trainer.py_docs.md)

### `test_bleu`

Occurrences: 1

Context: ...the metrics "bleu" will be named                 "test_bleu" if the prefix is "test" (default)          <Tip>...

[View in documentation](trainer.py_docs.md)

### `test_dataloader`

Occurrences: 2

Context: ...ble         self._memory_tracker.start()          test_dataloader = self.get_test_dataloader(test_dataset)         ...

[View in documentation](trainer.py_docs.md)

### `test_dataset`

Occurrences: 7

Context: ...key,         )      def get_test_dataloader(self, test_dataset: Dataset) -> DataLoader:         """         Retu...

[View in documentation](trainer.py_docs.md)

### `this`

Occurrences: 48

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](trainer.py_docs.md)

### `tie_weights`

Occurrences: 3

Context: ...llel_mode == ParallelMode.TPU and hasattr(model, "tie_weights"):             model.tie_weights()      def _alig...

[View in documentation](trainer.py_docs.md)

### `time`

Occurrences: 14

Context: ...e import shutil import sys import tempfile import time import warnings from collections.abc import Calla...

[View in documentation](trainer.py_docs.md)

### `tmp_trainer`

Occurrences: 2

Context: ...           `output_dir` set to a directory named *tmp_trainer* in the current directory if not provided.       ...

[View in documentation](trainer.py_docs.md)

### `to_cpu_and_numpy`

Occurrences: 4

Context: ...cumulation_steps == 0:                 all_losses.to_cpu_and_numpy()                 all_preds.to_cpu_and_numpy()   ...

[View in documentation](trainer.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...accelerator_config = self.args.accelerator_config.to_dict()          # Extract dataloader config params fro...

[View in documentation](trainer.py_docs.md)

### `to_model_card`

Occurrences: 1

Context: ...,         )         model_card = training_summary.to_model_card()         with open(model_card_filepath, "w") as ...

[View in documentation](trainer.py_docs.md)

### `to_save`

Occurrences: 1

Context: ..._config set, so we check accelerate if we're on a to_save rank         elif getattr(self.accelerator, "para...

[View in documentation](trainer.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...(     is_torch_greater_or_equal_than_2_3, ) from .tokenization_utils_base import PreTrainedTokenizerBase from .trainer_call...

[View in documentation](trainer.py_docs.md)

### `tokenizer_has_new_bos`

Occurrences: 3

Context: ...ken is not None]          # 2 - Align BOS         tokenizer_has_new_bos = tokenizer.bos_token_id != self.model.config.bos...

[View in documentation](trainer.py_docs.md)

### `tokenizer_has_new_eos`

Occurrences: 4

Context: ...y hold more than one EOS         # token.         tokenizer_has_new_eos = tokenizer.eos_token_id != self.model.config.eos...

[View in documentation](trainer.py_docs.md)

### `tokenizer_has_new_pad`

Occurrences: 3

Context: ...zer.bos_token_id          # 3 - Align PAD         tokenizer_has_new_pad = tokenizer.pad_token_id != self.model.config.pad...

[View in documentation](trainer.py_docs.md)

### `torch`

Occurrences: 170

Context: ...f_hub_utils import numpy as np import safetensors.torch import torch import torch.distributed as dist fro...

[View in documentation](trainer.py_docs.md)

### `torch.distributed`

Occurrences: 5

Context: ...s np import safetensors.torch import torch import torch.distributed as dist from huggingface_hub import CommitInfo, M...

[View in documentation](trainer.py_docs.md)

