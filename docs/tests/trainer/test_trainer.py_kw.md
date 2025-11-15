# Keywords: test_trainer.py

**File**: `tests/trainer/test_trainer.py`
**Keywords extracted**: 922

---

## Keyword Index

### `ALL_HYPERPARAMETER_SEARCH_BACKENDS`

Occurrences: 2

Context: ... ) from transformers.hyperparameter_search import ALL_HYPERPARAMETER_SEARCH_BACKENDS from transformers.testing_utils import (     ENDP...

[View in documentation](test_trainer.py_docs.md)

### `Accelerator`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import Accelerator     from accelerate.state import AcceleratorState...

[View in documentation](test_trainer.py_docs.md)

### `AcceleratorConfig`

Occurrences: 6

Context: ...  )     from transformers.trainer_pt_utils import AcceleratorConfig  if is_datasets_available():     import datasets ...

[View in documentation](test_trainer.py_docs.md)

### `AcceleratorState`

Occurrences: 3

Context: ...port Accelerator     from accelerate.state import AcceleratorState   PATH_SAMPLE_TEXT = f"{get_tests_dir()}/fixtures...

[View in documentation](test_trainer.py_docs.md)

### `Adafactor`

Occurrences: 3

Context: ...er          from transformers.optimization import Adafactor, AdafactorSchedule          train_dataset = Regre...

[View in documentation](test_trainer.py_docs.md)

### `AdafactorSchedule`

Occurrences: 2

Context: ... from transformers.optimization import Adafactor, AdafactorSchedule          train_dataset = RegressionDataset()     ...

[View in documentation](test_trainer.py_docs.md)

### `AdamW4bit`

Occurrences: 2

