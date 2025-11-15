# Keywords: test_sequence_feature_extraction_common.py

**File**: `tests/test_sequence_feature_extraction_common.py`
**Keywords extracted**: 63

---

## Keyword Index

### `BatchFeature`

Occurrences: 9

Context: ...e.   import numpy as np  from transformers import BatchFeature from transformers.testing_utils import require_to...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `FeatureExtractionSavingTestMixin`

Occurrences: 2

Context: ...orch  from .test_feature_extraction_common import FeatureExtractionSavingTestMixin   class SequenceFeatureExtractionTestMixin(Featur...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 1

Context: ...n import FeatureExtractionSavingTestMixin   class SequenceFeatureExtractionTestMixin(FeatureExtractionSavingTestMixin):     # to overw...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ding="max_length"`         with self.assertRaises(ValueError):             feat_extract.pad(processed_features...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `_check_padding`

Occurrences: 3

Context: ...t_extract_tester.feature_size)         )      def _check_padding(self, numpify=False):         def _inputs_have_eq...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `_check_truncation`

Occurrences: 3

Context: ...in_length))             < 1e-3         )      def _check_truncation(self, numpify=False):         def _inputs_have_eq...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `_inputs_are_equal`

Occurrences: 5

Context: ...return False             return True          def _inputs_are_equal(input_1, input_2):             if len(input_1) !=...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `_inputs_have_equal_length`

Occurrences: 14

Context: ... _check_padding(self, numpify=False):         def _inputs_have_equal_length(input):             length = len(input[0])       ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...est", return_tensors="np")         self.assertIn("attention_mask", processed)         self.assertListEqual(list(pr...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `batch_features_input`

Occurrences: 10

