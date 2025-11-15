# Keywords: test_tokenization_pop2piano.py

**File**: `tests/models/pop2piano/test_tokenization_pop2piano.py`
**Keywords extracted**: 99

---

## Keyword Index

### `BatchEncoding`

Occurrences: 6

Context: ...ch, ) from transformers.tokenization_utils import BatchEncoding   if is_torch_available():     import torch   req...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...from transformers.feature_extraction_utils import BatchFeature from transformers.testing_utils import (     is_p...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `Pop2PianoTokenizer`

Occurrences: 9

Context: ...mitations under the License. """ Please note that Pop2PianoTokenizer is too far from our usual tokenizers and thus can...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `Pop2PianoTokenizerTest`

Occurrences: 1

Context: ...nizer   @require_torch @require_pretty_midi class Pop2PianoTokenizerTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...pretty_midi class Pop2PianoTokenizerTest(unittest.TestCase):     def setUp(self):         super().setUp()   ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 1

Context: ...from our usual tokenizers and thus cannot use the TokenizerTesterMixin class. """  import shutil import tempfile import ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... "right")          self.assertRaises(             ValueError,             Pop2PianoTokenizer.from_pretrained, ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...additional_special_token")         self.tokenizer.add_special_tokens({"additional_special_tokens": additional_special_...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...ab), len(self.tokenizer))          self.tokenizer.add_tokens(["asdfasdfasdfasdf"])         vocab = [self.token...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `additional_special_tokens`

Occurrences: 6

Context: ...f.tokenizer.add_tokens(["bim", "bambam"])         additional_special_tokens = self.tokenizer.additional_special_tokens       ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `after_token_ids`

Occurrences: 2

Context: ...zer.__class__.from_pretrained(tmpdirname)         after_token_ids = after_tokenizer(sample_notes)["token_ids"]     ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `after_tokenizer`

Occurrences: 4

Context: ...lf.tokenizer.save_pretrained(tmpdirname)          after_tokenizer = self.tokenizer.__class__.from_pretrained(tmpdir...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `after_vocab`

Occurrences: 4

Context: ...fter_tokenizer(sample_notes)["token_ids"]         after_vocab = after_tokenizer.get_vocab()         self.assert...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ... 1, 1, 1, 1, 0, 0, 0, 0]])          torch.testing.assert_close(output["token_ids"], expected_output_token_ids, r...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...=1e-4)         torch.testing.assert_close(output["attention_mask"], expected_output_attention_mask, rtol=1e-4, ato...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `attention_mask_beatsteps`

Occurrences: 1

Context: ...      axis=0,                 ),                 "attention_mask_beatsteps": torch.ones([2, 955]),                 "attentio...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `attention_mask_extrapolated_beatstep`

Occurrences: 1

Context: ...eatsteps": torch.ones([2, 955]),                 "attention_mask_extrapolated_beatstep": torch.ones([2, 1000]),             }         ) ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...igned to make sure that         # the tokenizer's batch_decode can deal with attention_mask in feature-extractor...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `before_token_ids`

Occurrences: 2

Context: ...cial_tokens": additional_special_tokens})         before_token_ids = self.tokenizer(sample_notes)["token_ids"]      ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `before_vocab`

Occurrences: 2

Context: ...self.tokenizer(sample_notes)["token_ids"]         before_vocab = self.tokenizer.get_vocab()         self.tokeniz...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...len(vocab_dict))          vocab = [self.tokenizer.convert_ids_to_tokens(i) for i in range(len(self.tokenizer))]         s...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `do_not_pad`

Occurrences: 2

Context: ...notes_without_padding = tokenizer(notes, padding="do_not_pad")["token_ids"]         padding_size = max_length ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `expected_end_timings`

Occurrences: 2

Context: ...e-4)          # Checking note end timings         expected_end_timings = torch.tensor(             [                 0.1...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `expected_output_attention_mask`

Occurrences: 2

