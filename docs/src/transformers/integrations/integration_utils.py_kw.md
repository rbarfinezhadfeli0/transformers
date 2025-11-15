# Keywords: integration_utils.py

**File**: `src/transformers/integrations/integration_utils.py`
**Keywords extracted**: 487

---

## Keyword Index

### `ASHAScheduler`

Occurrences: 2

Context: ...n kwargs:         from ray.tune.schedulers import ASHAScheduler, HyperBandForBOHB, MedianStoppingRule, Population...

[View in documentation](integration_utils.py_docs.md)

### `AttributeError`

Occurrences: 7

Context: ...otFoundError, ImportError, ValueError, TypeError, AttributeError, KeyError):     _comet_version = None     _is_com...

[View in documentation](integration_utils.py_docs.md)

### `AzureMLCallback`

Occurrences: 3

Context: ...h, framework="transformers"             )   class AzureMLCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `BaseTrial`

Occurrences: 1

Context: ...optuna          if isinstance(trial, optuna.trial.BaseTrial):             return trial.params      if is_ray_...

[View in documentation](integration_utils.py_docs.md)

### `BestRun`

Occurrences: 8

Context: ...rom ..trainer_utils import PREFIX_CHECKPOINT_DIR, BestRun, IntervalStrategy  # noqa: E402 from ..training_a...

[View in documentation](integration_utils.py_docs.md)

### `CLIReporter`

Occurrences: 2

Context: ...rter" not in kwargs:         from ray.tune import CLIReporter          kwargs["progress_reporter"] = CLIReporte...

[View in documentation](integration_utils.py_docs.md)

### `ClearMLCallback`

Occurrences: 38

Context: ...ess_zero:             self.tracker.stop()   class ClearMLCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `CodeCarbon`

Occurrences: 1

Context: ...ne and state.is_local_process_zero:             # CodeCarbon will automatically handle environment variables f...

[View in documentation](integration_utils.py_docs.md)

### `CodeCarbonCallback`

Occurrences: 5

Context: ...[name].log(value, step=state.global_step)   class CodeCarbonCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `CometCallback`

Occurrences: 3

Context: ...s)             self._trackio.log(metrics)   class CometCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `ConfigError`

Occurrences: 2

Context: ...tup         from wandb.sdk.lib.config_util import ConfigError as WandbConfigError          if state.is_world_pr...

[View in documentation](integration_utils.py_docs.md)

### `DVCLiveCallback`

Occurrences: 3

Context: ... TableRenderer().to_html(log_history_df))   class DVCLiveCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `DagsHub`

Occurrences: 2

