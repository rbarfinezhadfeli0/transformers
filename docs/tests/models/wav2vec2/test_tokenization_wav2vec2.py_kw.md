# Keywords: test_tokenization_wav2vec2.py

**File**: `tests/models/wav2vec2/test_tokenization_wav2vec2.py`
**Keywords extracted**: 181

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...mport numpy as np  from transformers import (     AddedToken,     Wav2Vec2Config,     Wav2Vec2CTCTokenizer,   ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ... #        from transformers import AutoTokenizer, AutoFeatureExtractor, AutoModelForCTC         #        from datasets i...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...  # ```         #        from transformers import AutoTokenizer, AutoFeatureExtractor, AutoModelForCTC         # ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...okenizerOutput))              # transform list to ModelOutput             outputs_batch_2 = Wav2Vec2CTCTokenize...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...enizer.encoder, ita_vocab)          with tempfile.TemporaryDirectory() as tempdir:             tempfile_path = os.path...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...urn values   class Wav2Vec2TokenizerTest(unittest.TestCase):     tokenizer_class = Wav2Vec2Tokenizer      @c...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   global_rng = random.Random()   # Copied from te...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 4

Context: ...mers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES, Wav2Vec2CTCTokenizerOutput from transformers.tes...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `Wav2Vec2CTCTokenizerTest`

Occurrences: 1

Context: ...ask, config.feat_extract_norm == "layer")   class Wav2Vec2CTCTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `Wav2Vec2TokenizerTest`

Occurrences: 1

Context: ...(rng.random() * scale)      return values   class Wav2Vec2TokenizerTest(unittest.TestCase):     tokenizer_class = Wav2Vec...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `_check_zero_mean_unit_variance`

Occurrences: 4