Context: ..., 132, 74, 134, 134, 134, 134]]         )         expected_output_attention_mask = torch.tensor([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `expected_output_token_ids`

Occurrences: 2

Context: ...tchEncoding))          # check the values         expected_output_token_ids = torch.tensor(             [[134, 133, 74, 135, ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `expected_start_timings`

Occurrences: 2

Context: ...d)          # Checking note start timings         expected_start_timings = torch.tensor(             [                 0.0...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `extrapolated_beatstep`

Occurrences: 4

Context: ... with model, feature-extractor outputs(beatsteps, extrapolated_beatstep)          # Please note that this test does not t...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...mport tempfile import unittest  from transformers.feature_extraction_utils import BatchFeature from transformers.testing_uti...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `feature_extractor_output`

Occurrences: 2

Context: ...lf.tokenizer.batch_decode(token_ids=model_output, feature_extractor_output=input_features)[             "pretty_midi_objects...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...tUp()         self.tokenizer = Pop2PianoTokenizer.from_pretrained("sweetcocoa/pop2piano")      def get_input_notes(...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `full_encoded_notes`

Occurrences: 10

Context: ...      tokenizer.truncation_side = "right"         full_encoded_notes = tokenizer(notes)["token_ids"]         full_enco...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `full_encoded_notes_length`

Occurrences: 10

Context: ...ded_notes = tokenizer(notes)["token_ids"]         full_encoded_notes_length = len(full_encoded_notes)         truncated_notes...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `get_input_notes`

Occurrences: 6

Context: ....from_pretrained("sweetcocoa/pop2piano")      def get_input_notes(self):         notes = [             [           ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `get_vocab`

Occurrences: 3

Context: ..._vocab(self):         vocab_dict = self.tokenizer.get_vocab()         self.assertIsInstance(vocab_dict, dict)...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `input_features`

Occurrences: 4

Context: ...         ],             axis=0,         )         input_features = BatchFeature(             {                 "be...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `is_pretty_midi_available`

Occurrences: 2

Context: ...ture from transformers.testing_utils import (     is_pretty_midi_available,     is_torch_available,     require_pretty_midi,...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ..._utils import (     is_pretty_midi_available,     is_torch_available,     require_pretty_midi,     require_torch, ) fr...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `longest_first`

Occurrences: 2

Context: ...uncated_notes_left = tokenizer(notes, truncation="longest_first")["token_ids"]         self.assertEqual(len(trunc...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `max_length`

Occurrences: 16

Context: ...        return_tensors="pt",             padding="max_length",             truncation=True,             max_le...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...        if "attention_mask" not in self.tokenizer.model_input_names:             self.skipTest(reason="This model doe...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `model_output`

Occurrences: 4

Context: ...ee the `test_batch_decode_outputs` test.          model_output = torch.concatenate(             [               ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `new_additional_special_token`

Occurrences: 2

Context: ..._tokens         additional_special_tokens.append("new_additional_special_token")         self.tokenizer.add_special_tokens({"add...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `no_padding`

Occurrences: 1

Context: ...G - Check that nothing is done for 'longest' and 'no_padding'         notes_without_padding = tokenizer(notes)...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `no_truncation`

Occurrences: 1

Context: ...N - Check that nothing is done for 'longest' and 'no_truncation'         tokenizer.truncation_side = "right"     ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `normal_tokens`

Occurrences: 6

Context: ...on="No padding token.")         else:             normal_tokens = self.tokenizer(notes[0], padding=True, pad_to_m...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `notes_without_padding`

Occurrences: 15

Context: ...  padded_notes_length = len(padded_notes)         notes_without_padding = tokenizer(notes, padding="do_not_pad")["token_i...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ...l_tokens = self.tokenizer(notes[0], padding=True, pad_to_multiple_of=8)             for key, value in normal_tokens.it...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...self.get_input_notes()          if self.tokenizer.pad_token is None:             self.skipTest(reason="No pad...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... max_length = 20          padding_idx = tokenizer.pad_token_id          # RIGHT PADDING - Check that it correctl...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padded_features`

Occurrences: 3

Context: ..., "attention_mask": [1, 1, 0]},         ]         padded_features = self.tokenizer.pad(features)         if self.to...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padded_notes`

Occurrences: 6

Context: ...         tokenizer.padding_side = "right"         padded_notes = tokenizer(notes, padding="max_length", max_leng...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padded_notes_left`

Occurrences: 6

Context: ...          tokenizer.padding_side = "left"         padded_notes_left = tokenizer(notes, padding="longest")["token_ids"...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padded_notes_length`

Occurrences: 4

Context: ...gth", max_length=max_length)["token_ids"]         padded_notes_length = len(padded_notes)         notes_without_padding...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padded_notes_right`

Occurrences: 6

Context: ...         tokenizer.padding_side = "right"         padded_notes_right = tokenizer(notes, padding=False)["token_ids"]   ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...notes = notes[0]         max_length = 20          padding_idx = tokenizer.pad_token_id          # RIGHT PADDING...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padding_side`

Occurrences: 12

Context: ...Tokenizer.from_pretrained("sweetcocoa/pop2piano", padding_side="left")         self.assertEqual(tokenizer_p.padd...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `padding_size`

Occurrences: 4

Context: ...notes, padding="do_not_pad")["token_ids"]         padding_size = max_length - len(notes_without_padding)        ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `predicted_end_timings`

Occurrences: 5

Context: ...t["notes"]), 4)          predicted_start_timings, predicted_end_timings = [], []         for i in output["notes"]:       ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `predicted_start_timings`

Occurrences: 5

Context: ...elf.assertEqual(len(output["notes"]), 4)          predicted_start_timings, predicted_end_timings = [], []         for i in ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `pretty_midi`

Occurrences: 11

Context: ...available() if requirements_available:     import pretty_midi      from transformers import Pop2PianoTokenizer ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `pretty_midi_objects`

Occurrences: 1

Context: ...re_extractor_output=input_features)[             "pretty_midi_objects"         ]          # check length         self.a...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `require_pretty_midi`

Occurrences: 2

Context: ...retty_midi_available,     is_torch_available,     require_pretty_midi,     require_torch, ) from transformers.tokenizat...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... is_torch_available,     require_pretty_midi,     require_torch, ) from transformers.tokenization_utils import Ba...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `requirements_available`

Occurrences: 2

Context: ...ing   if is_torch_available():     import torch   requirements_available = is_torch_available() and is_pretty_midi_availab...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...tion=True,             max_length=10,             return_attention_mask=True,         )          # check the output type ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... = self.tokenizer(             notes,             return_tensors="pt",             padding="max_length",          ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `sample_notes`

Occurrences: 3

Context: ...         tmpdirname = tempfile.mkdtemp()          sample_notes = self.get_input_notes()          self.tokenizer....

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...self.tokenizer.get_vocab()         self.tokenizer.save_pretrained(tmpdirname)          after_tokenizer = self.token...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...op2PianoTokenizerTest(unittest.TestCase):     def setUp(self):         super().setUp()         self.token...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...t use the TokenizerTesterMixin class. """  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...nizerTesterMixin class. """  import shutil import tempfile import unittest  from transformers.feature_extrac...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_batch_decode`

Occurrences: 1

Context: ...ut_attention_mask, rtol=1e-4, atol=1e-4)      def test_batch_decode(self):         # test batch decode with model, fe...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_batch_decode_outputs`

Occurrences: 2

Context: ... For the accuracy check         # please see the `test_batch_decode_outputs` test.          model_output = torch.concatenate(...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...      ],         ]          return notes      def test_call(self):         notes = self.get_input_notes()    ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...icted_end_timings, rtol=1e-4, atol=1e-4)      def test_get_vocab(self):         vocab_dict = self.tokenizer.get_vo...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_padding_side_in_kwargs`

Occurrences: 1

Context: ...kens)          shutil.rmtree(tmpdirname)      def test_padding_side_in_kwargs(self):         tokenizer_p = Pop2PianoTokenizer.f...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_padding_to_multiple_of`

Occurrences: 1

Context: ...runcated_notes_left, full_encoded_notes)      def test_padding_to_multiple_of(self):         notes = self.get_input_notes()    ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_padding_with_attention_mask`

Occurrences: 1

Context: ...     pad_to_multiple_of=8,             )      def test_padding_with_attention_mask(self):         if self.tokenizer.pad_token is Non...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_right_and_left_padding`

Occurrences: 1

Context: ...runcation_side="unauthorized",         )      def test_right_and_left_padding(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_right_and_left_truncation`

Occurrences: 1

Context: ...added_notes_left, notes_without_padding)      def test_right_and_left_truncation(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...rtEqual(len(vocab), len(self.tokenizer))      def test_save_and_load_tokenizer(self):         tmpdirname = tempfile.mkdtemp()   ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `test_truncation_side_in_kwargs`

Occurrences: 1

Context: ...  padding_side="unauthorized",         )      def test_truncation_side_in_kwargs(self):         tokenizer_p = Pop2PianoTokenizer.f...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ction_utils import BatchFeature from transformers.testing_utils import (     is_pretty_midi_available,     is_tor...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `token_ids`

Occurrences: 24

Context: ... 0]])          torch.testing.assert_close(output["token_ids"], expected_output_token_ids, rtol=1e-4, atol=1e-...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...etty_midi,     require_torch, ) from transformers.tokenization_utils import BatchEncoding   if is_torch_available():  ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `tokenizer_p`

