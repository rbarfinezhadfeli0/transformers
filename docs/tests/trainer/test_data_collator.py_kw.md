# Keywords: test_data_collator.py

**File**: `tests/trainer/test_data_collator.py`
**Keywords extracted**: 150

---

## Keyword Index

### `BertTokenizer`

Occurrences: 34

Context: ...mport numpy as np  from transformers import (     BertTokenizer,     BertTokenizerFast,     DataCollatorForLangua...

[View in documentation](test_data_collator.py_docs.md)

### `BertTokenizerFast`

Occurrences: 7

Context: ...from transformers import (     BertTokenizer,     BertTokenizerFast,     DataCollatorForLanguageModeling,     DataCol...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorForLanguageModeling`

Occurrences: 47

Context: ...t (     BertTokenizer,     BertTokenizerFast,     DataCollatorForLanguageModeling,     DataCollatorForPermutationLanguageModeling, ...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorForLanguageModelingUnitTest`

Occurrences: 1

Context: ...inal, batch_data=features_batch         )   class DataCollatorForLanguageModelingUnitTest(unittest.TestCase):     def test__calc_word_ids_a...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorForPermutationLanguageModeling`

Occurrences: 5

Context: ...zerFast,     DataCollatorForLanguageModeling,     DataCollatorForPermutationLanguageModeling,     DataCollatorForSeq2Seq,     DataCollatorForT...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorForTokenClassification`

Occurrences: 21

Context: ...LanguageModeling,     DataCollatorForSeq2Seq,     DataCollatorForTokenClassification,     DataCollatorForWholeWordMask,     DataCollat...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorForWholeWordMask`

Occurrences: 16

Context: ...2Seq,     DataCollatorForTokenClassification,     DataCollatorForWholeWordMask,     DataCollatorWithFlattening,     DataCollator...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorImmutabilityTest`

Occurrences: 1

Context: ...].shape, torch.Size((2,)))   @require_torch class DataCollatorImmutabilityTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorIntegrationTest`

Occurrences: 1

Context: ...ilable():     import torch   @require_torch class DataCollatorIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 7

Context: ...sification,     DataCollatorForWholeWordMask,     DataCollatorWithFlattening,     DataCollatorWithPadding,     default_data_co...

[View in documentation](test_data_collator.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 11

Context: ...holeWordMask,     DataCollatorWithFlattening,     DataCollatorWithPadding,     default_data_collator,     is_torch_availabl...

[View in documentation](test_data_collator.py_docs.md)

### `DataLoader`

Occurrences: 6

Context: ... range(10)]         dataloader = torch.utils.data.DataLoader(             features,             batch_size=2, ...

[View in documentation](test_data_collator.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_data_collator.py_docs.md)

### `NumpyDataCollatorImmutabilityTest`

Occurrences: 1

Context: ...atch["sentence_order_label"].shape, (2,))   class NumpyDataCollatorImmutabilityTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_data_collator.py_docs.md)

### `NumpyDataCollatorIntegrationTest`

Occurrences: 1

Context: ...inal, batch_data=features_batch         )   class NumpyDataCollatorIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_data_collator.py_docs.md)

### `PaddingStrategy`

Occurrences: 21

Context: ...port require_torch from transformers.utils import PaddingStrategy   if is_torch_available():     import torch   @re...

[View in documentation](test_data_collator.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ..._torch class DataCollatorIntegrationTest(unittest.TestCase):     def setUp(self):         self.tmpdirname = ...

[View in documentation](test_data_collator.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...rategy.DO_NOT_PAD)         with self.assertRaises(ValueError):             # expects an error due to unequal s...

[View in documentation](test_data_collator.py_docs.md)

### `_test_data_collator_for_seq2seq`

Occurrences: 3

Context: ...0, 1, 2] + [tokenizer.pad_token_id] * 3)      def _test_data_collator_for_seq2seq(self, to_torch):         def create_features(to_t...

[View in documentation](test_data_collator.py_docs.md)

### `_test_no_pad_and_pad`

Occurrences: 6

Context: ...data_collator_for_seq2seq(to_torch=True)      def _test_no_pad_and_pad(self, no_pad_features, pad_features):         tok...

[View in documentation](test_data_collator.py_docs.md)

### `_turn_to_none`

Occurrences: 6

Context: ...:         shutil.rmtree(self.tmpdirname)      def _turn_to_none(self, item):         """used to convert `item` to...

[View in documentation](test_data_collator.py_docs.md)

### `_validate_original_data_against_collated_data`

Occurrences: 22

Context: ...m` to `None` type"""         return None      def _validate_original_data_against_collated_data(self, collator, original_data, batch_data):      ...

[View in documentation](test_data_collator.py_docs.md)

### `_validate_original_data_against_collated_data_on_specified_keys_and_datatypes`

Occurrences: 22

Context: ...elf.assertEqual(original_val, batch_val)      def _validate_original_data_against_collated_data_on_specified_keys_and_datatypes(         self, collator, base_data, input_key, in...

[View in documentation](test_data_collator.py_docs.md)

### `add_tokens`

Occurrences: 6

Context: ...f"token_{i}" for i in range(8)]         tokenizer.add_tokens(input_tokens)         features = [tokenizer(" ".j...

[View in documentation](test_data_collator.py_docs.md)

### `assert_array_equal`

Occurrences: 3

Context: ..., 1],             ]         )          np.testing.assert_array_equal(output_word_ids, expected_word_ids)         np.te...

[View in documentation](test_data_collator.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...es)          for unexpected_key in [             "attention_mask",             "cu_seq_lens_k",             "cu_se...

[View in documentation](test_data_collator.py_docs.md)

### `base_data`

Occurrences: 26

Context: ...ified_keys_and_datatypes(         self, collator, base_data, input_key, input_datatype, label_key, label_data...

[View in documentation](test_data_collator.py_docs.md)

### `batch_data`

Occurrences: 32

Context: ...inst_collated_data(self, collator, original_data, batch_data):         # we only care about side effects, the ...

[View in documentation](test_data_collator.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...ata.DataLoader(             features,             batch_size=2,             num_workers=2,             generat...

[View in documentation](test_data_collator.py_docs.md)

### `batch_val`

Occurrences: 6

Context: ..._data, batch_data):             for original_val, batch_val in zip(original.values(), batch.values()):       ...

[View in documentation](test_data_collator.py_docs.md)

### `collate_fn`

Occurrences: 6

Context: ...or=torch.Generator().manual_seed(42),             collate_fn=DataCollatorForLanguageModeling(tokenizer, seed=4...

[View in documentation](test_data_collator.py_docs.md)

### `convert_to_tensors`

Occurrences: 3

Context: ....join(input_tokens), return_offsets_mapping=True).convert_to_tensors("np") for _ in range(2)         ]         batch =...

[View in documentation](test_data_collator.py_docs.md)

### `create_features`

Occurrences: 6

Context: ...collator_for_seq2seq(self, to_torch):         def create_features(to_torch):             if to_torch:              ...

[View in documentation](test_data_collator.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 10

Context: ...y in [             "attention_mask",             "cu_seq_lens_k",             "cu_seq_lens_q",             "max_l...

[View in documentation](test_data_collator.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 10

Context: ..._mask",             "cu_seq_lens_k",             "cu_seq_lens_q",             "max_length_k",             "max_le...

[View in documentation](test_data_collator.py_docs.md)

### `data_collator`

Occurrences: 168

Context: ...ault_classification_and_regression(self):         data_collator = default_data_collator          features = [{"in...

[View in documentation](test_data_collator.py_docs.md)

### `datatype_input`

Occurrences: 30

Context: ..., 1, 2, 3, 4, 5)} for i in range(4)]          for datatype_input, datatype_label in [             (list, int),    ...

[View in documentation](test_data_collator.py_docs.md)

### `datatype_label`

Occurrences: 30

Context: ...} for i in range(4)]          for datatype_input, datatype_label in [             (list, int),             (list, ...

[View in documentation](test_data_collator.py_docs.md)

### `default_data_collator`

Occurrences: 21

Context: ...rWithFlattening,     DataCollatorWithPadding,     default_data_collator,     is_torch_available,     set_seed, ) from tra...

[View in documentation](test_data_collator.py_docs.md)

### `expected_key`

Occurrences: 8

Context: ...lf.assertNotIn(unexpected_key, batch)         for expected_key in [             "position_ids",             "cu_...

[View in documentation](test_data_collator.py_docs.md)

### `expected_mask`

Occurrences: 2

Context: ...odeling._whole_word_mask(word_ids, mask)          expected_mask = np.array(             [                 [0, 1, ...

[View in documentation](test_data_collator.py_docs.md)

### `expected_prob_mask`

Occurrences: 2

Context: ...-1, -1, -1, -1],             ]         )          expected_prob_mask = np.array(             [                 [1, 0, ...

[View in documentation](test_data_collator.py_docs.md)

### `expected_word_ids`

Occurrences: 2

Context: ...  offsets, special_tokens_mask         )          expected_word_ids = np.array(             [                 [-1, 1,...

[View in documentation](test_data_collator.py_docs.md)

### `features_base`

Occurrences: 12

Context: ...kenizer = BertTokenizer(self.vocab_file)          features_base = [             {"input_ids": (0, 1, 2), "labels"...

[View in documentation](test_data_collator.py_docs.md)

### `features_base_multiple_labels`

Occurrences: 4

Context: ...": (0, 1, 2, 3, 4, 5)} for i in range(4)]         features_base_multiple_labels = [{"label": (0, 1, 2), "inputs": (0, 1, 2, 3, 4,...

[View in documentation](test_data_collator.py_docs.md)

### `features_base_no_pad`

Occurrences: 8

Context: ...            ignore_label=True,         )          features_base_no_pad = [             {"input_ids": list(range(3)), "la...

[View in documentation](test_data_collator.py_docs.md)

### `features_base_pad`

Occurrences: 4

Context: ...le(range(10)), "labels": (1,)},         ]         features_base_pad = [             {"input_ids": tuple(range(5)), "l...

[View in documentation](test_data_collator.py_docs.md)

### `features_base_single_label`

Occurrences: 4

Context: ...test_default_collator_immutability(self):         features_base_single_label = [{"label": i, "inputs": (0, 1, 2, 3, 4, 5)} for...

[View in documentation](test_data_collator.py_docs.md)

### `features_base_single_label_alt`

Occurrences: 4

Context: ...l_datatype=datatype_label,             )          features_base_single_label_alt = [{"input_ids": (0, 1, 2, 3, 4), "label": float(...

[View in documentation](test_data_collator.py_docs.md)

### `features_batch`

Occurrences: 24

Context: ...        for sample in base_data         ]         features_batch = [             {label_key: label_datatype(sample...

[View in documentation](test_data_collator.py_docs.md)

### `features_original`

Occurrences: 24

Context: ...ir respective (potentially new) datatypes         features_original = [             {label_key: label_datatype(sample...

[View in documentation](test_data_collator.py_docs.md)

### `ignore_label`

Occurrences: 12

Context: ...t_key, input_datatype, label_key, label_datatype, ignore_label=False     ):         # using the arguments to rec...

[View in documentation](test_data_collator.py_docs.md)

### `input_datatype`

Occurrences: 26

Context: ...es(         self, collator, base_data, input_key, input_datatype, label_key, label_datatype, ignore_label=False   ...

[View in documentation](test_data_collator.py_docs.md)

### `input_ids`

Occurrences: 281

Context: ...or = default_data_collator          features = [{"input_ids": [0, 1, 2, 3, 4], "label": i} for i in range(4)]...

[View in documentation](test_data_collator.py_docs.md)

### `input_key`

Occurrences: 30

Context: ...and_datatypes(         self, collator, base_data, input_key, input_datatype, label_key, label_datatype, ignor...

[View in documentation](test_data_collator.py_docs.md)

### `input_tokens`

Occurrences: 24

Context: ...zer = BertTokenizerFast(self.vocab_file)          input_tokens = [f"token_{i}" for i in range(8)]         tokeni...

[View in documentation](test_data_collator.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...llatorWithPadding,     default_data_collator,     is_torch_available,     set_seed, ) from transformers.testing_utils ...

[View in documentation](test_data_collator.py_docs.md)

### `label_datatype`

Occurrences: 26

Context: ... base_data, input_key, input_datatype, label_key, label_datatype, ignore_label=False     ):         # using the ar...

[View in documentation](test_data_collator.py_docs.md)

### `label_ids`

Occurrences: 8

Context: ...puts"].shape, torch.Size([8, 6]))          # With label_ids         features = [{"label_ids": [0, 1, 2], "inp...

[View in documentation](test_data_collator.py_docs.md)

### `label_key`

Occurrences: 34

Context: ..., collator, base_data, input_key, input_datatype, label_key, label_datatype, ignore_label=False     ):       ...

[View in documentation](test_data_collator.py_docs.md)

### `label_pad_token_id`

Occurrences: 9

Context: ...r = DataCollatorForTokenClassification(tokenizer, label_pad_token_id=-1)         batch = data_collator(features)      ...

[View in documentation](test_data_collator.py_docs.md)

### `lm_collators`

Occurrences: 4

Context: ...ple(range(5)), "labels": (1,)},         ]         lm_collators = [             DataCollatorForLanguageModeling(t...

[View in documentation](test_data_collator.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...orkers=2,             generator=torch.Generator().manual_seed(42),             collate_fn=DataCollatorForLangua...

[View in documentation](test_data_collator.py_docs.md)

### `mask_token_id`

Occurrences: 8

Context: ...  masked_tokens = batch["input_ids"] == tokenizer.mask_token_id         self.assertTrue(torch.any(masked_tokens))...

[View in documentation](test_data_collator.py_docs.md)

### `masked_tokens`

Occurrences: 24

Context: ...ch["labels"].shape, torch.Size((2, 10)))          masked_tokens = batch["input_ids"] == tokenizer.mask_token_id  ...

[View in documentation](test_data_collator.py_docs.md)

### `max_length`

Occurrences: 22

Context: ...tor = DataCollatorWithPadding(tokenizer, padding="max_length", max_length=10)         batch = data_collator(fe...

[View in documentation](test_data_collator.py_docs.md)

### `max_length_`

Occurrences: 2

Context: ...tolist(), [0, 3, 9, 16])         # The flash attn max_length_{k,q} are simple python ints         self.assertEq...

[View in documentation](test_data_collator.py_docs.md)

### `max_length_k`

Occurrences: 8

Context: ...ens_k",             "cu_seq_lens_q",             "max_length_k",             "max_length_q",             "seq_id...

[View in documentation](test_data_collator.py_docs.md)

### `max_length_q`

Occurrences: 8

Context: ...lens_q",             "max_length_k",             "max_length_q",             "seq_idx",         ]:             s...

[View in documentation](test_data_collator.py_docs.md)

### `next_sentence_label`

Occurrences: 10

Context: ... 1, 2, 3, 4], "token_type_ids": [0, 1, 2, 3, 4], "next_sentence_label": i}             for i in range(2)         ]     ...

[View in documentation](test_data_collator.py_docs.md)

### `no_pad_features`

Occurrences: 22

Context: ...o_torch=True)      def _test_no_pad_and_pad(self, no_pad_features, pad_features):         tokenizer = BertTokenizer...

[View in documentation](test_data_collator.py_docs.md)

### `no_pad_features_batch`

Occurrences: 4

Context: ...ge(10))}, {"input_ids": list(range(10))}]         no_pad_features_batch = [{"input_ids": list(range(10))}, {"input_ids": ...

[View in documentation](test_data_collator.py_docs.md)

### `no_pad_features_original`

Occurrences: 4

Context: ...orPermutationLanguageModeling(tokenizer)          no_pad_features_original = [{"input_ids": list(range(10))}, {"input_ids": ...

[View in documentation](test_data_collator.py_docs.md)

### `nsp_collator`

Occurrences: 8

Context: ...             for i in range(2)         ]          nsp_collator = DataCollatorForLanguageModeling(tokenizer)     ...

[View in documentation](test_data_collator.py_docs.md)

### `num_workers`

Occurrences: 6

Context: ...  features,             batch_size=2,             num_workers=2,             generator=torch.Generator().manual...

[View in documentation](test_data_collator.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import (     BertTokeniz...

[View in documentation](test_data_collator.py_docs.md)

### `original_data`

Occurrences: 30

Context: ...iginal_data_against_collated_data(self, collator, original_data, batch_data):         # we only care about side e...

[View in documentation](test_data_collator.py_docs.md)

### `original_val`

Occurrences: 8

Context: ...n zip(original_data, batch_data):             for original_val, batch_val in zip(original.values(), batch.values...

[View in documentation](test_data_collator.py_docs.md)

### `output_mask`

Occurrences: 2

Context: ...0],             ]         ).astype(bool)          output_mask = DataCollatorForLanguageModeling._whole_word_mas...

[View in documentation](test_data_collator.py_docs.md)

### `output_prob_mask`

Occurrences: 2

Context: ...            ]         )          output_word_ids, output_prob_mask = DataCollatorForLanguageModeling._calc_word_ids_...

[View in documentation](test_data_collator.py_docs.md)

### `output_word_ids`

Occurrences: 2

Context: ... 1, 1, 1, 1, 1],             ]         )          output_word_ids, output_prob_mask = DataCollatorForLanguageModeli...

[View in documentation](test_data_collator.py_docs.md)

### `pad_features`

Occurrences: 24

Context: ...  def _test_no_pad_and_pad(self, no_pad_features, pad_features):         tokenizer = BertTokenizer(self.vocab_fi...

[View in documentation](test_data_collator.py_docs.md)

### `pad_features_batch`

Occurrences: 4

Context: ...nge(5))}, {"input_ids": list(range(10))}]         pad_features_batch = [{"input_ids": list(range(5))}, {"input_ids": l...

[View in documentation](test_data_collator.py_docs.md)

### `pad_features_original`

Occurrences: 4

Context: ...tch_data=no_pad_features_batch         )          pad_features_original = [{"input_ids": list(range(5))}, {"input_ids": l...

[View in documentation](test_data_collator.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 29

Context: ...ata_collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8)         batch = data_collator(features)       ...

[View in documentation](test_data_collator.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ..."].shape, torch.Size((2, 16)))          tokenizer.pad_token = None         data_collator = DataCollatorForLan...

[View in documentation](test_data_collator.py_docs.md)

### `pad_token_id`

Occurrences: 20

Context: ...["input_ids"][0].tolist(), [0, 1, 2] + [tokenizer.pad_token_id] * 3)          data_collator = DataCollatorWithPa...

[View in documentation](test_data_collator.py_docs.md)

### `perm_mask`

Occurrences: 4

Context: ...ch.Size((2, 10)))         self.assertEqual(batch["perm_mask"].shape, torch.Size((2, 10, 10)))         self.as...

[View in documentation](test_data_collator.py_docs.md)

### `plm_collator`

Occurrences: 6

Context: ...kenizer = BertTokenizer(self.vocab_file)          plm_collator = DataCollatorForPermutationLanguageModeling(toke...

[View in documentation](test_data_collator.py_docs.md)

### `position_ids`

Occurrences: 18

Context: ...tIn(unexpected_key, batch)         self.assertIn("position_ids", batch)          self.assertEqual(batch["input_i...

[View in documentation](test_data_collator.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...et_seed, ) from transformers.testing_utils import require_torch from transformers.utils import PaddingStrategy   ...

[View in documentation](test_data_collator.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 2

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)         batch = data_collator(features)    ...

[View in documentation](test_data_collator.py_docs.md)

### `return_offsets_mapping`

Occurrences: 12

Context: ...    features = [tokenizer(" ".join(input_tokens), return_offsets_mapping=True) for _ in range(2)]          data_collator =...

[View in documentation](test_data_collator.py_docs.md)

### `return_seq_idx`

Occurrences: 2

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_seq_idx=True)         batch = data_collator(features)    ...

[View in documentation](test_data_collator.py_docs.md)

### `return_tensors`

Occurrences: 73

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt")         batch = data_collator(features)    ...

[View in documentation](test_data_collator.py_docs.md)

### `sentence_order_label`

Occurrences: 10

Context: ...: torch.tensor([0, 1, 2, 3, 4]),                 "sentence_order_label": i,             }             for i in range(2) ...

[View in documentation](test_data_collator.py_docs.md)

### `seq_idx`

Occurrences: 10

Context: ...ngth_k",             "max_length_q",             "seq_idx",         ]:             self.assertNotIn(unexpec...

[View in documentation](test_data_collator.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...llatorIntegrationTest(unittest.TestCase):     def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_data_collator.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...efault_data_collator,     is_torch_available,     set_seed, ) from transformers.testing_utils import require...

[View in documentation](test_data_collator.py_docs.md)

### `shutil`

Occurrences: 5

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_data_collator.py_docs.md)

### `sop_collator`

Occurrences: 8

Context: ...             for i in range(2)         ]          sop_collator = DataCollatorForLanguageModeling(tokenizer)     ...

[View in documentation](test_data_collator.py_docs.md)

### `special_tokens_mask`

Occurrences: 2

Context: ...(0, 0), (0, 0)],             ]         )          special_tokens_mask = np.array(             [                 [1, 0, ...

[View in documentation](test_data_collator.py_docs.md)

### `target_mapping`

Occurrences: 4

Context: ...ize((2, 10, 10)))         self.assertEqual(batch["target_mapping"].shape, torch.Size((2, 10, 10)))         self.as...

[View in documentation](test_data_collator.py_docs.md)

### `tearDown`

Occurrences: 4

Context: ....join([x + "\n" for x in vocab_tokens]))      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_data_collator.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...nder the License.  import os import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_data_collator.py_docs.md)

### `test__calc_word_ids_and_prob_mask`

Occurrences: 1

Context: ...guageModelingUnitTest(unittest.TestCase):     def test__calc_word_ids_and_prob_mask(self):         offsets = np.array(             [ ...

[View in documentation](test_data_collator.py_docs.md)

### `test__whole_word_mask`

Occurrences: 1

Context: ...al(output_prob_mask, expected_prob_mask)      def test__whole_word_mask(self):         word_ids = np.array(             [...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_language_modeling`

Occurrences: 2

Context: ...tch["labels"][~masked_tokens].tolist()))      def test_data_collator_for_language_modeling(self):         no_pad_features = [{"input_ids": l...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_language_modeling_with_seed`

Occurrences: 2

Context: ...d_and_pad(no_pad_features, pad_features)      def test_data_collator_for_language_modeling_with_seed(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_seq2seq`

Occurrences: 1

Context: ...els"][0].tolist(), [0, 1, 2] + [-1] * 3)      def test_data_collator_for_seq2seq(self):         def create_features():            ...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_seq2seq_with_lists`

Occurrences: 1

Context: ...ange(3)) + [tokenizer.pad_token_id] * 3)      def test_data_collator_for_seq2seq_with_lists(self):         self._test_data_collator_for_seq2s...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_seq2seq_with_pt`

Occurrences: 1

Context: ...ata_collator_for_seq2seq(to_torch=False)      def test_data_collator_for_seq2seq_with_pt(self):         self._test_data_collator_for_seq2s...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_token_classification`

Occurrences: 2

Context: ... 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2])      def test_data_collator_for_token_classification(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_token_classification_works_with_pt_tensors`

Occurrences: 1

Context: ...0, 1, 2] + [tokenizer.pad_token_id] * 3)      def test_data_collator_for_token_classification_works_with_pt_tensors(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_whole_word_mask`

Occurrences: 2

Context: ...h.all(batch_3_labels == batch_5_labels))      def test_data_collator_for_whole_word_mask(self):         tokenizer = BertTokenizerFast(self...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_for_whole_word_mask_with_seed`

Occurrences: 2

Context: ...ch["labels"].shape, torch.Size((2, 10)))      def test_data_collator_for_whole_word_mask_with_seed(self):         tokenizer = BertTokenizerFast(self...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_with_flattening`

Occurrences: 2

Context: ...["input_ids"].shape, torch.Size([2, 8]))      def test_data_collator_with_flattening(self):         features = [             {"input_i...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_with_flattening_flash_attn_kwargs`

Occurrences: 2

Context: ... 0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5, 6])      def test_data_collator_with_flattening_flash_attn_kwargs(self):         features = [             {"input_i...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_with_flattening_seq_idx`

Occurrences: 2

Context: ...lf.assertEqual(batch["max_length_q"], 7)      def test_data_collator_with_flattening_seq_idx(self):         features = [             {"input_i...

[View in documentation](test_data_collator.py_docs.md)

### `test_data_collator_with_padding`

Occurrences: 2

Context: ...tch["inputs"].shape, torch.Size([8, 6]))      def test_data_collator_with_padding(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_default_classification_and_regression`

Occurrences: 2

Context: ...ch["inputs"].shape, torch.Size([8, 10]))      def test_default_classification_and_regression(self):         data_collator = default_data_colla...

[View in documentation](test_data_collator.py_docs.md)

### `test_default_collator_immutability`

Occurrences: 2

Context: ...nal, batch_data=features_batch         )      def test_default_collator_immutability(self):         features_base_single_label = [{"la...

[View in documentation](test_data_collator.py_docs.md)

### `test_default_with_dict`

Occurrences: 2

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_default_with_dict(self):         features = [{"label": i, "inputs":...

[View in documentation](test_data_collator.py_docs.md)

### `test_default_with_no_labels`

Occurrences: 2

Context: ...qual(batch["labels"].dtype, torch.float)      def test_default_with_no_labels(self):         features = [{"label": None, "input...

[View in documentation](test_data_collator.py_docs.md)

### `test_for_token_classification_collator_immutability`

Occurrences: 2

Context: ...nal, batch_data=features_batch         )      def test_for_token_classification_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_language_modelling_collator_immutability`

Occurrences: 2

Context: ...l_datatype=datatype_label,             )      def test_language_modelling_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_next_sentence_prediction_collator_immutability`

Occurrences: 2

Context: ... batch_data=pad_features_batch         )      def test_next_sentence_prediction_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_nsp`

Occurrences: 2

Context: ...ength             data_collator(example)      def test_nsp(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_permutation_language_modelling_collator_immutability`

Occurrences: 2

Context: ...al_data, batch_data=batch_data         )      def test_permutation_language_modelling_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_plm`

Occurrences: 2

Context: ...h.all(batch_3_labels == batch_5_labels))      def test_plm(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_sentence_order_prediction_collator_immutability`

Occurrences: 2

Context: ...nal, batch_data=features_batch         )      def test_sentence_order_prediction_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_seq2seq_collator_immutability`

Occurrences: 2

Context: ...            ignore_label=True,         )      def test_seq2seq_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_sop`

Occurrences: 2

Context: ...entence_label"].shape, torch.Size((2,)))      def test_sop(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `test_whole_world_masking_collator_immutability`

Occurrences: 2

Context: ...    ignore_label=True,                 )      def test_whole_world_masking_collator_immutability(self):         tokenizer = BertTokenizerFast(self...

[View in documentation](test_data_collator.py_docs.md)

### `test_with_padding_collator_immutability`

Occurrences: 2

Context: ...         label_datatype=float,         )      def test_with_padding_collator_immutability(self):         tokenizer = BertTokenizer(self.voc...

[View in documentation](test_data_collator.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...orch_available,     set_seed, ) from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_data_collator.py_docs.md)

### `to_torch`

Occurrences: 9

Context: ...3)      def _test_data_collator_for_seq2seq(self, to_torch):         def create_features(to_torch):         ...

[View in documentation](test_data_collator.py_docs.md)

### `token_classification_collators`

Occurrences: 6

Context: ... "labels": (0, 1, 2, 3, 4, 5)},         ]         token_classification_collators = [             DataCollatorForTokenClassificatio...

[View in documentation](test_data_collator.py_docs.md)

### `token_type_ids`

Occurrences: 20

Context: ...s = [             {"input_ids": [0, 1, 2, 3, 4], "token_type_ids": [0, 1, 2, 3, 4], "next_sentence_label": i}     ...

[View in documentation](test_data_collator.py_docs.md)

### `torch`

Occurrences: 173

Context: ...ingStrategy   if is_torch_available():     import torch   @require_torch class DataCollatorIntegrationTes...

[View in documentation](test_data_collator.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers import (     BertTokenizer,     BertTokenizerFast...

[View in documentation](test_data_collator.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tor,     is_torch_available,     set_seed, ) from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_data_collator.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import PaddingStrategy   if is_torch_available():...

[View in documentation](test_data_collator.py_docs.md)

### `unexpected_key`

Occurrences: 12

Context: ...     batch = data_collator(features)          for unexpected_key in [             "attention_mask",             "c...

[View in documentation](test_data_collator.py_docs.md)

### `unittest`

Occurrences: 6

Context: ....  import os import shutil import tempfile import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_data_collator.py_docs.md)

### `vocab_file`

Occurrences: 47

Context: ..."[CLS]", "[SEP]", "[PAD]", "[MASK]"]         self.vocab_file = os.path.join(self.tmpdirname, "vocab.txt")     ...

[View in documentation](test_data_collator.py_docs.md)

### `vocab_tokens`

Occurrences: 8

Context: ...    self.tmpdirname = tempfile.mkdtemp()          vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]"] ...

[View in documentation](test_data_collator.py_docs.md)

### `vocab_writer`

Occurrences: 8

Context: ...h open(self.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_data_collator.py_docs.md)

### `whole_word_masking_collator`

Occurrences: 4

Context: ...ta:             feature["labels"] = (1,)          whole_word_masking_collator = DataCollatorForWholeWordMask(tokenizer)        ...

[View in documentation](test_data_collator.py_docs.md)

### `word_ids`

Occurrences: 2

Context: ...sk)      def test__whole_word_mask(self):         word_ids = np.array(             [                 [-1, 1,...

[View in documentation](test_data_collator.py_docs.md)