Context: ...ao_available():         from torchao.optim import AdamW4bit, AdamW8bit          optim_test_params.append(    ...

[View in documentation](test_trainer.py_docs.md)

### `AlmostAccuracy`

Occurrences: 29

Context: ...put_x": self.xs[i], "labels": self.ys[i]}   class AlmostAccuracy:     def __init__(self, thresh=0.25):         sel...

[View in documentation](test_trainer.py_docs.md)

### `AlmostAccuracyBatched`

Occurrences: 8

Context: ...": true.astype(np.float32).mean().item()}   class AlmostAccuracyBatched:     def __init__(self, thresh=0.25):         sel...

[View in documentation](test_trainer.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...               trainer.train()             except AssertionError:                 self.assertEqual(trainer.state.g...

[View in documentation](test_trainer.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 3

Context: ...ort parameterized  from transformers import (     AutoFeatureExtractor,     AutoImageProcessor,     AutoProcessor,     A...

[View in documentation](test_trainer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 5

Context: ...ansformers import (     AutoFeatureExtractor,     AutoImageProcessor,     AutoProcessor,     AutoTokenizer,     BitsAn...

[View in documentation](test_trainer.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 3

Context: ...rs import (         AutoModelForCausalLM,         AutoModelForSequenceClassification,         EarlyStoppingCallback,         GlueDatas...

[View in documentation](test_trainer.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...AutoFeatureExtractor,     AutoImageProcessor,     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     D...

[View in documentation](test_trainer.py_docs.md)

### `AutoTokenizer`

Occurrences: 18

Context: ...r,     AutoImageProcessor,     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     DataCollatorForLangu...

[View in documentation](test_trainer.py_docs.md)

### `BasicTextGenerationModel`

Occurrences: 3

Context: ..., labels)             return (loss, y)      class BasicTextGenerationModel(nn.Module):         def __init__(self, vocab_size...

[View in documentation](test_trainer.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...cessor,     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     DataCollatorForLanguageModeling,     Interva...

[View in documentation](test_trainer.py_docs.md)

### `CaptureLogger`

Occurrences: 5

Context: ... (     ENDPOINT_STAGING,     TOKEN,     USER,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     Test...

[View in documentation](test_trainer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...outputs["logits"]             loss_fct = torch.nn.CrossEntropyLoss()             loss = loss_fct(logits.view(-1, log...

[View in documentation](test_trainer.py_docs.md)

### `CustomAcceleratorConfig`

Occurrences: 2

Context: ...lass         @dataclasses.dataclass         class CustomAcceleratorConfig(AcceleratorConfig):             pass          @da...

[View in documentation](test_trainer.py_docs.md)

### `CustomDataloaderTrainer`

Occurrences: 2

Context: ...ers:                 yield from loader      class CustomDataloaderTrainer(Trainer):         def get_train_dataloader(self):...

[View in documentation](test_trainer.py_docs.md)

### `CustomTrainingArguments`

Occurrences: 2

Context: ...ass          @dataclasses.dataclass         class CustomTrainingArguments(TrainingArguments):             accelerator_confi...

[View in documentation](test_trainer.py_docs.md)

### `DataCollatorForLanguageModeling`

Occurrences: 3

Context: ...r,     AutoTokenizer,     BitsAndBytesConfig,     DataCollatorForLanguageModeling,     IntervalStrategy,     PreTrainedConfig,     ...

[View in documentation](test_trainer.py_docs.md)

### `DataLoader`

Occurrences: 1

Context: ...   self.assertIsInstance(loader, torch.utils.data.DataLoader)             self.assertIsInstance(loader.sampler...

[View in documentation](test_trainer.py_docs.md)

### `DataParallel`

Occurrences: 5

Context: ... want multiple gpus to test for         # example DataParallel(DataParallel(model))          trainer = get_regre...

[View in documentation](test_trainer.py_docs.md)

### `DummyDictDataset`

Occurrences: 2

Context: ...n {"loss": loss, "logits": logits}          class DummyDictDataset(torch.utils.data.Dataset):             def __init...

[View in documentation](test_trainer.py_docs.md)

### `DummyModel`

Occurrences: 2

Context: ...s defined locally for this test ---         class DummyModel(nn.Module):             def __init__(self, input_...

[View in documentation](test_trainer.py_docs.md)

### `DynamicShapesDataset`

Occurrences: 2

Context: ...lf.sequences[i], "label": self.labels[i]}   class DynamicShapesDataset:     def __init__(self, length=64, seed=42, batch...

[View in documentation](test_trainer.py_docs.md)

### `EarlyStoppingCallback`

Occurrences: 4

Context: ...      AutoModelForSequenceClassification,         EarlyStoppingCallback,         GlueDataset,         GlueDataTrainingArg...

[View in documentation](test_trainer.py_docs.md)

### `FakeCollator`

Occurrences: 2

Context: ...ollator_tokenizer_by_default(self):         class FakeCollator:             def __init__(self):                 ...

[View in documentation](test_trainer.py_docs.md)

### `FiniteIterableDataset`

Occurrences: 1

Context: ...                 yield self.dataset[i]      class FiniteIterableDataset(SampleIterableDataset):         def __init__(self...

[View in documentation](test_trainer.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...els) <= self.thresh         acc = true.type(torch.FloatTensor).mean().item()         self.batch_acc.extend([acc...

[View in documentation](test_trainer.py_docs.md)

### `ForCausalLMLoss`

Occurrences: 2

Context: ...  raise RuntimeError("CUDA out of memory.")   def ForCausalLMLoss(logits, labels, vocab_size, num_items_in_batch, d...

[View in documentation](test_trainer.py_docs.md)

### `FusedAdam`

Occurrences: 7

Context: ...ADAMW_APEX_FUSED,                 apex.optimizers.FusedAdam,                 default_adam_kwargs,            ...

[View in documentation](test_trainer.py_docs.md)

### `GlueDataTrainingArguments`

Occurrences: 2

Context: ...rlyStoppingCallback,         GlueDataset,         GlueDataTrainingArguments,         GPT2Config,         GPT2LMHeadModel,    ...

[View in documentation](test_trainer.py_docs.md)

### `GlueDataset`

Occurrences: 2

Context: ...ification,         EarlyStoppingCallback,         GlueDataset,         GlueDataTrainingArguments,         GPT2C...

[View in documentation](test_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_trainer.py_docs.md)

### `HyperParameterSearchBackendsTest`

Occurrences: 1

Context: ...eys, {"a", "b", "assignments", "metric"})   class HyperParameterSearchBackendsTest(unittest.TestCase):     def test_hyperparameter_s...

[View in documentation](test_trainer.py_docs.md)

### `ImportError`

Occurrences: 9

Context: ...": None}):                 with self.assertRaises(ImportError):                     Trainer.get_optimizer_cls_a...

[View in documentation](test_trainer.py_docs.md)

### `IntervalStrategy`

Occurrences: 14

Context: ...sConfig,     DataCollatorForLanguageModeling,     IntervalStrategy,     PreTrainedConfig,     TrainerCallback,     T...

[View in documentation](test_trainer.py_docs.md)

### `IterableDataset`

Occurrences: 2

Context: ... torch import nn     from torch.utils.data import IterableDataset      import transformers.optimization     from tr...

[View in documentation](test_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...dden_size, hidden_size)             self.ln1 = nn.LayerNorm(hidden_size)             self.linear2 = nn.Linear...

[View in documentation](test_trainer.py_docs.md)

### `LigerRMSNorm`

Occurrences: 4

Context: ...ger_rotary_pos_emb)             self.assertFalse("LigerRMSNorm" in tiny_llama.model.norm.__repr__())            ...

[View in documentation](test_trainer.py_docs.md)

### `LlamaConfig`

Occurrences: 32

Context: ...     GPT2Config,         GPT2LMHeadModel,         LlamaConfig,         LlamaForCausalLM,         PreTrainedMode...

[View in documentation](test_trainer.py_docs.md)

### `LoggingLevel`

Occurrences: 3

Context: ...GING,     TOKEN,     USER,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     TestCasePlus,     back...

[View in documentation](test_trainer.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ftune(trainer.model)          dummy_input = torch.LongTensor([[1, 0, 1]]).to(torch_device)          emb1 = tra...

[View in documentation](test_trainer.py_docs.md)

### `LoraConfig`

Occurrences: 4

Context: ... test_bnb_compile(self):         from peft import LoraConfig, get_peft_model          # Simply tests if initia...

[View in documentation](test_trainer.py_docs.md)

### `Mock`

Occurrences: 15

Context: ... from typing import Any from unittest.mock import Mock, patch  import numpy as np import pytest from hug...

[View in documentation](test_trainer.py_docs.md)

### `MockCudaOOMCallback`

Occurrences: 3

Context: ...         self.losses.append(logs["loss"])   class MockCudaOOMCallback(TrainerCallback):     """     Simple callback to ...

[View in documentation](test_trainer.py_docs.md)

### `ModelCard`

Occurrences: 2

Context: ...y as np import pytest from huggingface_hub import ModelCard, create_branch, list_repo_commits, list_repo_file...

[View in documentation](test_trainer.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...r().__init__(config)             self.layers = nn.ModuleList([nn.Linear(config.hidden_size, config.hidden_size...

[View in documentation](test_trainer.py_docs.md)

### `MultiLoader`

Occurrences: 3

Context: ...              self.current_sample += 1      class MultiLoader:         def __init__(self, loaders):            ...

[View in documentation](test_trainer.py_docs.md)

### `MyTrialShortNamer`

Occurrences: 6

Context: ...f test_hyperparameter_search(self):         class MyTrialShortNamer(TrialShortNamer):             DEFAULTS = {"a": 0,...

[View in documentation](test_trainer.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...() as tmp_dir:             with self.assertRaises(NotImplementedError) as context:                 _ = RegressionTraini...

[View in documentation](test_trainer.py_docs.md)

### `OptimizerAndModelInspectionTest`

Occurrences: 1

Context: ...PSearchBackend),         )   @require_torch class OptimizerAndModelInspectionTest(unittest.TestCase):     def test_get_num_trainabl...

[View in documentation](test_trainer.py_docs.md)

### `OptimizerNames`

Occurrences: 43

Context: ...ule_exists from transformers.training_args import OptimizerNames from transformers.utils import (     SAFE_WEIGHTS...

[View in documentation](test_trainer.py_docs.md)

### `PREFIX_CHECKPOINT_DIR`

Occurrences: 9

Context: ..._device, ) from transformers.trainer_utils import PREFIX_CHECKPOINT_DIR, HPSearchBackend, check_target_module_exists from...

[View in documentation](test_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ...from itertools import product from pathlib import Path from typing import Any from unittest.mock import ...

[View in documentation](test_trainer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...torForLanguageModeling,     IntervalStrategy,     PreTrainedConfig,     TrainerCallback,     TrainingArguments,     ...

[View in documentation](test_trainer.py_docs.md)

### `PreTrainedModel`

Occurrences: 9

Context: ...   LlamaConfig,         LlamaForCausalLM,         PreTrainedModel,         Trainer,         TrainerState,     )    ...

[View in documentation](test_trainer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...)         else:             # DP is deprecated by PyTorch, accelerators like XPU doesn't support DP        ...

[View in documentation](test_trainer.py_docs.md)

### `RegressionDataset`

Occurrences: 36

Context: ...loss / num_items_in_batch     return loss   class RegressionDataset:     def __init__(self, a=2, b=3, length=64, seed...

[View in documentation](test_trainer.py_docs.md)

### `RegressionDictModel`

Occurrences: 3

Context: ...) if self.double_output else (loss, y)      class RegressionDictModel(nn.Module):         def __init__(self, a=0, b=0):...

[View in documentation](test_trainer.py_docs.md)

### `RegressionModel`

Occurrences: 17

Context: ...       return MultiLoader(dataloaders)      class RegressionModel(nn.Module):         def __init__(self, a=0, b=0, ...

[View in documentation](test_trainer.py_docs.md)

### `RegressionModelConfig`

Occurrences: 30

Context: ....batch_acc = []             return result   class RegressionModelConfig(PreTrainedConfig):     def __init__(self, a=0, b=...

[View in documentation](test_trainer.py_docs.md)

### `RegressionPreTrainedModel`

Occurrences: 25

Context: ...s(y, labels)             return result      class RegressionPreTrainedModel(PreTrainedModel):         config_class = Regressi...

[View in documentation](test_trainer.py_docs.md)

### `RegressionPreTrainedModelWithGradientCheckpointing`

Occurrences: 2

Context: ...) if self.double_output else (loss, y)      class RegressionPreTrainedModelWithGradientCheckpointing(PreTrainedModel):         config_class = Regressi...

[View in documentation](test_trainer.py_docs.md)

### `RegressionRandomPreTrainedModel`

Occurrences: 8

Context: ...) if self.double_output else (loss, y)      class RegressionRandomPreTrainedModel(PreTrainedModel):         config_class = Regressi...

[View in documentation](test_trainer.py_docs.md)

### `RegressionTrainingArguments`

Occurrences: 21

Context: ...peak - self.begin)   @dataclasses.dataclass class RegressionTrainingArguments(TrainingArguments):     a: float = 0.0     b: flo...

[View in documentation](test_trainer.py_docs.md)

### `RepeatDataset`

Occurrences: 39

Context: ...eport_to:             self.report_to = []   class RepeatDataset:     def __init__(self, x, length=64):         se...

[View in documentation](test_trainer.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ..._size >= self.batch_size_limit:             raise RuntimeError("CUDA out of memory.")   def ForCausalLMLoss(logi...

[View in documentation](test_trainer.py_docs.md)

### `SampleIterableDataset`

Occurrences: 14

Context: ...en_size = 1   if is_torch_available():      class SampleIterableDataset(IterableDataset):         def __init__(self, a=2,...

[View in documentation](test_trainer.py_docs.md)

### `SequenceClassificationDataset`

Occurrences: 1

Context: ...n {"input_ids": self.x, "labels": self.x}   class SequenceClassificationDataset:     def __init__(self, length=64, vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `StoreLossCallback`

Occurrences: 7

Context: ...])      return tokenized_dataset["train"]   class StoreLossCallback(TrainerCallback):     """     Simple callback to ...

[View in documentation](test_trainer.py_docs.md)

### `SunMarc`

Occurrences: 1

Context: ... for commit in commits]      # TODO: @ydshieh or @SunMarc     @unittest.skip("unknown failure reason, possi...

[View in documentation](test_trainer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 137

Context: ...ize = args.train_batch_size         with tempfile.TemporaryDirectory() as tmp_dir:             trainer = get_regressio...

[View in documentation](test_trainer.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 8

Context: ...   USER,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     TestCasePlus,     backend_device_count,     ...

[View in documentation](test_trainer.py_docs.md)

### `TestCase`

Occurrences: 9

Context: ...st class TrainerIntegrationWithHubTester(unittest.TestCase):     @classmethod     def setUpClass(cls):      ...

[View in documentation](test_trainer.py_docs.md)

### `TestCasePlus`

Occurrences: 3

Context: ...gger,     LoggingLevel,     TemporaryHubRepo,     TestCasePlus,     backend_device_count,     backend_empty_cach...

[View in documentation](test_trainer.py_docs.md)

### `TinyStories`

Occurrences: 1

Context: ...   set_seed(42)          model_name = "roneneldan/TinyStories-33M"         dataset_name = "wikitext"         da...

[View in documentation](test_trainer.py_docs.md)

### `TorchDtypeTrainingArguments`

Occurrences: 2

Context: ...lf):         @dataclasses.dataclass         class TorchDtypeTrainingArguments(TrainingArguments):             dtype: torch.dtyp...

[View in documentation](test_trainer.py_docs.md)

### `TorchTracemalloc`

Occurrences: 4

Context: ...deps/test_peak_memory_usage.py#L40C1-L73C68 class TorchTracemalloc:     def __enter__(self):         gc.collect()   ...

[View in documentation](test_trainer.py_docs.md)

### `TrainerCallback`

Occurrences: 3

Context: ...,     IntervalStrategy,     PreTrainedConfig,     TrainerCallback,     TrainingArguments,     default_data_collator...

[View in documentation](test_trainer.py_docs.md)

### `TrainerHyperParameterMultiObjectOptunaIntegrationTest`

Occurrences: 1

Context: ..._trials=4)   @require_torch @require_optuna class TrainerHyperParameterMultiObjectOptunaIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_trainer.py_docs.md)

### `TrainerHyperParameterOptunaIntegrationTest`

Occurrences: 1

Context: ...ommit.oid)   @require_torch @require_optuna class TrainerHyperParameterOptunaIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_trainer.py_docs.md)

### `TrainerHyperParameterOptunaIntegrationTestWithFullEval`

Occurrences: 1

Context: ...         )   @require_torch @require_optuna class TrainerHyperParameterOptunaIntegrationTestWithFullEval(unittest.TestCase):     def test_hyperparameter_s...

[View in documentation](test_trainer.py_docs.md)

### `TrainerHyperParameterRayIntegrationTest`

Occurrences: 1

Context: ...            )   @require_torch @require_ray class TrainerHyperParameterRayIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_trainer.py_docs.md)

### `TrainerHyperParameterWandbIntegrationTest`

Occurrences: 1

Context: ...wargs(args)   @require_torch @require_wandb class TrainerHyperParameterWandbIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_trainer.py_docs.md)

### `TrainerIntegrationCommon`

Occurrences: 3

Context: ...rain"],         )          return trainer   class TrainerIntegrationCommon:     def check_saved_checkpoints(         self, o...

[View in documentation](test_trainer.py_docs.md)

### `TrainerIntegrationPrerunTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TrainerIntegrationPrerunTest(TestCasePlus, TrainerIntegrationCommon):     """ ...

[View in documentation](test_trainer.py_docs.md)

### `TrainerIntegrationTest`

Occurrences: 2

Context: ... import datasets  # for version specific tests in TrainerIntegrationTest if is_accelerate_available():     from accelerate...

[View in documentation](test_trainer.py_docs.md)

### `TrainerIntegrationWithHubTester`

Occurrences: 1

Context: ... saved!")   @require_torch @is_staging_test class TrainerIntegrationWithHubTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_trainer.py_docs.md)

### `TrainerOptimizerChoiceTest`

Occurrences: 1

Context: ...s,             )         )   @require_torch class TrainerOptimizerChoiceTest(unittest.TestCase):     def check_optim_and_kwarg...

[View in documentation](test_trainer.py_docs.md)

### `TrainerState`

Occurrences: 2

Context: ...        PreTrainedModel,         Trainer,         TrainerState,     )     from transformers.trainer_pt_utils imp...

[View in documentation](test_trainer.py_docs.md)

### `TrainerWithLRLogs`

Occurrences: 2

Context: ...st the ReduceLROnPlateau scheduler          class TrainerWithLRLogs(Trainer):             def log(self, logs):       ...

[View in documentation](test_trainer.py_docs.md)

### `TrainingArguments`

Occurrences: 132

Context: ...y,     PreTrainedConfig,     TrainerCallback,     TrainingArguments,     default_data_collator,     get_polynomial_de...

[View in documentation](test_trainer.py_docs.md)

### `TrialShortNamer`

Occurrences: 4

Context: ...lable, ) from transformers.utils.hp_naming import TrialShortNamer   if torch_device == "hpu":     RTOL = 1e-3     A...

[View in documentation](test_trainer.py_docs.md)

### `TstLayer`

Occurrences: 4

Context: ...": input_ids})          return dataset      class TstLayer(nn.Module):         def __init__(self, hidden_siz...

[View in documentation](test_trainer.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...steps=5,         )         with self.assertRaises(ValueError):             _ = Trainer(tiny_model, args, train...

[View in documentation](test_trainer.py_docs.md)

### `ZeroDivisionError`

Occurrences: 1

Context: ...l) < gradient_accumulation_steps shouldn't give ``ZeroDivisionError`` when ``max_steps`` is given.         # It shoul...

[View in documentation](test_trainer.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...resh=0.25):         self.thresh = thresh      def __call__(self, eval_pred):         predictions, labels = e...

[View in documentation](test_trainer.py_docs.md)

### `__enter__`

Occurrences: 1

Context: ...e.py#L40C1-L73C68 class TorchTracemalloc:     def __enter__(self):         gc.collect()         if torch_devi...

[View in documentation](test_trainer.py_docs.md)

### `__exit__`

Occurrences: 1

Context: ...ocated(torch_device)         return self      def __exit__(self, *exc):         gc.collect()         if torc...

[View in documentation](test_trainer.py_docs.md)

### `__getitem__`

Occurrences: 5

Context: ..._len__(self):         return self.length      def __getitem__(self, i):         result = {name: y[i] for name, ...

[View in documentation](test_trainer.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...mple callback to store the loss.     """      def __init__(self):         self.losses = []      def on_log(s...

[View in documentation](test_trainer.py_docs.md)

### `__iter__`

Occurrences: 3

Context: ... seed=seed, label_names=label_names)          def __iter__(self):             for i in range(len(self.datase...

[View in documentation](test_trainer.py_docs.md)

### `__len__`

Occurrences: 6

Context: ... [y.astype(np.float32) for y in self.ys]      def __len__(self):         return self.length      def __geti...

[View in documentation](test_trainer.py_docs.md)

### `__post_init__`

Occurrences: 2

Context: ...t = 0.0     keep_report_to: bool = False      def __post_init__(self):         super().__post_init__()         # ...

[View in documentation](test_trainer.py_docs.md)

### `_tokenize_function`

Occurrences: 2

Context: ...izer.pad_token = tokenizer.eos_token          def _tokenize_function(examples):             model_inputs = tokenizer(e...

[View in documentation](test_trainer.py_docs.md)

### `accelerate`

Occurrences: 7

Context: ...rationTest if is_accelerate_available():     from accelerate import Accelerator     from accelerate.state impo...

[View in documentation](test_trainer.py_docs.md)

### `accelerate.state`

Occurrences: 1

Context: ...:     from accelerate import Accelerator     from accelerate.state import AcceleratorState   PATH_SAMPLE_TEXT = f"{g...

[View in documentation](test_trainer.py_docs.md)

### `accelerator_config`

Occurrences: 23

Context: ...al_dataset = SampleIterableDataset()              accelerator_config: dict[str, Any] = {                 "split_batche...

[View in documentation](test_trainer.py_docs.md)

### `actual_cls`

Occurrences: 2

Context: ...rguments, expected_cls, expected_kwargs):         actual_cls, optim_kwargs = Trainer.get_optimizer_cls_and_kwa...

[View in documentation](test_trainer.py_docs.md)

### `actual_v`

Occurrences: 3

Context: ...   self.assertTrue(p in optim_kwargs)             actual_v = optim_kwargs[p]             self.assertTrue(act...

[View in documentation](test_trainer.py_docs.md)

### `adam_epsilon`

Occurrences: 4

Context: ...a1=0.89,             adam_beta2=0.98,             adam_epsilon=1e-8,             optim="stable_adamw",          ...

[View in documentation](test_trainer.py_docs.md)

### `add_adapter`

Occurrences: 1

Context: ...odel, peft_config, "adapter1")         tiny_model.add_adapter("adapter2", peft_config)          train_dataset =...

[View in documentation](test_trainer.py_docs.md)

### `add_callback`

Occurrences: 3

Context: ...del="accuracy",             )             trainer.add_callback(EarlyStoppingCallback(1, 0.0001))             tra...

[View in documentation](test_trainer.py_docs.md)

### `add_model_tags`

Occurrences: 1

Context: ...                 )                  trainer.model.add_model_tags(["test-trainer-tags"])                  url = tra...

[View in documentation](test_trainer.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...:         tokenized = tokenizer(examples["text"], add_special_tokens=True, truncation=True, max_length=max_len)       ...

[View in documentation](test_trainer.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...ert-base-uncased")                 self.tokenizer.add_tokens(["<NEW_TOKEN1>", "<NEW_TOKEN2>"])              de...

[View in documentation](test_trainer.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...m_start|>"         tokenizer.add_special_tokens({"additional_special_tokens": ["<|im_end|>", "<|im_start|>"]})          # the...

[View in documentation](test_trainer.py_docs.md)

### `adjust_scheduler`

Occurrences: 1

Context: ...rgs = {             "num_steps": 10,             "adjust_scheduler": False,             "sync_with_dataloader": Fals...

[View in documentation](test_trainer.py_docs.md)

### `alternate_seed`

Occurrences: 4

Context: ...odel.b)      def check_trained_model(self, model, alternate_seed=False, **kwargs):         # Checks a training see...

[View in documentation](test_trainer.py_docs.md)

### `alternate_trained_model`

Occurrences: 3

Context: ...ings:     - self.default_trained_model     - self.alternate_trained_model     directly, or via check_trained_model     """ ...

[View in documentation](test_trainer.py_docs.md)

### `apex`

Occurrences: 14

Context: ...    ]      if is_apex_available():         import apex          optim_test_params.append(             ( ...

[View in documentation](test_trainer.py_docs.md)

### `apollo_adamw`

Occurrences: 4

Context: ...,             logging_steps=5,             optim="apollo_adamw",             optim_target_modules=[r".*attn.*", ...

[View in documentation](test_trainer.py_docs.md)

### `apollo_adamw_layerwise`

Occurrences: 2

Context: ...,             logging_steps=5,             optim="apollo_adamw_layerwise",             optim_target_modules=[r".*attn.*", ...

[View in documentation](test_trainer.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ed             self.assertNotEqual(modeling_llama.apply_rotary_pos_emb, liger_rotary_pos_emb)             self.assertFal...

[View in documentation](test_trainer.py_docs.md)

### `args`

Occurrences: 289

Context: ...):         self.losses = []      def on_log(self, args, state, control, logs=None, **kwargs):         if...

[View in documentation](test_trainer.py_docs.md)

### `args_dict`

Occurrences: 3

Context: ..._dir=tmp_dir, dtype=torch_dtype)                  args_dict = args.to_dict()                 self.assertIn("d...

[View in documentation](test_trainer.py_docs.md)

### `args_kwargs`

Occurrences: 6

Context: ...Modeling(tokenizer=tokenizer, mlm=False)          args_kwargs = {             "report_to": "none",             ...

[View in documentation](test_trainer.py_docs.md)

### `array_equal`

Occurrences: 8

Context: ...], 1.5 * x + 2.5))             self.assertTrue(np.array_equal(labels[0], trainer.eval_dataset.ys[0]))          ...

[View in documentation](test_trainer.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...del.to(trainer.args.device)         torch.testing.assert_close(best_model.a, trainer.model.a)         torch.test...

[View in documentation](test_trainer.py_docs.md)

### `assert_flos_extraction`

Occurrences: 3

Context: ...ng_rate=0.1, output_dir=tmp_dir)              def assert_flos_extraction(trainer, wrapped_model_to_check):                ...

[View in documentation](test_trainer.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...ls = torch.tensor([0, 1])          # 1. Test with attention_mask         tokenized_dataset_with_mask = tokenizer(s...

[View in documentation](test_trainer.py_docs.md)

### `auto_find_batch_size`

Occurrences: 3

Context: ...               --report_to none                 --auto_find_batch_size 0                 """.split()             with se...

[View in documentation](test_trainer.py_docs.md)

### `backend_device_count`

Occurrences: 10

Context: ...evel,     TemporaryHubRepo,     TestCasePlus,     backend_device_count,     backend_empty_cache,     backend_max_memory_...

[View in documentation](test_trainer.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...,     TestCasePlus,     backend_device_count,     backend_empty_cache,     backend_max_memory_allocated,     backend_me...

[View in documentation](test_trainer.py_docs.md)

### `backend_max_memory_allocated`

Occurrences: 2

Context: ...ackend_device_count,     backend_empty_cache,     backend_max_memory_allocated,     backend_memory_allocated,     backend_reset_...

[View in documentation](test_trainer.py_docs.md)

### `backend_memory_allocated`

Occurrences: 3

Context: ...mpty_cache,     backend_max_memory_allocated,     backend_memory_allocated,     backend_reset_max_memory_allocated,     eval...

[View in documentation](test_trainer.py_docs.md)

### `backend_reset_max_memory_allocated`

Occurrences: 2

Context: ...mory_allocated,     backend_memory_allocated,     backend_reset_max_memory_allocated,     evaluate_side_effect_factory,     execute_su...

[View in documentation](test_trainer.py_docs.md)

### `bad_epochs`

Occurrences: 5

Context: ...     best_loss = logs[0]["eval_loss"]             bad_epochs = 0             for i, log in enumerate(logs[:-1]...

[View in documentation](test_trainer.py_docs.md)

### `base_loss_callback`

Occurrences: 9

Context: ...rCausalLM.from_pretrained(model_name)             base_loss_callback = StoreLossCallback()             trainer = Train...

[View in documentation](test_trainer.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ...     config_class = RegressionModelConfig         base_model_prefix = "regression"          def __init__(self, config...

[View in documentation](test_trainer.py_docs.md)

### `batch_acc`

Occurrences: 4

Context: ...=0.25):         self.thresh = thresh         self.batch_acc = []      def __call__(self, eval_pred, compute_r...

[View in documentation](test_trainer.py_docs.md)

### `batch_eval_metrics`

Occurrences: 7

Context: ..., b=2.5, compute_metrics=AlmostAccuracyBatched(), batch_eval_metrics=True, output_dir=tmp_dir             )           ...

[View in documentation](test_trainer.py_docs.md)

### `batch_first`

Occurrences: 2

Context: ...    self.lstm = nn.LSTM(hidden_size, hidden_size, batch_first=True)             self.fc = nn.Linear(hidden_size...

[View in documentation](test_trainer.py_docs.md)

### `batch_samples`

Occurrences: 3

Context: ...eater(num_batches, 0)                             batch_samples, num_items_in_batch = fn(epoch_iterator, num_batc...

[View in documentation](test_trainer.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ...taset:     def __init__(self, length=64, seed=42, batch_size=8):         self.length = length         np.rando...

[View in documentation](test_trainer.py_docs.md)

### `batch_size_limit`

Occurrences: 5

Context: ...te CUDA OOM error if     the batch size is >= to `batch_size_limit`.     """      def __init__(self, batch_size_limi...

[View in documentation](test_trainer.py_docs.md)

### `best_checkpoint`

Occurrences: 2

Context: ...es) if greater_is_better else min(values)         best_checkpoint = (values.index(best_value) + 1) * freq         c...

[View in documentation](test_trainer.py_docs.md)

### `best_ckpt`

Occurrences: 6

Context: ....best_global_step == steps_per_epoch              best_ckpt = os.path.join(tmpdir, f"{PREFIX_CHECKPOINT_DIR}-...

[View in documentation](test_trainer.py_docs.md)

### `best_global_step`

Occurrences: 7

Context: ...t_metric == 0.59             assert trainer.state.best_global_step == steps_per_epoch              best_ckpt = os.pa...

[View in documentation](test_trainer.py_docs.md)

### `best_loss`

Occurrences: 3

Context: ... logs = trainer.state.log_history[1:]             best_loss = logs[0]["eval_loss"]             bad_epochs = 0...

[View in documentation](test_trainer.py_docs.md)

### `best_metric`

Occurrences: 8

Context: ...tal_limit > 1 and save_steps == 1.         # Both best_metric and best_model_checkpoint should be None.        ...

[View in documentation](test_trainer.py_docs.md)

### `best_model`

Occurrences: 7

Context: ...eckpoint}")         if is_pretrained:             best_model = RegressionPreTrainedModel.from_pretrained(check...

[View in documentation](test_trainer.py_docs.md)

### `best_model_checkpoint`

Occurrences: 15

Context: ...      # even if load_best_model_at_end is False, `best_model_checkpoint` should be set         with tempfile.TemporaryDir...

[View in documentation](test_trainer.py_docs.md)

### `best_run`

Occurrences: 6

Context: ...         "n_trials": 4,             }             best_run = trainer.hyperparameter_search(**sweep_kwargs)  ...

[View in documentation](test_trainer.py_docs.md)

### `best_value`

Occurrences: 3

Context: ...values = [d[metric] for d in log_history]         best_value = max(values) if greater_is_better else min(value...

[View in documentation](test_trainer.py_docs.md)

### `bitsandbytes`

Occurrences: 55

Context: ...   if is_bitsandbytes_available():         import bitsandbytes as bnb          optim_test_params.append(        ...

[View in documentation](test_trainer.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...enizer.pad_token = "<|im_end|>"         tokenizer.bos_token = "<|im_start|>"         tokenizer.add_special_to...

[View in documentation](test_trainer.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...         self.assertNotEqual(trainer.model.config.bos_token_id, tokenizer.bos_token_id)              trainer.tra...

[View in documentation](test_trainer.py_docs.md)

### `broken_loss_callback`

Occurrences: 7

Context: ...rCausalLM.from_pretrained(model_name)             broken_loss_callback = StoreLossCallback()             trainer = Train...

[View in documentation](test_trainer.py_docs.md)

### `bytes2megabytes`

Occurrences: 6

Context: ...turn result   # Converting Bytes to Megabytes def bytes2megabytes(x):     return int(x / 2**20)   # Copied from acc...

[View in documentation](test_trainer.py_docs.md)

### `capture_output`

Occurrences: 1

Context: ...cess.run(             ["git", "log"],             capture_output=True,             check=True,             encodin...

[View in documentation](test_trainer.py_docs.md)

### `check_best_model_has_been_loaded`

Occurrences: 6

Context: ...ile(os.path.join(checkpoint, filename)))      def check_best_model_has_been_loaded(         self, output_dir, freq, total, trainer, ...

[View in documentation](test_trainer.py_docs.md)

### `check_checkpoint_deletion`

Occurrences: 5

Context: ...stance(trainer.state.total_flos, float))      def check_checkpoint_deletion(self, trainer, output_dir, expected):         # M...

[View in documentation](test_trainer.py_docs.md)

### `check_func`

Occurrences: 9

Context: ...      )      def check_mem_metrics(self, trainer, check_func):         metrics = trainer.train().metrics      ...

[View in documentation](test_trainer.py_docs.md)

### `check_mem_metrics`

Occurrences: 3

Context: ...te.json)",             cl.out,         )      def check_mem_metrics(self, trainer, check_func):         metrics = tra...

[View in documentation](test_trainer.py_docs.md)

### `check_optim_and_kwargs`

Occurrences: 16

Context: ...erOptimizerChoiceTest(unittest.TestCase):     def check_optim_and_kwargs(self, training_args: TrainingArguments, expected_...

[View in documentation](test_trainer.py_docs.md)

### `check_saved_checkpoints`

Occurrences: 13

Context: ...trainer   class TrainerIntegrationCommon:     def check_saved_checkpoints(         self, output_dir, freq, total, is_pretra...

[View in documentation](test_trainer.py_docs.md)

### `check_target_module_exists`

Occurrences: 6

Context: ...ls import PREFIX_CHECKPOINT_DIR, HPSearchBackend, check_target_module_exists from transformers.training_args import OptimizerN...

[View in documentation](test_trainer.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 3

Context: ...ME,     WEIGHTS_INDEX_NAME,     WEIGHTS_NAME,     check_torch_load_is_safe,     is_accelerate_available,     is_apex_availab...

[View in documentation](test_trainer.py_docs.md)

### `check_trained_model`

Occurrences: 14

Context: ...self.alternate_trained_model     directly, or via check_trained_model     """      def setUp(self):         super().set...

[View in documentation](test_trainer.py_docs.md)

### `check_trainer_state_are_the_same`

Occurrences: 11

Context: ...alue is NaN                 del log[key]      def check_trainer_state_are_the_same(self, trainer_state, trainer_state1):         # W...

[View in documentation](test_trainer.py_docs.md)

### `checkpoint`

Occurrences: 93

Context: ...for step in range(freq, total, freq):             checkpoint = os.path.join(output_dir, f"checkpoint-{step}") ...

[View in documentation](test_trainer.py_docs.md)

### `checkpoint_dir`

Occurrences: 2

Context: ...self.assertEqual(len(checkpoints), 3)             checkpoint_dir = min(checkpoints, key=lambda x: int(x.replace("c...

[View in documentation](test_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...int was created before the "interruption"         checkpoint_path = os.path.join(output_dir_initial, "checkpoint-2"...

[View in documentation](test_trainer.py_docs.md)

### `checkpoint_trainer`

Occurrences: 2

Context: ... os.path.join(tmpdir, "checkpoint-5")             checkpoint_trainer = get_regression_trainer(                 output_...

[View in documentation](test_trainer.py_docs.md)

### `class`

Occurrences: 49

Context: ..."text"])      return tokenized_dataset["train"]   class StoreLossCallback(TrainerCallback):     """     S...

[View in documentation](test_trainer.py_docs.md)

### `column_names`

Occurrences: 1

Context: ...ze_function, batched=True, remove_columns=dataset.column_names)          data_collator = DataCollatorForLanguage...

[View in documentation](test_trainer.py_docs.md)

### `commit_id`

Occurrences: 1

Context: ...f._token)             self.assertEqual(commits[0].commit_id, push_commit.oid)   @require_torch @require_optun...

[View in documentation](test_trainer.py_docs.md)

### `commit_logs`

Occurrences: 2

Context: ...      def get_commit_history(self, repo):         commit_logs = subprocess.run(             ["git", "log"],    ...

[View in documentation](test_trainer.py_docs.md)

### `compensation_buffer_dtype`

Occurrences: 1

Context: ...        "variance_dtype": torch.float32,         "compensation_buffer_dtype": torch.bfloat16,     }      optim_test_params = ...

[View in documentation](test_trainer.py_docs.md)

### `compute_loss`

Occurrences: 3

Context: ...CausalLM.from_pretrained(model_name)          def compute_loss(logits, labels, vocab_size, num_items_in_batch, d...

[View in documentation](test_trainer.py_docs.md)

### `compute_loss_func`

Occurrences: 4

Context: ...  callbacks=[base_loss_callback],                 compute_loss_func=loss_fn,                 data_collator=data_colla...

[View in documentation](test_trainer.py_docs.md)

### `compute_metrics`

Occurrences: 29

Context: ...l(a=a, b=b, double_output=double_output)          compute_metrics = kwargs.pop("compute_metrics", None)         dat...

[View in documentation](test_trainer.py_docs.md)

### `compute_objective`

Occurrences: 3

Context: ...alShortNamer.shortname(trial.params)          def compute_objective(metrics: dict[str, float]) -> list[float]:       ...

[View in documentation](test_trainer.py_docs.md)

### `compute_result`

Occurrences: 2

Context: ...batch_acc = []      def __call__(self, eval_pred, compute_result):         predictions, labels = eval_pred        ...

[View in documentation](test_trainer.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...gressionPreTrainedModel(PreTrainedModel):         config_class = RegressionModelConfig         base_model_prefix...

[View in documentation](test_trainer.py_docs.md)

### `convert_to_sharded_checkpoint`

Occurrences: 3

Context: ...             self.assertEqual(log, log1)      def convert_to_sharded_checkpoint(self, folder, save_safe=True, load_safe=True):   ...

[View in documentation](test_trainer.py_docs.md)

### `cosine_warmup_with_min_lr`

Occurrences: 1

Context: ...   "./regression",             lr_scheduler_type="cosine_warmup_with_min_lr",             lr_scheduler_kwargs=extra_kwargs,  ...

[View in documentation](test_trainer.py_docs.md)

### `cosine_with_min_lr`

Occurrences: 1

Context: ...      tmp_dir,                 lr_scheduler_type="cosine_with_min_lr",                 lr_scheduler_kwargs=extra_kwarg...

[View in documentation](test_trainer.py_docs.md)

### `create_branch`

Occurrences: 2

Context: ...ort pytest from huggingface_hub import ModelCard, create_branch, list_repo_commits, list_repo_files from paramete...

[View in documentation](test_trainer.py_docs.md)

### `create_dummy_dataset`

Occurrences: 2

Context: ... self.labels[idx],                 }          def create_dummy_dataset():             """Creates a dummy dataset for thi...

[View in documentation](test_trainer.py_docs.md)

### `create_dummy_dataset_for_text_generation`

Occurrences: 1

Context: ...iew(-1))             return loss, logits      def create_dummy_dataset_for_text_generation(vocab_size, seq_length, num_samples):         imp...

[View in documentation](test_trainer.py_docs.md)

### `create_optimizer`

Occurrences: 3

Context: ... trainer.get_learning_rates()             trainer.create_optimizer()             self.assertEqual(trainer.get_learni...

[View in documentation](test_trainer.py_docs.md)

### `create_optimizer_and_scheduler`

Occurrences: 8

Context: ... train_dataset=train_dataset)             trainer.create_optimizer_and_scheduler(num_training_steps=num_steps)              # Chec...

[View in documentation](test_trainer.py_docs.md)

### `cross_entropy`

Occurrences: 4

Context: ..._num_items_in_batch:         loss = nn.functional.cross_entropy(shift_logits, shift_labels, ignore_index=-100, re...

[View in documentation](test_trainer.py_docs.md)

### `current_sample`

Occurrences: 4

Context: ...a, b, length, seed, label_names)             self.current_sample = 0          def __iter__(self):             whil...

[View in documentation](test_trainer.py_docs.md)

### `custom_loss_func`

Occurrences: 2

Context: ...puts["labels"].ne(-100).sum().item()          def custom_loss_func(outputs, labels, num_items_in_batch=None):       ...

[View in documentation](test_trainer.py_docs.md)

### `data_args`

Occurrences: 2

Context: ...eClassification.from_pretrained(MODEL_ID)         data_args = GlueDataTrainingArguments(             task_nam...

[View in documentation](test_trainer.py_docs.md)

### `data_collator`

Occurrences: 33

Context: ...ics = kwargs.pop("compute_metrics", None)         data_collator = kwargs.pop("data_collator", None)         optim...

[View in documentation](test_trainer.py_docs.md)

### `data_dir`

Occurrences: 1

Context: ...aTrainingArguments(             task_name="mrpc", data_dir=f"{get_tests_dir()}/fixtures/tests_samples/MRPC",...

[View in documentation](test_trainer.py_docs.md)

### `data_files`

Occurrences: 1

Context: ...len):     dataset = datasets.load_dataset("text", data_files=file_path)      # Filter out empty lines     data...

[View in documentation](test_trainer.py_docs.md)

### `dataclasses`

Occurrences: 25

Context: ...ions and # limitations under the License.  import dataclasses import gc import json import math import os impor...

[View in documentation](test_trainer.py_docs.md)

### `dataloader_drop_last`

Occurrences: 1

Context: ...       per_device_eval_batch_size=32,             dataloader_drop_last=True,             output_dir=tmp_dir,         )  ...

[View in documentation](test_trainer.py_docs.md)

### `dataloader_num_workers`

Occurrences: 1

Context: ...  dataloader_persistent_workers=True,             dataloader_num_workers=2,         )          # Single evaluation dataset...

[View in documentation](test_trainer.py_docs.md)

### `dataloader_persistent_workers`

Occurrences: 2

Context: ...self.get_auto_remove_tmp_dir(), report_to="none", dataloader_persistent_workers=False)          # Single evaluation dataset      ...

[View in documentation](test_trainer.py_docs.md)

### `dataloader_with_dataset`

Occurrences: 6

Context: ...ataloader = trainer.get_eval_dataloader()         dataloader_with_dataset = trainer.get_eval_dataloader(eval_dataset)      ...

[View in documentation](test_trainer.py_docs.md)

### `dataset_config`

Occurrences: 5

Context: ...ma-15M"         dataset_name = "wikitext"         dataset_config = "wikitext-2-raw-v1"         dataset = datasets....

[View in documentation](test_trainer.py_docs.md)

### `dataset_name`

Occurrences: 5

Context: ...    model_name = "nickypro/tinyllama-15M"         dataset_name = "wikitext"         dataset_config = "wikitext-2...

[View in documentation](test_trainer.py_docs.md)

### `dataset_no_mask`

Occurrences: 3

Context: ...th_mask.items() if k != "attention_mask"}         dataset_no_mask = datasets.Dataset.from_dict(tokenized_dataset_no...

[View in documentation](test_trainer.py_docs.md)

### `dataset_with_mask`

Occurrences: 4

Context: ...ized_dataset_with_mask["labels"] = labels         dataset_with_mask = datasets.Dataset.from_dict(tokenized_dataset_wi...

[View in documentation](test_trainer.py_docs.md)

### `datasets`

Occurrences: 13

Context: ...torConfig  if is_datasets_available():     import datasets  # for version specific tests in TrainerIntegrati...

[View in documentation](test_trainer.py_docs.md)

### `ddp_timeout`

Occurrences: 1

Context: ...    "--predict_with_generate",                 "--ddp_timeout",                 "60",                 "--report...

[View in documentation](test_trainer.py_docs.md)

### `decouple_lr`

Occurrences: 1

Context: ...    optim="stable_adamw",             optim_args="decouple_lr=True,max_lr=1e-3,kahan_sum=True",             opt...

[View in documentation](test_trainer.py_docs.md)

### `decreasing_lrs`

Occurrences: 9

Context: ...    if i < num_warmup_steps - 1         ]         decreasing_lrs = [             logs[i]["learning_rate"] > logs[i...

[View in documentation](test_trainer.py_docs.md)

### `default_adam_kwargs`

Occurrences: 16

Context: ...tim_test_params = [] if is_torch_available():     default_adam_kwargs = {         "betas": (TrainingArguments.adam_beta...

[View in documentation](test_trainer.py_docs.md)

### `default_ademamix_kwargs`

Occurrences: 9

Context: ..."lr": TrainingArguments.learning_rate,     }      default_ademamix_kwargs = {         "betas": (TrainingArguments.adam_beta...

[View in documentation](test_trainer.py_docs.md)

### `default_anyprecision_kwargs`

Occurrences: 3

Context: ..."lr": TrainingArguments.learning_rate,     }      default_anyprecision_kwargs = {         "use_kahan_summation": False,        ...

[View in documentation](test_trainer.py_docs.md)

### `default_data_collator`

Occurrences: 3

Context: ...,     TrainerCallback,     TrainingArguments,     default_data_collator,     get_polynomial_decay_schedule_with_warmup,  ...

[View in documentation](test_trainer.py_docs.md)

### `default_dataloader`

Occurrences: 6

Context: ...rainer.accelerator.prepare = lambda x: x          default_dataloader = trainer.get_eval_dataloader()         dataloade...

[View in documentation](test_trainer.py_docs.md)

### `default_lion_kwargs`

Occurrences: 8

Context: ..."lr": TrainingArguments.learning_rate,     }      default_lion_kwargs = {         "betas": (TrainingArguments.adam_beta...

[View in documentation](test_trainer.py_docs.md)

### `default_trained_model`

Occurrences: 5

Context: ...tap into the auto-pre-run 2 trainings:     - self.default_trained_model     - self.alternate_trained_model     directly, ...

[View in documentation](test_trainer.py_docs.md)

### `device_map`

Occurrences: 4

Context: ... a model with some parts offloaded to CPU         device_map = {"a": "cpu"}         if torch.cuda.is_available...

[View in documentation](test_trainer.py_docs.md)

### `diff_broken`

Occurrences: 6

Context: ...rad_accum_loss_callback.losses)         ]         diff_broken = [abs(base - grad) for base, grad in zip(base_lo...

[View in documentation](test_trainer.py_docs.md)

### `diff_truth`

Occurrences: 6

Context: ...een the base loss and the grad_accum loss         diff_truth = [             abs(base - grad) for base, grad i...

[View in documentation](test_trainer.py_docs.md)

### `disable_num_items_in_batch`

Occurrences: 6

Context: ...s(logits, labels, vocab_size, num_items_in_batch, disable_num_items_in_batch=False):     # Upcast to float if we need to compu...

[View in documentation](test_trainer.py_docs.md)

### `disable_tqdm`

Occurrences: 7

Context: ...,             "learning_rate": 3e-4,             "disable_tqdm": True,         }          with tempfile.Temporar...

[View in documentation](test_trainer.py_docs.md)

### `dispatch_batches`

Occurrences: 9

Context: ...             self.assertEqual(trainer.accelerator.dispatch_batches, None)             self.assertEqual(trainer.accel...

[View in documentation](test_trainer.py_docs.md)

### `do_eval`

Occurrences: 1

Context: ...mrpc                 --do_train                 --do_eval                 --max_seq_len 128                ...

[View in documentation](test_trainer.py_docs.md)

### `do_predict`

Occurrences: 1

Context: ...t_lang",                 "ro",                 "--do_predict",                 "--max_predict_samples",       ...

[View in documentation](test_trainer.py_docs.md)

### `do_train`

Occurrences: 4

Context: ...               --task_name mrpc                 --do_train                 --do_eval                 --max_s...

[View in documentation](test_trainer.py_docs.md)

### `does`

Occurrences: 16

Context: ...           # the LR is computed after metrics and does not exist for the first epoch                 if ...

[View in documentation](test_trainer.py_docs.md)

### `double_output`

Occurrences: 30

Context: ...eTrainedConfig):     def __init__(self, a=0, b=0, double_output=False, random_torch=True, **kwargs):         supe...

[View in documentation](test_trainer.py_docs.md)

### `drop_last`

Occurrences: 1

Context: ...().total_batch_size, 16 * n_gpu)          # Check drop_last works         trainer = get_regression_trainer(  ...

[View in documentation](test_trainer.py_docs.md)

### `dummy_attention_mask`

Occurrences: 2

Context: ... = torch.rand(num_samples, input_dim)             dummy_attention_mask = torch.ones(num_samples, input_dim)             ...

[View in documentation](test_trainer.py_docs.md)

### `dummy_dataset`

Occurrences: 3

Context: ... = DummyModel(input_dim=10, num_labels=2)         dummy_dataset = create_dummy_dataset()          # 2. First trai...

[View in documentation](test_trainer.py_docs.md)

### `dummy_input`

Occurrences: 6

Context: ...trainer._activate_neftune(trainer.model)          dummy_input = torch.LongTensor([[1, 0, 1]]).to(torch_device) ...

[View in documentation](test_trainer.py_docs.md)

### `dummy_input_ids`

Occurrences: 2

Context: ...mples = 13             input_dim = 10             dummy_input_ids = torch.rand(num_samples, input_dim)             ...

[View in documentation](test_trainer.py_docs.md)

### `dummy_labels`

Occurrences: 2

Context: ... = torch.ones(num_samples, input_dim)             dummy_labels = torch.randint(0, 2, (num_samples,))            ...

[View in documentation](test_trainer.py_docs.md)

### `eos_token`

Occurrences: 6

Context: ...ty/gpt2")         tokenizer.pad_token = tokenizer.eos_token          def _tokenize_function(examples):       ...

[View in documentation](test_trainer.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...         self.assertNotEqual(trainer.model.config.eos_token_id, tokenizer.eos_token_id)             self.assertN...

[View in documentation](test_trainer.py_docs.md)

### `epoch_iterator`

Occurrences: 2

Context: ...mples(fn):                         def wrapped_fn(epoch_iterator, num_batches, device):                           ...

[View in documentation](test_trainer.py_docs.md)

### `eval_accumulation_steps`

Occurrences: 1

Context: ...ir:             args = TrainingArguments(tmp_dir, eval_accumulation_steps=2, report_to="none")             trainer = Traine...

[View in documentation](test_trainer.py_docs.md)

### `eval_accuracy`

Occurrences: 29

Context: ...acy"]             self.assertAlmostEqual(results["eval_accuracy"], expected_acc)              # With a number of ...

[View in documentation](test_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 133

Context: ...taloaders)          def get_eval_dataloader(self, eval_dataset):             dataloaders = [super().get_eval_dat...

[View in documentation](test_trainer.py_docs.md)

### `eval_len`

Occurrences: 18

Context: ...ouble_output=False,         train_len=64,         eval_len=64,         pretrained=True,         keep_report_...

[View in documentation](test_trainer.py_docs.md)

### `eval_loss`

Occurrences: 25

Context: ...y="epoch",                 metric_for_best_model="eval_loss",                 report_to="none",             )...

[View in documentation](test_trainer.py_docs.md)

### `eval_mem_cpu_alloc_delta`

Occurrences: 1

Context: ... metrics = trainer.evaluate()         check_func("eval_mem_cpu_alloc_delta", metrics)         if backend_device_count(torch_...

[View in documentation](test_trainer.py_docs.md)

### `eval_mem_gpu_alloc_delta`

Occurrences: 5

Context: ..._count(torch_device) > 0:             check_func("eval_mem_gpu_alloc_delta", metrics)          metrics = trainer.predict(Reg...

[View in documentation](test_trainer.py_docs.md)

### `eval_pred`

Occurrences: 4

Context: ...     self.thresh = thresh      def __call__(self, eval_pred):         predictions, labels = eval_pred        ...

[View in documentation](test_trainer.py_docs.md)

### `eval_steps`

Occurrences: 11

Context: ...5,             eval_strategy="steps",             eval_steps=5,             max_steps=9,         )         tra...

[View in documentation](test_trainer.py_docs.md)

### `eval_strategy`

Occurrences: 30

Context: ...guments(                 tmp_dir,                 eval_strategy="epoch",                 metric_for_best_model="e...

[View in documentation](test_trainer.py_docs.md)

### `eval_use_gather_object`

Occurrences: 1

Context: ...gs = TrainingArguments(tmp_dir, report_to="none", eval_use_gather_object=True)             trainer = Trainer(model, args, ...

[View in documentation](test_trainer.py_docs.md)

### `evaluate_side_effect_factory`

Occurrences: 5

Context: ...ated,     backend_reset_max_memory_allocated,     evaluate_side_effect_factory,     execute_subprocess_async,     get_steps_per_...

[View in documentation](test_trainer.py_docs.md)

### `even_batches`

Occurrences: 9

Context: ...             self.assertEqual(trainer.accelerator.even_batches, True)             self.assertEqual(trainer.accel...

[View in documentation](test_trainer.py_docs.md)

### `exact_patterns`

Occurrences: 2

Context: ...               self.assertTrue(is_regex)          exact_patterns = ["q_proj", "up_proj"]          module_names = [...

[View in documentation](test_trainer.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ..._allocated,     evaluate_side_effect_factory,     execute_subprocess_async,     get_steps_per_epoch,     get_tests_dir,     ...

[View in documentation](test_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...join(output_dir, f"{PREFIX_CHECKPOINT_DIR}-{n}"), exist_ok=True)         trainer._rotate_checkpoints(output_...

[View in documentation](test_trainer.py_docs.md)

### `expected_acc`

Occurrences: 20

Context: ...(results["eval_loss"], expected_loss)             expected_acc = AlmostAccuracy()((pred, y))["accuracy"]        ...

[View in documentation](test_trainer.py_docs.md)

### `expected_cls`

Occurrences: 4

Context: ...nd_kwargs(self, training_args: TrainingArguments, expected_cls, expected_kwargs):         actual_cls, optim_kwar...

[View in documentation](test_trainer.py_docs.md)

### `expected_kwargs`

Occurrences: 4

Context: ..., training_args: TrainingArguments, expected_cls, expected_kwargs):         actual_cls, optim_kwargs = Trainer.get_...

[View in documentation](test_trainer.py_docs.md)

### `expected_loss`

Occurrences: 16

Context: ...s[0]             pred = 1.5 * x + 2.5             expected_loss = ((pred - y) ** 2).mean()             self.asser...

[View in documentation](test_trainer.py_docs.md)

### `expected_value`

Occurrences: 10

Context: ..._values = [False, True, False, True]          for expected_value, module_name in zip(expected_values, module_names...

[View in documentation](test_trainer.py_docs.md)

### `expected_values`

Occurrences: 10

Context: ...l.transformer.h.0.mlp.up_proj",         ]         expected_values = [False, True, False, True]          for expecte...

[View in documentation](test_trainer.py_docs.md)

### `external_deps`

Occurrences: 1

Context: ...88cb4ae981aacbe/src/accelerate/test_utils/scripts/external_deps/test_peak_memory_usage.py#L40C1-L73C68 class Torc...

[View in documentation](test_trainer.py_docs.md)

### `extra_kwargs`

Occurrences: 7

Context: ...      num_steps, num_warmup_steps = 10, 2         extra_kwargs = {"power": 5.0, "lr_end": 1e-5}  # Non-default a...

[View in documentation](test_trainer.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ... MODEL_ID = "facebook/wav2vec2-base-960h"         feature_extractor = AutoFeatureExtractor.from_pretrained(MODEL_ID) ...

[View in documentation](test_trainer.py_docs.md)

### `file_list`

Occurrences: 4

Context: ...f not safe_weights else SAFE_WEIGHTS_NAME         file_list = [weights_file, "training_args.bin", "optimizer....

[View in documentation](test_trainer.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...ir()}/fixtures/sample_text.txt"   def get_dataset(file_path, tokenizer, max_len):     dataset = datasets.load...

[View in documentation](test_trainer.py_docs.md)

### `final_checkpoint_path`

Occurrences: 3

Context: ...t a checkpoint for the final step exists.         final_checkpoint_path = os.path.join(output_dir_resumed, "checkpoint-3"...

[View in documentation](test_trainer.py_docs.md)

### `final_model_path`

Occurrences: 2

Context: ...` by default if safetensors is available.         final_model_path = os.path.join(final_checkpoint_path, SAFE_WEIGHT...

[View in documentation](test_trainer.py_docs.md)

### `final_model_weights`

Occurrences: 2

Context: ... model_state = trainer.model.state_dict()         final_model_weights = safetensors.torch.load_file(os.path.join(tmp_di...

[View in documentation](test_trainer.py_docs.md)

### `first_dataloader`

Occurrences: 8

Context: ...rainer.accelerator.prepare = lambda x: x          first_dataloader = trainer.get_eval_dataloader("first")         fi...

[View in documentation](test_trainer.py_docs.md)

### `first_dataloader_repeated`

Occurrences: 6

Context: ...er = trainer.get_eval_dataloader("first")         first_dataloader_repeated = trainer.get_eval_dataloader("first")         se...

[View in documentation](test_trainer.py_docs.md)

### `first_dataset`

Occurrences: 6

Context: ...)          # Multiple evaluation datasets         first_dataset = RegressionDataset()         second_dataset = Re...

[View in documentation](test_trainer.py_docs.md)

### `forward`

Occurrences: 11

Context: ...utput             self.config = None          def forward(self, input_x, labels=None, **kwargs):           ...

[View in documentation](test_trainer.py_docs.md)

### `found_log`

Occurrences: 3

Context: ...output_dir_name}", token=self._token)             found_log = False             for f in files:              ...

[View in documentation](test_trainer.py_docs.md)

### `from_dict`

Occurrences: 5

Context: ...tasets.Dataset         dataset = datasets.Dataset.from_dict({"input_ids": input_ids, "labels": input_ids})   ...

[View in documentation](test_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 42

Context: ...pt-prompts")         model = AutoModelForCausalLM.from_pretrained("openai-community/gpt2")         tokenizer = Auto...

[View in documentation](test_trainer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...s import sys import tempfile import unittest from functools import partial from itertools import product from...

[View in documentation](test_trainer.py_docs.md)

### `fused_linear_cross_entropy`

Occurrences: 1

Context: ...onfig={"rms_norm": False, "cross_entropy": True, "fused_linear_cross_entropy": False},             )             trainer = Tra...

[View in documentation](test_trainer.py_docs.md)

### `galore_adafactor`

Occurrences: 3

Context: ...          logging_steps=5,                 optim="galore_adafactor",                 optim_target_modules=[r".*attn....

[View in documentation](test_trainer.py_docs.md)

### `galore_adamw`

Occurrences: 4

Context: ...,             logging_steps=5,             optim="galore_adamw",             optim_target_modules=[r".*attn.*", ...

[View in documentation](test_trainer.py_docs.md)

### `galore_adamw_layerwise`

Occurrences: 2

Context: ...,             logging_steps=5,             optim="galore_adamw_layerwise",             optim_target_modules=[r".*attn.*", ...

[View in documentation](test_trainer.py_docs.md)

### `galore_peak_memory`

Occurrences: 9

Context: ...is works             _ = trainer.train()          galore_peak_memory = tracemalloc.peaked + bytes2megabytes(tracemallo...

[View in documentation](test_trainer.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 63

Context: ...DictModel()         args = TrainingArguments(self.get_auto_remove_tmp_dir(), report_to="none")         trainer = Trainer(mo...

[View in documentation](test_trainer.py_docs.md)

### `get_batch_samples`

Occurrences: 2

Context: ...   return wrapped_fn                      trainer.get_batch_samples = wrap_get_batch_samples(trainer.get_batch_sample...

[View in documentation](test_trainer.py_docs.md)

### `get_commit_history`

Occurrences: 1

Context: ...(model.b.item(), trainer.model.b.item())      def get_commit_history(self, repo):         commit_logs = subprocess.run...

[View in documentation](test_trainer.py_docs.md)

### `get_dataset`

Occurrences: 5

Context: ...{get_tests_dir()}/fixtures/sample_text.txt"   def get_dataset(file_path, tokenizer, max_len):     dataset = dat...

[View in documentation](test_trainer.py_docs.md)

### `get_eval_dataloader`

Occurrences: 23

Context: ...     return MultiLoader(dataloaders)          def get_eval_dataloader(self, eval_dataset):             dataloaders = [s...

[View in documentation](test_trainer.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...]).to(torch_device)          emb1 = trainer.model.get_input_embeddings()(dummy_input)         emb2 = trainer.model.get_i...

[View in documentation](test_trainer.py_docs.md)

### `get_language_model_trainer`

Occurrences: 3

Context: ...ss_kwargs = False         return trainer      def get_language_model_trainer(**kwargs):         dataset = datasets.load_datase...

[View in documentation](test_trainer.py_docs.md)

### `get_last_lr`

Occurrences: 1

Context: ...            self.assertEqual(trainer.lr_scheduler.get_last_lr()[0], 1e-5)      def test_cosine_with_min_lr_sche...

[View in documentation](test_trainer.py_docs.md)

### `get_learning_rates`

Occurrences: 5

Context: ...ed lr in trainer         self.assertEqual(trainer.get_learning_rates(), [learning_rate, learning_rate])      @require_...

[View in documentation](test_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...and is tested elsewhere)         logger = logging.get_logger()         log_info_string = "Running training"   ...

[View in documentation](test_trainer.py_docs.md)

### `get_num_trainable_parameters`

Occurrences: 2

Context: ..._to="none"))             self.assertEqual(trainer.get_num_trainable_parameters(), layer_1 + layer_2)             # Freeze the la...

[View in documentation](test_trainer.py_docs.md)

### `get_optimizer_cls_and_kwargs`

Occurrences: 15

Context: ...args):         actual_cls, optim_kwargs = Trainer.get_optimizer_cls_and_kwargs(training_args)         self.assertEqual(expected_...

[View in documentation](test_trainer.py_docs.md)

### `get_optimizer_group`

Occurrences: 3

Context: ...assertRaises(ValueError):                 trainer.get_optimizer_group()             trainer.create_optimizer()         ...

[View in documentation](test_trainer.py_docs.md)

### `get_peft_model`

Occurrences: 4

Context: ...mpile(self):         from peft import LoraConfig, get_peft_model          # Simply tests if initializing a Trainer...

[View in documentation](test_trainer.py_docs.md)

### `get_polynomial_decay_schedule_with_warmup`

Occurrences: 2

Context: ...TrainingArguments,     default_data_collator,     get_polynomial_decay_schedule_with_warmup,     is_datasets_available,     is_torch_availabl...

[View in documentation](test_trainer.py_docs.md)

### `get_regression_trainer`

Occurrences: 112

Context: ...      return self.ln2(x + h + self.bias)      def get_regression_trainer(         a=0,         b=0,         double_output=...

[View in documentation](test_trainer.py_docs.md)

### `get_steps_per_epoch`

Occurrences: 3

Context: ...effect_factory,     execute_subprocess_async,     get_steps_per_epoch,     get_tests_dir,     is_staging_test,     requ...

[View in documentation](test_trainer.py_docs.md)

### `get_tests_dir`

Occurrences: 3

Context: ...te_subprocess_async,     get_steps_per_epoch,     get_tests_dir,     is_staging_test,     require_accelerate,    ...

[View in documentation](test_trainer.py_docs.md)

### `get_train_dataloader`

Occurrences: 9

Context: ...ass CustomDataloaderTrainer(Trainer):         def get_train_dataloader(self):             dataloaders = [super().get_tra...

[View in documentation](test_trainer.py_docs.md)

### `get_verbosity`

Occurrences: 1

Context: ...st depending on is_info         is_info = logging.get_verbosity() <= 20          with tempfile.TemporaryDirectory...

[View in documentation](test_trainer.py_docs.md)

### `gets`

Occurrences: 6

Context: ...er.model)          # Checks that a different seed gets different (reproducible) results.         with te...

[View in documentation](test_trainer.py_docs.md)

### `given`

Occurrences: 7

Context: ... trainer.state.log_history[1:-1]          # reach given learning rate peak and end with 0 lr         self...

[View in documentation](test_trainer.py_docs.md)

### `glob_checkpoints`

Occurrences: 2

Context: ...rotate_checkpoints(output_dir=output_dir)         glob_checkpoints = [str(x) for x in Path(output_dir).glob(f"{PREFI...

[View in documentation](test_trainer.py_docs.md)

### `global_step`

Occurrences: 14

Context: ...ner.train()         self.assertEqual(train_output.global_step, self.n_epochs * 64 / self.batch_size)          #...

[View in documentation](test_trainer.py_docs.md)

### `grad_acc_kwargs`

Occurrences: 2

Context: ... accelerator is initialized respectively          grad_acc_kwargs = {             "num_steps": 10,             "adj...

[View in documentation](test_trainer.py_docs.md)

### `grad_accum`

Occurrences: 3

Context: ...late the difference between the base loss and the grad_accum loss         diff_truth = [             abs(base ...

[View in documentation](test_trainer.py_docs.md)

### `grad_accum_loss_callback`

Occurrences: 6

Context: ...rCausalLM.from_pretrained(model_name)             grad_accum_loss_callback = StoreLossCallback()             trainer = Train...

[View in documentation](test_trainer.py_docs.md)

### `grad_norm`

Occurrences: 1

Context: ...t huge values             self.assertEqual(log_0["grad_norm"] < 100, True)      @require_torch_bf16     @requ...

[View in documentation](test_trainer.py_docs.md)

### `gradient_accumulation_kwargs`

Occurrences: 6

Context: ...ue,             }             accelerator_config["gradient_accumulation_kwargs"] = {"sync_each_batch": True}              # Leav...

[View in documentation](test_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 22

Context: ...r,                 **args_kwargs,                 gradient_accumulation_steps=2,                 per_device_train_batch_size=4,...

[View in documentation](test_trainer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 7

Context: ...nn.Linear(config.hidden_size, 1)             self.gradient_checkpointing = False             self.double_output = config.d...

[View in documentation](test_trainer.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 1

Context: ...     gradient_checkpointing=True,                 gradient_checkpointing_kwargs={"use_reentrant": False},                 output_...

[View in documentation](test_trainer.py_docs.md)

### `gradient_state`

Occurrences: 3

Context: ...        # gradient accumulation kwargs configures gradient_state             self.assertNotIn("sync_each_batch", t...

[View in documentation](test_trainer.py_docs.md)

### `greater_is_better`

Occurrences: 15

Context: ...  self, output_dir, freq, total, trainer, metric, greater_is_better=False, is_pretrained=True, safe_weights=True     ...

[View in documentation](test_trainer.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...            device_map["b"] = "cpu"         model.hf_device_map = device_map          with tempfile.TemporaryDire...

[View in documentation](test_trainer.py_docs.md)

### `hidden_size`

Occurrences: 49

Context: ...    self.random_torch = random_torch         self.hidden_size = 1   if is_torch_available():      class SampleI...

[View in documentation](test_trainer.py_docs.md)

### `hp_keys`

Occurrences: 2

Context: ...assertIsNotNone(best_run.run_summary)             hp_keys = set(best_run.hyperparameters.keys())           ...

[View in documentation](test_trainer.py_docs.md)

### `hp_name`

Occurrences: 9

Context: ...rainedModel(config).to(torch_device)          def hp_name(trial):             return MyTrialShortNamer.shor...

[View in documentation](test_trainer.py_docs.md)

### `hp_naming`

Occurrences: 1

Context: ...s_torchdistx_available, ) from transformers.utils.hp_naming import TrialShortNamer   if torch_device == "hpu"...

[View in documentation](test_trainer.py_docs.md)

### `hp_space`

Occurrences: 15

Context: ...         DEFAULTS = {"a": 0, "b": 0}          def hp_space(trial):             return {}          def model_...

[View in documentation](test_trainer.py_docs.md)

### `hub_always_push`

Occurrences: 2

Context: ... faster than the uploads.                         hub_always_push=True,                         save_strategy="epoc...

[View in documentation](test_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 3

Context: ...            push_to_hub=True,                     hub_model_id=f"valid_org/{output_dir_name}",                  ...

[View in documentation](test_trainer.py_docs.md)

### `hub_token`

Occurrences: 7

Context: ...            push_to_hub=True,                     hub_token=self._token,                 )                 ur...

[View in documentation](test_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ock, patch  import numpy as np import pytest from huggingface_hub import ModelCard, create_branch, list_repo_commit...

[View in documentation](test_trainer.py_docs.md)

### `hyperparameter_search`

Occurrences: 7

Context: ...e,     logging,     set_seed, ) from transformers.hyperparameter_search import ALL_HYPERPARAMETER_SEARCH_BACKENDS from tr...

[View in documentation](test_trainer.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...ctional.cross_entropy(shift_logits, shift_labels, ignore_index=-100, reduction="mean")     else:         loss = ...

[View in documentation](test_trainer.py_docs.md)

### `im_end`

Occurrences: 3

Context: ...th the tokenizer         tokenizer.eos_token = "<|im_end|>"         tokenizer.pad_token = "<|im_end|>"    ...

[View in documentation](test_trainer.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...n = "<|im_end|>"         tokenizer.bos_token = "<|im_start|>"         tokenizer.add_special_tokens({"additio...

[View in documentation](test_trainer.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...MODEL_ID = "openai/clip-vit-base-patch32"         image_processor = AutoImageProcessor.from_pretrained(MODEL_ID)   ...

[View in documentation](test_trainer.py_docs.md)

### `image_processor_dict`

Occurrences: 3

Context: ...rocessor.to_dict(), processor.to_dict())          image_processor_dict = image_processor.to_dict()         reloaded_imag...

[View in documentation](test_trainer.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...(nn.Linear(128, 64), nn.Linear(64, 32))         # in_features * out_features + bias         layer_1 = 128 * 64 ...

[View in documentation](test_trainer.py_docs.md)

### `include_num_input_tokens_seen`

Occurrences: 3

Context: ...              output_dir=tmp_dir,                 include_num_input_tokens_seen="non_padding",                 per_device_train_b...

[View in documentation](test_trainer.py_docs.md)

### `increasing_lrs`

Occurrences: 9

Context: ... increasing and decreasing pattern of lrs         increasing_lrs = [             logs[i]["learning_rate"] < logs[i...

[View in documentation](test_trainer.py_docs.md)

### `index_file`

Occurrences: 3

Context: ...  saver = safetensors.torch.save_file             index_file = os.path.join(folder, SAFE_WEIGHTS_INDEX_NAME)  ...

[View in documentation](test_trainer.py_docs.md)

### `init_mem_cpu_alloc_delta`

Occurrences: 1

Context: ...ics = trainer.train().metrics         check_func("init_mem_cpu_alloc_delta", metrics)         check_func("train_mem_cpu_allo...

[View in documentation](test_trainer.py_docs.md)

### `init_mem_gpu_alloc_delta`

Occurrences: 5

Context: ..._count(torch_device) > 0:             check_func("init_mem_gpu_alloc_delta", metrics)             check_func("train_mem_gpu_...

[View in documentation](test_trainer.py_docs.md)

### `initial_safe`

Occurrences: 3

Context: ...he training dataloader is shuffled).          for initial_safe in [False, True]:             for loaded_safe in ...

[View in documentation](test_trainer.py_docs.md)

### `input_dim`

Occurrences: 6

Context: ...yModel(nn.Module):             def __init__(self, input_dim=10, num_labels=2):                 super().__init...

[View in documentation](test_trainer.py_docs.md)

### `input_ids`

Occurrences: 34

Context: ...length=max_len)         # Add labels as a copy of input_ids         tokenized["labels"] = tokenized["input_id...

[View in documentation](test_trainer.py_docs.md)

### `input_x`

Occurrences: 14

Context: ...n zip(self.label_names, self.ys)}         result["input_x"] = self.x[i]         return result   # Convertin...

[View in documentation](test_trainer.py_docs.md)

### `int_uniform`

Occurrences: 1

Context: ...1e-4},                     "b": {"distribution": "int_uniform", "min": 1, "max": 6},                 },        ...

[View in documentation](test_trainer.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...  WEIGHTS_NAME,     check_torch_load_is_safe,     is_accelerate_available,     is_apex_available,     is_bitsandbytes_avail...

[View in documentation](test_trainer.py_docs.md)

### `is_any_loss_nan_or_inf`

Occurrences: 3

Context: ...y_filter = trainer.state.log_history          def is_any_loss_nan_or_inf(log_history):             losses = [l["loss"] for...

[View in documentation](test_trainer.py_docs.md)

### `is_apex_available`

Occurrences: 2

Context: ...ch_load_is_safe,     is_accelerate_available,     is_apex_available,     is_bitsandbytes_available,     is_torchao_av...

[View in documentation](test_trainer.py_docs.md)

### `is_available`

Occurrences: 4

Context: ...  device_map = {"a": "cpu"}         if torch.cuda.is_available():             device_map["b"] = "cuda:0"        ...

[View in documentation](test_trainer.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ..._accelerate_available,     is_apex_available,     is_bitsandbytes_available,     is_torchao_available,     is_torchdistx_avai...

[View in documentation](test_trainer.py_docs.md)

### `is_connected`

Occurrences: 1

Context: ..._server():             assert ray.util.client.ray.is_connected()             self.ray_hyperparameter_search()   ...

[View in documentation](test_trainer.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...   get_polynomial_decay_schedule_with_warmup,     is_datasets_available,     is_torch_available,     logging,     set_see...

[View in documentation](test_trainer.py_docs.md)

### `is_info`

Occurrences: 3

Context: ... the same as before and thus we test depending on is_info         is_info = logging.get_verbosity() <= 20  ...

[View in documentation](test_trainer.py_docs.md)

### `is_module_matched`

Occurrences: 15

Context: ...n zip(expected_values, module_names):             is_module_matched, is_regex = check_target_module_exists(regex_patt...

[View in documentation](test_trainer.py_docs.md)

### `is_pretrained`

Occurrences: 9

Context: ...eckpoints(         self, output_dir, freq, total, is_pretrained=True, safe_weights=True, use_scaler=False     ): ...

[View in documentation](test_trainer.py_docs.md)

### `is_regex`

Occurrences: 10

Context: ...es, module_names):             is_module_matched, is_regex = check_target_module_exists(regex_patterns, modu...

[View in documentation](test_trainer.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...,     get_steps_per_epoch,     get_tests_dir,     is_staging_test,     require_accelerate,     require_apollo_torch...

[View in documentation](test_trainer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...edule_with_warmup,     is_datasets_available,     is_torch_available,     logging,     set_seed, ) from transformers.h...

[View in documentation](test_trainer.py_docs.md)

### `is_torchao_available`

Occurrences: 2

Context: ...pex_available,     is_bitsandbytes_available,     is_torchao_available,     is_torchdistx_available, ) from transformers...

[View in documentation](test_trainer.py_docs.md)

### `is_torchdistx_available`

Occurrences: 2

Context: ...andbytes_available,     is_torchao_available,     is_torchdistx_available, ) from transformers.utils.hp_naming import Trial...

[View in documentation](test_trainer.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...mport unittest from functools import partial from itertools import product from pathlib import Path from typi...

[View in documentation](test_trainer.py_docs.md)

### `json`

Occurrences: 10

Context: ...the License.  import dataclasses import gc import json import math import os import random import re imp...

[View in documentation](test_trainer.py_docs.md)

### `just_decreased`

Occurrences: 3

Context: ...          loss = log["eval_loss"]                 just_decreased = False                 if loss > best_loss:     ...

[View in documentation](test_trainer.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ..._alpha=32,             target_modules=["q_proj", "k_proj", "v_proj"],             lora_dropout=0.05,      ...

[View in documentation](test_trainer.py_docs.md)

### `kahan_sum`

Occurrences: 1

Context: ...         optim_args="decouple_lr=True,max_lr=1e-3,kahan_sum=True",             optim_target_modules=[r".*attn...

[View in documentation](test_trainer.py_docs.md)

### `keep_report_to`

Occurrences: 7

Context: ...ments):     a: float = 0.0     b: float = 0.0     keep_report_to: bool = False      def __post_init__(self):      ...

[View in documentation](test_trainer.py_docs.md)

### `label_ids`

Occurrences: 4

Context: ... outputs.predictions             labels = outputs.label_ids             x = trainer.eval_dataset.x           ...

[View in documentation](test_trainer.py_docs.md)

### `label_names`

Occurrences: 22

Context: ... def __init__(self, a=2, b=3, length=64, seed=42, label_names=None):         np.random.seed(seed)         self....

[View in documentation](test_trainer.py_docs.md)

### `learning_rate`

Occurrences: 146

Context: ...dir:             trainer = get_regression_trainer(learning_rate=0.1, output_dir=tmp_dir)             trainer.trai...

[View in documentation](test_trainer.py_docs.md)

### `liger_kernel`

Occurrences: 2

Context: ...s.models.llama.modeling_llama"):             from liger_kernel.transformers import liger_rotary_pos_emb         ...

[View in documentation](test_trainer.py_docs.md)

### `liger_kernel.transformers`

Occurrences: 2

Context: ...s.models.llama.modeling_llama"):             from liger_kernel.transformers import liger_rotary_pos_emb              from tra...

[View in documentation](test_trainer.py_docs.md)

### `liger_kernel_config`

Occurrences: 2

Context: ...           use_liger_kernel=True,                 liger_kernel_config={"rms_norm": False},  # Don't apply Liger's RMSNo...

[View in documentation](test_trainer.py_docs.md)

### `liger_rotary_pos_emb`

Occurrences: 3

Context: ...            from liger_kernel.transformers import liger_rotary_pos_emb              from transformers.models.llama impor...

[View in documentation](test_trainer.py_docs.md)

### `list_repo_commits`

Occurrences: 4

Context: ... huggingface_hub import ModelCard, create_branch, list_repo_commits, list_repo_files from parameterized import parame...

[View in documentation](test_trainer.py_docs.md)

### `list_repo_files`

Occurrences: 2

Context: ...port ModelCard, create_branch, list_repo_commits, list_repo_files from parameterized import parameterized  from tra...

[View in documentation](test_trainer.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ....transformer.h.0.attn.q_proj",             "model.lm_head",             "model.transformer.h.0.mlp.up_proj"...

[View in documentation](test_trainer.py_docs.md)

### `load_best_model`

Occurrences: 1

Context: ...  # - save at step 10 (loaded in at the end when `load_best_model=True`)         # - save at step 11         tmp_di...

[View in documentation](test_trainer.py_docs.md)

### `load_best_model_at_end`

Occurrences: 20

Context: ...gy="steps",             eval_steps=5,             load_best_model_at_end=True,             save_total_limit=2,            ...

[View in documentation](test_trainer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...path, tokenizer, max_len):     dataset = datasets.load_dataset("text", data_files=file_path)      # Filter out e...

[View in documentation](test_trainer.py_docs.md)

### `load_file`

Occurrences: 3

Context: ...e:                 state_dict = safetensors.torch.load_file(os.path.join(checkpoint, SAFE_WEIGHTS_NAME))     ...

[View in documentation](test_trainer.py_docs.md)

### `load_from_json`

Occurrences: 1

Context: ...req) * freq}")         log_history = TrainerState.load_from_json(os.path.join(checkpoint, "trainer_state.json")).l...

[View in documentation](test_trainer.py_docs.md)

### `load_safe`

Occurrences: 3

Context: ..._sharded_checkpoint(self, folder, save_safe=True, load_safe=True):         # Converts a checkpoint of a regre...

[View in documentation](test_trainer.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...point, SAFE_WEIGHTS_NAME))             best_model.load_state_dict(state_dict)             best_model.to(trainer.arg...

[View in documentation](test_trainer.py_docs.md)

### `loaded_safe`

Occurrences: 3

Context: ...or initial_safe in [False, True]:             for loaded_safe in [False, True]:                 with tempfile.T...

[View in documentation](test_trainer.py_docs.md)

### `loaded_tokenizer`

Occurrences: 2

Context: ...ollator         )         trainer.train()         loaded_tokenizer = AutoTokenizer.from_pretrained(os.path.join(tmp_...

[View in documentation](test_trainer.py_docs.md)

### `loader`

Occurrences: 10

Context: ...    def __len__(self):             return sum(len(loader) for loader in self.loaders)          def __iter_...

[View in documentation](test_trainer.py_docs.md)

### `log_history`

Occurrences: 23

Context: ..., f"checkpoint-{(total // freq) * freq}")         log_history = TrainerState.load_from_json(os.path.join(checkp...

[View in documentation](test_trainer.py_docs.md)

### `log_history_filter`

Occurrences: 2

Context: ...et=train_dataset)         trainer.train()         log_history_filter = trainer.state.log_history          def is_any_l...

[View in documentation](test_trainer.py_docs.md)

### `log_history_no_filter`

Occurrences: 2

Context: ...et=train_dataset)         trainer.train()         log_history_no_filter = trainer.state.log_history          # Trainer wi...

[View in documentation](test_trainer.py_docs.md)

### `log_info_string`

Occurrences: 5

Context: ...re)         logger = logging.get_logger()         log_info_string = "Running training"          # test with the def...

[View in documentation](test_trainer.py_docs.md)

### `log_level`

Occurrences: 6

Context: ...ef test_log_level(self):         # testing only --log_level (--log_level_replica requires multiple gpus and D...

[View in documentation](test_trainer.py_docs.md)

### `log_level_replica`

Occurrences: 1

Context: ...evel(self):         # testing only --log_level (--log_level_replica requires multiple gpus and DDP and is tested else...

[View in documentation](test_trainer.py_docs.md)

### `logging_nan_inf_filter`

Occurrences: 9

Context: ...te=1e-9,             logging_steps=5,             logging_nan_inf_filter=False,             optim="rmsprop_bnb",         )...

[View in documentation](test_trainer.py_docs.md)

### `logging_steps`

Occurrences: 50

Context: ...= {             "report_to": "none",             "logging_steps": 1,             "max_steps": 5,             "lea...

[View in documentation](test_trainer.py_docs.md)

### `logging_strategy`

Occurrences: 1

Context: ...                "save_steps": 1,                 "logging_strategy": "steps",                 "logging_steps": 1,   ...

[View in documentation](test_trainer.py_docs.md)

### `lora_alpha`

Occurrences: 2

Context: ...config = LoraConfig(             r=8,             lora_alpha=32,             target_modules=["q_proj", "k_proj...

[View in documentation](test_trainer.py_docs.md)

### `lora_dropout`

Occurrences: 2

Context: ...dules=["q_proj", "k_proj", "v_proj"],             lora_dropout=0.05,             bias="none",             task_t...

[View in documentation](test_trainer.py_docs.md)

### `loss_base`

Occurrences: 3

Context: ...(diff_broken)} is not greater than 0.7")          loss_base = sum(base_loss_callback.losses)         loss_bro...

[View in documentation](test_trainer.py_docs.md)

### `loss_broken`

Occurrences: 3

Context: ...oss_base = sum(base_loss_callback.losses)         loss_broken = sum(broken_loss_callback.losses)          # mea...

[View in documentation](test_trainer.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...           logits = outputs["logits"]             loss_fct = torch.nn.CrossEntropyLoss()             loss = ...

[View in documentation](test_trainer.py_docs.md)

### `loss_fn`

Occurrences: 7

Context: ...disable_num_items_in_batch             )          loss_fn = partial(compute_loss, vocab_size=model.config.v...

[View in documentation](test_trainer.py_docs.md)

### `lower_bound_pm`

Occurrences: 6

Context: ...ug somewhere         upper_bound_pm = 700         lower_bound_pm = 650          config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `lr_end`

Occurrences: 1

Context: ...ps = 10, 2         extra_kwargs = {"power": 5.0, "lr_end": 1e-5}  # Non-default arguments         with tem...

[View in documentation](test_trainer.py_docs.md)

### `lr_lambda`

Occurrences: 1

Context: ...er = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda=lambda x: 1.0)             trainer = Trainer(mode...

[View in documentation](test_trainer.py_docs.md)

### `lr_lambdas`

Occurrences: 4

Context: ...            )             self.assertEqual(sched1.lr_lambdas[0].args, sched2.lr_lambdas[0].args)             s...

[View in documentation](test_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 26

Context: ...optim.SGD(model.parameters(), lr=1.0)             lr_scheduler = torch.optim.lr_scheduler.LambdaLR(optimizer, lr...

[View in documentation](test_trainer.py_docs.md)

### `lr_scheduler_kwargs`

Occurrences: 3

Context: ...  lr_scheduler_type="polynomial",                 lr_scheduler_kwargs=extra_kwargs,                 learning_rate=0.2, ...

[View in documentation](test_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 12

Context: ...guments(                 tmp_dir,                 lr_scheduler_type="polynomial",                 lr_scheduler_kwargs...

[View in documentation](test_trainer.py_docs.md)

### `lstm_out`

Occurrences: 2

Context: ... embedded = self.embedding(input_ids)             lstm_out, _ = self.lstm(embedded)             logits = sel...

[View in documentation](test_trainer.py_docs.md)

### `math`

Occurrences: 4

Context: ...  import dataclasses import gc import json import math import os import random import re import subproce...

[View in documentation](test_trainer.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...text.txt"   def get_dataset(file_path, tokenizer, max_len):     dataset = datasets.load_dataset("text", dat...

[View in documentation](test_trainer.py_docs.md)

### `max_len_single_sentence`

Occurrences: 4

Context: ...et_dataset(PATH_SAMPLE_TEXT, tokenizer, tokenizer.max_len_single_sentence)          tokenizer.pad_token = tokenizer.eos_tok...

[View in documentation](test_trainer.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...text"], add_special_tokens=True, truncation=True, max_length=max_len)         # Add labels as a copy of input_...

[View in documentation](test_trainer.py_docs.md)

### `max_lr`

Occurrences: 1

Context: ..._adamw",             optim_args="decouple_lr=True,max_lr=1e-3,kahan_sum=True",             optim_target_mo...

[View in documentation](test_trainer.py_docs.md)

### `max_predict_samples`

Occurrences: 1

Context: ...               "--do_predict",                 "--max_predict_samples",                 "64",                 "--predic...

[View in documentation](test_trainer.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...train                 --do_eval                 --max_seq_len 128                 --per_device_train_batch_size...

[View in documentation](test_trainer.py_docs.md)

### `max_steps`

Occurrences: 28

Context: ...ne",             "logging_steps": 1,             "max_steps": 5,             "learning_rate": 3e-4,          ...

[View in documentation](test_trainer.py_docs.md)

### `max_train_samples`

Occurrences: 1

Context: ...                 "--do_train",                 "--max_train_samples",                 "64",                 "--num_tr...

[View in documentation](test_trainer.py_docs.md)

### `metric_for_best_model`

Occurrences: 22

Context: ...           eval_strategy="epoch",                 metric_for_best_model="eval_loss",                 report_to="none",   ...

[View in documentation](test_trainer.py_docs.md)

### `min_lr`

Occurrences: 2

Context: ...num_warmup_steps = 10, 2         extra_kwargs = {"min_lr": 1e-5}  # Non-default arguments         with tem...

[View in documentation](test_trainer.py_docs.md)

### `model_accepts_loss_kwargs`

Occurrences: 5

Context: ... num_item_per_batch, to fix later         trainer.model_accepts_loss_kwargs = False         return trainer      def get_langu...

[View in documentation](test_trainer.py_docs.md)

### `model_card`

Occurrences: 2

Context: ...o_name, f"{USER}/{output_dir_name}")              model_card = ModelCard.load(repo_name)             self.asse...

[View in documentation](test_trainer.py_docs.md)

### `model_config`

Occurrences: 4

Context: ...["a"]                 b = config["b"]             model_config = RegressionModelConfig(a=a, b=b, double_output=F...

[View in documentation](test_trainer.py_docs.md)

### `model_init`

Occurrences: 21

Context: ...ength=eval_len, label_names=label_names)          model_init = kwargs.pop("model_init", None)         if model...

[View in documentation](test_trainer.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...    def _tokenize_function(examples):             model_inputs = tokenizer(examples["prompt"], padding="max_leng...

[View in documentation](test_trainer.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...h_model_loss(self):         set_seed(42)          model_name = "nickypro/tinyllama-15M"         dataset_name =...

[View in documentation](test_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ..."""                 run_glue.py                 --model_name_or_path distilbert/distilbert-base-uncased               ...

[View in documentation](test_trainer.py_docs.md)

### `model_param_len`

Occurrences: 2

Context: ...for p in trainer.model.parameters()])             model_param_len = len(model_params)             # Sample uniform ...

[View in documentation](test_trainer.py_docs.md)

### `model_params`

Occurrences: 7

Context: ...Get the parameter length of the model             model_params = torch.cat([p.cpu().flatten() for p in trainer.m...

[View in documentation](test_trainer.py_docs.md)

### `model_params_sample`

Occurrences: 2

Context: ...f the parameters for later comparison             model_params_sample = model_params[indices].detach().clone()         ...

[View in documentation](test_trainer.py_docs.md)

### `model_state`

Occurrences: 2

Context: ...won't be         # the last model *saved*         model_state = trainer.model.state_dict()         final_model_...

[View in documentation](test_trainer.py_docs.md)

### `model_wrapped`

Occurrences: 2

Context: ...er.train()         model_wrapped_before = trainer.model_wrapped         trainer.train()         model_wrapped_aft...

[View in documentation](test_trainer.py_docs.md)

### `model_wrapped_after`

Occurrences: 2

Context: ...ner.model_wrapped         trainer.train()         model_wrapped_after = trainer.model_wrapped         self.assertIs(mod...

[View in documentation](test_trainer.py_docs.md)

### `model_wrapped_before`

Occurrences: 2

Context: ...remove_tmp_dir())         trainer.train()         model_wrapped_before = trainer.model_wrapped         trainer.train()  ...

[View in documentation](test_trainer.py_docs.md)

### `modeling_llama`

Occurrences: 7

Context: ...sts         with patch("transformers.models.llama.modeling_llama"):             from liger_kernel.transformers imp...

[View in documentation](test_trainer.py_docs.md)

### `module_name`

Occurrences: 10

Context: ..., True, False, True]          for expected_value, module_name in zip(expected_values, module_names):           ...

[View in documentation](test_trainer.py_docs.md)

### `module_names`

Occurrences: 10

Context: ...x_patterns = [r".*.attn.*", r".*.mlp.*"]          module_names = [             "model.transformer.h.0.ln_1",    ...

[View in documentation](test_trainer.py_docs.md)

### `module_weight_config_triple`

Occurrences: 1

Context: ...timizer()                 modules = optimizer.mng.module_weight_config_triple                 self.assertNotEqual(len(modules),...

[View in documentation](test_trainer.py_docs.md)

### `momentum_dtype`

Occurrences: 1

Context: ... {         "use_kahan_summation": False,         "momentum_dtype": torch.float32,         "variance_dtype": torch....

[View in documentation](test_trainer.py_docs.md)

### `mse_loss`

Occurrences: 5

Context: ...output else (y,)             loss = nn.functional.mse_loss(y, labels)             return (loss, y, y) if sel...

[View in documentation](test_trainer.py_docs.md)

### `n_embd`

Occurrences: 9

Context: ...fig = GPT2Config(vocab_size=100, n_positions=128, n_embd=32, n_layer=3, n_head=4)         tiny_gpt2 = GPT2...

[View in documentation](test_trainer.py_docs.md)

### `n_epochs`

Occurrences: 16

Context: ...      args = TrainingArguments("..")         self.n_epochs = args.num_train_epochs         self.batch_size =...

[View in documentation](test_trainer.py_docs.md)

### `n_gpu`

Occurrences: 10

Context: ...):         if torch_device == "cuda":             n_gpu = max(1, backend_device_count(torch_device))     ...

[View in documentation](test_trainer.py_docs.md)

### `n_gpus`

Occurrences: 6

Context: ...     )      def test_training_loss(self):         n_gpus = max(1, backend_device_count(torch_device))     ...

[View in documentation](test_trainer.py_docs.md)

### `n_head`

Occurrences: 9

Context: ..._size=100, n_positions=128, n_embd=32, n_layer=3, n_head=4)         tiny_gpt2 = GPT2LMHeadModel(config)   ...

[View in documentation](test_trainer.py_docs.md)

### `n_layer`

Occurrences: 9

Context: ...onfig(vocab_size=100, n_positions=128, n_embd=32, n_layer=3, n_head=4)         tiny_gpt2 = GPT2LMHeadModel(...

[View in documentation](test_trainer.py_docs.md)

### `n_positions`

Occurrences: 9

Context: ...elf):         config = GPT2Config(vocab_size=100, n_positions=128, n_embd=32, n_layer=3, n_head=4)         tiny...

[View in documentation](test_trainer.py_docs.md)

### `n_trials`

Occurrences: 5

Context: ...n="minimize", hp_space=hp_space, hp_name=hp_name, n_trials=4)   @require_torch @require_optuna class Trainer...

[View in documentation](test_trainer.py_docs.md)

### `name_optim`

Occurrences: 2

Context: ....TemporaryDirectory() as tmp_dir:             for name_optim in ["rmsprop_bnb_8bit", "adamw_8bit"]:           ...

[View in documentation](test_trainer.py_docs.md)

### `named_parameters`

Occurrences: 8

Context: ... {k: v.detach().clone() for k, v in trainer.model.named_parameters()}              trainer.train()              # Ch...

[View in documentation](test_trainer.py_docs.md)

### `nb_empty_commits`

Occurrences: 2

Context: ...it per 5 epochs + 1 commit at the end             nb_empty_commits = len(                 [record for record in logs...

[View in documentation](test_trainer.py_docs.md)

### `nb_epoch_commits`

Occurrences: 2

Context: ...it." in record.message]             )             nb_epoch_commits = len([commit for commit in commits if "Training ...

[View in documentation](test_trainer.py_docs.md)

### `nb_expected_commits`

Occurrences: 2

Context: ... len(trainer.get_train_dataloader()))             nb_expected_commits = len(range(5, max_steps, 5))              # '>='...

[View in documentation](test_trainer.py_docs.md)

### `neftune_noise_alpha`

Occurrences: 2

Context: ...        logging_nan_inf_filter=False,             neftune_noise_alpha=0.4,             report_to="none",         )     ...

[View in documentation](test_trainer.py_docs.md)

### `new_eval_dataset`

Occurrences: 2

Context: ...assing a new dataset for evaluation works         new_eval_dataset = RegressionDataset(length=128)         self.asse...

[View in documentation](test_trainer.py_docs.md)

### `new_train_loss`

Occurrences: 2

Context: ...ing loss should be the same as before             new_train_loss = log_history[-1]["train_loss"]             self....

[View in documentation](test_trainer.py_docs.md)

### `no_wd_params`

Occurrences: 2

Context: ....named_parameters() if n in wd_names]             no_wd_params = [p for n, p in model.named_parameters() if n no...

[View in documentation](test_trainer.py_docs.md)

### `non_padded_tokens_no_mask`

Occurrences: 2

Context: ...]  # use original to compute expected             non_padded_tokens_no_mask = (input_ids != tokenizer.pad_token_id).sum().ite...

[View in documentation](test_trainer.py_docs.md)

### `non_padded_tokens_with_mask`

Occurrences: 2

Context: ...d_dataset_with_mask["attention_mask"]             non_padded_tokens_with_mask = attention_mask.sum().item()             self.as...

[View in documentation](test_trainer.py_docs.md)

### `non_padding`

Occurrences: 4

Context: ...rectory() as tmp_dir:             # Test case 1: "non_padding" with attention_mask             args = TrainingA...

[View in documentation](test_trainer.py_docs.md)

### `np_rand`

Occurrences: 2

Context: ...torch_rand = torch.randn(1).squeeze()             np_rand = np.random.rand()             rand_rand = random...

[View in documentation](test_trainer.py_docs.md)

### `num_attention_heads`

Occurrences: 31

Context: ...ab_size=100, hidden_size=32, num_hidden_layers=3, num_attention_heads=4)         tiny_llama = LlamaForCausalLM(config) ...

[View in documentation](test_trainer.py_docs.md)

### `num_batches`

Occurrences: 5

Context: ...                   def wrapped_fn(epoch_iterator, num_batches, device):                             self.assert...

[View in documentation](test_trainer.py_docs.md)

### `num_gpus`

Occurrences: 2

Context: ...ush_to_hub_with_saves_each_n_steps(self):         num_gpus = max(1, backend_device_count(torch_device))     ...

[View in documentation](test_trainer.py_docs.md)

### `num_groups`

Occurrences: 2

Context: ..._optimizer()             # Get groups             num_groups = len(trainer.get_optimizer_group())             ...

[View in documentation](test_trainer.py_docs.md)

### `num_hidden_layers`

Occurrences: 31

Context: ...fig = LlamaConfig(vocab_size=100, hidden_size=32, num_hidden_layers=3, num_attention_heads=4)         tiny_llama = Ll...

[View in documentation](test_trainer.py_docs.md)

### `num_input_tokens_seen`

Occurrences: 5

Context: ...item()             self.assertEqual(trainer.state.num_input_tokens_seen, non_padded_tokens_with_mask)              # Test...

[View in documentation](test_trainer.py_docs.md)

### `num_item_per_batch`

Occurrences: 1

Context: ...unction defined in RegressionModel doesn't accept num_item_per_batch, to fix later         trainer.model_accepts_loss_...

[View in documentation](test_trainer.py_docs.md)

### `num_items_in_batch`

Occurrences: 13

Context: ...  def ForCausalLMLoss(logits, labels, vocab_size, num_items_in_batch, disable_num_items_in_batch=False):     # Upcast ...

[View in documentation](test_trainer.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...    def __init__(self, length=64, vocab_size=100, num_labels=5):         self.length = length         self.seq...

[View in documentation](test_trainer.py_docs.md)

### `num_samples`

Occurrences: 6

Context: ...taset_for_text_generation(vocab_size, seq_length, num_samples):         import numpy as np          # Create ra...

[View in documentation](test_trainer.py_docs.md)

### `num_steps`

Occurrences: 27

Context: ...taset()         model = RegressionModel()         num_steps, num_warmup_steps = 10, 2         extra_kwargs = ...

[View in documentation](test_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 36

Context: ...iningArguments("..")         self.n_epochs = args.num_train_epochs         self.batch_size = args.train_batch_size  ...

[View in documentation](test_trainer.py_docs.md)

### `num_training_epochs`

Occurrences: 1

Context: ...):         # early stopping stops training before num_training_epochs         with tempfile.TemporaryDirectory() as tmp...

[View in documentation](test_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 8

Context: ...           trainer.create_optimizer_and_scheduler(num_training_steps=num_steps)              # Checking that the sched...

[View in documentation](test_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 23

Context: ...     model = RegressionModel()         num_steps, num_warmup_steps = 10, 2         extra_kwargs = {"power": 5.0, "lr...

[View in documentation](test_trainer.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...Any from unittest.mock import Mock, patch  import numpy as np import pytest from huggingface_hub import M...

[View in documentation](test_trainer.py_docs.md)

### `on_log`

Occurrences: 1

Context: ...__init__(self):         self.losses = []      def on_log(self, args, state, control, logs=None, **kwargs):...

[View in documentation](test_trainer.py_docs.md)

### `on_step_end`

Occurrences: 1

Context: ...self.batch_size_limit = batch_size_limit      def on_step_end(self, args, state, control, **kwargs):         # ...

[View in documentation](test_trainer.py_docs.md)

### `optim_args`

Occurrences: 3

Context: ...=5,             optim="galore_adamw",             optim_args="rank=64, update_proj_gap=100, scale=0.10",      ...

[View in documentation](test_trainer.py_docs.md)

### `optim_bits`

Occurrences: 1

Context: ...")                 self.assertDictEqual(config, {"optim_bits": 32}) ...

[View in documentation](test_trainer.py_docs.md)

### `optim_kwargs`

Occurrences: 4

Context: ...pected_cls, expected_kwargs):         actual_cls, optim_kwargs = Trainer.get_optimizer_cls_and_kwargs(training_a...

[View in documentation](test_trainer.py_docs.md)

### `optim_target_modules`

Occurrences: 21

Context: ...=5,             optim="galore_adamw",             optim_target_modules=[r".*attn.*", r".*mlp.*"],         )         trai...

[View in documentation](test_trainer.py_docs.md)

### `optim_test_params`

Occurrences: 18

Context: ...()             self.ray_hyperparameter_search()   optim_test_params = [] if is_torch_available():     default_adam_kw...

[View in documentation](test_trainer.py_docs.md)

### `original_eval_loss`

Occurrences: 2

Context: ...         metrics = trainer.evaluate()             original_eval_loss = metrics["eval_loss"]              trainer = get...

[View in documentation](test_trainer.py_docs.md)

### `original_train_loss`

Occurrences: 2

Context: ...            metrics = trainer.train()             original_train_loss = metrics.training_loss              trainer = ge...

[View in documentation](test_trainer.py_docs.md)

### `out_features`

Occurrences: 1

Context: ..., 64), nn.Linear(64, 32))         # in_features * out_features + bias         layer_1 = 128 * 64 + 64         la...

[View in documentation](test_trainer.py_docs.md)

### `output_dir`

Occurrences: 186

Context: ...ained=True,         keep_report_to=False,         output_dir=None,         **kwargs,     ):         label_name...

[View in documentation](test_trainer.py_docs.md)

### `output_dir_initial`

Occurrences: 3

Context: ...aining phase (simulating an interruption)         output_dir_initial = self.get_auto_remove_tmp_dir()         training...

[View in documentation](test_trainer.py_docs.md)

### `output_dir_name`

Occurrences: 22

Context: ...bRepo(token=self._token) as tmp_repo:             output_dir_name = tmp_repo.repo_name             with tempfile.Te...

[View in documentation](test_trainer.py_docs.md)

### `output_dir_resumed`

Occurrences: 3

Context: ...ning phase (resuming from the checkpoint)         output_dir_resumed = self.get_auto_remove_tmp_dir()         # Note: ...

[View in documentation](test_trainer.py_docs.md)

### `overwrite_cache`

Occurrences: 1

Context: ...f"{get_tests_dir()}/fixtures/tests_samples/MRPC", overwrite_cache=True         )         eval_dataset = GlueDataset...

[View in documentation](test_trainer.py_docs.md)

### `pad_sequence`

Occurrences: 1

Context: ...         inputs["input_ids"] = torch.nn.utils.rnn.pad_sequence(inputs["input_ids"], batch_first=True, padding_va...

[View in documentation](test_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...    model.resize_token_embeddings(len(tokenizer), pad_to_multiple_of=64)          # create a random dataset from the *...

[View in documentation](test_trainer.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...rained("openai-community/gpt2")         tokenizer.pad_token = tokenizer.eos_token          def _tokenize_func...

[View in documentation](test_trainer.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...okenizer.pad_token = "[PAD]"         model.config.pad_token_id = tokenizer.pad_token_id          sentences = ["T...

[View in documentation](test_trainer.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...d_sequence(inputs["input_ids"], batch_first=True, padding_value=0)         inputs["labels"] = inputs["input_ids"]...

[View in documentation](test_trainer.py_docs.md)

### `param_groups`

Occurrences: 5

Context: ... self.assertEqual(trainer.optimizer.state_dict()["param_groups"][0]["lr"], 1.0)      def test_lr_scheduler_kwarg...

[View in documentation](test_trainer.py_docs.md)

### `param_name`

Occurrences: 3

Context: ... + "\n"             f.write(content)          for param_name, shard_file in zip(keys, shard_files):           ...

[View in documentation](test_trainer.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...e_branch, list_repo_commits, list_repo_files from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_trainer.py_docs.md)

### `partial`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import partial from itertools import product from pathlib import...

[View in documentation](test_trainer.py_docs.md)

### `path_file`

Occurrences: 3

Context: ...file.TemporaryDirectory() as tmp_dir:             path_file = Path(tmp_dir) / "accelerator_config.json"      ...

[View in documentation](test_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import partial from itertools import product from pathlib import Path from typing import Any from unittest....

[View in documentation](test_trainer.py_docs.md)

### `peft`

Occurrences: 2

Context: ...test     def test_bnb_compile(self):         from peft import LoraConfig, get_peft_model          # Simp...

[View in documentation](test_trainer.py_docs.md)

### `peft_config`

Occurrences: 5

Context: ...ytesConfig(load_in_4bit=True),         )          peft_config = LoraConfig(             r=8,             lora_a...

[View in documentation](test_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 4

Context: ...ainer = get_regression_trainer(learning_rate=0.1, per_device_eval_batch_size=16, output_dir=tmp_dir)         self.assertEqual(...

[View in documentation](test_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 32

Context: ...   gradient_accumulation_steps=2,                 per_device_train_batch_size=4,             )              # train with gradie...

[View in documentation](test_trainer.py_docs.md)

### `plugin_kwargs`

Occurrences: 2

Context: ...c_each_batch", trainer.accelerator.gradient_state.plugin_kwargs)      def test_accelerator_config_from_dict(self)...

[View in documentation](test_trainer.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...le_output = config.double_output             self.post_init()          def forward(self, input_x, labels=None...

[View in documentation](test_trainer.py_docs.md)

### `predict_loss`

Occurrences: 2

Context: ...g_step(model, inputs, num_items_in_batch)         predict_loss = trainer.prediction_step(model, inputs, predicti...

[View in documentation](test_trainer.py_docs.md)

### `predict_with_generate`

Occurrences: 1

Context: ...amples",                 "64",                 "--predict_with_generate",                 "--ddp_timeout",               ...

[View in documentation](test_trainer.py_docs.md)

### `prediction_loss_only`

Occurrences: 1

Context: ...ict_loss = trainer.prediction_step(model, inputs, prediction_loss_only=True)[0]          torch.testing.assert_close(trai...

[View in documentation](test_trainer.py_docs.md)

### `prediction_step`

Occurrences: 2

Context: ...ining_step is the same as the one computed during prediction_step.         for the same inputs         """         ...

[View in documentation](test_trainer.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 6

Context: ... = kwargs.pop("optimizers", (None, None))         preprocess_logits_for_metrics = kwargs.pop("preprocess_logits_for_metrics", Non...

[View in documentation](test_trainer.py_docs.md)

### `previous_batch_size`

Occurrences: 2

Context: ...daOOMCallback()])         trainer.train()         previous_batch_size = trainer._train_batch_size         # Depends on ...

[View in documentation](test_trainer.py_docs.md)

### `previous_params`

Occurrences: 4

Context: ...    output_dir=tmp_dir,             )             previous_params = {k: v.detach().clone() for k, v in trainer.mode...

[View in documentation](test_trainer.py_docs.md)

### `processing_class`

Occurrences: 13

Context: ...     data_collator=data_collator,                 processing_class=tokenizer,             )             trainer.trai...

[View in documentation](test_trainer.py_docs.md)

### `product`

Occurrences: 2

Context: ...om functools import partial from itertools import product from pathlib import Path from typing import Any f...

[View in documentation](test_trainer.py_docs.md)

### `push_commit`

Occurrences: 2

Context: ...token=self._token, exist_ok=True)                 push_commit = trainer.push_to_hub(revision=branch)           ...

[View in documentation](test_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 15

Context: ...in(tmp_dir, output_dir_name),                     push_to_hub=True,                     hub_token=self._token, ...

[View in documentation](test_trainer.py_docs.md)

### `pytest`

Occurrences: 5

Context: ...ock import Mock, patch  import numpy as np import pytest from huggingface_hub import ModelCard, create_bra...

[View in documentation](test_trainer.py_docs.md)

### `q_proj`

Occurrences: 9

Context: ...      lora_alpha=32,             target_modules=["q_proj", "k_proj", "v_proj"],             lora_dropout=0...

[View in documentation](test_trainer.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...esting/tiny-random-LlamaForCausalLM",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),         ) ...

[View in documentation](test_trainer.py_docs.md)

### `rand_rand`

Occurrences: 2

Context: ...           np_rand = np.random.rand()             rand_rand = random.random()              if self.random_tor...

[View in documentation](test_trainer.py_docs.md)

### `random`

Occurrences: 27

Context: ...mport gc import json import math import os import random import re import subprocess import sys import tem...

[View in documentation](test_trainer.py_docs.md)

### `random_torch`

Occurrences: 12

Context: ...def __init__(self, a=0, b=0, double_output=False, random_torch=True, **kwargs):         super().__init__(**kwarg...

[View in documentation](test_trainer.py_docs.md)

### `ray.util.client.ray_client_helpers`

Occurrences: 1

Context: ...ray_client(self):         import ray         from ray.util.client.ray_client_helpers import ray_start_client_server          with ray_...

[View in documentation](test_trainer.py_docs.md)

### `ray_client_helpers`

Occurrences: 1

Context: ...:         import ray         from ray.util.client.ray_client_helpers import ray_start_client_server          with ray_...

[View in documentation](test_trainer.py_docs.md)

### `ray_hyperparameter_search`

Occurrences: 3

Context: ... self.batch_size = args.train_batch_size      def ray_hyperparameter_search(self):         class MyTrialShortNamer(TrialShort...

[View in documentation](test_trainer.py_docs.md)

### `ray_start_client_server`

Occurrences: 2

Context: ...   from ray.util.client.ray_client_helpers import ray_start_client_server          with ray_start_client_server():         ...

[View in documentation](test_trainer.py_docs.md)

### `re_search`

Occurrences: 9

Context: ...     # Extract repo_name from the url             re_search = re.search(ENDPOINT_STAGING + r"/([^/]+/[^/]+)/"...

[View in documentation](test_trainer.py_docs.md)

### `reduce_lr_on_plateau`

Occurrences: 1

Context: ...      tmp_dir,                 lr_scheduler_type="reduce_lr_on_plateau",                 eval_strategy="epoch",         ...

[View in documentation](test_trainer.py_docs.md)

### `regex_patterns`

Occurrences: 2

Context: ...   def test_galore_matched_modules(self):         regex_patterns = [r".*.attn.*", r".*.mlp.*"]          module_nam...

[View in documentation](test_trainer.py_docs.md)

### `relative_diff`

Occurrences: 3

Context: ...# mean/sum loss should not vary too much.         relative_diff = abs(loss_base - loss_broken) / max(loss_base, l...

[View in documentation](test_trainer.py_docs.md)

### `relative_step`

Occurrences: 2

Context: ...        model.parameters(), scale_parameter=True, relative_step=True, warmup_init=True, lr=None             )    ...

[View in documentation](test_trainer.py_docs.md)

### `reload_image_processor`

Occurrences: 1

Context: ...the trainer, the _processor_class gets set in the reload_image_processor dict         image_processor_dict.pop("_processor...

[View in documentation](test_trainer.py_docs.md)

### `reloaded_feature_extractor`

Occurrences: 2

Context: ...  )             trainer.save_model()              reloaded_feature_extractor = AutoFeatureExtractor.from_pretrained(tmp_dir)  ...

[View in documentation](test_trainer.py_docs.md)

### `reloaded_image_processor`

Occurrences: 4

Context: ...   )             trainer.save_model()             reloaded_image_processor = AutoImageProcessor.from_pretrained(tmp_dir)    ...

[View in documentation](test_trainer.py_docs.md)

### `reloaded_image_processor_dict`

Occurrences: 3

Context: ...rocessor_dict = image_processor.to_dict()         reloaded_image_processor_dict = reloaded_image_processor.to_dict()         # Wh...

[View in documentation](test_trainer.py_docs.md)

### `reloaded_processor`

Occurrences: 2

Context: ...  )             trainer.save_model()              reloaded_processor = AutoProcessor.from_pretrained(tmp_dir)         ...

[View in documentation](test_trainer.py_docs.md)

### `reloaded_tokenizer`

Occurrences: 4

Context: ...  )             trainer.save_model()              reloaded_tokenizer = AutoTokenizer.from_pretrained(tmp_dir)         ...

[View in documentation](test_trainer.py_docs.md)

### `remove_columns`

Occurrences: 2

Context: ...et = dataset.map(tokenize_function, batched=True, remove_columns=["text"])      return tokenized_dataset["train"] ...

[View in documentation](test_trainer.py_docs.md)

### `remove_nan_logs`

Occurrences: 3

Context: ...assertEqual(metrics[metric], best_value)      def remove_nan_logs(self, log):         for key in list(log.keys()): ...

[View in documentation](test_trainer.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...    branch = "v1.0"                 create_branch(repo_id=trainer.hub_model_id, branch=branch, token=self._...

[View in documentation](test_trainer.py_docs.md)

### `repo_name`

Occurrences: 18

Context: ... tmp_repo:             output_dir_name = tmp_repo.repo_name             with tempfile.TemporaryDirectory() as...

[View in documentation](test_trainer.py_docs.md)

### `report_to`

Occurrences: 45

Context: ...     if not self.keep_report_to:             self.report_to = []   class RepeatDataset:     def __init__(self...

[View in documentation](test_trainer.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...poch,     get_tests_dir,     is_staging_test,     require_accelerate,     require_apollo_torch,     require_bitsandbyt...

[View in documentation](test_trainer.py_docs.md)

### `require_apollo_torch`

Occurrences: 7

Context: ...     is_staging_test,     require_accelerate,     require_apollo_torch,     require_bitsandbytes,     require_deepspeed,...

[View in documentation](test_trainer.py_docs.md)

### `require_bitsandbytes`

Occurrences: 20

Context: ...require_accelerate,     require_apollo_torch,     require_bitsandbytes,     require_deepspeed,     require_galore_torch,...

[View in documentation](test_trainer.py_docs.md)

### `require_deepspeed`

Occurrences: 2

Context: ...quire_apollo_torch,     require_bitsandbytes,     require_deepspeed,     require_galore_torch,     require_grokadamw,...

[View in documentation](test_trainer.py_docs.md)

### `require_galore_torch`

Occurrences: 11

Context: ... require_bitsandbytes,     require_deepspeed,     require_galore_torch,     require_grokadamw,     require_liger_kernel,...

[View in documentation](test_trainer.py_docs.md)

### `require_grokadamw`

Occurrences: 2

Context: ... require_deepspeed,     require_galore_torch,     require_grokadamw,     require_liger_kernel,     require_lomo,     ...

[View in documentation](test_trainer.py_docs.md)

### `require_liger_kernel`

Occurrences: 5

Context: ... require_galore_torch,     require_grokadamw,     require_liger_kernel,     require_lomo,     require_non_hpu,     requi...

[View in documentation](test_trainer.py_docs.md)

### `require_lomo`

Occurrences: 3

Context: ... require_grokadamw,     require_liger_kernel,     require_lomo,     require_non_hpu,     require_optuna,     req...

[View in documentation](test_trainer.py_docs.md)

### `require_non_hpu`

Occurrences: 3

Context: ...,     require_liger_kernel,     require_lomo,     require_non_hpu,     require_optuna,     require_peft,     requir...

[View in documentation](test_trainer.py_docs.md)

### `require_optuna`

Occurrences: 4

Context: ...ernel,     require_lomo,     require_non_hpu,     require_optuna,     require_peft,     require_ray,     require_s...

[View in documentation](test_trainer.py_docs.md)

### `require_peft`

Occurrences: 3

Context: ...omo,     require_non_hpu,     require_optuna,     require_peft,     require_ray,     require_schedulefree,     r...

[View in documentation](test_trainer.py_docs.md)

### `require_ray`

Occurrences: 2

Context: ...on_hpu,     require_optuna,     require_peft,     require_ray,     require_schedulefree,     require_sentencepi...

[View in documentation](test_trainer.py_docs.md)

### `require_schedulefree`

Occurrences: 3

Context: ...re_optuna,     require_peft,     require_ray,     require_schedulefree,     require_sentencepiece,     require_tensorboa...

[View in documentation](test_trainer.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...t,     require_ray,     require_schedulefree,     require_sentencepiece,     require_tensorboard,     require_tokenizers,...

[View in documentation](test_trainer.py_docs.md)

### `require_tensorboard`

Occurrences: 2

Context: ...uire_schedulefree,     require_sentencepiece,     require_tensorboard,     require_tokenizers,     require_torch,     r...

[View in documentation](test_trainer.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...quire_sentencepiece,     require_tensorboard,     require_tokenizers,     require_torch,     require_torch_accelerator...

[View in documentation](test_trainer.py_docs.md)

### `require_torch`

Occurrences: 11

Context: ... require_tensorboard,     require_tokenizers,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_trainer.py_docs.md)

### `require_torch_accelerator`

Occurrences: 35

Context: ...d,     require_tokenizers,     require_torch,     require_torch_accelerator,     require_torch_bf16,     require_torch_fp16, ...

[View in documentation](test_trainer.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...  require_torch_bf16,     require_torch_fp16,     require_torch_gpu,     require_torch_multi_accelerator,     require...

[View in documentation](test_trainer.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 4

Context: ...   require_torch_fp16,     require_torch_gpu,     require_torch_multi_accelerator,     require_torch_non_multi_accelerator,     req...

[View in documentation](test_trainer.py_docs.md)

### `require_torch_non_multi_accelerator`

Occurrences: 7

Context: ...rch_gpu,     require_torch_multi_accelerator,     require_torch_non_multi_accelerator,     require_torch_optimi,     require_torch_tf32...

[View in documentation](test_trainer.py_docs.md)

### `require_torch_optimi`

Occurrences: 6

Context: ...tor,     require_torch_non_multi_accelerator,     require_torch_optimi,     require_torch_tf32,     require_torch_up_to_...

[View in documentation](test_trainer.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...tf32,     require_torch_up_to_2_accelerators,     require_vision,     require_wandb,     run_first,     run_test_u...

[View in documentation](test_trainer.py_docs.md)

### `require_wandb`

Occurrences: 2

Context: ...rch_up_to_2_accelerators,     require_vision,     require_wandb,     run_first,     run_test_using_subprocess,   ...

[View in documentation](test_trainer.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...nt)              self.assertFalse(trainer.model.a.requires_grad)             (a1, b1) = trainer.model.a.item(), t...

[View in documentation](test_trainer.py_docs.md)

### `requires_grad_`

Occurrences: 2

Context: ...te=0.1,             )             trainer.model.a.requires_grad_(False)             trainer.train()             (a...

[View in documentation](test_trainer.py_docs.md)

### `reset_partial_state`

Occurrences: 2

Context: ...tate(self):         AcceleratorState._reset_state(reset_partial_state=True)         with tempfile.TemporaryDirectory() ...

[View in documentation](test_trainer.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...embedding layer resized accordingly         model.resize_token_embeddings(len(tokenizer), pad_to_multiple_of=64)          #...

[View in documentation](test_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 19

Context: ...n(tmp_dir, "checkpoint-5")          trainer.train(resume_from_checkpoint=checkpoint)         parameters1 = dict(tiny_model...

[View in documentation](test_trainer.py_docs.md)

### `resume_from_step`

Occurrences: 2

Context: ...eling example         training_steps = 10         resume_from_step = 8         with tempfile.TemporaryDirectory() as...

[View in documentation](test_trainer.py_docs.md)

### `return_is_regex`

Occurrences: 5

Context: ...target_module_exists(regex_patterns, module_name, return_is_regex=True)             self.assertTrue(is_module_match...

[View in documentation](test_trainer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...er(sentences, truncation=True, padding="longest", return_tensors="pt")         tokenized_dataset_with_mask["labels...

[View in documentation](test_trainer.py_docs.md)

### `rms_norm`

Occurrences: 2

Context: ...ernel=True,                 liger_kernel_config={"rms_norm": False},  # Don't apply Liger's RMSNorm         ...

[View in documentation](test_trainer.py_docs.md)

### `rmsprop_bnb`

Occurrences: 1

Context: ... logging_nan_inf_filter=False,             optim="rmsprop_bnb",         )         trainer = Trainer(tiny_gpt2, ...

[View in documentation](test_trainer.py_docs.md)

### `row_ind`

Occurrences: 1

Context: ...= {}         inputs["input_ids"] = []         for row_ind in range(4):             seq_len = torch.randint(...

[View in documentation](test_trainer.py_docs.md)

### `run_first`

Occurrences: 3

Context: ...ators,     require_vision,     require_wandb,     run_first,     run_test_using_subprocess,     slow,     tor...

[View in documentation](test_trainer.py_docs.md)

### `run_glue`

Occurrences: 4

Context: ...)         sys.path.append(SRC_DIR)         import run_glue          with tempfile.TemporaryDirectory() as tm...

[View in documentation](test_trainer.py_docs.md)

### `run_id`

Occurrences: 2

Context: ...wargs)              self.assertIsNotNone(best_run.run_id)             self.assertIsNotNone(best_run.run_su...

[View in documentation](test_trainer.py_docs.md)

### `run_name`

Occurrences: 4

Context: ...     load_best_model_at_end=True,                 run_name="test",                 model_init=model_init,   ...

[View in documentation](test_trainer.py_docs.md)

### `run_summary`

Occurrences: 4

Context: ...run_id)             self.assertIsNotNone(best_run.run_summary)             hp_keys = set(best_run.hyperparamete...

[View in documentation](test_trainer.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ...ire_vision,     require_wandb,     run_first,     run_test_using_subprocess,     slow,     torch_device, ) from transformers....

[View in documentation](test_trainer.py_docs.md)

### `run_translation`

Occurrences: 1

Context: .....", "..", "examples", "pytorch", "translation", "run_translation.py"             )         )          with tempfil...

[View in documentation](test_trainer.py_docs.md)

### `safe_weights`

Occurrences: 9

Context: ...elf, output_dir, freq, total, is_pretrained=True, safe_weights=True, use_scaler=False     ):         weights_fil...

[View in documentation](test_trainer.py_docs.md)

### `safetensors.torch`

Occurrences: 5

Context: ... ATOL = 1e-5  if is_torch_available():     import safetensors.torch     import torch     from torch import nn     fro...

[View in documentation](test_trainer.py_docs.md)

### `sample_text`

Occurrences: 1

Context: ...  PATH_SAMPLE_TEXT = f"{get_tests_dir()}/fixtures/sample_text.txt"   def get_dataset(file_path, tokenizer, max_...

[View in documentation](test_trainer.py_docs.md)

### `save_file`

Occurrences: 1

Context: ...afetensors"             saver = safetensors.torch.save_file             index_file = os.path.join(folder, SAF...

[View in documentation](test_trainer.py_docs.md)

### `save_model`

Occurrences: 5

Context: ...lass=tokenizer,             )             trainer.save_model()              reloaded_tokenizer = AutoTokenizer...

[View in documentation](test_trainer.py_docs.md)

### `save_safe`

Occurrences: 3

Context: ...  def convert_to_sharded_checkpoint(self, folder, save_safe=True, load_safe=True):         # Converts a check...

[View in documentation](test_trainer.py_docs.md)

### `save_safetensors`

Occurrences: 16

Context: ...     def test_safe_checkpoints(self):         for save_safetensors in [True, False]:             tmp_dir = self.get_...

[View in documentation](test_trainer.py_docs.md)

### `save_steps`

Occurrences: 43

Context: ...ze=1,             learning_rate=1e-9,             save_steps=5,             logging_steps=5,             max_s...

[View in documentation](test_trainer.py_docs.md)

### `save_strategy`

Occurrences: 28

Context: ...  "lr_scheduler_type": "cosine",                 "save_strategy": "steps",                 "save_steps": 1,      ...

[View in documentation](test_trainer.py_docs.md)

### `save_total_limit`

Occurrences: 10

Context: ...         load_best_model_at_end=True,             save_total_limit=2,             max_steps=11,         )         tr...

[View in documentation](test_trainer.py_docs.md)

### `scale_parameter`

Occurrences: 2

Context: ... = Adafactor(                 model.parameters(), scale_parameter=True, relative_step=True, warmup_init=True, lr=No...

[View in documentation](test_trainer.py_docs.md)

### `scale_type`

Occurrences: 1

Context: ...pollo_adamw",             optim_args="proj=random,scale_type=tensor,rank=1,update_proj_gap=100,scale=128.0",  ...

[View in documentation](test_trainer.py_docs.md)

### `schedule_free_adamw`

Occurrences: 1

Context: ...          logging_steps=5,                 optim="schedule_free_adamw",                 lr_scheduler_type="constant",  ...

[View in documentation](test_trainer.py_docs.md)

### `schedule_free_radam`

Occurrences: 1

Context: ...scheduler_type="constant",                 optim="schedule_free_radam",             )             trainer = Trainer(tin...

[View in documentation](test_trainer.py_docs.md)

### `scratch`

Occurrences: 2

Context: ...l)              # Re-training should restart from scratch, thus lead the same results.             trainer....

[View in documentation](test_trainer.py_docs.md)

### `script_path`

Occurrences: 2

Context: ... `translation.py` will run without issues         script_path = os.path.abspath(             os.path.join(     ...

[View in documentation](test_trainer.py_docs.md)

### `second_dataloader`

Occurrences: 8

Context: ...ed = trainer.get_eval_dataloader("first")         second_dataloader = trainer.get_eval_dataloader("second")         s...

[View in documentation](test_trainer.py_docs.md)

### `second_dataloader_repeated`

Occurrences: 6

Context: ...r = trainer.get_eval_dataloader("second")         second_dataloader_repeated = trainer.get_eval_dataloader("second")          ...

[View in documentation](test_trainer.py_docs.md)

### `second_dataset`

Occurrences: 6

Context: ...      first_dataset = RegressionDataset()         second_dataset = RegressionDataset()         trainer = Trainer( ...

[View in documentation](test_trainer.py_docs.md)

### `seedable_sampler`

Occurrences: 1

Context: ...an take an accelerate configuration. Need to set `seedable_sampler=True`."     )     def test_resume_training_with_r...

[View in documentation](test_trainer.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...= []         for row_ind in range(4):             seq_len = torch.randint(32, 64, (1,)).item()             ...

[View in documentation](test_trainer.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...ate_dummy_dataset_for_text_generation(vocab_size, seq_length, num_samples):         import numpy as np        ...

[View in documentation](test_trainer.py_docs.md)

### `setUp`

Occurrences: 8

Context: ...ctly, or via check_trained_model     """      def setUp(self):         super().setUp()         args = Tra...

[View in documentation](test_trainer.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ster(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_trainer.py_docs.md)

### `set_format`

Occurrences: 1

Context: ...  # Can return tensors.             train_dataset.set_format(type="torch", dtype=torch.float32)             mo...

[View in documentation](test_trainer.py_docs.md)

### `set_seed`

Occurrences: 8

Context: ...ailable,     is_torch_available,     logging,     set_seed, ) from transformers.hyperparameter_search import...

[View in documentation](test_trainer.py_docs.md)

### `shard_file`

Occurrences: 2

Context: ...        f.write(content)          for param_name, shard_file in zip(keys, shard_files):             saver({par...

[View in documentation](test_trainer.py_docs.md)

### `shard_files`

Occurrences: 3

Context: ...)         keys = list(state_dict.keys())          shard_files = [             shard_name.replace(f".{extension}...

[View in documentation](test_trainer.py_docs.md)

### `shard_name`

Occurrences: 3

Context: ...join(folder, SAFE_WEIGHTS_INDEX_NAME)             shard_name = SAFE_WEIGHTS_NAME         else:             ext...

[View in documentation](test_trainer.py_docs.md)

### `shift_labels`

Occurrences: 7

Context: ...ift_logits = logits[..., :-1, :].contiguous()     shift_labels = labels[..., 1:].contiguous()      # Flatten the...

[View in documentation](test_trainer.py_docs.md)

### `shift_logits`

Occurrences: 6

Context: ...at()     # Shift so that tokens < n predict n     shift_logits = logits[..., :-1, :].contiguous()     shift_labe...

[View in documentation](test_trainer.py_docs.md)

### `side_effect`

Occurrences: 6

Context: ...ner,                 "_evaluate",                 side_effect=[                     {"eval_loss": 0.03, "eval_a...

[View in documentation](test_trainer.py_docs.md)

### `simple_regex`

Occurrences: 4

Context: ...              self.assertFalse(is_regex)          simple_regex = r".*.attn.*"          module_names = [         ...

[View in documentation](test_trainer.py_docs.md)

### `skip_log_keys`

Occurrences: 2

Context: ...)         self.assertEqual(state, state1)         skip_log_keys = ["train_runtime", "train_samples_per_second", "...

[View in documentation](test_trainer.py_docs.md)

### `skip_memory_metrics`

Occurrences: 6

Context: ...bled             trainer = get_regression_trainer(skip_memory_metrics=False, output_dir=tmp_dir)             self.check...

[View in documentation](test_trainer.py_docs.md)

### `skip_on_empty`

Occurrences: 1

Context: ....")      @parameterized.expand(optim_test_params, skip_on_empty=True)     def test_optim_supported(self, optim: s...

[View in documentation](test_trainer.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...            content = json.dumps(index, indent=2, sort_keys=True) + "\n"             f.write(content)        ...

[View in documentation](test_trainer.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ...fig",                 "ro-en",                 "--source_lang",                 "en",                 "--target...

[View in documentation](test_trainer.py_docs.md)

### `split_batches`

Occurrences: 10

Context: ...             self.assertEqual(trainer.accelerator.split_batches, False)             self.assertEqual(trainer.acce...

[View in documentation](test_trainer.py_docs.md)

### `stable_adamw`

Occurrences: 5

Context: ...,             logging_steps=5,             optim="stable_adamw",             optim_target_modules=[r".*attn.*", ...

[View in documentation](test_trainer.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...       check_torch_load_is_safe()                 state_dict = torch.load(os.path.join(checkpoint, WEIGHTS_NAM...

[View in documentation](test_trainer.py_docs.md)

### `step_lrs`

Occurrences: 5

Context: ...)          # Check the last learning rate         step_lrs = []         for _ in range(num_steps):          ...

[View in documentation](test_trainer.py_docs.md)

### `steps_per_epoch`

Occurrences: 4

Context: ...  ):                 trainer.train()              steps_per_epoch = get_steps_per_epoch(trainer)              asser...

[View in documentation](test_trainer.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...ort math import os import random import re import subprocess import sys import tempfile import unittest from f...

[View in documentation](test_trainer.py_docs.md)

### `suggest_int`

Occurrences: 6

Context: ...  if trial is not None:                 a = trial.suggest_int("a", -4, 4)                 b = trial.suggest_int...

[View in documentation](test_trainer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...         base_model_prefix = "regression"         supports_gradient_checkpointing = True          def __init__(self, config):      ...

[View in documentation](test_trainer.py_docs.md)

### `sweep_id`

Occurrences: 1

Context: ...nviron["WANDB_PROJECT"]             sweep_kwargs["sweep_id"] = best_run.run_summary             updated_best...

[View in documentation](test_trainer.py_docs.md)

### `sweep_kwargs`

Occurrences: 4

Context: ... model_init=model_init,             )             sweep_kwargs = {                 "direction": "minimize",     ...

[View in documentation](test_trainer.py_docs.md)

### `sync_each_batch`

Occurrences: 3

Context: ...ures gradient_state             self.assertNotIn("sync_each_batch", trainer.accelerator.gradient_state.plugin_kwarg...

[View in documentation](test_trainer.py_docs.md)

### `sync_with_dataloader`

Occurrences: 1

Context: ...          "adjust_scheduler": False,             "sync_with_dataloader": False,             "sync_each_batch": True,    ...

[View in documentation](test_trainer.py_docs.md)

### `target_cls`

Occurrences: 2

Context: ...ses gradient_checkpointing or not                 target_cls = (                     RegressionPreTrainedModel...

[View in documentation](test_trainer.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ...e_lang",                 "en",                 "--target_lang",                 "ro",                 "--do_pre...

[View in documentation](test_trainer.py_docs.md)

### `target_modules`

Occurrences: 3

Context: ...      r=8,             lora_alpha=32,             target_modules=["q_proj", "k_proj", "v_proj"],             lora_...

[View in documentation](test_trainer.py_docs.md)

### `task_name`

Occurrences: 2

Context: ...tilbert/distilbert-base-uncased                 --task_name mrpc                 --do_train                 -...

[View in documentation](test_trainer.py_docs.md)

### `task_type`

Occurrences: 2

Context: ...ropout=0.05,             bias="none",             task_type="CAUSAL_LM",         )         tiny_model = get_p...

[View in documentation](test_trainer.py_docs.md)

### `tempfile`

Occurrences: 138

Context: ...dom import re import subprocess import sys import tempfile import unittest from functools import partial fro...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerate_config_from_dataclass_grad_accum`

Occurrences: 1

Context: ...accelerator.use_seedable_sampler, False)      def test_accelerate_config_from_dataclass_grad_accum(self):         # Checks that accelerator kwargs c...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_empty`

Occurrences: 1

Context: ...ed an error or a timeout in the sub-call      def test_accelerator_config_empty(self):         # Checks that a config can be made...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_from_dataclass`

Occurrences: 1

Context: ...accelerator.use_seedable_sampler, False)      def test_accelerator_config_from_dataclass(self):         # Checks that accelerator kwargs c...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_from_dict`

Occurrences: 1

Context: ...ccelerator.gradient_state.plugin_kwargs)      def test_accelerator_config_from_dict(self):         # Checks that accelerator kwargs c...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_from_dict_grad_accum_num_steps`

Occurrences: 1

Context: ...e._reset_state(reset_partial_state=True)      def test_accelerator_config_from_dict_grad_accum_num_steps(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_from_partial`

Occurrences: 1

Context: ...er.args.gradient_accumulation_steps, 10)      def test_accelerator_config_from_partial(self):         # Checks that accelerator kwargs c...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_from_yaml`

Occurrences: 1

Context: ....accelerator.use_seedable_sampler, True)      def test_accelerator_config_from_yaml(self):         # Checks that accelerator kwargs c...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_config_not_instantiated`

Occurrences: 1

Context: ...` is set but" in str(context.exception))      def test_accelerator_config_not_instantiated(self):         # Checks that accelerator kwargs c...

[View in documentation](test_trainer.py_docs.md)

### `test_accelerator_custom_state`

Occurrences: 1

Context: ....accelerator.use_seedable_sampler, True)      def test_accelerator_custom_state(self):         AcceleratorState._reset_state(rese...

[View in documentation](test_trainer.py_docs.md)

### `test_accuracy`

Occurrences: 2

Context: ...          self.assertAlmostEqual(results.metrics["test_accuracy"], expected_acc)              # With a number of ...

[View in documentation](test_trainer.py_docs.md)

### `test_adafactor_lr_none`

Occurrences: 1

Context: ...["learning_rate"], log["learning_rate"])      def test_adafactor_lr_none(self):         # test the special case where lr=N...

[View in documentation](test_trainer.py_docs.md)

### `test_adalomo`

Occurrences: 1

Context: ...quire_lomo     @require_torch_accelerator     def test_adalomo(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_ademamix_bnb`

Occurrences: 1

Context: ...rainer.train()      @require_bitsandbytes     def test_ademamix_bnb(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_ademamix_bnb_8bit`

Occurrences: 1

Context: ...rainer.train()      @require_bitsandbytes     def test_ademamix_bnb_8bit(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_anyprecision_adamw`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_anyprecision_adamw(self):         # Pretend that torchdistx is insta...

[View in documentation](test_trainer.py_docs.md)

### `test_apollo`

Occurrences: 1

Context: ...ollo_torch     @require_torch_accelerator     def test_apollo(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_apollo_extra_args`

Occurrences: 1

Context: ...ollo_torch     @require_torch_accelerator     def test_apollo_extra_args(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_apollo_layerwise`

Occurrences: 1

Context: ...ollo_torch     @require_torch_accelerator     def test_apollo_layerwise(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_apollo_layerwise_with_scheduler`

Occurrences: 1

Context: ...ollo_torch     @require_torch_accelerator     def test_apollo_layerwise_with_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_apollo_lr_display_with_scheduler`

Occurrences: 1

Context: ...ollo_torch     @require_torch_accelerator     def test_apollo_lr_display_with_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_apollo_lr_display_without_scheduler`

Occurrences: 1

Context: ...ollo_torch     @require_torch_accelerator     def test_apollo_lr_display_without_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_auto_batch_size_finder`

Occurrences: 1

Context: ...     @require_torch_non_multi_accelerator     def test_auto_batch_size_finder(self):         if torch.cuda.is_available():     ...

[View in documentation](test_trainer.py_docs.md)

### `test_auto_batch_size_with_deepspeed`

Occurrences: 1

Context: ...  run_glue.main()      @require_deepspeed     def test_auto_batch_size_with_deepspeed(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_auto_batch_size_with_resume_from_checkpoint`

Occurrences: 1

Context: ...sertEqual(trainer._train_batch_size, 14)      def test_auto_batch_size_with_resume_from_checkpoint(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_best_model_checkpoint_behavior`

Occurrences: 1

Context: ...er.args.metric_for_best_model == "loss")      def test_best_model_checkpoint_behavior(self):         # Case 1. Never evaluated, save_to...

[View in documentation](test_trainer.py_docs.md)

### `test_bf16_full_eval`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_bf16     def test_bf16_full_eval(self):         # note: most of the logic is the s...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_8bit_optimizer_skip_embedding`

Occurrences: 1

Context: ...oup["params"])      @require_bitsandbytes     def test_bnb_8bit_optimizer_skip_embedding(self):         model = BasicTextGenerationModel(8...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_adam8bit`

Occurrences: 1

Context: ...d_kwargs(args)      @require_bitsandbytes     def test_bnb_adam8bit(self):         # Pretend that Bits and Bytes is i...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_adam8bit_no_bnb`

Occurrences: 1

Context: ...  default_lion_kwargs,                 )      def test_bnb_adam8bit_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_ademamix`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_ademamix(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_ademamix8bit`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_ademamix8bit(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_ademamix8bit_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_ademamix8bit_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_ademamix_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_ademamix_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_compile`

Occurrences: 1

Context: ...bytes     @pytest.mark.torch_compile_test     def test_bnb_compile(self):         from peft import LoraConfig, get_p...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_lion`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_lion(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_lion8bit`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_lion8bit(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_adam`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_adam(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_adam8bit`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_adam8bit(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_adam8bit_alias`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_adam8bit_alias(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_adam8bit_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_paged_adam8bit_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_adam_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_paged_adam_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_ademamix`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_ademamix(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_ademamix8bit`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_ademamix8bit(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_ademamix8bit_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_paged_ademamix8bit_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_ademamix_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_paged_ademamix_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_lion`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_lion(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_lion8bit`

Occurrences: 1

Context: ...             )      @require_bitsandbytes     def test_bnb_paged_lion8bit(self):         mock = Mock()         modules = { ...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_lion8bit_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_paged_lion8bit_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_bnb_paged_lion_no_bnb`

Occurrences: 1

Context: ...ainer.get_optimizer_cls_and_kwargs(args)      def test_bnb_paged_lion_no_bnb(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_can_resume_training`

Occurrences: 1

Context: ...     @require_torch_non_multi_accelerator     def test_can_resume_training(self):         # This test will fail for more tha...

[View in documentation](test_trainer.py_docs.md)

### `test_can_resume_training_lm`

Occurrences: 1

Context: ...using_subprocess     @run_first     @slow     def test_can_resume_training_lm(self):         # Check if it works for a simple l...

[View in documentation](test_trainer.py_docs.md)

### `test_checkpoint_rotation`

Occurrences: 1

Context: ...sertSetEqual(set(values), set(expected))      def test_checkpoint_rotation(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_compare_trainer_and_checkpoint_args_logging`

Occurrences: 1

Context: ...oint_deletion(trainer, tmp_dir, [5, 25])      def test_compare_trainer_and_checkpoint_args_logging(self):         logger = logging.get_logger()     ...

[View in documentation](test_trainer.py_docs.md)

### `test_cosine_with_min_lr_schedule_with_warmup_lr_rate`

Occurrences: 1

Context: ...ner.lr_scheduler.get_last_lr()[0], 1e-5)      def test_cosine_with_min_lr_schedule_with_warmup_lr_rate(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_cosine_with_min_lr_scheduler`

Occurrences: 1

Context: ...keywords, sched2.lr_lambdas[0].keywords)      def test_cosine_with_min_lr_scheduler(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_custom_optimizer`

Occurrences: 1

Context: ...al(train_loss, new_train_loss, places=4)      def test_custom_optimizer(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_dataloader_without_dataset`

Occurrences: 1

Context: ...e dataloader to have a .dataset attribute     def test_dataloader_without_dataset(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_dataset`

Occurrences: 3

Context: ...ed by the model should have no impact             test_dataset = SampleIterableDataset(length=66, label_names=["...

[View in documentation](test_trainer.py_docs.md)

### `test_dtype_to_json`

Occurrences: 1

Context: ...ator_config`" in str(context.exception))      def test_dtype_to_json(self):         @dataclasses.dataclass         cla...

[View in documentation](test_trainer.py_docs.md)

### `test_dynamic_shapes`

Occurrences: 1

Context: ...(labels[1], trainer.eval_dataset.ys[1]))      def test_dynamic_shapes(self):         eval_dataset = DynamicShapesDatase...

[View in documentation](test_trainer.py_docs.md)

### `test_early_stopping_callback`

Occurrences: 1

Context: ..._train_epochs, sum(total_batch_samples))      def test_early_stopping_callback(self):         # early stopping stops training be...

[View in documentation](test_trainer.py_docs.md)

### `test_end_to_end_example`

Occurrences: 1

Context: ..._hpu     @require_torch_multi_accelerator     def test_end_to_end_example(self):         # Tests that `translation.py` will...

[View in documentation](test_trainer.py_docs.md)

### `test_eval_use_gather_object`

Occurrences: 1

Context: ...f.assertEqual(args_dict["dtype"], dtype)      def test_eval_use_gather_object(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_evaluate`

Occurrences: 1

Context: ...n(decreasing_lrs) > len(increasing_lrs))      def test_evaluate(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_evaluate_with_batch_eval_metrics`

Occurrences: 1

Context: ...(results["eval_accuracy"], expected_acc)      def test_evaluate_with_batch_eval_metrics(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_evaluation_iterable_dataset`

Occurrences: 1

Context: ...ata.dataloader._InfiniteConstantSampler)      def test_evaluation_iterable_dataset(self):         config = RegressionModelConfig(a=1...

[View in documentation](test_trainer.py_docs.md)

### `test_flos_extraction`

Occurrences: 1

Context: ...one(trainer.state.best_model_checkpoint)      def test_flos_extraction(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_fp16_full_eval`

Occurrences: 2

Context: ...torch_fp16     @require_torch_accelerator     def test_fp16_full_eval(self):         # this is a sensitive test so let'...

[View in documentation](test_trainer.py_docs.md)

### `test_fused_adam`

Occurrences: 1

Context: ...cted_kwargs)             trainer.train()      def test_fused_adam(self):         # Pretend that apex is installed a...

[View in documentation](test_trainer.py_docs.md)

### `test_fused_adam_no_apex`

Occurrences: 1

Context: ...  default_adam_kwargs,                 )      def test_fused_adam_no_apex(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_galore`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_adafactor`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_adafactor(self):         # These are the intervals of the p...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_adafactor_all_linear`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_adafactor_all_linear(self):         # These are the intervals of the p...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_adafactor_attention_only`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_adafactor_attention_only(self):         # These are the intervals of the p...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_adamw_8bit`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_adamw_8bit(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_extra_args`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_extra_args(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_layerwise`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_layerwise(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_layerwise_with_scheduler`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_layerwise_with_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_lr_display_with_scheduler`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_lr_display_with_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_lr_display_without_scheduler`

Occurrences: 1

Context: ...lore_torch     @require_torch_accelerator     def test_galore_lr_display_without_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_galore_matched_modules`

Occurrences: 1

Context: ...k this works         _ = trainer.train()      def test_galore_matched_modules(self):         regex_patterns = [r".*.attn.*", r"...

[View in documentation](test_trainer.py_docs.md)

### `test_get_eval_dataloader_with_persistent_workers`

Occurrences: 1

Context: ..._dataloader, second_dataloader_repeated)      def test_get_eval_dataloader_with_persistent_workers(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_get_eval_dataloader_without_persistent_workers`

Occurrences: 1

Context: ...ainer.train()         trainer.evaluate()      def test_get_eval_dataloader_without_persistent_workers(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_get_learning_rates`

Occurrences: 1

Context: ...get_num_trainable_parameters(), layer_1)      def test_get_learning_rates(self):         model = nn.Sequential(nn.Linear(12...

[View in documentation](test_trainer.py_docs.md)

### `test_get_num_trainable_parameters`

Occurrences: 1

Context: ...ndModelInspectionTest(unittest.TestCase):     def test_get_num_trainable_parameters(self):         model = nn.Sequential(nn.Linear(12...

[View in documentation](test_trainer.py_docs.md)

### `test_get_optimizer_group`

Occurrences: 1

Context: ...er.get_learning_rates(), [5e-05, 5e-05])      def test_get_optimizer_group(self):         model = nn.Sequential(nn.Linear(12...

[View in documentation](test_trainer.py_docs.md)

### `test_gradient_accumulation`

Occurrences: 1

Context: ...ax(diff_broken)} is not greater than 3")      def test_gradient_accumulation(self):         # Training with half the batch siz...

[View in documentation](test_trainer.py_docs.md)

### `test_gradient_accumulation_loss_alignment_with_loss_func`

Occurrences: 1

Context: ...ence {relative_diff} is not within 0.2")      def test_gradient_accumulation_loss_alignment_with_loss_func(self):         set_seed(42)          model_name =...

[View in documentation](test_trainer.py_docs.md)

### `test_gradient_accumulation_loss_alignment_with_model_loss`

Occurrences: 1

Context: ...er.model, alternate_seed=True)      @slow     def test_gradient_accumulation_loss_alignment_with_model_loss(self):         set_seed(42)          model_name =...

[View in documentation](test_trainer.py_docs.md)

### `test_gradient_checkpointing`

Occurrences: 1

Context: ... self.check_trained_model(trainer.model)      def test_gradient_checkpointing(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_grokadamw`

Occurrences: 1

Context: ..._grokadamw     @require_torch_accelerator     def test_grokadamw(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_hyperparameter_search`

Occurrences: 5

Context: ... self.batch_size = args.train_batch_size      def test_hyperparameter_search(self):         class MyTrialShortNamer(TrialShort...

[View in documentation](test_trainer.py_docs.md)

### `test_hyperparameter_search_backends`

Occurrences: 1

Context: ...terSearchBackendsTest(unittest.TestCase):     def test_hyperparameter_search_backends(self):         self.assertEqual(             list...

[View in documentation](test_trainer.py_docs.md)

### `test_hyperparameter_search_ray_client`

Occurrences: 1

Context: ...        self.ray_hyperparameter_search()      def test_hyperparameter_search_ray_client(self):         import ray         from ray.util.c...

[View in documentation](test_trainer.py_docs.md)

### `test_include_num_input_tokens_seen`

Occurrences: 1

Context: ... self.check_trained_model(trainer.model)      def test_include_num_input_tokens_seen(self):         model = AutoModelForSequenceClassi...

[View in documentation](test_trainer.py_docs.md)

### `test_init_with_offloaded_model`

Occurrences: 1

Context: ...       _ = trainer.predict(eval_dataset)      def test_init_with_offloaded_model(self):         # Test that Trainer can be initial...

[View in documentation](test_trainer.py_docs.md)

### `test_load_best_model_at_end`

Occurrences: 1

Context: ...rainer_state_are_the_same(state, state1)      def test_load_best_model_at_end(self):         total = int(self.n_epochs * 64 / s...

[View in documentation](test_trainer.py_docs.md)

### `test_load_best_model_from_safetensors`

Occurrences: 1

Context: ...ainer, "eval_loss", is_pretrained=False)      def test_load_best_model_from_safetensors(self):         total = int(self.n_epochs * 64 / s...

[View in documentation](test_trainer.py_docs.md)

### `test_load_best_model_with_save`

Occurrences: 1

Context: ...zer), "Failed to load updated tokenizer"      def test_load_best_model_with_save(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_trainer.py_docs.md)

### `test_log_level`

Occurrences: 1

Context: ....all(seen[expected.shape[0] :] == -100))      def test_log_level(self):         # testing only --log_level (--log_...

[View in documentation](test_trainer.py_docs.md)

### `test_logging_inf_nan_filter`

Occurrences: 1

Context: ...  torch.testing.assert_close(emb1, emb2)      def test_logging_inf_nan_filter(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_lomo`

Occurrences: 1

Context: ...quire_lomo     @require_torch_accelerator     def test_lomo(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_lr_scheduler_kwargs`

Occurrences: 1

Context: ...te_dict()["param_groups"][0]["lr"], 1.0)      def test_lr_scheduler_kwargs(self):         # test scheduler kwargs passed via...

[View in documentation](test_trainer.py_docs.md)

### `test_mem_cpu_alloc_delta`

Occurrences: 1

Context: ...(RegressionDataset()).metrics         check_func("test_mem_cpu_alloc_delta", metrics)         if backend_device_count(torch_...

[View in documentation](test_trainer.py_docs.md)

### `test_mem_gpu_alloc_delta`

Occurrences: 1

Context: ..._count(torch_device) > 0:             check_func("test_mem_gpu_alloc_delta", metrics)      def test_mem_metrics(self):      ...

[View in documentation](test_trainer.py_docs.md)

### `test_mem_metrics`

Occurrences: 1

Context: ...unc("test_mem_gpu_alloc_delta", metrics)      def test_mem_metrics(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_metric_for_best_model_behavior`

Occurrences: 1

Context: ...          total=total,                 )      def test_metric_for_best_model_behavior(self):         # Case 1: Metric name not provided...

[View in documentation](test_trainer.py_docs.md)

### `test_mixed_bf16`

Occurrences: 1

Context: ...torch_bf16     @require_torch_accelerator     def test_mixed_bf16(self):         # very basic test         with tem...

[View in documentation](test_trainer.py_docs.md)

### `test_mixed_fp16`

Occurrences: 1

Context: ...torch_fp16     @require_torch_accelerator     def test_mixed_fp16(self):         # very basic test         with tem...

[View in documentation](test_trainer.py_docs.md)

### `test_model_init`

Occurrences: 1

Context: ... self.check_trained_model(trainer.model)      def test_model_init(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_multiple_peft_adapters`

Occurrences: 1

Context: ...train_dataset)  # noqa      @require_peft     def test_multiple_peft_adapters(self):         from peft import LoraConfig, get_p...

[View in documentation](test_trainer.py_docs.md)

### `test_neftune`

Occurrences: 1

Context: ...s without errors         trainer.train()      def test_neftune(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_no_torchdistx_anyprecision_adamw`

Occurrences: 1

Context: ..._anyprecision_kwargs),                 )      def test_no_torchdistx_anyprecision_adamw(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_no_wd_param_group`

Occurrences: 1

Context: ...l(bf16_eval, fp32_init / 2, delta=5_000)      def test_no_wd_param_group(self):         model = nn.Sequential(TstLayer(128...

[View in documentation](test_trainer.py_docs.md)

### `test_num_batches_in_training_with_gradient_accumulation`

Occurrences: 1

Context: ...s))      @require_torch_multi_accelerator     def test_num_batches_in_training_with_gradient_accumulation(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_num_train_epochs_in_training`

Occurrences: 1

Context: ...tTrue(np.allclose(preds, 1.5 * x + 2.5))      def test_num_train_epochs_in_training(self):         # len(train_dl) < gradient_accumul...

[View in documentation](test_trainer.py_docs.md)

### `test_number_of_steps_in_training`

Occurrences: 1

Context: ...self.assertEqual(dict1[key], dict2[key])      def test_number_of_steps_in_training(self):         # Regular training has n_epochs * ...

[View in documentation](test_trainer.py_docs.md)

### `test_optim_supported`

Occurrences: 1

Context: ...nd(optim_test_params, skip_on_empty=True)     def test_optim_supported(self, optim: str, expected_cls, expected_kwargs):...

[View in documentation](test_trainer.py_docs.md)

### `test_peak_memory_usage`

Occurrences: 1

Context: ...e/src/accelerate/test_utils/scripts/external_deps/test_peak_memory_usage.py#L40C1-L73C68 class TorchTracemalloc:     def _...

[View in documentation](test_trainer.py_docs.md)

### `test_predict`

Occurrences: 1

Context: ...(results["eval_accuracy"], expected_acc)      def test_predict(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_predict_iterable_dataset`

Occurrences: 1

Context: ...(results["eval_accuracy"], expected_acc)      def test_predict_iterable_dataset(self):         config = RegressionModelConfig(a=1...

[View in documentation](test_trainer.py_docs.md)

### `test_predict_with_batch_eval_metrics`

Occurrences: 1

Context: ...n_loss, predict_loss, atol=1e-6, rtol=0)      def test_predict_with_batch_eval_metrics(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...(model.b.item(), trainer.model.b.item())      def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub_tags`

Occurrences: 1

Context: ...True, "No tensorboard log found in repo"      def test_push_to_hub_tags(self):         # Checks if `trainer.push_to_hub()...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub_with_revision`

Occurrences: 1

Context: ...t-trainer-tags" in model_card.data.tags)      def test_push_to_hub_with_revision(self):         # Checks if `trainer.push_to_hub()...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub_with_saves_each_epoch`

Occurrences: 1

Context: ...lure reason, possibly staging hub issue")     def test_push_to_hub_with_saves_each_epoch(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub_with_saves_each_n_steps`

Occurrences: 1

Context: ...ord.message for record in logs.records))      def test_push_to_hub_with_saves_each_n_steps(self):         num_gpus = max(1, backend_device_c...

[View in documentation](test_trainer.py_docs.md)

### `test_push_to_hub_with_tensorboard_logs`

Occurrences: 1

Context: ...pected_commits)      @require_tensorboard     def test_push_to_hub_with_tensorboard_logs(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_trainer.py_docs.md)

### `test_reduce_lr_on_plateau`

Occurrences: 1

Context: ...tEqual(trainer.lr_scheduler.cooldown, 2)      def test_reduce_lr_on_plateau(self):         # test the ReduceLROnPlateau sched...

[View in documentation](test_trainer.py_docs.md)

### `test_reduce_lr_on_plateau_args`

Occurrences: 1

Context: ...   self.assertEqual(step_lrs[-1], 1e-05)      def test_reduce_lr_on_plateau_args(self):         # test passed arguments for a cust...

[View in documentation](test_trainer.py_docs.md)

### `test_reproducible_training`

Occurrences: 2

Context: ...sting.assert_close(model.b, b, **kwargs)      def test_reproducible_training(self):         # Checks that training worked, mod...

[View in documentation](test_trainer.py_docs.md)

### `test_resume_from_interrupted_training`

Occurrences: 1

Context: ...           )             trainer.train()      def test_resume_from_interrupted_training(self):         """         Tests resuming trainin...

[View in documentation](test_trainer.py_docs.md)

### `test_resume_training_with_frozen_params`

Occurrences: 1

Context: ...      @require_torch_up_to_2_accelerators     def test_resume_training_with_frozen_params(self):         # This test will fail for more tha...

[View in documentation](test_trainer.py_docs.md)

### `test_resume_training_with_gradient_accumulation`

Occurrences: 1

Context: ...      @require_torch_up_to_2_accelerators     def test_resume_training_with_gradient_accumulation(self):         # This test will fail for more tha...

[View in documentation](test_trainer.py_docs.md)

### `test_resume_training_with_randomness`

Occurrences: 1

Context: ...ed to set `seedable_sampler=True`."     )     def test_resume_training_with_randomness(self):         # For more than 1 GPUs, since the ...

[View in documentation](test_trainer.py_docs.md)

### `test_resume_training_with_safe_checkpoint`

Occurrences: 1

Context: ...      @require_torch_up_to_2_accelerators     def test_resume_training_with_safe_checkpoint(self):         # This test will fail for more tha...

[View in documentation](test_trainer.py_docs.md)

### `test_resume_training_with_shard_checkpoint`

Occurrences: 1

Context: ...      @require_torch_up_to_2_accelerators     def test_resume_training_with_shard_checkpoint(self):         # This test will fail for more tha...

[View in documentation](test_trainer.py_docs.md)

### `test_rmsprop_bnb`

Occurrences: 1

Context: ...state, state1)      @require_bitsandbytes     def test_rmsprop_bnb(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_rmsprop_bnb_32bit`

Occurrences: 1

Context: ...rainer.train()      @require_bitsandbytes     def test_rmsprop_bnb_32bit(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_rmsprop_bnb_8bit`

Occurrences: 1

Context: ...rainer.train()      @require_bitsandbytes     def test_rmsprop_bnb_8bit(self):         config = GPT2Config(vocab_size=100...

[View in documentation](test_trainer.py_docs.md)

### `test_run_seq2seq_double_train_wrap_once`

Occurrences: 1

Context: ...me"      @require_torch_multi_accelerator     def test_run_seq2seq_double_train_wrap_once(self):         # test that we don't wrap the mode...

[View in documentation](test_trainer.py_docs.md)

### `test_safe_checkpoints`

Occurrences: 1

Context: ...n_epochs * 64 / self.batch_size), False)      def test_safe_checkpoints(self):         for save_safetensors in [True, Fal...

[View in documentation](test_trainer.py_docs.md)

### `test_save_best_checkpoint`

Occurrences: 1

Context: ...dding="max_length").input_ids,         )      def test_save_best_checkpoint(self):         freq = int(64 / self.batch_size)  ...

[View in documentation](test_trainer.py_docs.md)

### `test_save_checkpoints`

Occurrences: 1

Context: ...elf.assertNotIn(log_info_string, cl.out)      def test_save_checkpoints(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_trainer.py_docs.md)

### `test_save_collator_tokenizer_by_default`

Occurrences: 1

Context: ...e_weights=save_safetensors             )      def test_save_collator_tokenizer_by_default(self):         class FakeCollator:             de...

[View in documentation](test_trainer.py_docs.md)

### `test_schedulefree_adam`

Occurrences: 1

Context: ...hedulefree     @require_torch_accelerator     def test_schedulefree_adam(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_schedulefree_radam`

Occurrences: 1

Context: ...hedulefree     @require_torch_accelerator     def test_schedulefree_radam(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_sentence`

Occurrences: 6

Context: ... equal by comparing their encoded outputs         test_sentence = "This is a test sentence"         self.assertLi...

[View in documentation](test_trainer.py_docs.md)

### `test_special_token_alignment`

Occurrences: 1

Context: ...pdir)) == trainer.state.global_step // 2      def test_special_token_alignment(self):         """         Tests that special tok...

[View in documentation](test_trainer.py_docs.md)

### `test_stable_adamw`

Occurrences: 1

Context: ...rch_optimi     @require_torch_accelerator     def test_stable_adamw(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_stable_adamw_extra_args`

Occurrences: 1

Context: ...rch_optimi     @require_torch_accelerator     def test_stable_adamw_extra_args(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_stable_adamw_lr_display_with_scheduler`

Occurrences: 1

Context: ...rch_optimi     @require_torch_accelerator     def test_stable_adamw_lr_display_with_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_stable_adamw_lr_display_without_scheduler`

Occurrences: 1

Context: ...rch_optimi     @require_torch_accelerator     def test_stable_adamw_lr_display_without_scheduler(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_stable_adamw_trainer_adamw_args`

Occurrences: 1

Context: ...rch_optimi     @require_torch_accelerator     def test_stable_adamw_trainer_adamw_args(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_tf32`

Occurrences: 1

Context: ...require_torch_gpu     @require_torch_tf32     def test_tf32(self):         # very basic test         with tem...

[View in documentation](test_trainer.py_docs.md)

### `test_torch_compile_eval`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_torch_compile_eval(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_torch_compile_loss_func_compatibility`

Occurrences: 1

Context: ... 10)      @pytest.mark.torch_compile_test     def test_torch_compile_loss_func_compatibility(self):         config = LlamaConfig(vocab_size=10...

[View in documentation](test_trainer.py_docs.md)

### `test_torch_compile_train`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_torch_compile_train(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_trainer.py_docs.md)

### `test_train_and_eval_dataloaders`

Occurrences: 1

Context: ...any_loss_nan_or_inf(log_history_filter))      def test_train_and_eval_dataloaders(self):         if torch_device == "cuda":        ...

[View in documentation](test_trainer.py_docs.md)

### `test_train_and_predict_loss_parity`

Occurrences: 1

Context: ...(labels[1], trainer.eval_dataset.ys[1]))      def test_train_and_predict_loss_parity(self):         """         Tests that the loss co...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_eval_lm`

Occurrences: 1

Context: ...tIn("eval_data2_loss", result)      @slow     def test_trainer_eval_lm(self):         MODEL_ID = "distilbert/distilrober...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_eval_mrpc`

Occurrences: 1

Context: ..._safetensors                 )      @slow     def test_trainer_eval_mrpc(self):         MODEL_ID = "google-bert/bert-base-...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_eval_multiple`

Occurrences: 1

Context: ...Less(result["eval_loss"], 0.2)      @slow     def test_trainer_eval_multiple(self):         MODEL_ID = "openai-community/gpt2"...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_saves_feature_extractor`

Occurrences: 1

Context: ...t(), reloaded_image_processor.to_dict())      def test_trainer_saves_feature_extractor(self):         MODEL_ID = "facebook/wav2vec2-base...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_saves_image_processor`

Occurrences: 1

Context: ...input_ids,         )      @require_vision     def test_trainer_saves_image_processor(self):         MODEL_ID = "openai/clip-vit-base-p...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_saves_processor`

Occurrences: 1

Context: ...extractor.to_dict())      @require_vision     def test_trainer_saves_processor(self):         MODEL_ID = "openai/clip-vit-base-p...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_saves_tokenizer`

Occurrences: 1

Context: ...       _ = trainer.predict(eval_dataset)      def test_trainer_saves_tokenizer(self):         MODEL_ID = "google-bert/bert-base-...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_with_datasets`

Occurrences: 1

Context: ...odel(trainer.model, alternate_seed=True)      def test_trainer_with_datasets(self):         np.random.seed(42)         x = np....

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_works_with_dict`

Occurrences: 1

Context: ... self.batch_size = args.train_batch_size      def test_trainer_works_with_dict(self):         # Edge case because Apex with mode...

[View in documentation](test_trainer.py_docs.md)

### `test_trainer_works_without_model_config`

Occurrences: 1

Context: ...ig.bos_token_id, tokenizer.bos_token_id)      def test_trainer_works_without_model_config(self):         """         Tests that models with...

[View in documentation](test_trainer.py_docs.md)

### `test_training_arguments_are_left_untouched`

Occurrences: 1

Context: ...args, train_dataset=RegressionDataset())      def test_training_arguments_are_left_untouched(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_trainer.py_docs.md)

### `test_training_iterable_dataset`

Occurrences: 1

Context: ...      self.assertEqual(len(dataset), 31)      def test_training_iterable_dataset(self):         config = RegressionModelConfig()  ...

[View in documentation](test_trainer.py_docs.md)

### `test_training_loss`

Occurrences: 1

Context: ...ave not been updated",                 )      def test_training_loss(self):         n_gpus = max(1, backend_device_cou...

[View in documentation](test_trainer.py_docs.md)

### `test_training_with_resume_from_checkpoint_false`

Occurrences: 1

Context: ...com/huggingface/transformers/issues/12970     def test_training_with_resume_from_checkpoint_false(self):         train_dataset = RegressionDataset(...

[View in documentation](test_trainer.py_docs.md)

### `test_use_liger_kernel_custom_config_patching`

Occurrences: 1

Context: ...rm.__repr__())      @require_liger_kernel     def test_use_liger_kernel_custom_config_patching(self):         # Ensure any monkey patching is cl...

[View in documentation](test_trainer.py_docs.md)

### `test_use_liger_kernel_custom_config_trainer`

Occurrences: 1

Context: ...n_multi_accelerator  # don't work with DP     def test_use_liger_kernel_custom_config_trainer(self):         # Ensure any monkey patching is cl...

[View in documentation](test_trainer.py_docs.md)

### `test_use_liger_kernel_patching`

Occurrences: 1

Context: ...ader_repeated)      @require_liger_kernel     def test_use_liger_kernel_patching(self):         # Ensure any monkey patching is cl...

[View in documentation](test_trainer.py_docs.md)

### `test_use_liger_kernel_trainer`

Occurrences: 1

Context: ...n_multi_accelerator  # Don't work with DP     def test_use_liger_kernel_trainer(self):         # Ensure any monkey patching is cl...

[View in documentation](test_trainer.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...66fb7848892519e804688cb4ae981aacbe/src/accelerate/test_utils/scripts/external_deps/test_peak_memory_usage.py#L...

[View in documentation](test_trainer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._HYPERPARAMETER_SEARCH_BACKENDS from transformers.testing_utils import (     ENDPOINT_STAGING,     TOKEN,     USE...

[View in documentation](test_trainer.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...ame="mrpc", data_dir=f"{get_tests_dir()}/fixtures/tests_samples/MRPC", overwrite_cache=True         )         eva...

[View in documentation](test_trainer.py_docs.md)

### `tiny_llama`

Occurrences: 67

Context: ...m_hidden_layers=3, num_attention_heads=4)         tiny_llama = LlamaForCausalLM(config)          x = torch.ran...

[View in documentation](test_trainer.py_docs.md)

### `tiny_model`

Occurrences: 14

Context: ...        # loading and let torch throw the         tiny_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_trainer.py_docs.md)

### `tmp_dir`

Occurrences: 318

Context: ...ize         with tempfile.TemporaryDirectory() as tmp_dir:             trainer = get_regression_trainer(lea...

[View in documentation](test_trainer.py_docs.md)

### `tmp_repo`

Occurrences: 14

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             output_dir_name = tmp_repo.repo_name...

[View in documentation](test_trainer.py_docs.md)

### `to_dict`

Occurrences: 13

Context: ...mp_dir, report_to=[])         dict1, dict2 = args.to_dict(), trainer.args.to_dict()         for key in dict...

[View in documentation](test_trainer.py_docs.md)

### `tokenize_function`

Occurrences: 6

Context: ... > 0)      # Define tokenization function     def tokenize_function(examples):         tokenized = tokenizer(examples...

[View in documentation](test_trainer.py_docs.md)

### `tokenized_dataset`

Occurrences: 10

Context: ... tokenization and remove original text column     tokenized_dataset = dataset.map(tokenize_function, batched=True, re...

[View in documentation](test_trainer.py_docs.md)

### `tokenized_dataset_no_mask`

Occurrences: 2

Context: ...         # 2. Test without attention_mask         tokenized_dataset_no_mask = {k: v for k, v in tokenized_dataset_with_mask.i...

[View in documentation](test_trainer.py_docs.md)

### `tokenized_dataset_with_mask`

Occurrences: 6

Context: ...])          # 1. Test with attention_mask         tokenized_dataset_with_mask = tokenizer(sentences, truncation=True, padding="...

[View in documentation](test_trainer.py_docs.md)

### `tokenized_datasets`

Occurrences: 2

Context: ...p.int64)             return model_inputs          tokenized_datasets = dataset.map(_tokenize_function, batched=True)  ...

[View in documentation](test_trainer.py_docs.md)

### `tokenizer_no_pad`

Occurrences: 3

Context: ...    # 3. Test with no padding information         tokenizer_no_pad = AutoTokenizer.from_pretrained("bert-base-cased"...

[View in documentation](test_trainer.py_docs.md)

### `torch`

Occurrences: 124

Context: ...  if is_torch_available():     import safetensors.torch     import torch     from torch import nn     fro...

[View in documentation](test_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 4

Context: ...   import torch     from torch import nn     from torch.utils.data import IterableDataset      import transformers.o...

[View in documentation](test_trainer.py_docs.md)

### `torch_compile`

Occurrences: 3

Context: ...       per_device_train_batch_size=2,             torch_compile=True,             max_steps=1,  # compile happens...

[View in documentation](test_trainer.py_docs.md)

### `torch_compile_test`

Occurrences: 4

Context: ...l(train_output.global_step, 10)      @pytest.mark.torch_compile_test     def test_torch_compile_loss_func_compatibilit...

[View in documentation](test_trainer.py_docs.md)

### `torch_device`

Occurrences: 26

Context: ...rst,     run_test_using_subprocess,     slow,     torch_device, ) from transformers.trainer_utils import PREFIX_...

[View in documentation](test_trainer.py_docs.md)

### `torch_dtype`

Occurrences: 2

Context: ...nt64",             "bool",         ]:             torch_dtype = getattr(torch, dtype)             with tempfile...

[View in documentation](test_trainer.py_docs.md)

### `torch_rand`

Occurrences: 2

Context: ...            if self.random_torch:                 torch_rand = torch.randn(1).squeeze()             np_rand = ...

[View in documentation](test_trainer.py_docs.md)

### `torchao.optim`

Occurrences: 1

Context: ...    )     if is_torchao_available():         from torchao.optim import AdamW4bit, AdamW8bit          optim_test_p...

[View in documentation](test_trainer.py_docs.md)

### `torchdistx`

Occurrences: 13

Context: ...     if is_torchdistx_available():         import torchdistx          optim_test_params.append(             ( ...

[View in documentation](test_trainer.py_docs.md)

### `total_batch_samples`

Occurrences: 3

Context: ...p_dir,                     )                      total_batch_samples = []                      def wrap_get_batch_samp...

[View in documentation](test_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...  self.assertEqual(trainer.get_train_dataloader().total_batch_size, 16 * n_gpu)         trainer = get_regression_tra...

[View in documentation](test_trainer.py_docs.md)

### `total_flos`

Occurrences: 2

Context: ...tor.unwrap_model(wrapped_model_to_check).config, "total_flos", 0), 0                 )              # with pla...

[View in documentation](test_trainer.py_docs.md)

### `total_tokens`

Occurrences: 4

Context: ...r log in cm.output)                 )             total_tokens = input_ids.numel()             self.assertEqual(...

[View in documentation](test_trainer.py_docs.md)

### `train_batch_size`

Occurrences: 8

Context: ...# simulate OOM on the first step         if state.train_batch_size >= self.batch_size_limit:             raise Runti...

[View in documentation](test_trainer.py_docs.md)

### `train_dataset`

Occurrences: 219

Context: ...args.get("gradient_checkpointing", False)         train_dataset = RegressionDataset(length=train_len, label_names...

[View in documentation](test_trainer.py_docs.md)

### `train_dl`

Occurrences: 3

Context: ...f):         # Regular training has n_epochs * len(train_dl) steps         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_trainer.py_docs.md)

### `train_len`

Occurrences: 21

Context: ...        b=0,         double_output=False,         train_len=64,         eval_len=64,         pretrained=True,...

[View in documentation](test_trainer.py_docs.md)

### `train_loss`

Occurrences: 8

Context: ...n_samples_per_second", "train_steps_per_second", "train_loss"]         for log, log1 in zip(log_history, log_h...

[View in documentation](test_trainer.py_docs.md)

### `train_mem_cpu_alloc_delta`

Occurrences: 1

Context: ...em_cpu_alloc_delta", metrics)         check_func("train_mem_cpu_alloc_delta", metrics)         if backend_device_count(torch_...

[View in documentation](test_trainer.py_docs.md)

### `train_mem_gpu_alloc_delta`

Occurrences: 1

Context: ...pu_alloc_delta", metrics)             check_func("train_mem_gpu_alloc_delta", metrics)          metrics = trainer.evaluate() ...

[View in documentation](test_trainer.py_docs.md)

### `train_micro_batch_size_per_gpu`

Occurrences: 1

Context: ...     "train_batch_size": "auto",                 "train_micro_batch_size_per_gpu": "auto",             }          args = Regressio...

[View in documentation](test_trainer.py_docs.md)

### `train_output`

Occurrences: 13

Context: ...er(learning_rate=0.1, output_dir=tmp_dir)         train_output = trainer.train()         self.assertEqual(train_...

[View in documentation](test_trainer.py_docs.md)

### `train_runtime`

Occurrences: 1

Context: ...ertEqual(state, state1)         skip_log_keys = ["train_runtime", "train_samples_per_second", "train_steps_per_se...

[View in documentation](test_trainer.py_docs.md)

### `train_samples_per_second`

Occurrences: 1

Context: ...tate1)         skip_log_keys = ["train_runtime", "train_samples_per_second", "train_steps_per_second", "train_loss"]        ...

[View in documentation](test_trainer.py_docs.md)

### `train_steps_per_second`

Occurrences: 1

Context: ... = ["train_runtime", "train_samples_per_second", "train_steps_per_second", "train_loss"]         for log, log1 in zip(log_...

[View in documentation](test_trainer.py_docs.md)

### `trainer_initial`

Occurrences: 2

Context: ...tep 2 to simulate interruption         )          trainer_initial = Trainer(             model=model,             a...

[View in documentation](test_trainer.py_docs.md)

### `trainer_pt_utils`

Occurrences: 1

Context: ...        TrainerState,     )     from transformers.trainer_pt_utils import AcceleratorConfig  if is_datasets_availabl...

[View in documentation](test_trainer.py_docs.md)

### `trainer_resumed`

Occurrences: 3

Context: ...s=1,             report_to=[],         )          trainer_resumed = Trainer(             model=model,             a...

[View in documentation](test_trainer.py_docs.md)

### `trainer_state`

Occurrences: 7

Context: ...ining_args.bin", "optimizer.pt", "scheduler.pt", "trainer_state.json"]         if is_pretrained:             file...

[View in documentation](test_trainer.py_docs.md)

### `trainer_state.json`

Occurrences: 5

Context: ...ining_args.bin", "optimizer.pt", "scheduler.pt", "trainer_state.json"]         if is_pretrained:             file_list...

[View in documentation](test_trainer.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_utils import PREFIX_CHECKPOINT_DIR, HPSearchBackend, ch...

[View in documentation](test_trainer.py_docs.md)

### `training_args`

Occurrences: 14

Context: ...end, check_target_module_exists from transformers.training_args import OptimizerNames from transformers.utils imp...

[View in documentation](test_trainer.py_docs.md)

### `training_args_initial`

Occurrences: 2

Context: ..._initial = self.get_auto_remove_tmp_dir()         training_args_initial = TrainingArguments(             output_dir=outpu...

[View in documentation](test_trainer.py_docs.md)

### `training_args_resumed`

Occurrences: 2

Context: ...umed training should run for 1 more step.         training_args_resumed = TrainingArguments(             output_dir=outpu...

[View in documentation](test_trainer.py_docs.md)

### `training_loss`

Occurrences: 2

Context: ...train()             original_train_loss = metrics.training_loss              trainer = get_regression_trainer(tor...

[View in documentation](test_trainer.py_docs.md)

### `training_step`

Occurrences: 2

Context: ..."""         Tests that the loss computed during a training_step is the same as the one computed during prediction...

[View in documentation](test_trainer.py_docs.md)

### `training_steps`

Occurrences: 3

Context: ...ks for a simple language modeling example         training_steps = 10         resume_from_step = 8         with te...

[View in documentation](test_trainer.py_docs.md)

### `transformers`

Occurrences: 23

Context: ...les from parameterized import parameterized  from transformers import (     AutoFeatureExtractor,     AutoImageP...

[View in documentation](test_trainer.py_docs.md)

### `transformers.hyperparameter_search`

Occurrences: 1

Context: ...orch_available,     logging,     set_seed, ) from transformers.hyperparameter_search import ALL_HYPERPARAMETER_SEARCH_BACKENDS from tr...

[View in documentation](test_trainer.py_docs.md)

### `transformers.models.llama`

Occurrences: 5

Context: ...eaned up for subsequent tests         with patch("transformers.models.llama.modeling_llama"):             from liger_kernel.t...

[View in documentation](test_trainer.py_docs.md)

### `transformers.optimization`

Occurrences: 3

Context: ...rch.utils.data import IterableDataset      import transformers.optimization     from transformers import (         AutoModelF...

[View in documentation](test_trainer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ch import ALL_HYPERPARAMETER_SEARCH_BACKENDS from transformers.testing_utils import (     ENDPOINT_STAGING,     TOKEN,     USE...

[View in documentation](test_trainer.py_docs.md)

### `transformers.trainer_pt_utils`

Occurrences: 1

Context: ...    Trainer,         TrainerState,     )     from transformers.trainer_pt_utils import AcceleratorConfig  if is_datasets_availabl...

[View in documentation](test_trainer.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...ng_subprocess,     slow,     torch_device, ) from transformers.trainer_utils import PREFIX_CHECKPOINT_DIR, HPSearchBackend, ch...

[View in documentation](test_trainer.py_docs.md)

### `transformers.training_args`

Occurrences: 1

Context: ... HPSearchBackend, check_target_module_exists from transformers.training_args import OptimizerNames from transformers.utils imp...

[View in documentation](test_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...sformers.training_args import OptimizerNames from transformers.utils import (     SAFE_WEIGHTS_INDEX_NAME,     SAFE_WE...

[View in documentation](test_trainer.py_docs.md)

### `transformers.utils.hp_naming`

Occurrences: 1

Context: ...ao_available,     is_torchdistx_available, ) from transformers.utils.hp_naming import TrialShortNamer   if torch_device == "hpu"...

[View in documentation](test_trainer.py_docs.md)

### `tune`

Occurrences: 3

Context: ... def hp_space(trial):             from ray import tune              return {                 "a": tune.r...

[View in documentation](test_trainer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import product from pathlib import Path from typing import Any from unittest.mock import Mock, patch ...

[View in documentation](test_trainer.py_docs.md)

### `unittest`

Occurrences: 13

Context: ...port subprocess import sys import tempfile import unittest from functools import partial from itertools impo...

[View in documentation](test_trainer.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...m pathlib import Path from typing import Any from unittest.mock import Mock, patch  import numpy as np import pyt...

[View in documentation](test_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...lf.assertEqual(trainer.model, trainer.accelerator.unwrap_model(wrapped_model_to_check))                 self.ass...

[View in documentation](test_trainer.py_docs.md)

### `up_proj`

Occurrences: 6

Context: ....lm_head",             "model.transformer.h.0.mlp.up_proj",         ]         expected_values = [False, Tru...

[View in documentation](test_trainer.py_docs.md)

### `update_proj_gap`

Occurrences: 2

Context: ...="galore_adamw",             optim_args="rank=64, update_proj_gap=100, scale=0.10",             optim_target_module...

[View in documentation](test_trainer.py_docs.md)

### `updated_best_run`

Occurrences: 4

Context: ...gs["sweep_id"] = best_run.run_summary             updated_best_run = trainer.hyperparameter_search(**sweep_kwargs)  ...

[View in documentation](test_trainer.py_docs.md)

### `updated_hp_keys`

Occurrences: 2

Context: ...un.run_summary, best_run.run_summary)             updated_hp_keys = set(updated_best_run.hyperparameters.keys())   ...

[View in documentation](test_trainer.py_docs.md)

### `upper_bound_pm`

Occurrences: 6

Context: ...en we know there might be a bug somewhere         upper_bound_pm = 700         lower_bound_pm = 650          confi...

[View in documentation](test_trainer.py_docs.md)

### `use_configured_state`

Occurrences: 2

Context: ...rguments(output_dir=tmp_dir, accelerator_config={"use_configured_state": True})                 self.assertIn("Please de...

[View in documentation](test_trainer.py_docs.md)

### `use_cpu`

Occurrences: 4

Context: ...ng_steps=5,             max_steps=10,             use_cpu=True,         )         trainer = Trainer(tiny_mo...

[View in documentation](test_trainer.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...kenizer = AutoTokenizer.from_pretrained(MODEL_ID, use_fast=False)          with tempfile.TemporaryDirectory(...

[View in documentation](test_trainer.py_docs.md)

### `use_kahan_summation`

Occurrences: 1

Context: ...  }      default_anyprecision_kwargs = {         "use_kahan_summation": False,         "momentum_dtype": torch.float32,...

[View in documentation](test_trainer.py_docs.md)

### `use_liger_kernel`

Occurrences: 4

Context: ...  self.get_auto_remove_tmp_dir(),                 use_liger_kernel=True,             )             Trainer(tiny_llam...

[View in documentation](test_trainer.py_docs.md)

### `use_reentrant`

Occurrences: 1

Context: ...,                 gradient_checkpointing_kwargs={"use_reentrant": False},                 output_dir=tmp_dir,    ...

[View in documentation](test_trainer.py_docs.md)

### `use_scaler`

Occurrences: 3

Context: ...eq, total, is_pretrained=True, safe_weights=True, use_scaler=False     ):         weights_file = WEIGHTS_NAME ...

[View in documentation](test_trainer.py_docs.md)

### `use_seedable_sampler`

Occurrences: 9

Context: ...             self.assertEqual(trainer.accelerator.use_seedable_sampler, True)             # gradient accumulation kwargs...

[View in documentation](test_trainer.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...             target_modules=["q_proj", "k_proj", "v_proj"],             lora_dropout=0.05,             bia...

[View in documentation](test_trainer.py_docs.md)

### `valid_org`

Occurrences: 4

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             wit...

[View in documentation](test_trainer.py_docs.md)

### `variance_dtype`

Occurrences: 1

Context: ...        "momentum_dtype": torch.float32,         "variance_dtype": torch.float32,         "compensation_buffer_dty...

[View in documentation](test_trainer.py_docs.md)

### `vocab_size`

Occurrences: 57

Context: ...f memory.")   def ForCausalLMLoss(logits, labels, vocab_size, num_items_in_batch, disable_num_items_in_batch=F...

[View in documentation](test_trainer.py_docs.md)

### `warmup_init`

Occurrences: 1

Context: ...ters(), scale_parameter=True, relative_step=True, warmup_init=True, lr=None             )             lr_schedu...

[View in documentation](test_trainer.py_docs.md)

### `warmup_steps`

Occurrences: 6

Context: ...               learning_rate=0.2,                 warmup_steps=num_warmup_steps,                 report_to="none...

[View in documentation](test_trainer.py_docs.md)

### `wd_names`

Occurrences: 3

Context: ...er.create_optimizer_and_scheduler(10)             wd_names = ['0.linear1.weight', '0.linear2.weight', '1.0.l...

[View in documentation](test_trainer.py_docs.md)

### `wd_params`

Occurrences: 2

Context: ...', '1.1.linear2.weight']  # fmt: skip             wd_params = [p for n, p in model.named_parameters() if n in...

[View in documentation](test_trainer.py_docs.md)

### `weight_decay`

Occurrences: 3

Context: ...ng_rate,             logging_steps=5,             weight_decay=0.001,             adam_beta1=0.89,             a...

[View in documentation](test_trainer.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...eys))         ]         index = {"metadata": {}, "weight_map": {key: shard_files[i] for i, key in enumerate(ke...

[View in documentation](test_trainer.py_docs.md)

### `weights_file`

Occurrences: 6

Context: ...afe_weights=True, use_scaler=False     ):         weights_file = WEIGHTS_NAME if not safe_weights else SAFE_WEIG...

[View in documentation](test_trainer.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...orch.load(os.path.join(checkpoint, WEIGHTS_NAME), weights_only=True)             else:                 state_dic...

[View in documentation](test_trainer.py_docs.md)

### `wrap_get_batch_samples`

Occurrences: 2

Context: ...total_batch_samples = []                      def wrap_get_batch_samples(fn):                         def wrapped_fn(epoch...

[View in documentation](test_trainer.py_docs.md)

### `wrapped_fn`

Occurrences: 2

Context: ...et_batch_samples(fn):                         def wrapped_fn(epoch_iterator, num_batches, device):            ...

[View in documentation](test_trainer.py_docs.md)

### `wrapped_model_to_check`

Occurrences: 3

Context: ...              def assert_flos_extraction(trainer, wrapped_model_to_check):                 self.assertEqual(trainer.model,...

[View in documentation](test_trainer.py_docs.md)

### `zero_optimization`

Occurrences: 1

Context: ...1, 2]:             deepspeed = {                 "zero_optimization": {                     "stage": stage,          ...

[View in documentation](test_trainer.py_docs.md)