Context: ...:     """     A [`TrainerCallback`] that logs to [DagsHub](https://dagshub.com/). Extends [`MLflowCallback`...

[View in documentation](integration_utils.py_docs.md)

### `DagsHubCallback`

Occurrences: 4

Context: ...   ):             self._ml_flow.end_run()   class DagsHubCallback(MLflowCallback):     """     A [`TrainerCallback`...

[View in documentation](integration_utils.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...rt TableRenderer              log_history_df = pd.DataFrame(state.log_history)             Deck("Log History"...

[View in documentation](integration_utils.py_docs.md)

### `Deck`

Occurrences: 3

Context: ...t to True, the training logs are saved as a Flyte Deck.          sync_checkpoints (`bool`, *optional*, d...

[View in documentation](integration_utils.py_docs.md)

### `ENV_VARS_TRUE_VALUES`

Occurrences: 8

Context: ...rt ParallelMode  # noqa: E402 from ..utils import ENV_VARS_TRUE_VALUES, is_torch_xla_available  # noqa: E402   # Integra...

[View in documentation](integration_utils.py_docs.md)

### `EmissionsTracker`

Occurrences: 1

Context: ...ation             self.tracker = self._codecarbon.EmissionsTracker(output_dir=args.output_dir)      def on_train_beg...

[View in documentation](integration_utils.py_docs.md)

### `Enum`

Occurrences: 3

Context: ...e from dataclasses import fields from enum import Enum from pathlib import Path from typing import TYPE_...

[View in documentation](integration_utils.py_docs.md)

### `ExperimentAnalysis`

Occurrences: 1

Context: ...io/en/latest/tune/api_docs/analysis.html#ray.tune.ExperimentAnalysis.get_best_trial)             for more options     ...

[View in documentation](integration_utils.py_docs.md)

### `ExperimentConfig`

Occurrences: 1

Context: ...omet_ml              experiment_config = comet_ml.ExperimentConfig(name=args.run_name)              self._experiment...

[View in documentation](integration_utils.py_docs.md)

### `FixedTrial`

Occurrences: 1

Context: ...trial)                 fixed_trial = optuna.trial.FixedTrial(trial.params, trial.number)                 trial...

[View in documentation](integration_utils.py_docs.md)

### `FlyteCallback`

Occurrences: 4

Context: ....copy_from_dict(flat_dict, prefix=prefix)   class FlyteCallback(TrainerCallback):     """A [`TrainerCallback`] th...

[View in documentation](integration_utils.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](integration_utils.py_docs.md)

### `ImportError`

Occurrences: 8

Context: ... except (importlib.metadata.PackageNotFoundError, ImportError, ValueError, TypeError, AttributeError, KeyError)...

[View in documentation](integration_utils.py_docs.md)

### `IntervalStrategy`

Occurrences: 2

Context: ...iner_utils import PREFIX_CHECKPOINT_DIR, BestRun, IntervalStrategy  # noqa: E402 from ..training_args import Paralle...

[View in documentation](integration_utils.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...portError, ValueError, TypeError, AttributeError, KeyError):     _comet_version = None     _is_comet_install...

[View in documentation](integration_utils.py_docs.md)

### `Live`

Occurrences: 10

Context: ...s/huggingface).      Args:         live (`dvclive.Live`, *optional*, defaults to `None`):             Op...

[View in documentation](integration_utils.py_docs.md)

### `MLflowCallback`

Occurrences: 5

Context: ...self.azureml_run.log(k, v, description=k)   class MLflowCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `MedianStoppingRule`

Occurrences: 2

Context: ...chedulers import ASHAScheduler, HyperBandForBOHB, MedianStoppingRule, PopulationBasedTraining          # Check for `do...

[View in documentation](integration_utils.py_docs.md)

### `Metric`

Occurrences: 2

Context: ...ocess_zero:             from dvclive.plots import Metric             from dvclive.utils import standardize...

[View in documentation](integration_utils.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...ner.add_callback(ProgressCallback)         except ModuleNotFoundError:             pass          local_trainer.objectiv...

[View in documentation](integration_utils.py_docs.md)

### `NeptuneCallback`

Occurrences: 12

Context: ...ns. You provided a custom Neptune run to         `NeptuneCallback` with the `run` argument. For the integration to ...

[View in documentation](integration_utils.py_docs.md)

### `NeptuneMissingApiTokenException`

Occurrences: 3

Context: ...it_run             from neptune.exceptions import NeptuneMissingApiTokenException, NeptuneMissingProjectNameException         excep...

[View in documentation](integration_utils.py_docs.md)

### `NeptuneMissingConfiguration`

Occurrences: 2

Context: ...(str(self.path)).add_dir(args.output_dir)   class NeptuneMissingConfiguration(Exception):     def __init__(self):         super...

[View in documentation](integration_utils.py_docs.md)

### `NeptuneMissingProjectNameException`

Occurrences: 3

Context: ...xceptions import NeptuneMissingApiTokenException, NeptuneMissingProjectNameException         except ImportError:             from nept...

[View in documentation](integration_utils.py_docs.md)

### `NotebookProgressCallback`

Occurrences: 2

Context: ...          from transformers.utils.notebook import NotebookProgressCallback              if local_trainer.pop_callback(Notebo...

[View in documentation](integration_utils.py_docs.md)

### `OutputModel`

Occurrences: 1

Context: ... time.")             output_model = self._clearml.OutputModel(task=self._clearml_task, name=name)             o...

[View in documentation](integration_utils.py_docs.md)

### `PREFIX_CHECKPOINT_DIR`

Occurrences: 3

Context: ...allback  # noqa: E402 from ..trainer_utils import PREFIX_CHECKPOINT_DIR, BestRun, IntervalStrategy  # noqa: E402 from ..t...

[View in documentation](integration_utils.py_docs.md)

### `PackageNotFoundError`

Occurrences: 3

Context: ...met_configured = False except (importlib.metadata.PackageNotFoundError, ImportError, ValueError, TypeError, AttributeErr...

[View in documentation](integration_utils.py_docs.md)

### `ParallelMode`

Occurrences: 5

Context: ...trategy  # noqa: E402 from ..training_args import ParallelMode  # noqa: E402 from ..utils import ENV_VARS_TRUE_V...

[View in documentation](integration_utils.py_docs.md)

### `Path`

Occurrences: 5

Context: ... fields from enum import Enum from pathlib import Path from typing import TYPE_CHECKING, Any, Literal, O...

[View in documentation](integration_utils.py_docs.md)

### `PeftMixedModel`

Occurrences: 1

Context: ...name__ == "PeftModel" or type(model).__name__ == "PeftMixedModel":                     trainable_params, all_param...

[View in documentation](integration_utils.py_docs.md)

### `PeftModel`

Occurrences: 1

Context: ...eters                 if type(model).__name__ == "PeftModel" or type(model).__name__ == "PeftMixedModel":    ...

[View in documentation](integration_utils.py_docs.md)

### `PopulationBasedTraining`

Occurrences: 2

Context: ...AScheduler, HyperBandForBOHB, MedianStoppingRule, PopulationBasedTraining          # Check for `do_eval` and `eval_during_t...

[View in documentation](integration_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...] Running in WANDB offline mode")  from .. import PreTrainedModel, TrainingArguments from .. import __version__ as ...

[View in documentation](integration_utils.py_docs.md)

### `ProgressCallback`

Occurrences: 2

Context: ...card  # noqa: E402 from ..trainer_callback import ProgressCallback, TrainerCallback  # noqa: E402 from ..trainer_uti...

[View in documentation](integration_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 2

Context: ... __version__ as version from ..utils import (     PushToHubMixin,     flatten_dict,     is_datasets_available,    ...

[View in documentation](integration_utils.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ault_logdir() -> str:     """     Same default as PyTorch     """     import socket     from datetime impor...

[View in documentation](integration_utils.py_docs.md)

### `PythonModel`

Occurrences: 1

Context: ...                python_model=self._ml_flow.pyfunc.PythonModel(),             )      def __del__(self):         ...

[View in documentation](integration_utils.py_docs.md)

### `Repo`

Occurrences: 4

Context: ...l dagshub`.")          from dagshub.upload import Repo          self.Repo = Repo      def setup(self, *a...

[View in documentation](integration_utils.py_docs.md)

### `RuntimeError`

Occurrences: 17

Context: ...trial, dict):             return trial      raise RuntimeError(f"Unknown type for trial {trial.__class__}")   de...

[View in documentation](integration_utils.py_docs.md)

### `SummaryWriter`

Occurrences: 4

Context: ....org/tensorboard).      Args:         tb_writer (`SummaryWriter`, *optional*):             The writer to use. Wil...

[View in documentation](integration_utils.py_docs.md)

### `SwanLab`

Occurrences: 12

Context: ...] that logs metrics, media, model checkpoints to [SwanLab](https://swanlab.cn/).     """      def __init__(...

[View in documentation](integration_utils.py_docs.md)

### `SwanLabCallback`

Occurrences: 3

Context: ...", copy=True)             self.live.end()   class SwanLabCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... Enum from pathlib import Path from typing import TYPE_CHECKING, Any, Literal, Optional, Union  import numpy as n...

[View in documentation](integration_utils.py_docs.md)

### `TableRenderer`

Occurrences: 2

Context: ...        from flytekitplugins.deck.renderer import TableRenderer              log_history_df = pd.DataFrame(state....

[View in documentation](integration_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ...ective, "done": True})              with tempfile.TemporaryDirectory() as temp_checkpoint_dir:                 local_t...

[View in documentation](integration_utils.py_docs.md)

### `TensorBoard`

Occurrences: 2

Context: ...er(skip_memory_metrics=True)      # The model and TensorBoard writer do not pickle so we have to remove them (i...

[View in documentation](integration_utils.py_docs.md)

### `TensorBoardCallback`

Occurrences: 4

Context: ... hp search.     _tb_writer = trainer.pop_callback(TensorBoardCallback)     trainer.model = None      # Setup default `r...

[View in documentation](integration_utils.py_docs.md)

### `TrackioCallback`

Occurrences: 3

Context: ...ics)             self._wandb.log(metrics)   class TrackioCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](integration_utils.py_docs.md)

### `Trainer`

Occurrences: 21

Context: ...er.warning(             "Memory tracking for your Trainer is currently "             "enabled. Automaticall...

[View in documentation](integration_utils.py_docs.md)

### `TrainerCallback`

Occurrences: 26

Context: ... from ..trainer_callback import ProgressCallback, TrainerCallback  # noqa: E402 from ..trainer_utils import PREFIX_...

[View in documentation](integration_utils.py_docs.md)

### `TrainerMemoryTracker`

Occurrences: 2

Context: ...mory_metrics:         from ..trainer_utils import TrainerMemoryTracker          logger.warning(             "Memory trac...

[View in documentation](integration_utils.py_docs.md)

### `TrainingArguments`

Occurrences: 13

Context: ...B offline mode")  from .. import PreTrainedModel, TrainingArguments from .. import __version__ as version from ..util...

[View in documentation](integration_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ta.PackageNotFoundError, ImportError, ValueError, TypeError, AttributeError, KeyError):     _comet_version = ...

[View in documentation](integration_utils.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...rtlib.metadata.PackageNotFoundError, ImportError, ValueError, TypeError, AttributeError, KeyError):     _comet...

[View in documentation](integration_utils.py_docs.md)

### `WandbCallback`

Occurrences: 6

Context: ...`pip install wandb`")     import wandb      # add WandbCallback if not already added in trainer callbacks     rep...

[View in documentation](integration_utils.py_docs.md)

### `WandbConfigError`

Occurrences: 2

Context: ...m wandb.sdk.lib.config_util import ConfigError as WandbConfigError          if state.is_world_process_zero:         ...

[View in documentation](integration_utils.py_docs.md)

### `WandbLogModel`

Occurrences: 7

Context: ...      ):             print(model, file=f)   class WandbLogModel(str, Enum):     """Enum of possible log model val...

[View in documentation](integration_utils.py_docs.md)

### `__del__`

Occurrences: 2

Context: ...flow.pyfunc.PythonModel(),             )      def __del__(self):         # if the previous run is not termi...

[View in documentation](integration_utils.py_docs.md)

### `__init__`

Occurrences: 18

Context: ....path.join(datasets.load.init_dynamic_modules(), "__init__.py")             # load dynamic_modules from path...

[View in documentation](integration_utils.py_docs.md)

### `__version__`

Occurrences: 2

Context: ...PreTrainedModel, TrainingArguments from .. import __version__ as version from ..utils import (     PushToHubMix...

[View in documentation](integration_utils.py_docs.md)

### `_copy_training_args_as_hparams`

Occurrences: 3

Context: ...arml.Task.running_locally():                 self._copy_training_args_as_hparams(args, suffixed_hparams_section)                 s...

[View in documentation](integration_utils.py_docs.md)

### `_ensure_at_least_run_without_monitoring`

Occurrences: 2

Context: ...self._force_reset_monitoring_run = False      def _ensure_at_least_run_without_monitoring(self):         if self._initial_run is not None: ...

[View in documentation](integration_utils.py_docs.md)

### `_ensure_run_with_monitoring`

Occurrences: 2

Context: ...fetch()         self._initial_run = None      def _ensure_run_with_monitoring(self):         if self._initial_run is not None: ...

[View in documentation](integration_utils.py_docs.md)

### `_init_summary_writer`

Occurrences: 3

Context: ...r = os.path.expanduser(self.logging_dir)      def _init_summary_writer(self, args):         if self._SummaryWriter is no...

[View in documentation](integration_utils.py_docs.md)

### `_initialize_run`

Occurrences: 4

Context: ...l self._run             self._run = None      def _initialize_run(self, **additional_neptune_kwargs):         try: ...

[View in documentation](integration_utils.py_docs.md)

### `_is_package_available`

Occurrences: 2

Context: ...sion  from transformers.utils.import_utils import _is_package_available   if os.getenv("WANDB_MODE") == "offline":     pr...

[View in documentation](integration_utils.py_docs.md)

### `_log_hyper_param_search_parameters`

Occurrences: 2

Context: ...    model.config.to_dict()             )      def _log_hyper_param_search_parameters(self, state):         if state and hasattr(state,...

[View in documentation](integration_utils.py_docs.md)

### `_log_integration_version`

Occurrences: 2

Context: ...turn self.run[self._base_namespace_path]      def _log_integration_version(self):         self.run[NeptuneCallback.integrati...

[View in documentation](integration_utils.py_docs.md)

### `_log_model_checkpoint`

Occurrences: 2

Context: ...k.trial_params_key] = state.trial_params      def _log_model_checkpoint(self, source_directory: str, checkpoint: str):   ...

[View in documentation](integration_utils.py_docs.md)

### `_log_model_parameters`

Occurrences: 2

Context: ...rameters_key] = args.to_sanitized_dict()      def _log_model_parameters(self, model):         from neptune.utils import s...

[View in documentation](integration_utils.py_docs.md)

### `_log_trainer_parameters`

Occurrences: 2

Context: ...lback.integration_version_key] = version      def _log_trainer_parameters(self, args):         self._metadata_namespace[Nep...

[View in documentation](integration_utils.py_docs.md)

### `_metadata_namespace`

Occurrences: 9

Context: ...)         return self._run      @property     def _metadata_namespace(self):         return self.run[self._base_namespa...

[View in documentation](integration_utils.py_docs.md)

### `_missing_`

Occurrences: 1

Context: ...INT, WandbLogModel.END)      @classmethod     def _missing_(cls, value: Any) -> "WandbLogModel":         if n...

[View in documentation](integration_utils.py_docs.md)

### `_objective`

Occurrences: 7

Context: ... if trainer.args.process_index == 0:          def _objective(trial: optuna.Trial, checkpoint_dir=None):       ...

[View in documentation](integration_utils.py_docs.md)

### `_stop_run_if_exists`

Occurrences: 4

Context: ...ean_recently_uploaded_checkpoint = False      def _stop_run_if_exists(self):         if self._run:             self._ru...

[View in documentation](integration_utils.py_docs.md)

### `_use_initial_run`

Occurrences: 3

Context: ...ise NeptuneMissingConfiguration() from e      def _use_initial_run(self):         self._run = self._initial_run     ...

[View in documentation](integration_utils.py_docs.md)

### `accelerate.utils.memory`

Occurrences: 1

Context: ... **kwargs) -> BestRun:     import optuna     from accelerate.utils.memory import release_memory      if trainer.args.proces...

[View in documentation](integration_utils.py_docs.md)

### `active_run`

Occurrences: 5

Context: ...t_tracking_uri()}")              if self._ml_flow.active_run() is None or self._nested_run or self._run_id:   ...

[View in documentation](integration_utils.py_docs.md)

### `add_callback`

Occurrences: 3

Context: ...kProgressCallback):                 local_trainer.add_callback(ProgressCallback)         except ModuleNotFoundEr...

[View in documentation](integration_utils.py_docs.md)

### `add_dir`

Occurrences: 2

Context: ...etadata=checkpoint_metadata)             artifact.add_dir(artifact_path)             self._wandb.log_artifa...

[View in documentation](integration_utils.py_docs.md)

### `add_scalar`

Occurrences: 2

Context: ...(int, float)):                     self.tb_writer.add_scalar(k, v, state.global_step)                 elif isi...

[View in documentation](integration_utils.py_docs.md)

### `add_text`

Occurrences: 3

Context: ...tb_writer is not None:             self.tb_writer.add_text("args", args.to_json_string())             if "mo...

[View in documentation](integration_utils.py_docs.md)

### `additional_neptune_kwargs`

Occurrences: 2

Context: ...self._run = None      def _initialize_run(self, **additional_neptune_kwargs):         try:             from neptune import in...

[View in documentation](integration_utils.py_docs.md)

### `all_gather_object`

Occurrences: 1

Context: ...one] * dist.get_world_size()                 dist.all_gather_object(gathered_logs, gpu_memory_logs)                 g...

[View in documentation](integration_utils.py_docs.md)

### `all_param`

Occurrences: 2

Context: ...ixedModel":                     trainable_params, all_param = model.get_nb_trainable_parameters()            ...

[View in documentation](integration_utils.py_docs.md)

### `allocated_memory`

Occurrences: 1

Context: ...emory_logs = {                 f"gpu/{device_idx}/allocated_memory": memory_allocated / (1024**3),  # GB            ...

[View in documentation](integration_utils.py_docs.md)

### `allow_val_change`

Occurrences: 2

Context: ...   self._wandb.config.update(combined_dict or {}, allow_val_change=True)              # define default x-axis (for l...

[View in documentation](integration_utils.py_docs.md)

### `api_docs`

Occurrences: 1

Context: ...documentation (https://docs.ray.io/en/latest/tune/api_docs/analysis.html#ray.tune.ExperimentAnalysis.get_bes...

[View in documentation](integration_utils.py_docs.md)

### `api_key`

Occurrences: 1

Context: ...omet_ml      if comet_ml.config.get_config("comet.api_key") is not None:         _is_comet_configured = Tru...

[View in documentation](integration_utils.py_docs.md)

### `api_token`

Occurrences: 7

Context: ... For the integration to work fully, provide your `api_token` and         `project` by saving them as environm...

[View in documentation](integration_utils.py_docs.md)

### `args_for_fake`

Occurrences: 4

Context: ...       from ..trainer import Trainer              args_for_fake = copy.deepcopy(args)             args_for_fake.d...

[View in documentation](integration_utils.py_docs.md)

### `artifact_path`

Occurrences: 8

Context: ...r = f"checkpoint-{state.global_step}"             artifact_path = os.path.join(args.output_dir, ckpt_dir)        ...

[View in documentation](integration_utils.py_docs.md)

### `as_dict`

Occurrences: 2

Context: ..._as_hparams(self, training_args, prefix):         as_dict = {             field.name: getattr(training_args...

[View in documentation](integration_utils.py_docs.md)

### `as_directory`

Occurrences: 1

Context: ...ective = "objective"              with checkpoint.as_directory() as checkpoint_dir:                 checkpoint_p...

[View in documentation](integration_utils.py_docs.md)

### `as_posix`

Occurrences: 1

Context: ...heckpoint_dir).glob(f"{PREFIX_CHECKPOINT_DIR}*")).as_posix()                 local_trainer.train(resume_from...

[View in documentation](integration_utils.py_docs.md)

### `auto_connect_frameworks`

Occurrences: 1

Context: ...LEARML_TASK", "Trainer"),                         auto_connect_frameworks={"tensorboard": False, "pytorch": False},        ...

[View in documentation](integration_utils.py_docs.md)

### `auto_delete_file`

Occurrences: 1

Context: ...     iteration=state.global_step,                 auto_delete_file=False,             )             self._checkpoint...

[View in documentation](integration_utils.py_docs.md)

### `azure_ml`

Occurrences: 2

Context: ..._mlflow_available():         integrations.append("azure_ml")     if is_comet_available():         integratio...

[View in documentation](integration_utils.py_docs.md)

### `azureml.core.run`

Occurrences: 2

Context: ...return False     return importlib.util.find_spec("azureml.core.run") is not None   def is_mlflow_available():     if...

[View in documentation](integration_utils.py_docs.md)

### `azureml_run`

Occurrences: 7

Context: ...ct/azureml-sdk/).     """      def __init__(self, azureml_run=None):         if not is_azureml_available():    ...

[View in documentation](integration_utils.py_docs.md)

### `badge_markdown`

Occurrences: 4

Context: ...act, aliases=["base_model"])                      badge_markdown = (                         f'[<img src="https://...

[View in documentation](integration_utils.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...h.nn.Module, PushToHubMixin)) and hasattr(model, "base_model")         ):             print(model, file=f)   c...

[View in documentation](integration_utils.py_docs.md)

### `base_namespace`

Occurrences: 5

Context: ...r`, *optional*): Custom name for the run.         base_namespace (`str`, *optional*, defaults to "finetuning"): In...

[View in documentation](integration_utils.py_docs.md)

### `best_metric`

Occurrences: 3

Context: ...      f"eval/{args.metric_for_best_model}": state.best_metric,                         "train/total_floss": sta...

[View in documentation](integration_utils.py_docs.md)

### `best_metric_name`

Occurrences: 5

Context: ...  if self._log_checkpoints == "best":             best_metric_name = args.metric_for_best_model             if not b...

[View in documentation](integration_utils.py_docs.md)

### `best_run`

Occurrences: 2

Context: ...ective", mode=direction[:3], scope=ray_scope)     best_run = BestRun(best_trial.trial_id, best_trial.last_re...

[View in documentation](integration_utils.py_docs.md)

### `best_score`

Occurrences: 4

Context: ...format_metrics.keys()}"                 )         best_score = False         if best_trial["run_id"] is not No...

[View in documentation](integration_utils.py_docs.md)

### `best_trial`

Occurrences: 20

Context: ...  if not study._is_multi_objective():             best_trial = study.best_trial             return BestRun(str...

[View in documentation](integration_utils.py_docs.md)

### `best_trials`

Occurrences: 3

Context: ...lue, best_trial.params)         else:             best_trials = study.best_trials             return [BestRun(s...

[View in documentation](integration_utils.py_docs.md)

### `broadcast_object_list`

Occurrences: 2

Context: ...= [fixed_trial]                 torch.distributed.broadcast_object_list(trial_main_rank_list, src=0)                 trai...

[View in documentation](integration_utils.py_docs.md)

### `callback_handler`

Occurrences: 2

Context: ...ting_to_wandb = False     for callback in trainer.callback_handler.callbacks:         if isinstance(callback, WandbC...

[View in documentation](integration_utils.py_docs.md)

### `capture_hardware_metrics`

Occurrences: 1

Context: ...        capture_stderr=False,                     capture_hardware_metrics=False,                     capture_traceback=Fals...

[View in documentation](integration_utils.py_docs.md)

### `capture_stderr`

Occurrences: 1

Context: ...        capture_stdout=False,                     capture_stderr=False,                     capture_hardware_metri...

[View in documentation](integration_utils.py_docs.md)

### `capture_stdout`

Occurrences: 1

Context: ...        with_id=self._run_id,                     capture_stdout=False,                     capture_stderr=False, ...

[View in documentation](integration_utils.py_docs.md)

### `capture_traceback`

Occurrences: 1

Context: ...pture_hardware_metrics=False,                     capture_traceback=False,                 )                 self._is...

[View in documentation](integration_utils.py_docs.md)

### `checkpoint_dir`

Occurrences: 7

Context: ...= 0:          def _objective(trial: optuna.Trial, checkpoint_dir=None):             checkpoint = None             ...

[View in documentation](integration_utils.py_docs.md)

### `checkpoint_global_step_`

Occurrences: 1

Context: ...act, aliases=[f"epoch_{round(state.epoch, 2)}", f"checkpoint_global_step_{state.global_step}"]             )      def on_pr...

[View in documentation](integration_utils.py_docs.md)

### `checkpoint_metadata`

Occurrences: 3

Context: ...ized and state.is_world_process_zero:             checkpoint_metadata = {                 k: v                 for k, v...

[View in documentation](integration_utils.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...kpoint artifacts in {ckpt_dir}. ...")             checkpoint_name = (                 f"model-{self._wandb.run.id}"...

[View in documentation](integration_utils.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...as_directory() as checkpoint_dir:                 checkpoint_path = next(Path(checkpoint_dir).glob(f"{PREFIX_CHECKP...

[View in documentation](integration_utils.py_docs.md)

### `ckpt_dir`

Occurrences: 14

Context: ...b.config.get("model/num_parameters")              ckpt_dir = f"checkpoint-{state.global_step}"             a...

[View in documentation](integration_utils.py_docs.md)

### `clearml`

Occurrences: 7

Context: ...available():     return importlib.util.find_spec("clearml") is not None   def is_comet_available():     if ...

[View in documentation](integration_utils.py_docs.md)

### `codecarbon`

Occurrences: 9

Context: ...available():     return importlib.util.find_spec("codecarbon") is not None   def is_flytekit_available():     ...

[View in documentation](integration_utils.py_docs.md)

### `combined_dict`

Occurrences: 27

Context: ...      if state.is_world_process_zero:             combined_dict = {**args.to_dict()}              if hasattr(mode...

[View in documentation](integration_utils.py_docs.md)

### `combined_dict_items`

Occurrences: 8

Context: ...ues in one go, so we have to split it             combined_dict_items = list(combined_dict.items())             if self...

[View in documentation](integration_utils.py_docs.md)

### `comet_ml`

Occurrences: 12

Context: ...ort torch     import torch.distributed as dist  # comet_ml requires to be imported before any ML frameworks ...

[View in documentation](integration_utils.py_docs.md)

### `comet_old_mode`

Occurrences: 9

Context: ...      if state.is_world_process_zero:             comet_old_mode = os.getenv("COMET_MODE")              mode = Non...

[View in documentation](integration_utils.py_docs.md)

### `compute_objective`

Occurrences: 4

Context: ...ate()                 trainer.objective = trainer.compute_objective(metrics)              # Free GPU memory          ...

[View in documentation](integration_utils.py_docs.md)

### `config_dict`

Occurrences: 2

Context: ...earMLCallback.log_suffix,                         config_dict=model.config.to_dict(),                         d...

[View in documentation](integration_utils.py_docs.md)

### `config_util`

Occurrences: 1

Context: ...on issues during setup         from wandb.sdk.lib.config_util import ConfigError as WandbConfigError          i...

[View in documentation](integration_utils.py_docs.md)

### `configuration_object_description`

Occurrences: 4

Context: ...onfig_overrides                 )                 configuration_object_description = ClearMLCallback._model_config_description.forma...

[View in documentation](integration_utils.py_docs.md)

### `consistent_checkpoint_path`

Occurrences: 3

Context: ...volatile_checkpoints_dir is not None:             consistent_checkpoint_path = os.path.join(self._volatile_checkpoints_dir, ch...

[View in documentation](integration_utils.py_docs.md)

### `copy`

Occurrences: 9

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](integration_utils.py_docs.md)

### `copy_from_dict`

Occurrences: 1

Context: ...t).items()}         self._clearml_task._arguments.copy_from_dict(flat_dict, prefix=prefix)   class FlyteCallback(T...

[View in documentation](integration_utils.py_docs.md)

### `copy_path`

Occurrences: 2

Context: ...ace("..", "").lstrip(os.path.sep)                 copy_path = os.path.join(consistent_checkpoint_path, cpkt_p...

[View in documentation](integration_utils.py_docs.md)

### `could_log`

Occurrences: 1

Context: ... value in logs.items():                 if Metric.could_log(value):                     self.live.log_metric(...

[View in documentation](integration_utils.py_docs.md)

### `cpkt_path`

Occurrences: 2

Context: ...leading ../ from a relative path.                 cpkt_path = relative_path.replace("..", "").lstrip(os.path....

[View in documentation](integration_utils.py_docs.md)

### `create_study`

Occurrences: 1

Context: ...is not None else direction         study = optuna.create_study(direction=direction, directions=directions, **kwa...

[View in documentation](integration_utils.py_docs.md)

### `current_context`

Occurrences: 4

Context: ...setup steps for brevity.     from flytekit import current_context, task       @task     def train_hf_transformer():...

[View in documentation](integration_utils.py_docs.md)

### `current_device`

Occurrences: 1

Context: ..._available():             device_idx = torch.cuda.current_device()             total_memory = torch.cuda.get_devic...

[View in documentation](integration_utils.py_docs.md)

### `current_task`

Occurrences: 3

Context: ...arml.Task.running_locally() or self._clearml.Task.current_task():                         ClearMLCallback._shoul...

[View in documentation](integration_utils.py_docs.md)

### `current_time`

Occurrences: 2

Context: ...ort socket     from datetime import datetime      current_time = datetime.now().strftime("%b%d_%H-%M-%S")     re...

[View in documentation](integration_utils.py_docs.md)

### `dagshub.upload`

Occurrences: 1

Context: ...alled. Run `pip install dagshub`.")          from dagshub.upload import Repo          self.Repo = Repo      def se...

[View in documentation](integration_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... re import shutil import sys import tempfile from dataclasses import fields from enum import Enum from pathlib ...

[View in documentation](integration_utils.py_docs.md)

### `datasets.load`

Occurrences: 2

Context: ...kaging.version.parse("4.0.0"):             import datasets.load              dynamic_modules_path = os.path.join(...

[View in documentation](integration_utils.py_docs.md)

### `datasets_modules`

Occurrences: 5

Context: ...  Wrapper around `tune.with_parameters` to ensure datasets_modules are loaded on each Actor.          Without this, ...

[View in documentation](integration_utils.py_docs.md)

### `datetime`

Occurrences: 3

Context: ...ult as PyTorch     """     import socket     from datetime import datetime      current_time = datetime.now(...

[View in documentation](integration_utils.py_docs.md)

### `deepspeed_plugin`

Occurrences: 1

Context: ...r_fake.deepspeed = None             args_for_fake.deepspeed_plugin = None             fake_trainer = Trainer(       ...

[View in documentation](integration_utils.py_docs.md)

### `default_logdir`

Occurrences: 4

Context: ...   new_d["train/" + k] = v     return new_d   def default_logdir() -> str:     """     Same default as PyTorch    ...

[View in documentation](integration_utils.py_docs.md)

### `define_metric`

Occurrences: 3

Context: ...db versions)             if getattr(self._wandb, "define_metric", None):                 self._wandb.define_metri...

[View in documentation](integration_utils.py_docs.md)

### `delete_files`

Occurrences: 1

Context: ...ata_namespace[self._target_checkpoints_namespace].delete_files(self._recent_checkpoint_path)          self._rece...

[View in documentation](integration_utils.py_docs.md)

### `delete_weights_file`

Occurrences: 1

Context: ...lf._checkpoints_saved[0],                         delete_weights_file=True,                         force=True,        ...

[View in documentation](integration_utils.py_docs.md)

### `device_idx`

Occurrences: 7

Context: ...able() and torch.cuda.is_available():             device_idx = torch.cuda.current_device()             total_m...

[View in documentation](integration_utils.py_docs.md)

### `do_eval`

Occurrences: 3

Context: ...le, PopulationBasedTraining          # Check for `do_eval` and `eval_during_training` for schedulers that r...

[View in documentation](integration_utils.py_docs.md)

### `dvclive`

Occurrences: 17

Context: ...available():     return importlib.util.find_spec("dvclive") is not None   def is_swanlab_available():     r...

[View in documentation](integration_utils.py_docs.md)

### `dvclive.plots`

Occurrences: 1

Context: ... if state.is_world_process_zero:             from dvclive.plots import Metric             from dvclive.utils impo...

[View in documentation](integration_utils.py_docs.md)

### `dvclive.utils`

Occurrences: 1

Context: ...from dvclive.plots import Metric             from dvclive.utils import standardize_metric_name              for k...

[View in documentation](integration_utils.py_docs.md)

### `dynamic_modules`

Occurrences: 1

Context: ...amic_modules(), "__init__.py")             # load dynamic_modules from path             spec = importlib.util.spec_...

[View in documentation](integration_utils.py_docs.md)

### `dynamic_modules_import_trainable`

Occurrences: 3

Context: ...trainer)      @functools.wraps(trainable)     def dynamic_modules_import_trainable(*args, **kwargs):         """         Wrapper aro...

[View in documentation](integration_utils.py_docs.md)

### `dynamic_modules_path`

Occurrences: 2

Context: ..."):             import datasets.load              dynamic_modules_path = os.path.join(datasets.load.init_dynamic_modules...

[View in documentation](integration_utils.py_docs.md)

### `end_run`

Occurrences: 2

Context: ..._flow.active_run():                 self._ml_flow.end_run()      def on_save(self, args, state, control, **...

[View in documentation](integration_utils.py_docs.md)

### `enum`

Occurrences: 1

Context: ...port tempfile from dataclasses import fields from enum import Enum from pathlib import Path from typing ...

[View in documentation](integration_utils.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ..., model=model, processing_class=processing_class, eval_dataset=["fake"]             )             with tempfile....

[View in documentation](integration_utils.py_docs.md)

### `eval_during_training`

Occurrences: 1

Context: ...BasedTraining          # Check for `do_eval` and `eval_during_training` for schedulers that require intermediate reporti...

[View in documentation](integration_utils.py_docs.md)

### `eval_prefix`

Occurrences: 6

Context: ...rations   def rewrite_logs(d):     new_d = {}     eval_prefix = "eval_"     eval_prefix_len = len(eval_prefix) ...

[View in documentation](integration_utils.py_docs.md)

### `eval_prefix_len`

Occurrences: 4

Context: ...(d):     new_d = {}     eval_prefix = "eval_"     eval_prefix_len = len(eval_prefix)     test_prefix = "test_"     ...

[View in documentation](integration_utils.py_docs.md)

### `eval_strategy`

Occurrences: 2

Context: ...  ) and (not trainer.args.do_eval or trainer.args.eval_strategy == IntervalStrategy.NO):             raise Runtim...

[View in documentation](integration_utils.py_docs.md)

### `exec_module`

Occurrences: 1

Context: ....name] = datasets_modules             spec.loader.exec_module(datasets_modules)         return trainable(*args,...

[View in documentation](integration_utils.py_docs.md)

### `experiment_config`

Occurrences: 3

Context: ...create"              import comet_ml              experiment_config = comet_ml.ExperimentConfig(name=args.run_name)  ...

[View in documentation](integration_utils.py_docs.md)

### `experiment_name`

Occurrences: 5

Context: ... to `None`):             Whether to use an MLflow experiment_name under which to launch the run. Default to `None` ...

[View in documentation](integration_utils.py_docs.md)

### `experiment_url`

Occurrences: 1

Context: ...ght="32"/>]({self._swanlab.get_run().public.cloud.experiment_url})'                 )                  modelcard.A...

[View in documentation](integration_utils.py_docs.md)

### `fake_trainer`

Occurrences: 4

Context: ...args_for_fake.deepspeed_plugin = None             fake_trainer = Trainer(                 args=args_for_fake, mo...

[View in documentation](integration_utils.py_docs.md)

### `fields`

Occurrences: 2

Context: ...mport sys import tempfile from dataclasses import fields from enum import Enum from pathlib import Path fr...

[View in documentation](integration_utils.py_docs.md)

### `final_model`

Occurrences: 2

Context: ...    }                 )                 metadata["final_model"] = True                 logger.info("Logging mod...

[View in documentation](integration_utils.py_docs.md)

### `find_spec`

Occurrences: 22

Context: ...ured = False  _has_neptune = (     importlib.util.find_spec("neptune") is not None or importlib.util.find_spe...

[View in documentation](integration_utils.py_docs.md)

### `fixed_trial`

Occurrences: 2

Context: ...          trainer.hp_space(trial)                 fixed_trial = optuna.trial.FixedTrial(trial.params, trial.num...

[View in documentation](integration_utils.py_docs.md)

### `flat_dict`

Occurrences: 2

Context: ...t field.name.endswith("_token")         }         flat_dict = {str(k): v for k, v in self._clearml.utilities....

[View in documentation](integration_utils.py_docs.md)

### `flat_metrics`

Occurrences: 2

Context: ...trainer_parameters_key = "trainer_parameters"     flat_metrics = {"train/epoch"}      def __init__(         self...

[View in documentation](integration_utils.py_docs.md)

### `flatten_dict`

Occurrences: 2

Context: ...ion from ..utils import (     PushToHubMixin,     flatten_dict,     is_datasets_available,     is_pandas_availab...

[View in documentation](integration_utils.py_docs.md)

### `flatten_dictionary`

Occurrences: 1

Context: ... for k, v in self._clearml.utilities.proxy_object.flatten_dictionary(as_dict).items()}         self._clearml_task._arg...

[View in documentation](integration_utils.py_docs.md)

### `flatten_nested`

Occurrences: 1

Context: ...arams, framework="transformers", source="manual", flatten_nested=True             )              if state.is_hyper...

[View in documentation](integration_utils.py_docs.md)

### `flytekit`

Occurrences: 6

Context: ...available():     return importlib.util.find_spec("flytekit") is not None   def is_flyte_deck_standard_availa...

[View in documentation](integration_utils.py_docs.md)

### `flytekitplugins.deck.renderer`

Occurrences: 1

Context: ...       from flytekit import Deck             from flytekitplugins.deck.renderer import TableRenderer              log_history_df ...

[View in documentation](integration_utils.py_docs.md)

### `format_metrics`

Occurrences: 3

Context: ... = trainer.compute_objective(metrics)             format_metrics = rewrite_logs(metrics)             if metric not...

[View in documentation](integration_utils.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...:                     model.config = model.config.from_dict(                         self._clearml_task.get_c...

[View in documentation](integration_utils.py_docs.md)

### `from_directory`

Occurrences: 1

Context: ...                 checkpoint = ray.tune.Checkpoint.from_directory(temp_checkpoint_dir)                 ray.tune.rep...

[View in documentation](integration_utils.py_docs.md)

### `functools`

Occurrences: 2

Context: ...h other Python libraries. """  import copy import functools import importlib.metadata import importlib.util i...

[View in documentation](integration_utils.py_docs.md)

### `gathered_logs`

Occurrences: 3

Context: ...able() and dist.is_initialized():                 gathered_logs = [None] * dist.get_world_size()                 ...

[View in documentation](integration_utils.py_docs.md)

### `gc_after_trial`

Occurrences: 4

Context: ...         n_jobs = kwargs.pop("n_jobs", 1)         gc_after_trial = kwargs.pop("gc_after_trial", False)         cat...

[View in documentation](integration_utils.py_docs.md)

### `get_available_reporting_integrations`

Occurrences: 2

Context: ...], best_trial["hyperparameters"], sweep_id)   def get_available_reporting_integrations():     integrations = []     if is_azureml_availa...

[View in documentation](integration_utils.py_docs.md)

### `get_best_trial`

Occurrences: 2

Context: ...pi_docs/analysis.html#ray.tune.ExperimentAnalysis.get_best_trial)             for more options     """     import ...

[View in documentation](integration_utils.py_docs.md)

### `get_checkpoint`

Occurrences: 1

Context: ...r.objective = None          checkpoint = ray.tune.get_checkpoint()         if checkpoint:             # Upon trial...

[View in documentation](integration_utils.py_docs.md)

### `get_config`

Occurrences: 1

Context: ...s set     import comet_ml      if comet_ml.config.get_config("comet.api_key") is not None:         _is_comet_c...

[View in documentation](integration_utils.py_docs.md)

### `get_configuration_object_as_dict`

Occurrences: 1

Context: ..._dict(                         self._clearml_task.get_configuration_object_as_dict(                             ClearMLCallback._mod...

[View in documentation](integration_utils.py_docs.md)

### `get_context`

Occurrences: 1

Context: ..._process_zero:             self.azureml_run = Run.get_context()      def on_log(self, args, state, control, log...

[View in documentation](integration_utils.py_docs.md)

### `get_device_properties`

Occurrences: 1

Context: ...nt_device()             total_memory = torch.cuda.get_device_properties(device_idx).total_memory             memory_alloc...

[View in documentation](integration_utils.py_docs.md)

### `get_logger`

Occurrences: 5

Context: ...orch_available,     logging, )   logger = logging.get_logger(__name__)   if is_torch_available():     import t...

[View in documentation](integration_utils.py_docs.md)

### `get_nb_trainable_parameters`

Occurrences: 1

Context: ...              trainable_params, all_param = model.get_nb_trainable_parameters()                     self._swanlab.config.update...

[View in documentation](integration_utils.py_docs.md)

### `get_or_create`

Occurrences: 3

Context: ... - **COMET_MODE** (`str`, *optional*, default to `get_or_create`):             Control whether to create and log ...

[View in documentation](integration_utils.py_docs.md)

### `get_parameter`

Occurrences: 2

Context: ...        )             elif not self._clearml_task.get_parameter(ignore_hparams_config_section, default=True, cast...

[View in documentation](integration_utils.py_docs.md)

### `get_reporting_integration_callbacks`

Occurrences: 1

Context: ...Callback,     "swanlab": SwanLabCallback, }   def get_reporting_integration_callbacks(report_to):     if report_to is None:         ret...

[View in documentation](integration_utils.py_docs.md)

### `get_run`

Occurrences: 3

Context: ...lue, state.best_metric)      @classmethod     def get_run(cls, trainer):         for callback in trainer.ca...

[View in documentation](integration_utils.py_docs.md)

### `get_tracking_uri`

Occurrences: 1

Context: ...ug(f"MLflow tracking URI is set to {self._ml_flow.get_tracking_uri()}")              if self._ml_flow.active_run() i...

[View in documentation](integration_utils.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...():                 gathered_logs = [None] * dist.get_world_size()                 dist.all_gather_object(gathered...

[View in documentation](integration_utils.py_docs.md)

### `global_step`

Occurrences: 28

Context: ...            self.tb_writer.add_scalar(k, v, state.global_step)                 elif isinstance(v, str):        ...

[View in documentation](integration_utils.py_docs.md)

### `gpu_memory_logs`

Occurrences: 6

Context: ...ch.cuda.memory_allocated(device_idx)              gpu_memory_logs = {                 f"gpu/{device_idx}/allocated_...

[View in documentation](integration_utils.py_docs.md)

### `gpus_per_trial`

Occurrences: 2

Context: ...only uses GPUs that were allocated per trial.     gpus_per_trial = kwargs["resources_per_trial"].get("gpu", 0)    ...

[View in documentation](integration_utils.py_docs.md)

### `greater_is_better`

Occurrences: 1

Context: ..._name)              operator = np.greater if args.greater_is_better else np.less              self._should_upload_che...

[View in documentation](integration_utils.py_docs.md)

### `guide_cloud`

Occurrences: 1

Context: ...nformation         [here](https://docs.swanlab.cn/guide_cloud/integration/integration-huggingface-transformers....

[View in documentation](integration_utils.py_docs.md)

### `has_trackio`

Occurrences: 3

Context: ...     ```     """      def __init__(self):         has_trackio = is_trackio_available()         if not has_track...

[View in documentation](integration_utils.py_docs.md)

### `has_wandb`

Occurrences: 2

Context: ...b.com/).     """      def __init__(self):         has_wandb = is_wandb_available()         if not has_wandb: ...

[View in documentation](integration_utils.py_docs.md)

### `hp_params`

Occurrences: 1

Context: ...rtlib.util.find_spec("swanlab") is not None   def hp_params(trial):     if is_optuna_available():         imp...

[View in documentation](integration_utils.py_docs.md)

### `hp_search`

Occurrences: 2

Context: ...f self._wandb is None:             return         hp_search = state.is_hyper_param_search         if hp_searc...

[View in documentation](integration_utils.py_docs.md)

### `hp_space`

Occurrences: 3

Context: ....DISTRIBUTED currently.")                 trainer.hp_space(trial)                 fixed_trial = optuna.trial...

[View in documentation](integration_utils.py_docs.md)

### `hub_private_repo`

Occurrences: 2

Context: ... the arguments `project`, `trackio_space_id` and `hub_private_repo` in         [`TrainingArguments`]. Please refer t...

[View in documentation](integration_utils.py_docs.md)

### `hyperparameter_search`

Occurrences: 1

Context: ...es_per_trial` arg was passed into "             "`hyperparameter_search`. Setting it to a default value "             f"o...

[View in documentation](integration_utils.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...    shutil.rmtree(self._volatile_checkpoints_dir, ignore_errors=True)          self._stop_run_if_exists()      de...

[View in documentation](integration_utils.py_docs.md)

### `ignore_hparams_config_section`

Occurrences: 3

Context: ..._section + ClearMLCallback.log_suffix             ignore_hparams_config_section = suffixed_hparams_section + "/" + ClearMLCallbac...

[View in documentation](integration_utils.py_docs.md)

### `ignore_model_config_section`

Occurrences: 3

Context: ...del, "config", None) is not None:                 ignore_model_config_section = (                     suffixed_hparams_section ...

[View in documentation](integration_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...import packaging.version  from transformers.utils.import_utils import _is_package_available   if os.getenv("WAND...

[View in documentation](integration_utils.py_docs.md)

### `importlib.metadata`

Occurrences: 8

Context: ...braries. """  import copy import functools import importlib.metadata import importlib.util import json import numbers ...

[View in documentation](integration_utils.py_docs.md)

### `importlib.util`

Occurrences: 24

Context: ...import functools import importlib.metadata import importlib.util import json import numbers import os import re im...

[View in documentation](integration_utils.py_docs.md)

### `init_args`

Occurrences: 11

Context: ...        trial_name = state.trial_name             init_args = {}             if trial_name is not None:      ...

[View in documentation](integration_utils.py_docs.md)

### `init_dynamic_modules`

Occurrences: 1

Context: ...dynamic_modules_path = os.path.join(datasets.load.init_dynamic_modules(), "__init__.py")             # load dynamic_modu...

[View in documentation](integration_utils.py_docs.md)

### `init_run`

Occurrences: 5

Context: ...o be passed directly to the             [`neptune.init_run()`](https://docs.neptune.ai/api/neptune#init_run)...

[View in documentation](integration_utils.py_docs.md)

### `initial_model`

Occurrences: 1

Context: ...el/num_parameters"),                             "initial_model": True,                         },               ...

[View in documentation](integration_utils.py_docs.md)

### `integration_version_key`

Occurrences: 2

Context: ...rmers) in the Neptune documentation.     """      integration_version_key = "source_code/integrations/transformers"     mod...

[View in documentation](integration_utils.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...]          if is_torch_available() and torch.cuda.is_available():             device_idx = torch.cuda.current_de...

[View in documentation](integration_utils.py_docs.md)

### `is_azureml_available`

Occurrences: 3

Context: ...tlib.util.find_spec("ray.tune") is not None   def is_azureml_available():     if importlib.util.find_spec("azureml") is ...

[View in documentation](integration_utils.py_docs.md)

### `is_clearml_available`

Occurrences: 3

Context: ...rtlib.util.find_spec("trackio") is not None   def is_clearml_available():     return importlib.util.find_spec("clearml")...

[View in documentation](integration_utils.py_docs.md)

### `is_codecarbon_available`

Occurrences: 3

Context: ...eptune_available():     return _has_neptune   def is_codecarbon_available():     return importlib.util.find_spec("codecarbo...

[View in documentation](integration_utils.py_docs.md)

### `is_comet_available`

Occurrences: 2

Context: ...rtlib.util.find_spec("clearml") is not None   def is_comet_available():     if _is_comet_installed is False:         r...

[View in documentation](integration_utils.py_docs.md)

### `is_dagshub_available`

Occurrences: 3

Context: ...ortlib.util.find_spec("mlflow") is not None   def is_dagshub_available():     return None not in [importlib.util.find_sp...

[View in documentation](integration_utils.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...mport (     PushToHubMixin,     flatten_dict,     is_datasets_available,     is_pandas_available,     is_torch_available,...

[View in documentation](integration_utils.py_docs.md)

### `is_dvclive_available`

Occurrences: 3

Context: ...nd_spec("flytekitplugins.deck") is not None   def is_dvclive_available():     return importlib.util.find_spec("dvclive")...

[View in documentation](integration_utils.py_docs.md)

### `is_enabled`

Occurrences: 3

Context: ... "end"     FALSE = "false"      @property     def is_enabled(self) -> bool:         """Check if the value corr...

[View in documentation](integration_utils.py_docs.md)

### `is_file`

Occurrences: 2

Context: ...temp_dir).glob("*"):                         if f.is_file():                             with model_artifac...

[View in documentation](integration_utils.py_docs.md)

### `is_flyte_deck_standard_available`

Occurrences: 2

Context: ...tlib.util.find_spec("flytekit") is not None   def is_flyte_deck_standard_available():     if not is_flytekit_available():         re...

[View in documentation](integration_utils.py_docs.md)

### `is_flytekit_available`

Occurrences: 3

Context: ...ib.util.find_spec("codecarbon") is not None   def is_flytekit_available():     return importlib.util.find_spec("flytekit"...

[View in documentation](integration_utils.py_docs.md)

### `is_hyper_param_search`

Occurrences: 7

Context: ...rocess_zero:             return          if state.is_hyper_param_search:             trial_name = state.trial_name       ...

[View in documentation](integration_utils.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...Watts             if dist.is_available() and dist.is_initialized():                 gathered_logs = [None] * dist....

[View in documentation](integration_utils.py_docs.md)

### `is_local_process_zero`

Occurrences: 3

Context: ...wargs):         if self.tracker is None and state.is_local_process_zero:             # CodeCarbon will automatically hand...

[View in documentation](integration_utils.py_docs.md)

### `is_mlflow_available`

Occurrences: 4

Context: ...l.find_spec("azureml.core.run") is not None   def is_mlflow_available():     if os.getenv("DISABLE_MLFLOW_INTEGRATION",...

[View in documentation](integration_utils.py_docs.md)

### `is_neptune_available`

Occurrences: 3

Context: ...shub"), importlib.util.find_spec("mlflow")]   def is_neptune_available():     return _has_neptune   def is_codecarbon_av...

[View in documentation](integration_utils.py_docs.md)

### `is_optuna_available`

Occurrences: 2

Context: ....util.find_spec("tensorboardX") is not None   def is_optuna_available():     return importlib.util.find_spec("optuna") ...

[View in documentation](integration_utils.py_docs.md)

### `is_pandas_available`

Occurrences: 2

Context: ...     flatten_dict,     is_datasets_available,     is_pandas_available,     is_torch_available,     logging, )   logger ...

[View in documentation](integration_utils.py_docs.md)

### `is_ray_available`

Occurrences: 2

Context: ...ortlib.util.find_spec("optuna") is not None   def is_ray_available():     return importlib.util.find_spec("ray") is ...

[View in documentation](integration_utils.py_docs.md)

### `is_ray_tune_available`

Occurrences: 2

Context: ...importlib.util.find_spec("ray") is not None   def is_ray_tune_available():     if not is_ray_available():         return ...

[View in documentation](integration_utils.py_docs.md)

### `is_swanlab_available`

Occurrences: 3

Context: ...rtlib.util.find_spec("dvclive") is not None   def is_swanlab_available():     return importlib.util.find_spec("swanlab")...

[View in documentation](integration_utils.py_docs.md)

### `is_tensorboard_available`

Occurrences: 3

Context: ...    )         return False      return True   def is_tensorboard_available():     return importlib.util.find_spec("tensorboa...

[View in documentation](integration_utils.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ..._datasets_available,     is_pandas_available,     is_torch_available,     logging, )   logger = logging.get_logger(__n...

[View in documentation](integration_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...a: E402 from ..utils import ENV_VARS_TRUE_VALUES, is_torch_xla_available  # noqa: E402   # Integration functions: def is_w...

[View in documentation](integration_utils.py_docs.md)

### `is_tracking_uri_set`

Occurrences: 1

Context: ...ld_process_zero:             if not self._ml_flow.is_tracking_uri_set():                 if self._tracking_uri:        ...

[View in documentation](integration_utils.py_docs.md)

### `is_trackio_available`

Occurrences: 3

Context: ...andb, "run")     else:         return False   def is_trackio_available():     return importlib.util.find_spec("trackio")...

[View in documentation](integration_utils.py_docs.md)

### `is_wandb_available`

Occurrences: 5

Context: ...able  # noqa: E402   # Integration functions: def is_wandb_available():     if importlib.util.find_spec("wandb") is no...

[View in documentation](integration_utils.py_docs.md)

### `is_world_process_zero`

Occurrences: 36

Context: ..., state, control, **kwargs):         if not state.is_world_process_zero:             return          if state.is_hyper_pa...

[View in documentation](integration_utils.py_docs.md)

### `json`

Occurrences: 2

Context: ...t importlib.metadata import importlib.util import json import numbers import os import re import shutil ...

[View in documentation](integration_utils.py_docs.md)

### `last_result`

Occurrences: 1

Context: ...est_run = BestRun(best_trial.trial_id, best_trial.last_result["objective"], best_trial.config, analysis)     if...

[View in documentation](integration_utils.py_docs.md)

### `load_best_model_at_end`

Occurrences: 5

Context: ...           with [`~transformers.TrainingArguments.load_best_model_at_end`] to upload best model.         - **WANDB_WATCH**...

[View in documentation](integration_utils.py_docs.md)

### `local_trainer`

Occurrences: 16

Context: ... import ray.tune      def _objective(trial: dict, local_trainer):         try:             from transformers.util...

[View in documentation](integration_utils.py_docs.md)

### `log_artifact`

Occurrences: 8

Context: ...read_bytes())                     self._wandb.run.log_artifact(model_artifact, aliases=["base_model"])          ...

[View in documentation](integration_utils.py_docs.md)

### `log_artifacts`

Occurrences: 2

Context: ...nt. Default to `False`.         """          self.log_artifacts = os.getenv("HF_DAGSHUB_LOG_ARTIFACTS", "FALSE")....

[View in documentation](integration_utils.py_docs.md)

### `log_asset_folder`

Occurrences: 1

Context: ...take time.")                     self._experiment.log_asset_folder(                         args.output_dir, recursi...

[View in documentation](integration_utils.py_docs.md)

### `log_assets`

Occurrences: 2

Context: ...     """         self._initialized = True         log_assets = os.getenv("COMET_LOG_ASSETS", "FALSE").upper() ...

[View in documentation](integration_utils.py_docs.md)

### `log_checkpoints`

Occurrences: 5

Context: ...model parameters provided by the Trainer.         log_checkpoints (`str`, *optional*): If "same", uploads checkpoin...

[View in documentation](integration_utils.py_docs.md)

### `log_dir`

Occurrences: 1

Context: ...             self.tb_writer = self._SummaryWriter(log_dir=self.logging_dir)      def on_train_begin(self, a...

[View in documentation](integration_utils.py_docs.md)

### `log_file_name`

Occurrences: 1

Context: ...                 args.output_dir, recursive=True, log_file_name=True, step=state.global_step                     ...

[View in documentation](integration_utils.py_docs.md)

### `log_freq`

Occurrences: 1

Context: ...       self._wandb.watch(model, log=_watch_model, log_freq=max(100, state.logging_steps))             self._...

[View in documentation](integration_utils.py_docs.md)

### `log_history`

Occurrences: 1

Context: ...              log_history_df = pd.DataFrame(state.log_history)             Deck("Log History", TableRenderer()....

[View in documentation](integration_utils.py_docs.md)

### `log_history_df`

Occurrences: 2

Context: ...s.deck.renderer import TableRenderer              log_history_df = pd.DataFrame(state.log_history)             Dec...

[View in documentation](integration_utils.py_docs.md)

### `log_metric`

Occurrences: 3

Context: ... as a metric. '                         "MLflow's log_metric() only accepts float and int types so we dropped ...

[View in documentation](integration_utils.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...if self._async_log:                 self._ml_flow.log_metrics(metrics=sanitized_metrics, step=state.global_step...

[View in documentation](integration_utils.py_docs.md)

### `log_model`

Occurrences: 4

Context: ...may take time.")             self._ml_flow.pyfunc.log_model(                 ckpt_dir,                 artifa...

[View in documentation](integration_utils.py_docs.md)

### `log_model_env`

Occurrences: 3

Context: ...l         if self._log_model is None:             log_model_env = os.getenv("HF_DVCLIVE_LOG_MODEL", "FALSE")     ...

[View in documentation](integration_utils.py_docs.md)

### `log_optimization`

Occurrences: 1

Context: ..._params", None)                  self._experiment.log_optimization(optimization_id=optimization_id, parameters=optim...

[View in documentation](integration_utils.py_docs.md)

### `log_param`

Occurrences: 1

Context: ...a parameter. MLflow\'s'                         " log_param() only accepts values no longer than 250 characte...

[View in documentation](integration_utils.py_docs.md)

### `log_parameters`

Occurrences: 5

Context: ...l of the metadata logged by the callback.         log_parameters (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](integration_utils.py_docs.md)

### `log_params`

Occurrences: 3

Context: ...elf._async_log:                     self._ml_flow.log_params(                         dict(combined_dict_items...

[View in documentation](integration_utils.py_docs.md)

### `log_suffix`

Occurrences: 12

Context: ...models as artifacts during training.     """      log_suffix = ""      _hparams_section = "Transformers"     _...

[View in documentation](integration_utils.py_docs.md)

### `logging_dir`

Occurrences: 8

Context: ...r         self.tb_writer = tb_writer         self.logging_dir = os.getenv("TENSORBOARD_LOGGING_DIR", None)     ...

[View in documentation](integration_utils.py_docs.md)

### `logging_steps`

Occurrences: 1

Context: ...(model, log=_watch_model, log_freq=max(100, state.logging_steps))             self._wandb.run._label(code="transf...

[View in documentation](integration_utils.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...tps://huggingface.co/docs/transformers/v4.39.3/en/main_classes/trainer#transformers.TrainingArguments.report_to)...

[View in documentation](integration_utils.py_docs.md)

### `max_log_params`

Occurrences: 4

Context: ...d self._max_log_params.isdigit():                 max_log_params = int(self._max_log_params)                 if ma...

[View in documentation](integration_utils.py_docs.md)

### `memory_allocated`

Occurrences: 4

Context: ...e_properties(device_idx).total_memory             memory_allocated = torch.cuda.memory_allocated(device_idx)        ...

[View in documentation](integration_utils.py_docs.md)

### `memory_usage`

Occurrences: 1

Context: ...024**3),  # GB                 f"gpu/{device_idx}/memory_usage": memory_allocated / total_memory,  # ratio      ...

[View in documentation](integration_utils.py_docs.md)

### `metadata_containers`

Occurrences: 1

Context: ...s import verify_type             from neptune.new.metadata_containers.run import Run          verify_type("api_token", ...

[View in documentation](integration_utils.py_docs.md)

### `metric_columns`

Occurrences: 1

Context: ...        kwargs["progress_reporter"] = CLIReporter(metric_columns=["objective"])      if "scheduler" in kwargs:    ...

[View in documentation](integration_utils.py_docs.md)

### `metric_for_best_model`

Occurrences: 2

Context: ...      else {                         f"eval/{args.metric_for_best_model}": state.best_metric,                         "tr...

[View in documentation](integration_utils.py_docs.md)

### `metric_value`

Occurrences: 2

Context: ...ic_name = f"eval_{best_metric_name}"              metric_value = metrics.get(best_metric_name)              oper...

[View in documentation](integration_utils.py_docs.md)

### `mlflow`

Occurrences: 16

Context: ...return False     return importlib.util.find_spec("mlflow") is not None   def is_dagshub_available():     r...

[View in documentation](integration_utils.py_docs.md)

### `mlflow_tags`

Occurrences: 5

Context: ... + self._MAX_PARAMS_TAGS_PER_BATCH]))             mlflow_tags = os.getenv("MLFLOW_TAGS", None)             if m...

[View in documentation](integration_utils.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...y, output_dir: str):     with open(f"{output_dir}/model_architecture.txt", "w+") as f:         if isinstance(model, Pr...

[View in documentation](integration_utils.py_docs.md)

### `model_artifact`

Occurrences: 3

Context: ....name}"                     )                     model_artifact = self._wandb.Artifact(                         n...

[View in documentation](integration_utils.py_docs.md)

### `model_config`

Occurrences: 12

Context: ...ng()                     self.tb_writer.add_text("model_config", model_config_json)      def on_log(self, args, ...

[View in documentation](integration_utils.py_docs.md)

### `model_config_json`

Occurrences: 2

Context: ...and model.config is not None:                     model_config_json = model.config.to_json_string()                  ...

[View in documentation](integration_utils.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...oraryDirectory() as temp_dir:                     model_name = (                         f"model-{self._wandb....

[View in documentation](integration_utils.py_docs.md)

### `model_num_parameters`

Occurrences: 1

Context: ...ry:                 self._swanlab.config.update({"model_num_parameters": model.num_parameters()})                 # get ...

[View in documentation](integration_utils.py_docs.md)

### `model_parameters`

Occurrences: 1

Context: ...rations/transformers"     model_parameters_key = "model_parameters"     trial_name_key = "trial"     trial_params_ke...

[View in documentation](integration_utils.py_docs.md)

### `model_parameters_key`

Occurrences: 2

Context: ...key = "source_code/integrations/transformers"     model_parameters_key = "model_parameters"     trial_name_key = "trial"...

[View in documentation](integration_utils.py_docs.md)

### `model_path`

Occurrences: 1

Context: ...            ckpt_dir,                 artifacts={"model_path": artifact_path},                 python_model=se...

[View in documentation](integration_utils.py_docs.md)

### `model_wrapped`

Occurrences: 2

Context: ...            # Free GPU memory             trainer.model_wrapped, trainer.model = release_memory(trainer.model_wra...

[View in documentation](integration_utils.py_docs.md)

### `modelcard`

Occurrences: 3

Context: ...             _has_neptune = False  from .. import modelcard  # noqa: E402 from ..trainer_callback import Prog...

[View in documentation](integration_utils.py_docs.md)

### `module_from_spec`

Occurrences: 1

Context: ...th)             datasets_modules = importlib.util.module_from_spec(spec)             sys.modules[spec.name] = datase...

[View in documentation](integration_utils.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ..._per_trial"] = {"cpu": 1}         if trainer.args.n_gpu > 0:             kwargs["resources_per_trial"]["g...

[View in documentation](integration_utils.py_docs.md)

### `n_jobs`

Occurrences: 4

Context: ...    timeout = kwargs.pop("timeout", None)         n_jobs = kwargs.pop("n_jobs", 1)         gc_after_trial ...

[View in documentation](integration_utils.py_docs.md)

### `n_trials`

Occurrences: 8

Context: ....__class__}")   def run_hp_search_optuna(trainer, n_trials: int, direction: str, **kwargs) -> BestRun:     i...

[View in documentation](integration_utils.py_docs.md)

### `neptune`

Occurrences: 23

Context: ...e  _has_neptune = (     importlib.util.find_spec("neptune") is not None or importlib.util.find_spec("neptun...

[View in documentation](integration_utils.py_docs.md)

### `neptune.exceptions`

Occurrences: 1

Context: ...    from neptune import init_run             from neptune.exceptions import NeptuneMissingApiTokenException, NeptuneMi...

[View in documentation](integration_utils.py_docs.md)

### `neptune.internal.utils`

Occurrences: 1

Context: ...         from neptune import Run             from neptune.internal.utils import verify_type         except ImportError:   ...

[View in documentation](integration_utils.py_docs.md)

### `neptune.new`

Occurrences: 4

Context: ...type         except ImportError:             from neptune.new.internal.utils import verify_type             fro...

[View in documentation](integration_utils.py_docs.md)

### `neptune.new.exceptions`

Occurrences: 1

Context: ...from neptune.new import init_run             from neptune.new.exceptions import NeptuneMissingApiTokenException, NeptuneMi...

[View in documentation](integration_utils.py_docs.md)

### `neptune.new.internal.utils`

Occurrences: 1

Context: ...type         except ImportError:             from neptune.new.internal.utils import verify_type             from neptune.new.m...

[View in documentation](integration_utils.py_docs.md)

### `neptune.new.metadata_containers.run`

Occurrences: 1

Context: ...nternal.utils import verify_type             from neptune.new.metadata_containers.run import Run          verify_type("api_token", api_...

[View in documentation](integration_utils.py_docs.md)

### `neptune.utils`

Occurrences: 1

Context: ... _log_model_parameters(self, model):         from neptune.utils import stringify_unsupported          if model an...

[View in documentation](integration_utils.py_docs.md)

### `neptune_run_kwargs`

Occurrences: 3

Context: ...neptune.ai/logging/to_existing_object).         **neptune_run_kwargs (*optional*):             Additional keyword argu...

[View in documentation](integration_utils.py_docs.md)

### `new_d`

Occurrences: 5

Context: ...   return integrations   def rewrite_logs(d):     new_d = {}     eval_prefix = "eval_"     eval_prefix_le...

[View in documentation](integration_utils.py_docs.md)

### `new_file`

Occurrences: 2

Context: ...:                             with model_artifact.new_file(f.name, mode="wb") as fa:                        ...

[View in documentation](integration_utils.py_docs.md)

### `next_step`

Occurrences: 1

Context: ...ute."                     )             self.live.next_step()      def on_save(self, args, state, control, **...

[View in documentation](integration_utils.py_docs.md)

### `non_scalar_logs`

Occurrences: 12

Context: ...       self._wandb.run.summary[k] = v             non_scalar_logs = {k: v for k, v in logs.items() if k not in sing...

[View in documentation](integration_utils.py_docs.md)

### `num_parameters`

Occurrences: 11

Context: ...   try:                 self._wandb.config["model/num_parameters"] = model.num_parameters()             except Att...

[View in documentation](integration_utils.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...e,         config=trainer.hp_space(None),         num_samples=n_trials,         **kwargs,     )     ray_scope =...

[View in documentation](integration_utils.py_docs.md)

### `numbers`

Occurrences: 3

Context: ...metadata import importlib.util import json import numbers import os import re import shutil import sys impo...

[View in documentation](integration_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...E_CHECKING, Any, Literal, Optional, Union  import numpy as np import packaging.version  from transformers...

[View in documentation](integration_utils.py_docs.md)

### `on_evaluate`

Occurrences: 1

Context: ..._dir, f"checkpoint-{state.global_step}")      def on_evaluate(self, args, state, control, metrics=None, **kwarg...

[View in documentation](integration_utils.py_docs.md)

### `on_init_end`

Occurrences: 3

Context: ...)         self.azureml_run = azureml_run      def on_init_end(self, args, state, control, **kwargs):         fr...

[View in documentation](integration_utils.py_docs.md)

### `on_log`

Occurrences: 10

Context: ..._text("model_config", model_config_json)      def on_log(self, args, state, control, logs=None, **kwargs):...

[View in documentation](integration_utils.py_docs.md)

### `on_predict`

Occurrences: 4

Context: ...step_{state.global_step}"]             )      def on_predict(self, args, state, control, metrics, **kwargs):  ...

[View in documentation](integration_utils.py_docs.md)

### `on_save`

Occurrences: 8

Context: ..."train/global_step": state.global_step})      def on_save(self, args, state, control, **kwargs):         if...

[View in documentation](integration_utils.py_docs.md)

### `on_train_begin`

Occurrences: 10

Context: ..._SummaryWriter(log_dir=self.logging_dir)      def on_train_begin(self, args, state, control, **kwargs):         if...

[View in documentation](integration_utils.py_docs.md)

### `on_train_end`

Occurrences: 12

Context: ...    )             self.tb_writer.flush()      def on_train_end(self, args, state, control, **kwargs):         if...

[View in documentation](integration_utils.py_docs.md)

### `optimization_id`

Occurrences: 3

Context: ...  if state.is_hyper_param_search:                 optimization_id = getattr(state, "trial_name", None)             ...

[View in documentation](integration_utils.py_docs.md)

### `optimization_params`

Occurrences: 2

Context: ...etattr(state, "trial_name", None)                 optimization_params = getattr(state, "trial_params", None)           ...

[View in documentation](integration_utils.py_docs.md)

### `optuna`

Occurrences: 9

Context: ...available():     return importlib.util.find_spec("optuna") is not None   def is_ray_available():     retur...

[View in documentation](integration_utils.py_docs.md)

### `output_dir`

Occurrences: 29

Context: ...g the results. Default value is os.path.join(args.output_dir, default_logdir())     """      def __init__(self...

[View in documentation](integration_utils.py_docs.md)

### `output_model`

Occurrences: 4

Context: ... `{name}`. This may take some time.")             output_model = self._clearml.OutputModel(task=self._clearml_ta...

[View in documentation](integration_utils.py_docs.md)

### `output_uri`

Occurrences: 1

Context: ...False, "pytorch": False},                         output_uri=True,                     )                     s...

[View in documentation](integration_utils.py_docs.md)

### `outside`

Occurrences: 1

Context: ...ask is already initialized                 # from outside of Hugging Face                 if self._clearml....

[View in documentation](integration_utils.py_docs.md)

### `packaging.version`

Occurrences: 7

Context: ...teral, Optional, Union  import numpy as np import packaging.version  from transformers.utils.import_utils import _is_...

[View in documentation](integration_utils.py_docs.md)

### `pandas`

Occurrences: 3

Context: ...y requires both flytekitplugins-deck-standard and pandas to be installed. "                 "Run `pip inst...

[View in documentation](integration_utils.py_docs.md)

### `parallel_mode`

Occurrences: 2

Context: ...s.world_size > 1:                 if trainer.args.parallel_mode != ParallelMode.DISTRIBUTED:                     ...

[View in documentation](integration_utils.py_docs.md)

### `path`

Occurrences: 23

Context: ...INT_DIR):                         checkpoint = os.path.join(checkpoint_dir, subdir)             trainer....