Context: ...nput_values = processed.input_values          def _check_zero_mean_unit_variance(input_vector):             self.assertTrue(np.abs...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `_input_values_are_equal`

Occurrences: 4

Context: ...return False             return True          def _input_values_are_equal(input_values_1, input_values_2):             if l...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `_input_values_have_equal_length`

Occurrences: 4

Context: ...ef test_padding(self, max_length=50):         def _input_values_have_equal_length(input_values):             length = len(input_val...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `add_special_tokens`

Occurrences: 6

Context: ...okenizer.add_tokens(["!", "?"])         tokenizer.add_special_tokens({"cls_token": "$$$"})          sample_ids = [    ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `add_tokens`

Occurrences: 11

Context: ...("facebook/wav2vec2-base-960h")         tokenizer.add_tokens(["!", "?"])         tokenizer.add_special_tokens(...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `added_tokens`

Occurrences: 1

Context: ...ES_NAMES.values()) + ("special_tokens_map.json", "added_tokens.json")),             sorted(x.split(os.path.sep)[...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ...aaa bbbbbb", "cccccccccdddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `additional_special_tokens`

Occurrences: 5

Context: ...         tokenizer.add_tokens(["?", "!"])         additional_special_tokens = tokenizer.additional_special_tokens         add...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `after_tokenizer`

Occurrences: 7

Context: ...   tokenizer.save_pretrained(tmpdirname)          after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `after_tokens`

Occurrences: 4

Context: ...zer.__class__.from_pretrained(tmpdirname)         after_tokens = after_tokenizer.decode(sample_ids)         afte...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `after_vocab`

Occurrences: 4

Context: ...kens = after_tokenizer.decode(sample_ids)         after_vocab = after_tokenizer.get_vocab()          self.asser...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...ge(800, 1400, 200)]          # default case -> no attention_mask is returned         tokenizer = self.get_tokenize...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `batch_decode`

Occurrences: 14

Context: ...e(sample_ids[0])         batch_tokens = tokenizer.batch_decode(sample_ids)         self.assertEqual(tokens, batc...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         tokenizer = self.get_tokenizer()         ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `batch_tokens`

Occurrences: 16

Context: ... tokens = tokenizer.decode(sample_ids[0])         batch_tokens = tokenizer.batch_decode(sample_ids)         self...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `before_len`

Occurrences: 5

Context: ...         tmpdirname = tempfile.mkdtemp()          before_len = len(tokenizer)         sample_ids = [0, 1, 4, 8...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `before_tokens`

Occurrences: 4

Context: ...      sample_ids = [0, 1, 4, 8, 9, 0, 12]         before_tokens = tokenizer.decode(sample_ids)         before_voc...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `before_vocab`

Occurrences: 4

Context: ...ore_tokens = tokenizer.decode(sample_ids)         before_vocab = tokenizer.get_vocab()         tokenizer.save_pr...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...p = {"pad_token": "<pad>", "unk_token": "<unk>", "bos_token": "<s>", "eos_token": "</s>"}          cls.tmpdir...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ..."train", streaming=True)         #        ds = ds.cast_column("audio", datasets.Audio(sampling_rate=16_000))   ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `char_offsets`

Occurrences: 18

Context: ...("text" in outputs_char)         self.assertTrue("char_offsets" in outputs_char)         self.assertTrue(isinsta...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `char_offsets_end`

Occurrences: 2

Context: ...utput["char_offsets"][0], "start_offset")         char_offsets_end = self.get_from_offsets(output["char_offsets"][0]...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `char_offsets_start`

Occurrences: 2

Context: ...ffsets(output["char_offsets"][0], "char")         char_offsets_start = self.get_from_offsets(output["char_offsets"][0]...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `char_offsets_text`

Occurrences: 2

Context: ..._offsets=True, output_word_offsets=True)          char_offsets_text = self.get_from_offsets(output["char_offsets"][0]...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `char_time_stamps_end`

Occurrences: 2

Context: ...ec2_base, 2) for c in char_offsets_start]         char_time_stamps_end = [round(c * time_offset_wav2vec2_base, 2) for c ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `char_time_stamps_start`

Occurrences: 2

Context: ...ansform offsets to time stamps in seconds         char_time_stamps_start = [round(c * time_offset_wav2vec2_base, 2) for c ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `check_ita_first`

Occurrences: 3

Context: ...ta_vocab}          def check_tokenizer(tokenizer, check_ita_first=False):             if check_ita_first:          ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `check_list_tuples_equal`

Occurrences: 4

Context: ...    tokenizer = self.get_tokenizer()          def check_list_tuples_equal(outputs_batch, outputs_list):             self.as...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `check_tokenizer`

Occurrences: 3

Context: ... "spa": spa_vocab, "ita": ita_vocab}          def check_tokenizer(tokenizer, check_ita_first=False):             if...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ..."!", "?"])         tokenizer.add_special_tokens({"cls_token": "$$$"})          sample_ids = [             [  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `common_voice`

Occurrences: 2

Context: ...h")         #         #        ds = load_dataset("common_voice", "en", split="train", streaming=True)         # ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...er), len(vocab_dict))          vocab = [tokenizer.convert_ids_to_tokens(i) for i in range(len(tokenizer))]         self.a...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...ommon tokenizer tests assumes that the output of `convert_tokens_to_string` is a string which         # is not the case for ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...eExtractor, AutoModelForCTC         #        from datasets import load_dataset         #        import datas...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...r(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ion(self):         tokenizer = self.get_tokenizer(do_normalize=True)         speech_inputs = [floats_list((1, x)...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `ds_iter`

Occurrences: 2

Context: ...ets.Audio(sampling_rate=16_000))         #        ds_iter = iter(ds)         #        sample = next(ds_iter...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         tokenizer = self.ge...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `end_offset`

Occurrences: 23

Context: ...l(self.get_from_offsets(outputs["char_offsets"], "end_offset"), [1, 6, 8, 11, 13, 14, 15])          # check th...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `eng_vocab`

Occurrences: 4

Context: ...], str)      def test_nested_vocab(self):         eng_vocab = {"a": 7, "b": 8}         spa_vocab = {"a": 23, ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...pad>", "unk_token": "<unk>", "bos_token": "<s>", "eos_token": "</s>"}          cls.tmpdirname = tempfile.mkdt...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-3], tok...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_char_time_stamps_end`

Occurrences: 2

Context: ...6, 6.6, 6.62, 6.66, 6.8, 6.82, 6.9, 6.96]         expected_char_time_stamps_end = [1.44, 1.46, 1.54, 1.64, 1.66, 1.8, 1.86, 1.9, ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_char_time_stamps_start`

Occurrences: 2

Context: ..., 'H', 'E', ' ', 'W', 'A', 'L', 'L', ' ']         expected_char_time_stamps_start = [1.42, 1.44, 1.52, 1.58, 1.64, 1.76, 1.82, 1.88...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_char_time_stamps_text`

Occurrences: 2

Context: ...time_offset_wav2vec2_base = 320 / 16_000          expected_char_time_stamps_text = ['W', 'H', 'Y', ' ', 'D', 'O', 'E', 'S', ' ', '...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_sent`

Occurrences: 4

Context: ...izer(vocab_file)  # , unk_token="<unk>")          expected_sent = tokenizer.decode(tokenizer(sent).input_ids, spa...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_word_time_stamps_end`

Occurrences: 2

Context: ... 5.28, 5.68, 5.8, 5.94, 6.32, 6.54, 6.66]         expected_word_time_stamps_end = [1.54, 1.9, 2.9, 3.16, 3.52, 3.72, 4.04, 4.18, ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_word_time_stamps_start`

Occurrences: 2

Context: ...'ON', 'THE', 'RIVT', 'AP', 'THE', 'WALL']         expected_word_time_stamps_start = [1.42, 1.64, 2.26, 3.0, 3.28, 3.62, 3.8, 4.1, 4...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `expected_word_time_stamps_text`

Occurrences: 2

Context: ....62, 6.66, 6.68, 6.82, 6.84, 6.94, 7.02]          expected_word_time_stamps_text = ['WHY', 'DOES', 'MILISANDRA', 'LOOK', 'LIKE', '...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...sertEqual(tokenizer.return_attention_mask, config.feat_extract_norm == "layer")   class Wav2Vec2CTCTokenizerTest(Toke...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...d("facebook/wav2vec2-base-960h")         #        feature_extractor = AutoFeatureExtractor.from_pretrained("facebook/...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `floats_list`

Occurrences: 7

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `from_pretrained`

Occurrences: 21

Context: ...r cls.tmpdirname         return Wav2Vec2Tokenizer.from_pretrained(pretrained_name, **kwargs)      def test_tokenize...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/wav2vec2-base-960h"     tokenizer_cla...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `get_from_offsets`

Occurrences: 19

Context: ...l(sent, expected_sent)      @staticmethod     def get_from_offsets(offsets, key):         retrieved_list = [d[key] f...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `get_tokenizer`

Occurrences: 15

Context: ...s(vocab_tokens) + "\n")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `get_tokenizers`

Occurrences: 2

Context: ...tokens_tokenizer(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `get_vocab`

Occurrences: 5

Context: ...lf.get_tokenizer()         vocab_dict = tokenizer.get_vocab()         self.assertIsInstance(vocab_dict, dict)...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...tokenization_common import TokenizerTesterMixin   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...          self.assertIn(parameter_name, tokenizer.init_kwargs)      def test_zero_mean_unit_variance_normalizat...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...okens("x")         token_ids = tokenizer("C x A").input_ids         self.assertEqual(token_ids, [19, 4, 32, 4...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `input_values`

Occurrences: 26

Context: ... tokenizer(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = tokenizer(np_speech...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `input_values_slice`

Occurrences: 2

Context: ...    length = len(input_values[0])             for input_values_slice in input_values[1:]:                 if len(input...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `input_vector`

Occurrences: 3

Context: ...alues          def _check_zero_mean_unit_variance(input_vector):             self.assertTrue(np.abs(np.mean(inpu...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `inspect`

Occurrences: 3

Context: .... """Tests for the Wav2Vec2 tokenizer."""  import inspect import json import os import random import shutil...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `ita_vocab`

Occurrences: 4

Context: ...8}         spa_vocab = {"a": 23, "c": 88}         ita_vocab = {"a": 6, "d": 9}          nested_vocab = {"eng"...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `json`

Occurrences: 9

Context: ...the Wav2Vec2 tokenizer."""  import inspect import json import os import random import shutil import temp...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ModelForCTC         #        from datasets import load_dataset         #        import datasets         #       ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...nc_seq_2, atol=1e-3))      def test_padding(self, max_length=50):         def _input_values_have_equal_length(...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...nizer return the         # attention_mask         model_id = "facebook/wav2vec2-base-960h"         config = ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `nested_vocab`

Occurrences: 2

Context: ...88}         ita_vocab = {"a": 6, "d": 9}          nested_vocab = {"eng": eng_vocab, "spa": spa_vocab, "ita": ita...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `new_tokens`

Occurrences: 5

Context: ...-960h")         tokenizer.add_tokens(["!", "?", "<new_tokens>"])         tokenizer.add_special_tokens({"cls_to...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `new_toks`

Occurrences: 4

Context: ...ssertEqual(vocab_size, all_size)                  new_toks = ["aaaaa bbbbbb", "cccccccccdddddddd"]          ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `np_speech_inputs`

Occurrences: 5

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import (     AddedToken,...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `output_char_offsets`

Occurrences: 7

Context: ...      outputs_char = tokenizer.decode(sample_ids, output_char_offsets=True)         # check Wav2Vec2CTCTokenizerOutput ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `output_word_offsets`

Occurrences: 7

Context: ...      outputs_word = tokenizer.decode(sample_ids, output_word_offsets=True)         # check Wav2Vec2CTCTokenizerOutput ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `outputs_batch`

Occurrences: 9

Context: ..._tokenizer()          def check_list_tuples_equal(outputs_batch, outputs_list):             self.assertTrue(isins...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `outputs_char`

Occurrences: 8

Context: ...d_token_id, 15, 8, 98]         # fmt: on          outputs_char = tokenizer.decode(sample_ids, output_char_offset...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `outputs_char_batch`

Occurrences: 2

Context: ... is identical to `decode`          # char         outputs_char_batch = tokenizer.batch_decode(sample_ids, output_char_...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `outputs_list`

Occurrences: 4

Context: ...       def check_list_tuples_equal(outputs_batch, outputs_list):             self.assertTrue(isinstance(outputs_...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `outputs_word`

Occurrences: 8

Context: ...tputs_char, Wav2Vec2CTCTokenizerOutput))          outputs_word = tokenizer.decode(sample_ids, output_word_offset...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `outputs_word_batch`

Occurrences: 2

Context: ...char_batch, outputs_char)          # word         outputs_word_batch = tokenizer.batch_decode(sample_ids, output_word_...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...        input_values_6 = tokenizer(speech_inputs, pad_to_multiple_of=500).input_values         input_values_7 = tokeni...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...len(vocab))))          cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>", "bos_token": "<s...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `pad_token_id`

Occurrences: 20

Context: ... sample_ids = [             [11, 5, 15, tokenizer.pad_token_id, 15, 8, 98],             [24, 22, 5, tokenizer.wo...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `parameter_name`

Occurrences: 2

Context: ...    tokenizer = self.get_tokenizer()          for parameter_name, parameter in signature.parameters.items():      ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `pred_ids`

Occurrences: 4

Context: ...etrained("facebook/wav2vec2-base-960h")         # pred_ids correspond to the following code         # ```   ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `pretrained_name`

Occurrences: 10

Context: ...\n")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 1

Context: ...      pretrained_name = list(self.tokenizer_class.pretrained_vocab_files_map["vocab_file"].keys())[0]         tokenizer = self...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `random`

Occurrences: 4

Context: ...."""  import inspect import json import os import random import shutil import tempfile import unittest  im...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...text"], outputs_batch_2["text"])              def recursive_check(list_or_dict_1, list_or_dict_2):                 ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `replace_additional_special_tokens`

Occurrences: 1

Context: ...onal_special_tokens": additional_special_tokens}, replace_additional_special_tokens=False         )         before_tokens = tokenizer...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `replace_word_delimiter_char`

Occurrences: 2

Context: ...kenizer._get_word_offsets(char_offsets, tokenizer.replace_word_delimiter_char)          self.assertEqual(             word_offs...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...izerOutput from transformers.testing_utils import require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `retrieved_list`

Occurrences: 2

Context: ...d     def get_from_offsets(offsets, key):         retrieved_list = [d[key] for d in offsets]         return retrie...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...ntion_mask         tokenizer = self.get_tokenizer(return_attention_mask=True)         processed = tokenizer(speech_inputs...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...encoded_sequences_1 = tokenizer(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `sample_ids`

Occurrences: 33

Context: ...retrained("facebook/wav2vec2-base-960h")          sample_ids = [             [11, 5, 15, tokenizer.pad_token_i...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...      ds = ds.cast_column("audio", datasets.Audio(sampling_rate=16_000))         #        ds_iter = iter(ds)     ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...le.mkdtemp()          tokenizer_files = tokenizer.save_pretrained(tmpdirname2)         self.assertSequenceEqual(   ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `setUpClass`

Occurrences: 4

Context: ...ass = Wav2Vec2Tokenizer      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `set_target_lang`

Occurrences: 4

Context: ...zer.encoder, ita_vocab)                 tokenizer.set_target_lang("eng")              self.assertEqual(tokenizer.en...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...nspect import json import os import random import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...tch_tokens_2 = tokenizer.batch_decode(sample_ids, skip_special_tokens=True)          self.assertEqual(batch_tokens, ["H...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `spa_vocab`

Occurrences: 3

Context: ...lf):         eng_vocab = {"a": 7, "b": 8}         spa_vocab = {"a": 23, "c": 88}         ita_vocab = {"a": 6,...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 2

Context: ...ent = tokenizer.decode(tokenizer(sent).input_ids, spaces_between_special_tokens=True)         self.assertEqual(sent, expected_sen...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `special_tokenizer`

Occurrences: 2

Context: ...er.save_pretrained(os.path.join(self.tmpdirname, "special_tokenizer"))         tokenizer = Wav2Vec2CTCTokenizer.from_...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `special_tokens_map`

Occurrences: 7

Context: ... dict(zip(vocab, range(len(vocab))))          cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>", "b...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `speech_inputs`

Occurrences: 21

Context: ...hree inputs of length 800, 1000, and 1200         speech_inputs = [floats_list((1, x))[0] for x in range(800, 140...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `start_offset`

Occurrences: 23

Context: ...l(self.get_from_offsets(outputs["char_offsets"], "start_offset"), [0, 1, 6, 8, 12, 13, 14])         # 1 is H, 6 ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `target_lang`

Occurrences: 2

Context: ...r = Wav2Vec2CTCTokenizer.from_pretrained(tempdir, target_lang="eng")          check_tokenizer(tokenizer)       ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `temp_file`

Occurrences: 2

Context: ...on")             with open(tempfile_path, "w") as temp_file:                 json.dump(nested_vocab, temp_fil...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `tempfile`

Occurrences: 8

Context: ...json import os import random import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `tempfile_path`

Occurrences: 2

Context: ...file.TemporaryDirectory() as tempdir:             tempfile_path = os.path.join(tempdir, "vocab.json")            ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...# overwrite from test_tokenization_common     def test_add_tokens_tokenizer(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...atch_tokens_2, ["HELO!? !?", "BYE BYE"])      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_convert_tokens_to_string_format`

Occurrences: 1

Context: ...e_plus_sent_to_model(self):         pass      def test_convert_tokens_to_string_format(self):         # The default common tokenizer tes...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...map)          shutil.rmtree(tmpdirname2)      def test_get_vocab(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_nested_vocab`

Occurrences: 1

Context: ...lf.assertIsInstance(output["text"], str)      def test_nested_vocab(self):         eng_vocab = {"a": 7, "b": 8}      ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_offsets`

Occurrences: 1

Context: ...n offsets]         return retrieved_list      def test_offsets(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_offsets_batch`

Occurrences: 1

Context: ...offset": 5, "end_offset": 8}],         )      def test_offsets_batch(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_offsets_integration`

Occurrences: 1

Context: ...ist_tuples_equal(outputs_batch, outputs)      def test_offsets_integration(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_padding(self, max_length=50):         def _input_values_h...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_pretrained_checkpoints_are_set_correctly`

Occurrences: 1

Context: ...000, 1200])      @slow     @require_torch     def test_pretrained_checkpoints_are_set_correctly(self):         # this test makes sure that models...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_return_attention_mask`

Occurrences: 1

Context: ...zero_mean_unit_variance(input_values[2])      def test_return_attention_mask(self):         speech_inputs = [floats_list((1, x...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...h"     tokenizer_class = Wav2Vec2CTCTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ....assertEqual(len(vocab), len(tokenizer))      def test_save_and_load_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...rray(input_values_8[2])[1200:])) < 1e-3)      def test_save_pretrained(self):         pretrained_name = list(self.tokeni...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_special_characters_in_vocab`

Occurrences: 1

Context: ...!?<new_tokens>", "BYE BYE<new_tokens>"])      def test_special_characters_in_vocab(self):         sent = "ʈʰ æ æ̃ ˧ kʰ"          voc...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tf_encode_plus_sent_to_model`

Occurrences: 1

Context: ...Ds (except for labels), only to decode.")     def test_tf_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenization_common`

Occurrences: 2

Context: ...testing_utils import require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   global_rng = random...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenizer_add_token_chars`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def test_tokenizer_add_token_chars(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenizer_add_token_words`

Occurrences: 1

Context: ...sertEqual(token_ids, [19, 33, 7, 4, 35])      def test_tokenizer_add_token_words(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 2

Context: ...om_pretrained(pretrained_name, **kwargs)      def test_tokenizer_decode(self):         # TODO(PVP) - change to facebook  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenizer_decode_added_tokens`

Occurrences: 2

Context: ..._tokens, ["HELLO<unk>", "BYE BYE<unk>"])      def test_tokenizer_decode_added_tokens(self):         tokenizer = Wav2Vec2Tokenizer.from...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenizer_decode_special`

Occurrences: 2

Context: ..._tokens, ["HELLO<unk>", "BYE BYE<unk>"])      def test_tokenizer_decode_special(self):         # TODO(PVP) - change to facebook  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ...izer))         shutil.rmtree(tmpdirname)      def test_tokenizer_slow_store_full_signature(self):         signature = inspect.signature(self...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...Ds (except for labels), only to decode.")     def test_torch_encode_plus_sent_to_model(self):         pass      def test_convert_tokens_...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_word_offsets_from_char_offsets`

Occurrences: 1

Context: ..."word_offsets"], "end_offset"), [6, 15])      def test_word_offsets_from_char_offsets(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `test_zero_mean_unit_variance_normalization`

Occurrences: 1

Context: ...n(parameter_name, tokenizer.init_kwargs)      def test_zero_mean_unit_variance_normalization(self):         tokenizer = self.get_tokenizer(do_...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...MES, Wav2Vec2CTCTokenizerOutput from transformers.testing_utils import require_torch, slow  from ...test_tokeniza...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...in   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `token_ids`

Occurrences: 12

Context: ...e token         tokenizer.add_tokens("x")         token_ids = tokenizer("C x A").input_ids         self.asser...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `tokenizer_class`

Occurrences: 11

Context: ...ass Wav2Vec2TokenizerTest(unittest.TestCase):     tokenizer_class = Wav2Vec2Tokenizer      @classmethod     def set...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `tokenizer_files`

Occurrences: 2

Context: ...        tmpdirname2 = tempfile.mkdtemp()          tokenizer_files = tokenizer.save_pretrained(tmpdirname2)         ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `tokenizer_p`

Occurrences: 2

Context: ...verything loads correctly in the same way         tokenizer_p = self.tokenizer_class.from_pretrained(tmpdirname...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `torch`

Occurrences: 2

Context: ... #        import datasets         #        import torch         #        model = AutoModelForCTC.from_pre...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import (     AddedToken,     Wav2Vec2Config,     ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `transformers.models.wav2vec2.tokenization_wav2vec2`

Occurrences: 1

Context: ...v2Vec2CTCTokenizer,     Wav2Vec2Tokenizer, ) from transformers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES, Wav2Vec2CTCTokenizerOut...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...OCAB_FILES_NAMES, Wav2Vec2CTCTokenizerOutput from transformers.testing_utils import require_torch, slow  from ...test_tokeniza...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...mport random import shutil import tempfile import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ... cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>", "bos_token": "<s>", "eos_token": "</s>...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `vocab_dict`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         vocab_dict = tokenizer.get_vocab()         self.assertIsInst...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...  cls.tmpdirname = tempfile.mkdtemp()         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...{tokenizer.__class__.__name__}"):                 vocab_size = tokenizer.vocab_size                 all_size =...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `vocab_special`

Occurrences: 1

Context: ...      vocab_file = os.path.join(self.tmpdirname, "vocab_special.json")          with open(vocab_file, "w") as f: ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...M W C F G Y P B V K ' X J Q Z".split(" ")         vocab_tokens = dict(zip(vocab, range(len(vocab))))          cl...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_delimiter_token_id`

Occurrences: 15

Context: ...id, 15, 8, 98],             [24, 22, 5, tokenizer.word_delimiter_token_id, 24, 22, 5, 77],         ]         tokens = token...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_offsets`

Occurrences: 18

Context: ...("text" in outputs_word)         self.assertTrue("word_offsets" in outputs_word)         self.assertTrue(isinsta...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_offsets_end`

Occurrences: 2

Context: ...utput["word_offsets"][0], "start_offset")         word_offsets_end = self.get_from_offsets(output["word_offsets"][0]...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_offsets_start`

Occurrences: 2

Context: ...ffsets(output["word_offsets"][0], "word")         word_offsets_start = self.get_from_offsets(output["word_offsets"][0]...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_offsets_text`

Occurrences: 2

Context: ...output["char_offsets"][0], "end_offset")          word_offsets_text = self.get_from_offsets(output["word_offsets"][0]...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_time_stamps_end`

Occurrences: 2

Context: ...ec2_base, 2) for w in word_offsets_start]         word_time_stamps_end = [round(w * time_offset_wav2vec2_base, 2) for w ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

### `word_time_stamps_start`

Occurrences: 2

Context: ...vec2_base, 2) for c in char_offsets_end]          word_time_stamps_start = [round(w * time_offset_wav2vec2_base, 2) for w ...

[View in documentation](test_tokenization_wav2vec2.py_docs.md)