Occurrences: 8

Context: ...   def test_padding_side_in_kwargs(self):         tokenizer_p = Pop2PianoTokenizer.from_pretrained("sweetcocoa/...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `torch`

Occurrences: 36

Context: ...tchEncoding   if is_torch_available():     import torch   requirements_available = is_torch_available() a...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers.feature_extraction_utils import BatchFeature from...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `transformers.feature_extraction_utils`

Occurrences: 1

Context: ...port shutil import tempfile import unittest  from transformers.feature_extraction_utils import BatchFeature from transformers.testing_uti...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...feature_extraction_utils import BatchFeature from transformers.testing_utils import (     is_pretty_midi_available,     is_tor...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...   require_pretty_midi,     require_torch, ) from transformers.tokenization_utils import BatchEncoding   if is_torch_available():  ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `truncated_notes`

Occurrences: 6

Context: ...ed_notes_length = len(full_encoded_notes)         truncated_notes = tokenizer(notes, max_length=full_encoded_notes_...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `truncated_notes_left`

Occurrences: 6

Context: ...       tokenizer.truncation_side = "left"         truncated_notes_left = tokenizer(notes, truncation="longest_first")["t...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `truncated_notes_right`

Occurrences: 6

Context: ...      tokenizer.truncation_side = "right"         truncated_notes_right = tokenizer(notes, truncation=True)["token_ids"] ...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `truncation_side`

Occurrences: 11

Context: ...Tokenizer.from_pretrained("sweetcocoa/pop2piano", truncation_side="left")         self.assertEqual(tokenizer_p.trun...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `truncation_size`

Occurrences: 7

Context: ...et_input_notes()         notes = notes[0]         truncation_size = 3          # RIGHT TRUNCATION - Check that it c...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... class. """  import shutil import tempfile import unittest  from transformers.feature_extraction_utils impor...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

### `vocab_dict`

Occurrences: 3

Context: ...atol=1e-4)      def test_get_vocab(self):         vocab_dict = self.tokenizer.get_vocab()         self.assertI...

[View in documentation](test_tokenization_pop2piano.py_docs.md)