[View in documentation](integration_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...aclasses import fields from enum import Enum from pathlib import Path from typing import TYPE_CHECKING, Any...

[View in documentation](integration_utils.py_docs.md)

### `peft_config`

Occurrences: 24

Context: ..., **combined_dict}             if hasattr(model, "peft_config") and model.peft_config is not None:             ...

[View in documentation](integration_utils.py_docs.md)

### `peft_model_all_param`

Occurrences: 1

Context: ...                    self._swanlab.config.update({"peft_model_all_param": all_param})             except AttributeError: ...

[View in documentation](integration_utils.py_docs.md)

### `peft_model_trainable_params`

Occurrences: 1

Context: ...                    self._swanlab.config.update({"peft_model_trainable_params": trainable_params})                     self._sw...

[View in documentation](integration_utils.py_docs.md)

### `pop_callback`

Occurrences: 2

Context: ...ookProgressCallback              if local_trainer.pop_callback(NotebookProgressCallback):                 local_...

[View in documentation](integration_utils.py_docs.md)

### `power_draw`

Occurrences: 1

Context: ...ble("pynvml"):                 power = torch.cuda.power_draw(device_idx)                 gpu_memory_logs[f"gpu...

[View in documentation](integration_utils.py_docs.md)

### `process_index`

Occurrences: 1

Context: ...memory import release_memory      if trainer.args.process_index == 0:          def _objective(trial: optuna.Trial...

[View in documentation](integration_utils.py_docs.md)

### `processing_class`

Occurrences: 12

Context: ...s: TrainingArguments, state, control, model=None, processing_class=None, **kwargs):         if self._wandb is None: ...

[View in documentation](integration_utils.py_docs.md)

### `progress_reporter`

Occurrences: 3

Context: ...rgs._n_gpu = gpus_per_trial      # Setup default `progress_reporter`.     if "progress_reporter" not in kwargs:      ...

[View in documentation](integration_utils.py_docs.md)

### `project_name`

Occurrences: 1

Context: ... self._clearml.Task.init(                         project_name=os.getenv("CLEARML_PROJECT", "HuggingFace Transfo...

[View in documentation](integration_utils.py_docs.md)

### `proxy_object`

Occurrences: 1

Context: ... = {str(k): v for k, v in self._clearml.utilities.proxy_object.flatten_dictionary(as_dict).items()}         self...

[View in documentation](integration_utils.py_docs.md)

### `python_model`

Occurrences: 1

Context: ...ts={"model_path": artifact_path},                 python_model=self._ml_flow.pyfunc.PythonModel(),             )...

[View in documentation](integration_utils.py_docs.md)

### `raise_on_errors`

Occurrences: 1

Context: ...              force=True,                         raise_on_errors=True,                     )                 excep...

[View in documentation](integration_utils.py_docs.md)

### `ray.tune`

Occurrences: 10

Context: ...return False     return importlib.util.find_spec("ray.tune") is not None   def is_azureml_available():     i...

[View in documentation](integration_utils.py_docs.md)

### `ray.tune.schedulers`

Occurrences: 1

Context: ...ve"])      if "scheduler" in kwargs:         from ray.tune.schedulers import ASHAScheduler, HyperBandForBOHB, MedianSto...

[View in documentation](integration_utils.py_docs.md)

### `ray_scope`

Occurrences: 2

Context: ...num_samples=n_trials,         **kwargs,     )     ray_scope = os.getenv("RAY_SCOPE", "last")     best_trial =...