Context: ..._name: speech_inputs}, tensor_type="np")          batch_features_input = processed_features[input_name]          if len(...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...ut.shape             == (self.feat_extract_tester.batch_size, len(speech_inputs[0]), self.feat_extract_tester....

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...elf.feat_extract_tester.prepare_inputs_for_common(equal_length=True)         processed_features = BatchFeature({...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `expected_length`

Occurrences: 5

Context: ...input_9 = input_9[input_name]          # retrieve expected_length as multiple of pad_to_multiple_of         expecte...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `expected_mult_pad_length`

Occurrences: 4

Context: ...rue(_inputs_are_equal(input_6, input_7))          expected_mult_pad_length = pad_max_length if pad_max_length % 10 == 0 else...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `feat_dict`

Occurrences: 6

Context: ...1e-2)      def test_attention_mask(self):         feat_dict = self.feat_extract_dict         feat_dict["retur...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `feat_extract`

Occurrences: 46

Context: ...est_feat_extract_common_properties(self):         feat_extract = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `feat_extract_dict`

Occurrences: 9

Context: ...re_extraction_class = None      @property     def feat_extract_dict(self):         return self.feat_extract_tester.pr...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `feat_extract_tester`

Occurrences: 20

Context: ...rwrite at feature extractactor specific tests     feat_extract_tester = None     feature_extraction_class = None      @...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `feature_extraction_class`

Occurrences: 9

Context: ...specific tests     feat_extract_tester = None     feature_extraction_class = None      @property     def feat_extract_dict(s...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `feature_size`

Occurrences: 10

Context: ...t)         self.assertTrue(hasattr(feat_extract, "feature_size"))         self.assertTrue(hasattr(feat_extract, ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...xtract_tester.prepare_inputs_for_common()         input_lengths = [len(x) for x in speech_inputs]         input_n...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `input_name`

Occurrences: 45

Context: ...xtraction_class(**self.feat_extract_dict)         input_name = feat_extract.model_input_names[0]          proc...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `input_np`

Occurrences: 2

Context: ...atchFeature({input_name: speech_inputs})          input_np = feat_extract.pad(processed_features, padding="l...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `input_pt`

Occurrences: 2

Context: ...ongest", return_tensors="np")[input_name]         input_pt = feat_extract.pad(processed_features, padding="l...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `input_slice`

Occurrences: 4

Context: ...           length = len(input[0])             for input_slice in input[1:]:                 if len(input_slice)...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `max_length`

Occurrences: 42

Context: ...3 = feat_extract.pad(processed_features, padding="max_length", max_length=len(speech_inputs[-1]))         inpu...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...        pad_max_length = self.feat_extract_tester.max_seq_length + pad_diff         pad_min_length = self.feat_ext...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `min_seq_length`

Occurrences: 1

Context: ...        pad_min_length = self.feat_extract_tester.min_seq_length         batch_size = self.feat_extract_tester.bat...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `model_input_names`

Occurrences: 7

Context: ...t_extract_dict)         input_name = feat_extract.model_input_names[0]          processed_features = BatchFeature({in...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ons and # limitations under the License.   import numpy as np  from transformers import BatchFeature from...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `pad_diff`

Occurrences: 7

Context: ...atchFeature({input_name: speech_inputs})          pad_diff = self.feat_extract_tester.seq_length_diff       ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `pad_max_length`

Occurrences: 12

Context: ... self.feat_extract_tester.seq_length_diff         pad_max_length = self.feat_extract_tester.max_seq_length + pad_d...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `pad_min_length`

Occurrences: 13

Context: ..._extract_tester.max_seq_length + pad_diff         pad_min_length = self.feat_extract_tester.min_seq_length        ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 15

Context: ...[2] == feature_size)          # test padding for `pad_to_multiple_of` for list[int] + numpy         input_6 = feat_ext...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...))         self.assertTrue(hasattr(feat_extract, "padding_value"))      def test_batch_feature(self):         spe...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `padding_vector_sum`

Occurrences: 6

Context: ...         # Check padding value is correct         padding_vector_sum = (np.ones(self.feat_extract_tester.feature_size)...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 1

Context: ...ct(self):         return self.feat_extract_tester.prepare_feat_extract_dict()      def test_feat_extract_common_properties(se...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 8

Context: ...         speech_inputs = self.feat_extract_tester.prepare_inputs_for_common()         feat_extract = self.feature_extraction_...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `processed_features`

Occurrences: 34

Context: ...name = feat_extract.model_input_names[0]          processed_features = BatchFeature({input_name: speech_inputs})      ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `processed_pad`

Occurrences: 5

Context: ...         max_length = min(input_lengths)          processed_pad = feat_extract.pad(             processed, paddin...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tchFeature from transformers.testing_utils import require_torch  from .test_feature_extraction_common import Feat...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ..._dict = self.feat_extract_dict         feat_dict["return_attention_mask"] = True         feat_extract = self.feature_extr...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...xtract.pad(processed_features, padding="longest", return_tensors="np")         input_4 = input_4[input_name]      ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...))         self.assertTrue(hasattr(feat_extract, "sampling_rate"))         self.assertTrue(hasattr(feat_extract, ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `seq_length_diff`

Occurrences: 1

Context: ...ts})          pad_diff = self.feat_extract_tester.seq_length_diff         pad_max_length = self.feat_extract_tester...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `speech_inputs`

Occurrences: 37

Context: ...lue"))      def test_batch_feature(self):         speech_inputs = self.feat_extract_tester.prepare_inputs_for_com...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...tures = BatchFeature({input_name: speech_inputs}, tensor_type="np")          batch_features_input = processed_f...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_attention_mask`

Occurrences: 1

Context: ...umpy().astype(np.float32).sum()) < 1e-2)      def test_attention_mask(self):         feat_dict = self.feat_extract_dict...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_attention_mask_with_truncation`

Occurrences: 1

Context: ...on_mask.sum(-1).tolist(), input_lengths)      def test_attention_mask_with_truncation(self):         feat_dict = self.feat_extract_dict...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_batch_feature`

Occurrences: 1

Context: ...(hasattr(feat_extract, "padding_value"))      def test_batch_feature(self):         speech_inputs = self.feat_extract_...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_batch_feature_pt`

Occurrences: 1

Context: ...ature_size)         )      @require_torch     def test_batch_feature_pt(self):         speech_inputs = self.feat_extract_...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_feat_extract_common_properties`

Occurrences: 1

Context: ...tract_tester.prepare_feat_extract_dict()      def test_feat_extract_common_properties(self):         feat_extract = self.feature_extrac...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_feature_extraction_common`

Occurrences: 1

Context: ...formers.testing_utils import require_torch  from .test_feature_extraction_common import FeatureExtractionSavingTestMixin   class S...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_padding_accepts_tensors_pt`

Occurrences: 1

Context: ...ncation(numpify=True)      @require_torch     def test_padding_accepts_tensors_pt(self):         feat_extract = self.feature_extrac...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_padding_from_array`

Occurrences: 1

Context: ...      self._check_padding(numpify=False)      def test_padding_from_array(self):         self._check_padding(numpify=True) ...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_padding_from_list`

Occurrences: 1

Context: ...alse(_inputs_have_equal_length(input_9))      def test_padding_from_list(self):         self._check_padding(numpify=False)...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_truncation_from_array`

Occurrences: 1

Context: ...   self._check_truncation(numpify=False)      def test_truncation_from_array(self):         self._check_truncation(numpify=Tru...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `test_truncation_from_list`

Occurrences: 1

Context: ...       self._check_padding(numpify=True)      def test_truncation_from_list(self):         self._check_truncation(numpify=Fal...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import BatchFeature from transformers.testing_utils import require_torch  from .test_feature_extracti...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ons under the License.   import numpy as np  from transformers import BatchFeature from transformers.testing_uti...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...as np  from transformers import BatchFeature from transformers.testing_utils import require_torch  from .test_feature_extracti...

[View in documentation](test_sequence_feature_extraction_common.py_docs.md)

