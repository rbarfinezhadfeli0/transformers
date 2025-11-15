# Keywords: test_stopping_criteria.py

**File**: `tests/generation/test_stopping_criteria.py`
**Keywords extracted**: 71

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 7

Context: ...rt time import unittest  from transformers import AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_stopping_criteria.py_docs.md)

### `ConfidenceCriteria`

Occurrences: 2

Context: ...    from transformers.generation import (         ConfidenceCriteria,         EosTokenCriteria,         MaxLengthCrite...

[View in documentation](test_stopping_criteria.py_docs.md)

### `EosTokenCriteria`

Occurrences: 2

Context: ...tion import (         ConfidenceCriteria,         EosTokenCriteria,         MaxLengthCriteria,         MaxTimeCriter...

[View in documentation](test_stopping_criteria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `MaxLengthCriteria`

Occurrences: 7

Context: ...idenceCriteria,         EosTokenCriteria,         MaxLengthCriteria,         MaxTimeCriteria,         StoppingCriteri...

[View in documentation](test_stopping_criteria.py_docs.md)

### `MaxTimeCriteria`

Occurrences: 4

Context: ...TokenCriteria,         MaxLengthCriteria,         MaxTimeCriteria,         StoppingCriteriaList,         StopString...

[View in documentation](test_stopping_criteria.py_docs.md)

### `StopStringCriteria`

Occurrences: 10

Context: ...meCriteria,         StoppingCriteriaList,         StopStringCriteria,         validate_stopping_criteria,     )   @req...

[View in documentation](test_stopping_criteria.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 7

Context: ...xLengthCriteria,         MaxTimeCriteria,         StoppingCriteriaList,         StopStringCriteria,         validate_sto...

[View in documentation](test_stopping_criteria.py_docs.md)

### `StoppingCriteriaTestCase`

Occurrences: 1

Context: ...e_stopping_criteria,     )   @require_torch class StoppingCriteriaTestCase(unittest.TestCase):     def _get_tensors(self, le...

[View in documentation](test_stopping_criteria.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ire_torch class StoppingCriteriaTestCase(unittest.TestCase):     def _get_tensors(self, length):         bat...

[View in documentation](test_stopping_criteria.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...riteria(10)]), 10)          with self.assertWarns(UserWarning):             validate_stopping_criteria(Stopping...

[View in documentation](test_stopping_criteria.py_docs.md)

### `_get_tensors`

Occurrences: 11

Context: ...ppingCriteriaTestCase(unittest.TestCase):     def _get_tensors(self, length):         batch_size = 3         voc...

[View in documentation](test_stopping_criteria.py_docs.md)

### `add_special_tokens`

Occurrences: 8

Context: ..._strings, return_tensors="pt", padding="longest", add_special_tokens=False)         false_input_ids = tokenizer(false_...

[View in documentation](test_stopping_criteria.py_docs.md)

### `all_token_end_overlaps`

Occurrences: 2

Context: ...(token_list)))         all_token_valid_positions, all_token_end_overlaps = StopStringCriteria._stop_string_get_matching_po...

[View in documentation](test_stopping_criteria.py_docs.md)

### `all_token_valid_positions`

Occurrences: 2

Context: ...en_indices = list(range(len(token_list)))         all_token_valid_positions, all_token_end_overlaps = StopStringCriteria._sto...

[View in documentation](test_stopping_criteria.py_docs.md)

### `assistant_confidence_threshold`

Occurrences: 1

Context: ...eria(self):         criteria = ConfidenceCriteria(assistant_confidence_threshold=0.5)          vocab_size = 250         length = 5...

[View in documentation](test_stopping_criteria.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...ase):     def _get_tensors(self, length):         batch_size = 3         vocab_size = 250          input_ids =...

[View in documentation](test_stopping_criteria.py_docs.md)

### `embedding_vec`

Occurrences: 4

Context: ...en_indices = list(range(len(token_list)))         embedding_vec, max_valid_positions, max_valid_end_lens = StopSt...

[View in documentation](test_stopping_criteria.py_docs.md)

### `end_overlaps`

Occurrences: 4

Context: ..._positions[stop_string].items()         }         end_overlaps = {token_list[idx]: overlaps for idx, overlaps in...

[View in documentation](test_stopping_criteria.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...iteria(self):         criteria = EosTokenCriteria(eos_token_id=0)          input_ids, scores = self._get_tensors...

[View in documentation](test_stopping_criteria.py_docs.md)

### `false_input_ids`

Occurrences: 6

Context: ...ding="longest", add_special_tokens=False)         false_input_ids = tokenizer(false_strings, return_tensors="pt", p...

[View in documentation](test_stopping_criteria.py_docs.md)

### `false_strings`

Occurrences: 7

Context: ...    "stop",             "e nd",         ]         false_strings = [             "<|im_start|><|im_end|",         ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...okens for these         tokenizer = AutoTokenizer.from_pretrained("openai-community/gpt2")         tokenizer.pad_to...

[View in documentation](test_stopping_criteria.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ... torch_device  from ..test_modeling_common import ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `im_end`

Occurrences: 12

Context: ...      true_strings = [             "<|im_start|><|im_end|>",             "<|im_start|><|im_end|<|im_end|>"...

[View in documentation](test_stopping_criteria.py_docs.md)

### `im_start`

Occurrences: 6

Context: ...ia(self):         true_strings = [             "<|im_start|><|im_end|>",             "<|im_start|><|im_end|<...

[View in documentation](test_stopping_criteria.py_docs.md)

### `initial_timestamp`

Occurrences: 1

Context: ...         criteria = MaxTimeCriteria(max_time=0.1, initial_timestamp=time.time() - 0.2)         self.assertTrue(all(cr...

[View in documentation](test_stopping_criteria.py_docs.md)

### `input_ids`

Occurrences: 49

Context: ... batch_size = 3         vocab_size = 250          input_ids = ids_tensor((batch_size, length), vocab_size)   ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...unittest  from transformers import AutoTokenizer, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_stopping_criteria.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...(             [                 MaxLengthCriteria(max_length=10),                 MaxTimeCriteria(max_time=0.1...

[View in documentation](test_stopping_criteria.py_docs.md)

### `max_time`

Occurrences: 3

Context: ...a(max_length=10),                 MaxTimeCriteria(max_time=0.1),             ]         )          self.asser...

[View in documentation](test_stopping_criteria.py_docs.md)

### `max_valid_end_lens`

Occurrences: 1

Context: ...st)))         embedding_vec, max_valid_positions, max_valid_end_lens = StopStringCriteria._stop_string_create_embeddin...

[View in documentation](test_stopping_criteria.py_docs.md)

### `max_valid_positions`

Occurrences: 1

Context: ...st(range(len(token_list)))         embedding_vec, max_valid_positions, max_valid_end_lens = StopStringCriteria._stop_st...

[View in documentation](test_stopping_criteria.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...rained("openai-community/gpt2")         tokenizer.pad_token_id = tokenizer.eos_token_id         tokenizer.paddin...

[View in documentation](test_stopping_criteria.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...ken_id = tokenizer.eos_token_id         tokenizer.padding_side = "left"         true_input_ids = tokenizer(true_...

[View in documentation](test_stopping_criteria.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, torch_device  from ..test_modeling_common import...

[View in documentation](test_stopping_criteria.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...         true_input_ids = tokenizer(true_strings, return_tensors="pt", padding="longest", add_special_tokens=False...

[View in documentation](test_stopping_criteria.py_docs.md)

### `stop_string`

Occurrences: 6

Context: ...est_stop_string_matching_positions(self):         stop_string = "stop"         token_list = ["last", "top", "to...

[View in documentation](test_stopping_criteria.py_docs.md)

### `stop_strings`

Occurrences: 17

Context: ...  "|im_end|>",             "s",         ]         stop_strings = ["<|im_end|>", "stop", "e nd"]          # Use a...

[View in documentation](test_stopping_criteria.py_docs.md)

### `stopping_criteria`

Occurrences: 2

Context: ...iteriaList([MaxLengthCriteria(10)]), 11)          stopping_criteria = validate_stopping_criteria(StoppingCriteriaList...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_confidence_criteria`

Occurrences: 1

Context: ...scores).tolist(), [False, False, False])      def test_confidence_criteria(self):         criteria = ConfidenceCriteria(assi...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_criteria_per_row`

Occurrences: 1

Context: ...riteria(input_ids.unsqueeze(0), scores))      def test_criteria_per_row(self):         text = "They completed the challen...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_criteria_per_row_batched`

Occurrences: 1

Context: ...ia(inputs["input_ids"][:, :-1], scores))      def test_criteria_per_row_batched(self):         text = [             "They complet...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_eos_token_criteria`

Occurrences: 1

Context: ...rtTrue(all(criteria(input_ids, scores)))      def test_eos_token_criteria(self):         criteria = EosTokenCriteria(eos_to...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_list_criteria`

Occurrences: 1

Context: ... length         return input_ids, scores      def test_list_criteria(self):         input_ids, scores = self._get_tens...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_max_length_criteria`

Occurrences: 1

Context: ...rtTrue(all(criteria(input_ids, scores)))      def test_max_length_criteria(self):         criteria = MaxLengthCriteria(max_l...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_max_time_criteria`

Occurrences: 1

Context: ...rtTrue(all(criteria(input_ids, scores)))      def test_max_time_criteria(self):         input_ids, scores = self._get_tens...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._utils import require_torch, torch_device  from ..test_modeling_common import ids_tensor   if is_torch_available():     ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_single_letter_stop_string`

Occurrences: 1

Context: ...s, [len(token) for token in token_list])      def test_single_letter_stop_string(self):         true_strings = ["a", "baa", "abc"]...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_stop_string_criteria`

Occurrences: 1

Context: ...f.assertEqual(len(stopping_criteria), 1)      def test_stop_string_criteria(self):         true_strings = [             "<|im...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_stop_string_criteria_vocab_size_mismatch`

Occurrences: 1

Context: ...ut_ids["input_ids"][i : i + 1], scores))      def test_stop_string_criteria_vocab_size_mismatch(self):         """Test that StopStringCriteria ha...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_stop_string_embedding_vecs`

Occurrences: 1

Context: ..., {"top": [3], "topper": [3], "p": [1]})      def test_stop_string_embedding_vecs(self):         stop_string = "stop"         token...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_stop_string_matching_positions`

Occurrences: 1

Context: ...assertFalse(criteria(input_ids, scores))      def test_stop_string_matching_positions(self):         stop_string = "stop"         token...

[View in documentation](test_stopping_criteria.py_docs.md)

### `test_validate_stopping_criteria`

Occurrences: 1

Context: ....assertTrue(criteria(input_ids, scores))      def test_validate_stopping_criteria(self):         validate_stopping_criteria(Stoppin...

[View in documentation](test_stopping_criteria.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import require_torch, torch_device  from ..test_m...

[View in documentation](test_stopping_criteria.py_docs.md)

### `time`

Occurrences: 3

Context: ...ions and # limitations under the License.  import time import unittest  from transformers import AutoTok...

[View in documentation](test_stopping_criteria.py_docs.md)

### `token_indices`

Occurrences: 6

Context: ...ist = ["last", "top", "topper", "s", "p"]         token_indices = list(range(len(token_list)))         all_token_...

[View in documentation](test_stopping_criteria.py_docs.md)

### `token_lengths`

Occurrences: 2

Context: ..., 1, -1])          # Length of each token         token_lengths = embedding_vec[:-1, 2].tolist()         self.ass...

[View in documentation](test_stopping_criteria.py_docs.md)

### `token_list`

Occurrences: 11

Context: ...tions(self):         stop_string = "stop"         token_list = ["last", "top", "topper", "s", "p"]         tok...

[View in documentation](test_stopping_criteria.py_docs.md)

### `torch`

Occurrences: 5

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers.generation import (       ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, torch_device  from ..test_modeling_common import ids_tensor   ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...r the License.  import time import unittest  from transformers import AutoTokenizer, is_torch_available from tra...

[View in documentation](test_stopping_criteria.py_docs.md)

### `transformers.generation`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.generation import (         ConfidenceCriteria,         EosT...

[View in documentation](test_stopping_criteria.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoTokenizer, is_torch_available from transformers.testing_utils import require_torch, torch_device  from ..test_m...

[View in documentation](test_stopping_criteria.py_docs.md)

### `true_input_ids`

Occurrences: 6

Context: ...d         tokenizer.padding_side = "left"         true_input_ids = tokenizer(true_strings, return_tensors="pt", pa...

[View in documentation](test_stopping_criteria.py_docs.md)

### `true_strings`

Occurrences: 7

Context: ...     def test_stop_string_criteria(self):         true_strings = [             "<|im_start|><|im_end|>",        ...

[View in documentation](test_stopping_criteria.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...imitations under the License.  import time import unittest  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_stopping_criteria.py_docs.md)

### `valid_positions`

Occurrences: 4

Context: ...ces, stop_strings=[stop_string]         )         valid_positions = {             token_list[idx]: positions for id...

[View in documentation](test_stopping_criteria.py_docs.md)

### `validate_stopping_criteria`

Occurrences: 4

Context: ...CriteriaList,         StopStringCriteria,         validate_stopping_criteria,     )   @require_torch class StoppingCriteriaTes...

[View in documentation](test_stopping_criteria.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...ors(self, length):         batch_size = 3         vocab_size = 250          input_ids = ids_tensor((batch_size...

[View in documentation](test_stopping_criteria.py_docs.md)