[View in documentation](integration_utils.py_docs.md)

### `read_bytes`

Occurrences: 2

Context: ...as fa:                                 fa.write(f.read_bytes())                     self._wandb.run.log_artifa...

[View in documentation](integration_utils.py_docs.md)

### `relative_path`

Occurrences: 4

Context: ...ory: str, checkpoint: str):         target_path = relative_path = os.path.join(source_directory, checkpoint)     ...

[View in documentation](integration_utils.py_docs.md)

### `release_memory`

Occurrences: 2

Context: ...rt optuna     from accelerate.utils.memory import release_memory      if trainer.args.process_index == 0:         ...

[View in documentation](integration_utils.py_docs.md)

### `report_scalar`

Occurrences: 4

Context: ...                  self._clearml_task.get_logger().report_scalar(                             title="eval" + Clear...

[View in documentation](integration_utils.py_docs.md)

### `report_single_value`

Occurrences: 1

Context: ...                  self._clearml_task.get_logger().report_single_value(                             name=k + ClearMLCall...

[View in documentation](integration_utils.py_docs.md)

### `report_to`

Occurrences: 13

Context: ...er.add_callback(WandbCallback())     trainer.args.report_to = ["wandb"]     best_trial = {"run_id": None, "ob...

[View in documentation](integration_utils.py_docs.md)

### `reporting_to_wandb`

Occurrences: 3

Context: ...ack if not already added in trainer callbacks     reporting_to_wandb = False     for callback in trainer.callback_hand...

[View in documentation](integration_utils.py_docs.md)

### `resource_msg`

Occurrences: 2

Context: ... kwargs["resources_per_trial"]["gpu"] = 1         resource_msg = "1 CPU" + (" and 1 GPU" if trainer.args.n_gpu >...

[View in documentation](integration_utils.py_docs.md)

### `resources_per_trial`

Occurrences: 6

Context: ...k)     trainer.model = None      # Setup default `resources_per_trial`.     if "resources_per_trial" not in kwargs:    ...

[View in documentation](integration_utils.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 6

Context: ...n_rank_list, src=0)                 trainer.train(resume_from_checkpoint=checkpoint, trial=trial)             else:       ...

[View in documentation](integration_utils.py_docs.md)

### `rewrite_logs`

Occurrences: 12

Context: ...e_objective(metrics)             format_metrics = rewrite_logs(metrics)             if metric not in format_metr...

[View in documentation](integration_utils.py_docs.md)

### `rewritten_logs`

Occurrences: 2

Context: ... if self._experiment is not None:                 rewritten_logs = rewrite_logs(logs)                 self._experi...

[View in documentation](integration_utils.py_docs.md)

### `rewritten_metrics`

Occurrences: 2

Context: ...ero and self._experiment is not None:             rewritten_metrics = rewrite_logs(metrics)             self._experim...

[View in documentation](integration_utils.py_docs.md)

### `run_hp_search_optuna`

Occurrences: 1

Context: ..."Unknown type for trial {trial.__class__}")   def run_hp_search_optuna(trainer, n_trials: int, direction: str, **kwargs)...

[View in documentation](integration_utils.py_docs.md)

### `run_hp_search_ray`

Occurrences: 1

Context: ...pute_objective(metrics)         return None   def run_hp_search_ray(trainer, n_trials: int, direction: str, **kwargs)...

[View in documentation](integration_utils.py_docs.md)

### `run_hp_search_wandb`

Occurrences: 1

Context: ...dd_callback(_tb_writer)     return best_run   def run_hp_search_wandb(trainer, n_trials: int, direction: str, **kwargs)...

[View in documentation](integration_utils.py_docs.md)

### `run_id`

Occurrences: 7

Context: ...ner.args.report_to = ["wandb"]     best_trial = {"run_id": None, "objective": None, "hyperparameters": Non...

[View in documentation](integration_utils.py_docs.md)

### `run_name`

Occurrences: 23

Context: ...al_name                 init_args["group"] = args.run_name or args.output_dir             elif args.run_name...

[View in documentation](integration_utils.py_docs.md)

### `run_params`

Occurrences: 3

Context: ...f._stop_run_if_exists()          try:             run_params = additional_neptune_kwargs.copy()             ru...

[View in documentation](integration_utils.py_docs.md)

### `running_locally`

Occurrences: 4

Context: ...ne:                     if not self._clearml.Task.running_locally() or self._clearml.Task.current_task():          ...

[View in documentation](integration_utils.py_docs.md)

### `sanitized_metrics`

Occurrences: 3

Context: ...supported characters like parentheses             sanitized_metrics = {re.sub(r"[^0-9A-Za-z_\-\.\ :/]", "_", k): v fo...

[View in documentation](integration_utils.py_docs.md)

### `save_log_history`

Occurrences: 6

Context: ...nly works within a Flyte task.      Args:         save_log_history (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](integration_utils.py_docs.md)

### `save_model`

Occurrences: 2

Context: ...ctory() as temp_dir:                 fake_trainer.save_model(temp_dir)                 metadata = (           ...

[View in documentation](integration_utils.py_docs.md)

### `save_model_architecture_to_file`

Occurrences: 3

Context: ...r.close()             self.tb_writer = None   def save_model_architecture_to_file(model: Any, output_dir: str):     with open(f"{ou...

[View in documentation](integration_utils.py_docs.md)

### `save_steps`

Occurrences: 1

Context: ...eckpoint             will be uploaded every `args.save_steps` . If set to `"false"`, the model will not be upl...

[View in documentation](integration_utils.py_docs.md)

### `save_total_limit`

Occurrences: 4

Context: ... = None         if self._log_checkpoints and args.save_total_limit is not None:             self._volatile_checkpoin...

[View in documentation](integration_utils.py_docs.md)

### `set_configuration_object`

Occurrences: 2

Context: ...         )                     self._clearml_task.set_configuration_object(                         name=ClearMLCallback._mo...

[View in documentation](integration_utils.py_docs.md)

### `set_entity`

Occurrences: 1

Context: ...ndb.env          if entity:             wandb.env.set_entity(entity)         wandb.env.set_project(project)   ...

[View in documentation](integration_utils.py_docs.md)

### `set_experiment`

Occurrences: 2

Context: ...lf._experiment_name:                     # Use of set_experiment() ensure that Experiment is created if not exists...

[View in documentation](integration_utils.py_docs.md)

### `set_parameter`

Occurrences: 2

Context: ...arams_section)                 self._clearml_task.set_parameter(                     name=ignore_hparams_config_s...

[View in documentation](integration_utils.py_docs.md)

### `set_project`

Occurrences: 1

Context: ...   wandb.env.set_entity(entity)         wandb.env.set_project(project)      logger.info(f"wandb sweep id - {swe...

[View in documentation](integration_utils.py_docs.md)

### `set_tags`

Occurrences: 1

Context: ....loads(mlflow_tags)                 self._ml_flow.set_tags(mlflow_tags)         self._initialized = True    ...

[View in documentation](integration_utils.py_docs.md)

### `set_tracking_uri`

Occurrences: 1

Context: ...._tracking_uri:                     self._ml_flow.set_tracking_uri(self._tracking_uri)                     logger.de...

[View in documentation](integration_utils.py_docs.md)

### `setup`

Occurrences: 35

Context: ...l(os.getenv("WANDB_LOG_MODEL", "false"))      def setup(self, args, state, model, **kwargs):         """ ...

[View in documentation](integration_utils.py_docs.md)

### `shutil`

Occurrences: 3

Context: ...rt json import numbers import os import re import shutil import sys import tempfile from dataclasses impor...

[View in documentation](integration_utils.py_docs.md)

### `single_value`

Occurrences: 1

Context: ...scalars:                     self._swanlab.log({f"single_value/{k}": v}, step=state.global_step)             non...

[View in documentation](integration_utils.py_docs.md)

### `single_value_scalars`

Occurrences: 10

Context: ...ontrol, model=None, logs=None, **kwargs):         single_value_scalars = [             "train_runtime",             "tra...

[View in documentation](integration_utils.py_docs.md)

### `skip_memory_metrics`

Occurrences: 2

Context: ...t=checkpoint)      if not trainer._memory_tracker.skip_memory_metrics:         from ..trainer_utils import TrainerMemor...

[View in documentation](integration_utils.py_docs.md)

### `socket`

Occurrences: 2

Context: ...""     Same default as PyTorch     """     import socket     from datetime import datetime      current_ti...

[View in documentation](integration_utils.py_docs.md)

### `source_code`

Occurrences: 1

Context: ...entation.     """      integration_version_key = "source_code/integrations/transformers"     model_parameters_k...

[View in documentation](integration_utils.py_docs.md)

### `source_directory`

Occurrences: 2

Context: ...trial_params      def _log_model_checkpoint(self, source_directory: str, checkpoint: str):         target_path = rel...

[View in documentation](integration_utils.py_docs.md)

### `space_id`

Occurrences: 4

Context: ...ce_id instead."                 )                 space_id = os.getenv("TRACKIO_SPACE_ID")             else:...

[View in documentation](integration_utils.py_docs.md)

### `spec_from_file_location`

Occurrences: 1

Context: ...dules from path             spec = importlib.util.spec_from_file_location("datasets_modules", dynamic_modules_path)        ...

[View in documentation](integration_utils.py_docs.md)

### `standardize_metric_name`

Occurrences: 2

Context: ...port Metric             from dvclive.utils import standardize_metric_name              for key, value in logs.items():     ...

[View in documentation](integration_utils.py_docs.md)

### `start_run`

Occurrences: 2

Context: ...    `MLFLOW_RUN_ID` environment variable is set, `start_run` attempts to resume a run with the specified run ...

[View in documentation](integration_utils.py_docs.md)

### `step_metric`

Occurrences: 1

Context: ...")                 self._wandb.define_metric("*", step_metric="train/global_step", step_sync=True)             ...

[View in documentation](integration_utils.py_docs.md)

### `step_sync`

Occurrences: 1

Context: ...fine_metric("*", step_metric="train/global_step", step_sync=True)              # keep track of model topology...

[View in documentation](integration_utils.py_docs.md)

### `stringify_unsupported`

Occurrences: 2

Context: ...s(self, model):         from neptune.utils import stringify_unsupported          if model and hasattr(model, "config") an...

[View in documentation](integration_utils.py_docs.md)

### `suffixed_hparams_section`

Occurrences: 5

Context: ...            self._initialized = True              suffixed_hparams_section = ClearMLCallback._hparams_section + ClearMLCallb...

[View in documentation](integration_utils.py_docs.md)

### `swanlab`

Occurrences: 14

Context: ...available():     return importlib.util.find_spec("swanlab") is not None   def hp_params(trial):     if is_o...

[View in documentation](integration_utils.py_docs.md)

### `sweep_config`

Occurrences: 5

Context: ...  metric = kwargs.pop("metric", "eval/loss")      sweep_config = trainer.hp_space(None)     sweep_config["metric...

[View in documentation](integration_utils.py_docs.md)

### `sweep_id`

Occurrences: 7

Context: ..., "objective": None, "hyperparameters": None}     sweep_id = kwargs.pop("sweep_id", None)     project = kwar...

[View in documentation](integration_utils.py_docs.md)

### `sync_checkpoints`

Occurrences: 5

Context: ...training logs are saved as a Flyte Deck.          sync_checkpoints (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](integration_utils.py_docs.md)

### `target_filename`

Occurrences: 1

Context: ...      weights_path=artifact_path,                 target_filename=ckpt_dir,                 iteration=state.global_...

[View in documentation](integration_utils.py_docs.md)

### `target_path`

Occurrences: 3

Context: ... source_directory: str, checkpoint: str):         target_path = relative_path = os.path.join(source_directory, ...

[View in documentation](integration_utils.py_docs.md)

### `task_name`

Occurrences: 1

Context: ...ggingFace Transformers"),                         task_name=os.getenv("CLEARML_TASK", "Trainer"),            ...

[View in documentation](integration_utils.py_docs.md)

### `tb_writer`

Occurrences: 17

Context: ...w.tensorflow.org/tensorboard).      Args:         tb_writer (`SummaryWriter`, *optional*):             The wr...

[View in documentation](integration_utils.py_docs.md)

### `temp_checkpoint_dir`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as temp_checkpoint_dir:                 local_trainer._tune_save_checkpo...

[View in documentation](integration_utils.py_docs.md)

### `temp_dir`

Occurrences: 7

Context: ...            with tempfile.TemporaryDirectory() as temp_dir:                     model_name = (              ...

[View in documentation](integration_utils.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...port os import re import shutil import sys import tempfile from dataclasses import fields from enum import E...

[View in documentation](integration_utils.py_docs.md)

### `tensorboardX`

Occurrences: 3

Context: ...rboard") is not None or importlib.util.find_spec("tensorboardX") is not None   def is_optuna_available():     re...

[View in documentation](integration_utils.py_docs.md)

### `test_prefix`

Occurrences: 6

Context: ...eval_"     eval_prefix_len = len(eval_prefix)     test_prefix = "test_"     test_prefix_len = len(test_prefix) ...

[View in documentation](integration_utils.py_docs.md)

### `test_prefix_len`

Occurrences: 4

Context: ... = len(eval_prefix)     test_prefix = "test_"     test_prefix_len = len(test_prefix)     for k, v in d.items():    ...

[View in documentation](integration_utils.py_docs.md)

### `to_dict`

Occurrences: 15

Context: ...process_zero:             combined_dict = {**args.to_dict()}              if hasattr(model, "config") and m...

[View in documentation](integration_utils.py_docs.md)

### `to_existing_object`

Occurrences: 1

Context: ...uns in the [docs](https://docs.neptune.ai/logging/to_existing_object).         **neptune_run_kwargs (*optional*):     ...

[View in documentation](integration_utils.py_docs.md)

### `to_html`

Occurrences: 1

Context: ...)             Deck("Log History", TableRenderer().to_html(log_history_df))   class DVCLiveCallback(TrainerC...

[View in documentation](integration_utils.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...             self.tb_writer.add_text("args", args.to_json_string())             if "model" in kwargs:             ...

[View in documentation](integration_utils.py_docs.md)

### `to_sanitized_dict`

Occurrences: 1

Context: ...ce[NeptuneCallback.trainer_parameters_key] = args.to_sanitized_dict()      def _log_model_parameters(self, model):   ...

[View in documentation](integration_utils.py_docs.md)

### `torch`

Occurrences: 14

Context: ...r(__name__)   if is_torch_available():     import torch     import torch.distributed as dist  # comet_ml ...

[View in documentation](integration_utils.py_docs.md)

### `torch.distributed`

Occurrences: 3

Context: ...is_torch_available():     import torch     import torch.distributed as dist  # comet_ml requires to be imported befor...

[View in documentation](integration_utils.py_docs.md)

### `torch.utils.tensorboard`

Occurrences: 1

Context: ...rdX."             )         try:             from torch.utils.tensorboard import SummaryWriter         except ImportError: ...

[View in documentation](integration_utils.py_docs.md)

### `total_flos`

Occurrences: 5

Context: ...                       "train/total_floss": state.total_flos,                         "model/num_parameters": ...

[View in documentation](integration_utils.py_docs.md)

### `total_floss`

Occurrences: 1

Context: ...state.best_metric,                         "train/total_floss": state.total_flos,                         "mode...

[View in documentation](integration_utils.py_docs.md)

### `total_memory`

Occurrences: 3

Context: ...ice_idx = torch.cuda.current_device()             total_memory = torch.cuda.get_device_properties(device_idx).to...

[View in documentation](integration_utils.py_docs.md)

### `tracking_uri`

Occurrences: 1

Context: ...name}, nested={self._nested_run},"             f" tracking_uri={self._tracking_uri}"         )         if state....

[View in documentation](integration_utils.py_docs.md)

### `trackio`

Occurrences: 9

Context: ...available():     return importlib.util.find_spec("trackio") is not None   def is_clearml_available():     r...

[View in documentation](integration_utils.py_docs.md)

### `trackio_space_id`

Occurrences: 3

Context: ... setup you can also set the arguments `project`, `trackio_space_id` and `hub_private_repo` in         [`TrainingArgu...

[View in documentation](integration_utils.py_docs.md)

### `train_dataloader`

Occurrences: 2

Context: ...self.log_artifacts:             if getattr(self, "train_dataloader", None):                 torch.save(self.train_da...

[View in documentation](integration_utils.py_docs.md)

### `train_hf_transformer`

Occurrences: 1

Context: ... import current_context, task       @task     def train_hf_transformer():         cp = current_context().checkpoint     ...

[View in documentation](integration_utils.py_docs.md)

### `train_loss`

Occurrences: 4

Context: ...           "train_steps_per_second",             "train_loss",             "total_flos",         ]          if...

[View in documentation](integration_utils.py_docs.md)

### `train_runtime`

Occurrences: 4

Context: ...s):         single_value_scalars = [             "train_runtime",             "train_samples_per_second",        ...

[View in documentation](integration_utils.py_docs.md)

### `train_samples_per_second`

Occurrences: 4

Context: ...ars = [             "train_runtime",             "train_samples_per_second",             "train_steps_per_second",          ...

[View in documentation](integration_utils.py_docs.md)

### `train_steps_per_second`

Occurrences: 4

Context: ...         "train_samples_per_second",             "train_steps_per_second",             "train_loss",             "total_fl...

[View in documentation](integration_utils.py_docs.md)

### `trainable_params`

Occurrences: 2

Context: ...__name__ == "PeftMixedModel":                     trainable_params, all_param = model.get_nb_trainable_parameters() ...

[View in documentation](integration_utils.py_docs.md)

### `trainer_callback`

Occurrences: 1

Context: ...se  from .. import modelcard  # noqa: E402 from ..trainer_callback import ProgressCallback, TrainerCallback  # noqa:...

[View in documentation](integration_utils.py_docs.md)

### `trainer_parameters`

Occurrences: 1

Context: ...ey = "trial_params"     trainer_parameters_key = "trainer_parameters"     flat_metrics = {"train/epoch"}      def __in...

[View in documentation](integration_utils.py_docs.md)

### `trainer_parameters_key`

Occurrences: 2

Context: ..."trial"     trial_params_key = "trial_params"     trainer_parameters_key = "trainer_parameters"     flat_metrics = {"train...

[View in documentation](integration_utils.py_docs.md)

### `trainer_utils`

Occurrences: 2

Context: ...essCallback, TrainerCallback  # noqa: E402 from ..trainer_utils import PREFIX_CHECKPOINT_DIR, BestRun, IntervalSt...

[View in documentation](integration_utils.py_docs.md)

### `training_args`

Occurrences: 4

Context: ...R, BestRun, IntervalStrategy  # noqa: E402 from ..training_args import ParallelMode  # noqa: E402 from ..utils im...

[View in documentation](integration_utils.py_docs.md)

### `transformers.trainer`

Occurrences: 1

Context: ...and state.is_world_process_zero:             from transformers.trainer import Trainer              if self._log_model is...

[View in documentation](integration_utils.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...import numpy as np import packaging.version  from transformers.utils.import_utils import _is_package_available   if os.getenv("WAND...

[View in documentation](integration_utils.py_docs.md)

### `transformers.utils.notebook`

Occurrences: 1

Context: ...ct, local_trainer):         try:             from transformers.utils.notebook import NotebookProgressCallback              if l...

[View in documentation](integration_utils.py_docs.md)

### `transformers_trainer`

Occurrences: 1

Context: ..._steps))             self._wandb.run._label(code="transformers_trainer")              # add number of model parameters t...

[View in documentation](integration_utils.py_docs.md)

### `trial_id`

Occurrences: 1

Context: ...cope=ray_scope)     best_run = BestRun(best_trial.trial_id, best_trial.last_result["objective"], best_trial....

[View in documentation](integration_utils.py_docs.md)

### `trial_main_rank_list`

Occurrences: 5

Context: ...Trial(trial.params, trial.number)                 trial_main_rank_list = [fixed_trial]                 torch.distributed...

[View in documentation](integration_utils.py_docs.md)

### `trial_name`

Occurrences: 18

Context: ...wandb.run else wandb.init()         trainer.state.trial_name = run.name         run.config.update({"assignment...

[View in documentation](integration_utils.py_docs.md)

### `trial_name_key`

Occurrences: 2

Context: ...    model_parameters_key = "model_parameters"     trial_name_key = "trial"     trial_params_key = "trial_params"  ...

[View in documentation](integration_utils.py_docs.md)

### `trial_params`

Occurrences: 5

Context: ...            optimization_params = getattr(state, "trial_params", None)                  self._experiment.log_opt...

[View in documentation](integration_utils.py_docs.md)

### `trial_params_key`

Occurrences: 2

Context: ...odel_parameters"     trial_name_key = "trial"     trial_params_key = "trial_params"     trainer_parameters_key = "tr...

[View in documentation](integration_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om enum import Enum from pathlib import Path from typing import TYPE_CHECKING, Any, Literal, Optional, Uni...

[View in documentation](integration_utils.py_docs.md)

### `update_weights_package`

Occurrences: 1

Context: ...clearml_task, name=name)             output_model.update_weights_package(                 weights_path=artifact_path,     ...

[View in documentation](integration_utils.py_docs.md)

### `upload_files`

Occurrences: 1

Context: ...ata_namespace[self._target_checkpoints_namespace].upload_files(target_path)          if self._should_clean_recen...

[View in documentation](integration_utils.py_docs.md)

### `value_type`

Occurrences: 2

Context: ...                  value=True,                     value_type=bool,                     description=(          ...

[View in documentation](integration_utils.py_docs.md)

### `verify_type`

Occurrences: 9

Context: ...un             from neptune.internal.utils import verify_type         except ImportError:             from nept...

[View in documentation](integration_utils.py_docs.md)

### `wandb`

Occurrences: 32

Context: ...ndb_available():     if importlib.util.find_spec("wandb") is not None:         import wandb          # wa...

[View in documentation](integration_utils.py_docs.md)

### `wandb.env`

Occurrences: 3

Context: ...=project, entity=entity)     else:         import wandb.env          if entity:             wandb.env.set_ent...

[View in documentation](integration_utils.py_docs.md)

### `wandb.sdk.lib.config_util`

Occurrences: 1

Context: ...al configuration issues during setup         from wandb.sdk.lib.config_util import ConfigError as WandbConfigError          i...

[View in documentation](integration_utils.py_docs.md)

### `weights_path`

Occurrences: 1

Context: ...put_model.update_weights_package(                 weights_path=artifact_path,                 target_filename=ck...

[View in documentation](integration_utils.py_docs.md)

### `with_id`

Occurrences: 2

Context: ...itoring_run:                 self._initialize_run(with_id=self._run_id)                 self._is_monitoring...

[View in documentation](integration_utils.py_docs.md)

### `with_parameters`

Occurrences: 3

Context: ...__name__)             )      trainable = ray.tune.with_parameters(_objective, local_trainer=trainer)      @functool...

[View in documentation](integration_utils.py_docs.md)

### `world_size`

Occurrences: 1

Context: ...iner.objective = None             if trainer.args.world_size > 1:                 if trainer.args.parallel_mod...

[View in documentation](integration_utils.py_docs.md)

