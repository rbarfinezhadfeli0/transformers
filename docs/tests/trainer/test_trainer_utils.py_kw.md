# Keywords: test_trainer_utils.py

**File**: `tests/trainer/test_trainer_utils.py`
**Keywords extracted**: 132

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ... from transformers.tokenization_utils_base import BatchEncoding     from transformers.trainer_pt_utils import (  ...

[View in documentation](test_trainer_utils.py_docs.md)

### `DistributedLengthGroupedSampler`

Occurrences: 3

Context: ...om transformers.trainer_pt_utils import (         DistributedLengthGroupedSampler,         DistributedSamplerWithLoop,         Eval...

[View in documentation](test_trainer_utils.py_docs.md)

### `DistributedSamplerWithLoop`

Occurrences: 3

Context: ...         DistributedLengthGroupedSampler,         DistributedSamplerWithLoop,         EvalLoopContainer,         IterableDatas...

[View in documentation](test_trainer_utils.py_docs.md)

### `EvalLoopContainer`

Occurrences: 6

Context: ...pler,         DistributedSamplerWithLoop,         EvalLoopContainer,         IterableDatasetShard,         LabelSmoot...

[View in documentation](test_trainer_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_trainer_utils.py_docs.md)

### `IterableDataset`

Occurrences: 3

Context: ... torch import nn     from torch.utils.data import IterableDataset      from transformers.modeling_outputs import Se...

[View in documentation](test_trainer_utils.py_docs.md)

### `IterableDatasetShard`

Occurrences: 4

Context: ...mplerWithLoop,         EvalLoopContainer,         IterableDatasetShard,         LabelSmoother,         LengthGroupedSamp...

[View in documentation](test_trainer_utils.py_docs.md)

### `LabelSmoother`

Occurrences: 3

Context: ...pContainer,         IterableDatasetShard,         LabelSmoother,         LengthGroupedSampler,         ShardSampl...

[View in documentation](test_trainer_utils.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...dden_size, hidden_size)             self.ln1 = nn.LayerNorm(hidden_size)             self.linear2 = nn.Linear...

[View in documentation](test_trainer_utils.py_docs.md)

### `LengthGroupedSampler`

Occurrences: 4

Context: ...rableDatasetShard,         LabelSmoother,         LengthGroupedSampler,         ShardSampler,         get_parameter_name...

[View in documentation](test_trainer_utils.py_docs.md)

### `MockConfig`

Occurrences: 2

Context: ...fig with multi-label classification         class MockConfig:             problem_type = "multi_label_classifi...

[View in documentation](test_trainer_utils.py_docs.md)

### `MockLogger`

Occurrences: 2

Context: ...test_remove_columns_collator(self):         class MockLogger:             def __init__(self) -> None:         ...

[View in documentation](test_trainer_utils.py_docs.md)

### `MockModel`

Occurrences: 2

Context: ...ype = "multi_label_classification"          class MockModel(nn.Module):             def __init__(self):      ...

[View in documentation](test_trainer_utils.py_docs.md)

### `ModelWithRMSNorm`

Occurrences: 2

Context: ...arameter(torch.zeros(hidden_size))          class ModelWithRMSNorm(nn.Module):             def __init__(self):      ...

[View in documentation](test_trainer_utils.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...:         model = nn.Sequential(TstLayer(128), nn.ModuleList([TstLayer(128), TstLayer(128)]))         # fmt: o...

[View in documentation](test_trainer_utils.py_docs.md)

### `RMSNorm`

Occurrences: 2

Context: ..._get_parameter_names_rmsnorm(self):         class RMSNorm(nn.Module):             def __init__(self, hidden...

[View in documentation](test_trainer_utils.py_docs.md)

### `RandomIterableDataset`

Occurrences: 2

Context: ...    return self.ln2(x + h + self.bias)      class RandomIterableDataset(IterableDataset):         # For testing, an itera...

[View in documentation](test_trainer_utils.py_docs.md)

### `RemoveColumnsCollator`

Occurrences: 2

Context: ...uire_torch from transformers.trainer_utils import RemoveColumnsCollator, find_executable_batch_size from transformers.uti...

[View in documentation](test_trainer_utils.py_docs.md)

### `RuntimeError`

Occurrences: 3

Context: ...        if batch_size > 16:                 raise RuntimeError("CUDA out of memory.")          mock_training_loo...

[View in documentation](test_trainer_utils.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...et      from transformers.modeling_outputs import SequenceClassifierOutput     from transformers.tokenization_utils_base imp...

[View in documentation](test_trainer_utils.py_docs.md)

### `ShardSampler`

Occurrences: 4

Context: ...elSmoother,         LengthGroupedSampler,         ShardSampler,         get_parameter_names,         numpy_pad_a...

[View in documentation](test_trainer_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...   @require_torch class TrainerUtilsTest(unittest.TestCase):     def test_label_smoothing(self):         eps...

[View in documentation](test_trainer_utils.py_docs.md)

### `Trainer`

Occurrences: 3

Context: ...ngs  import numpy as np  from transformers import Trainer, TrainingArguments from transformers.data.data_co...

[View in documentation](test_trainer_utils.py_docs.md)

### `TrainerUtilsTest`

Occurrences: 1

Context: ...top = number < self.p_stop   @require_torch class TrainerUtilsTest(unittest.TestCase):     def test_label_smoothing(...

[View in documentation](test_trainer_utils.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...rt numpy as np  from transformers import Trainer, TrainingArguments from transformers.data.data_collator import defau...

[View in documentation](test_trainer_utils.py_docs.md)

### `TstLayer`

Occurrences: 4

Context: ...      torch_pad_and_concatenate,     )      class TstLayer(nn.Module):         def __init__(self, hidden_siz...

[View in documentation](test_trainer_utils.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...    )      class TstLayer(nn.Module):         def __init__(self, hidden_size):             super().__init__(...

[View in documentation](test_trainer_utils.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...  self.generator = torch.Generator()          def __iter__(self):             count = 0             stop = F...

[View in documentation](test_trainer_utils.py_docs.md)

### `array_equal`

Occurrences: 1

Context: ...tenate(array1, array2)         self.assertTrue(np.array_equal(np.array([1.0, 2.0]), result))          tensor1 =...

[View in documentation](test_trainer_utils.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ... epsilon * log_probs.mean()         torch.testing.assert_close(label_smoothed_loss, expected_loss)          # Wi...

[View in documentation](test_trainer_utils.py_docs.md)

### `auto_find_batch_size`

Occurrences: 3

Context: ...ind_executable_batch_size(starting_batch_size=64, auto_find_batch_size=True)         def mock_training_loop_function(bat...

[View in documentation](test_trainer_utils.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ...test_distributed_sampler_with_loop(self):         batch_size = 16         for length in [23, 64, 123]:        ...

[View in documentation](test_trainer_utils.py_docs.md)

### `batch_sizes`

Occurrences: 8

Context: ...    def test_executable_batch_size(self):         batch_sizes = []          @find_executable_batch_size(startin...

[View in documentation](test_trainer_utils.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...and disable label smoothing         with warnings.catch_warnings(record=True) as w:             warnings.simplefil...

[View in documentation](test_trainer_utils.py_docs.md)

### `check_iterable_dataset_shard`

Occurrences: 5

Context: ...]), set(total[: (len(total) - length)]))      def check_iterable_dataset_shard(self, dataset, batch_size, drop_last, num_process...

[View in documentation](test_trainer_utils.py_docs.md)

### `check_shard_sampler`

Occurrences: 5

Context: ...en(shard) for shard in expected_shards])      def check_shard_sampler(self, dataset, batch_size, drop_last, num_process...

[View in documentation](test_trainer_utils.py_docs.md)

### `concat_container`

Occurrences: 8

Context: ..., 2, 3]), torch.ones([4, 6])),         ]          concat_container = EvalLoopContainer(do_nested_concat=True, paddin...

[View in documentation](test_trainer_utils.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_trainer_utils.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ... num_labels, (4, 5))         loss = nn.functional.cross_entropy(random_logits.view(-1, num_labels), random_labels...

[View in documentation](test_trainer_utils.py_docs.md)

### `current_shard`

Occurrences: 4

Context: ...) * 4)         expected_shards = [[], []]         current_shard = 0         for i in range(0, 96, 4):            ...

[View in documentation](test_trainer_utils.py_docs.md)

### `data_batch`

Occurrences: 4

Context: ...+= 1                 self.last_msg = msg          data_batch = [             {"col1": 1, "col2": 2, "col3": 3}...

[View in documentation](test_trainer_utils.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...Trainer, TrainingArguments from transformers.data.data_collator import default_data_collator from transformers.te...

[View in documentation](test_trainer_utils.py_docs.md)

### `decay_parameters`

Occurrences: 6

Context: ... both type-based and name-based filtering         decay_parameters = get_parameter_names(model, [], ["bias", "rmsnor...

[View in documentation](test_trainer_utils.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ments from transformers.data.data_collator import default_data_collator from transformers.testing_utils import require_ac...

[View in documentation](test_trainer_utils.py_docs.md)

### `do_nested_concat`

Occurrences: 5

Context: ...  ]          concat_container = EvalLoopContainer(do_nested_concat=True, padding_index=-100)         concat_containe...

[View in documentation](test_trainer_utils.py_docs.md)

### `drop_last`

Occurrences: 23

Context: ...iterable_dataset_shard(self, dataset, batch_size, drop_last, num_processes=2, epoch=0):         # Set the see...

[View in documentation](test_trainer_utils.py_docs.md)

### `expected_loss`

Occurrences: 4

Context: ...tional.log_softmax(random_logits, dim=-1)         expected_loss = (1 - epsilon) * loss + epsilon * log_probs.mean...

[View in documentation](test_trainer_utils.py_docs.md)

### `expected_shards`

Occurrences: 8

Context: ...(so we stop at 96 = (100 // (4 * 2)) * 4)         expected_shards = [[], []]         current_shard = 0         for ...

[View in documentation](test_trainer_utils.py_docs.md)

### `find_executable_batch_size`

Occurrences: 4

Context: ...rmers.trainer_utils import RemoveColumnsCollator, find_executable_batch_size from transformers.utils import is_torch_available...

[View in documentation](test_trainer_utils.py_docs.md)

### `forward`

Occurrences: 2

Context: ....Parameter(torch.zeros(hidden_size))          def forward(self, x):             h = self.ln1(nn.functional....

[View in documentation](test_trainer_utils.py_docs.md)

### `get_arrays`

Occurrences: 5

Context: ...cpu_and_numpy()         arrays = concat_container.get_arrays()          # Test two nested batches concatenatio...

[View in documentation](test_trainer_utils.py_docs.md)

### `get_parameter_names`

Occurrences: 3

Context: ...ngthGroupedSampler,         ShardSampler,         get_parameter_names,         numpy_pad_and_concatenate,         torch...

[View in documentation](test_trainer_utils.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...s TstLayer(nn.Module):         def __init__(self, hidden_size):             super().__init__()             self...

[View in documentation](test_trainer_utils.py_docs.md)

### `info`

Occurrences: 1

Context: ...                 self.called = 0              def info(self, msg):                 self.called += 1     ...

[View in documentation](test_trainer_utils.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ... data = []         for _ in range(6):             input_ids = torch.randint(0, 25, (100,)).tolist()          ...

[View in documentation](test_trainer_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...cutable_batch_size from transformers.utils import is_torch_available   if is_torch_available():     import torch     f...

[View in documentation](test_trainer_utils.py_docs.md)

### `label_smoothed_loss`

Occurrences: 4

Context: ...nceClassifierOutput(logits=random_logits)         label_smoothed_loss = LabelSmoother(0.1)(model_output, random_labels)...

[View in documentation](test_trainer_utils.py_docs.md)

### `label_smoother`

Occurrences: 2

Context: ...ication", str(w[0].message))              # Check label_smoother was disabled             self.assertIsNone(traine...

[View in documentation](test_trainer_utils.py_docs.md)

### `label_smoothing_factor`

Occurrences: 1

Context: ...         output_dir="./test-trainer",             label_smoothing_factor=0.1,             per_device_train_batch_size=2,  ...

[View in documentation](test_trainer_utils.py_docs.md)

### `last_msg`

Occurrences: 2

Context: ...            self.called += 1                 self.last_msg = msg          data_batch = [             {"col1"...

[View in documentation](test_trainer_utils.py_docs.md)

### `list_container`

Occurrences: 5

Context: ... # Test two batches with no concatenation         list_container = EvalLoopContainer(do_nested_concat=False)      ...

[View in documentation](test_trainer_utils.py_docs.md)

### `log_probs`

Occurrences: 7

Context: ...moother(0.1)(model_output, random_labels)         log_probs = -nn.functional.log_softmax(random_logits, dim=-...

[View in documentation](test_trainer_utils.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...random_labels)         log_probs = -nn.functional.log_softmax(random_logits, dim=-1)         expected_loss = (1...

[View in documentation](test_trainer_utils.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...t the proper reference.         dataset.generator.manual_seed(epoch)         reference = list(dataset)         ...

[View in documentation](test_trainer_utils.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...om length         def __init__(self, p_stop=0.01, max_length=1000):             self.p_stop = p_stop          ...

[View in documentation](test_trainer_utils.py_docs.md)

### `mock_training_loop_function`

Occurrences: 6

Context: ...h_size=64, auto_find_batch_size=True)         def mock_training_loop_function(batch_size):             nonlocal batch_sizes    ...

[View in documentation](test_trainer_utils.py_docs.md)

### `model_output`

Occurrences: 4

Context: ...(-1, num_labels), random_labels.view(-1))         model_output = SequenceClassifierOutput(logits=random_logits) ...

[View in documentation](test_trainer_utils.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ata import IterableDataset      from transformers.modeling_outputs import SequenceClassifierOutput     from transfor...

[View in documentation](test_trainer_utils.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...    class MockConfig:             problem_type = "multi_label_classification"          class MockModel(nn.Module):            ...

[View in documentation](test_trainer_utils.py_docs.md)

### `n_elements`

Occurrences: 2

Context: ...])      def test_shard_sampler(self):         for n_elements in [64, 123]:             dataset = list(range(n_...

[View in documentation](test_trainer_utils.py_docs.md)

### `none_arr`

Occurrences: 4

Context: ...shape, (4, 6))          # Test no batches         none_arr = EvalLoopContainer(do_nested_concat=True, paddin...

[View in documentation](test_trainer_utils.py_docs.md)

### `num_examples`

Occurrences: 1

Context: ...ber of samples             self.assertEqual(shard.num_examples, len(reference))          observed = []         f...

[View in documentation](test_trainer_utils.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...el_smoothing(self):         epsilon = 0.1         num_labels = 12         random_logits = torch.randn(4, 5, nu...

[View in documentation](test_trainer_utils.py_docs.md)

### `num_processes`

Occurrences: 21

Context: ...taset_shard(self, dataset, batch_size, drop_last, num_processes=2, epoch=0):         # Set the seed for the base ...

[View in documentation](test_trainer_utils.py_docs.md)

### `num_replicas`

Occurrences: 4

Context: ...ocess_0 = list(DistributedLengthGroupedSampler(4, num_replicas=2, rank=0, lengths=lengths))         indices_proc...

[View in documentation](test_trainer_utils.py_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...       per_device_train_batch_size=2,             num_train_epochs=1,         )          # Should warn and disable l...

[View in documentation](test_trainer_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...port copy import unittest import warnings  import numpy as np  from transformers import Trainer, Training...

[View in documentation](test_trainer_utils.py_docs.md)

### `numpy_pad_and_concatenate`

Occurrences: 2

Context: ...hardSampler,         get_parameter_names,         numpy_pad_and_concatenate,         torch_pad_and_concatenate,     )      cl...

[View in documentation](test_trainer_utils.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...   training_args = TrainingArguments(             output_dir="./test-trainer",             label_smoothing_fac...

[View in documentation](test_trainer_utils.py_docs.md)

### `p_stop`

Occurrences: 4

Context: ...taset of random length         def __init__(self, p_stop=0.01, max_length=1000):             self.p_stop =...

[View in documentation](test_trainer_utils.py_docs.md)

### `pad_and_concatenate`

Occurrences: 1

Context: ...ncatenate_with_1d(self):         """Tests whether pad_and_concatenate works with scalars."""         array1 = 1.0      ...

[View in documentation](test_trainer_utils.py_docs.md)

### `padding_index`

Occurrences: 3

Context: ...tainer = EvalLoopContainer(do_nested_concat=True, padding_index=-100)         concat_container.add(batch_1)      ...

[View in documentation](test_trainer_utils.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...          label_smoothing_factor=0.1,             per_device_train_batch_size=2,             num_train_epochs=1,         )     ...

[View in documentation](test_trainer_utils.py_docs.md)

### `problem_type`

Occurrences: 1

Context: ...ssification         class MockConfig:             problem_type = "multi_label_classification"          class Moc...

[View in documentation](test_trainer_utils.py_docs.md)

### `process_index`

Occurrences: 5

Context: ...drop_last=drop_last, num_processes=num_processes, process_index=i             )             for i in range(num_pr...

[View in documentation](test_trainer_utils.py_docs.md)

### `random_labels`

Occurrences: 8

Context: ...om_logits = torch.randn(4, 5, num_labels)         random_labels = torch.randint(0, num_labels, (4, 5))         lo...

[View in documentation](test_trainer_utils.py_docs.md)

### `random_logits`

Occurrences: 7

Context: ...    epsilon = 0.1         num_labels = 12         random_logits = torch.randn(4, 5, num_labels)         random_la...

[View in documentation](test_trainer_utils.py_docs.md)

### `remove_columns_collator`

Occurrences: 4

Context: ...,         ]         logger = MockLogger()         remove_columns_collator = RemoveColumnsCollator(             default_data...

[View in documentation](test_trainer_utils.py_docs.md)

### `require_accelerate`

Occurrences: 4

Context: ...a_collator from transformers.testing_utils import require_accelerate, require_torch from transformers.trainer_utils im...

[View in documentation](test_trainer_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sformers.testing_utils import require_accelerate, require_torch from transformers.trainer_utils import RemoveColu...

[View in documentation](test_trainer_utils.py_docs.md)

### `sampler_shard`

Occurrences: 2

Context: ...range(num_processes)         ]         for shard, sampler_shard in zip(shard_lists, sampler_shards):             ...

[View in documentation](test_trainer_utils.py_docs.md)

### `sampler_shards`

Occurrences: 8

Context: ...epoch)         reference = list(dataset)          sampler_shards = [             ShardSampler(                 ref...

[View in documentation](test_trainer_utils.py_docs.md)

### `set_epoch`

Occurrences: 3

Context: ...nk=1)              # Set seeds             shard1.set_epoch(0)             shard2.set_epoch(0)              #...

[View in documentation](test_trainer_utils.py_docs.md)

### `shard_lists`

Occurrences: 11

Context: ...hards:             shard.set_epoch(epoch)         shard_lists = [list(shard) for shard in shards]          for ...

[View in documentation](test_trainer_utils.py_docs.md)

### `starting_batch_size`

Occurrences: 3

Context: ...h_sizes = []          @find_executable_batch_size(starting_batch_size=64, auto_find_batch_size=True)         def mock_t...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_distributed_length_grouped`

Occurrences: 1

Context: ...rtEqual(sorted(indices), list(range(6)))      def test_distributed_length_grouped(self):         # Get some inputs of random length...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_distributed_sampler_with_loop`

Occurrences: 1

Context: ...lf.assertNotIn("bias", decay_parameters)      def test_distributed_sampler_with_loop(self):         batch_size = 16         for length...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_eval_loop_container`

Occurrences: 1

Context: ...  self.assertIn("col3", logger.last_msg)      def test_eval_loop_container(self):         batch_1 = [             torch.ones...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_executable_batch_size`

Occurrences: 1

Context: ...num_processes=3)      @require_accelerate     def test_executable_batch_size(self):         batch_sizes = []          @find_ex...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_executable_batch_size_no_search`

Occurrences: 1

Context: ...22, 19, 17, 15])      @require_accelerate     def test_executable_batch_size_no_search(self):         batch_sizes = []          @find_ex...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_executable_batch_size_with_error`

Occurrences: 1

Context: ...tch_sizes, [64])      @require_accelerate     def test_executable_batch_size_with_error(self):         @find_executable_batch_size(starti...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_get_parameter_names`

Occurrences: 1

Context: ... + indices_process_1), list(range(100)))      def test_get_parameter_names(self):         model = nn.Sequential(TstLayer(128...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_get_parameter_names_rmsnorm`

Occurrences: 1

Context: ... '1.1.bias']         )         # fmt: on      def test_get_parameter_names_rmsnorm(self):         class RMSNorm(nn.Module):         ...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_group_by_length`

Occurrences: 1

Context: ...lose(label_smoothed_loss, expected_loss)      def test_group_by_length(self):         # Get some inputs of random length...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_group_by_length_with_batch_encoding`

Occurrences: 1

Context: ...rtEqual(sorted(indices), list(range(6)))      def test_group_by_length_with_batch_encoding(self):         # Get some inputs of random length...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_group_by_length_with_dict`

Occurrences: 1

Context: ...Equal(sorted(indices), list(range(100)))      def test_group_by_length_with_dict(self):         # Get some inputs of random length...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_iterable_dataset_shard`

Occurrences: 1

Context: ...ertListEqual(shard, list(sampler_shard))      def test_iterable_dataset_shard(self):         dataset = RandomIterableDataset() ...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_iterable_dataset_shard_with_length`

Occurrences: 1

Context: ...p_last=False, num_processes=3, epoch=42)      def test_iterable_dataset_shard_with_length(self):         sampler_shards = [             Ite...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_label_smoothing`

Occurrences: 1

Context: ...lass TrainerUtilsTest(unittest.TestCase):     def test_label_smoothing(self):         epsilon = 0.1         num_labels =...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_label_smoothing_multi_label_incompatibility`

Occurrences: 1

Context: ....assertEqual(arrays[2][1].shape, (8, 2))      def test_label_smoothing_multi_label_incompatibility(self):         """Test that Trainer warns and dis...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_pad_and_concatenate_with_1d`

Occurrences: 1

Context: ...tEqual("CUDA out of memory", cm.args[0])      def test_pad_and_concatenate_with_1d(self):         """Tests whether pad_and_concatena...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_remove_columns_collator`

Occurrences: 1

Context: ...equal(result, torch.Tensor([1.0, 2.0])))      def test_remove_columns_collator(self):         class MockLogger:             def ...

[View in documentation](test_trainer_utils.py_docs.md)

### `test_shard_sampler`

Occurrences: 1

Context: ...al(observed, reference[: len(observed)])      def test_shard_sampler(self):         for n_elements in [64, 123]:      ...

[View in documentation](test_trainer_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...or import default_data_collator from transformers.testing_utils import require_accelerate, require_torch from tra...

[View in documentation](test_trainer_utils.py_docs.md)

### `to_cpu_and_numpy`

Occurrences: 2

Context: ...t_container.add(batch_2)         concat_container.to_cpu_and_numpy()         arrays = concat_container.get_arrays() ...

[View in documentation](test_trainer_utils.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...rt SequenceClassifierOutput     from transformers.tokenization_utils_base import BatchEncoding     from transformers.traine...

[View in documentation](test_trainer_utils.py_docs.md)

### `torch`

Occurrences: 32

Context: ...h_available   if is_torch_available():     import torch     from torch import nn     from torch.utils.dat...

[View in documentation](test_trainer_utils.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...   import torch     from torch import nn     from torch.utils.data import IterableDataset      from transformers.mod...

[View in documentation](test_trainer_utils.py_docs.md)

### `torch_pad_and_concatenate`

Occurrences: 2

Context: ...names,         numpy_pad_and_concatenate,         torch_pad_and_concatenate,     )      class TstLayer(nn.Module):         de...

[View in documentation](test_trainer_utils.py_docs.md)

### `trainer_pt_utils`

Occurrences: 1

Context: ...s_base import BatchEncoding     from transformers.trainer_pt_utils import (         DistributedLengthGroupedSampler,...

[View in documentation](test_trainer_utils.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...quire_accelerate, require_torch from transformers.trainer_utils import RemoveColumnsCollator, find_executable_bat...

[View in documentation](test_trainer_utils.py_docs.md)

### `training_args`

Occurrences: 2

Context: ...Create training args with label smoothing         training_args = TrainingArguments(             output_dir="./te...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...nittest import warnings  import numpy as np  from transformers import Trainer, TrainingArguments from transforme...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.data.data_collator`

Occurrences: 1

Context: ...ansformers import Trainer, TrainingArguments from transformers.data.data_collator import default_data_collator from transformers.te...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...torch.utils.data import IterableDataset      from transformers.modeling_outputs import SequenceClassifierOutput     from transfor...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...a.data_collator import default_data_collator from transformers.testing_utils import require_accelerate, require_torch from tra...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ..._outputs import SequenceClassifierOutput     from transformers.tokenization_utils_base import BatchEncoding     from transformers.traine...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.trainer_pt_utils`

Occurrences: 1

Context: ...nization_utils_base import BatchEncoding     from transformers.trainer_pt_utils import (         DistributedLengthGroupedSampler,...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...ils import require_accelerate, require_torch from transformers.trainer_utils import RemoveColumnsCollator, find_executable_bat...

[View in documentation](test_trainer_utils.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...eColumnsCollator, find_executable_batch_size from transformers.utils import is_torch_available   if is_torch_available...

[View in documentation](test_trainer_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...imitations under the License.  import copy import unittest import warnings  import numpy as np  from transfo...

[View in documentation](test_trainer_utils.py_docs.md)

### `warnings`

Occurrences: 3

Context: ... the License.  import copy import unittest import warnings  import numpy as np  from transformers import Tra...

[View in documentation](test_trainer_utils.py_docs.md)

