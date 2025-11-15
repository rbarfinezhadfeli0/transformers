# Keywords: test_processing_dia.py

**File**: `tests/models/dia/test_processing_dia.py`
**Keywords extracted**: 92

---

## Keyword Index

### `DacModel`

Occurrences: 4

Context: ...ed import parameterized  from transformers import DacModel, DiaFeatureExtractor, DiaProcessor, DiaTokenizer ...

[View in documentation](test_processing_dia.py_docs.md)

### `DiaFeatureExtractor`

Occurrences: 4

Context: ...parameterized  from transformers import DacModel, DiaFeatureExtractor, DiaProcessor, DiaTokenizer from transformers.tes...

[View in documentation](test_processing_dia.py_docs.md)

### `DiaProcessor`

Occurrences: 8

Context: ...ransformers import DacModel, DiaFeatureExtractor, DiaProcessor, DiaTokenizer from transformers.testing_utils imp...

[View in documentation](test_processing_dia.py_docs.md)

### `DiaProcessorTest`

Occurrences: 1

Context: ...   return models_are_equal   @require_torch class DiaProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_dia.py_docs.md)

### `DiaTokenizer`

Occurrences: 4

Context: ...port DacModel, DiaFeatureExtractor, DiaProcessor, DiaTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_processing_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_dia.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...   @require_torch class DiaProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = ...

[View in documentation](test_processing_dia.py_docs.md)

### `apply_audio_delay`

Occurrences: 1

Context: ...sor.build_indices         delay_fn = DiaProcessor.apply_audio_delay          bos, pad = -2, -1         num_channels =...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_codes`

Occurrences: 3

Context: ...           codebooks = audio_tokenizer(raw_audio).audio_codes.transpose(1, 2)              pad_len = sequence_l...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_input`

Occurrences: 7

Context: ...       num_channels = len(delay_pattern)          audio_input = torch.arange(bsz * seq_len * num_channels).view...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_lens`

Occurrences: 4

Context: ...), ([2, 4, 6],)])     def test_decode_audio(self, audio_lens):         feature_extractor = self.get_feature_ex...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_mask`

Occurrences: 6

Context: ...self.processor(random_text)         audio_tokens, audio_mask = input_processor["decoder_input_ids"], input_pro...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_tokenizer`

Occurrences: 21

Context: ...tractor=self.get_feature_extractor(),             audio_tokenizer=self.get_audio_tokenizer(),         )          # ...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_tokenizer_add_kwargs`

Occurrences: 4

Context: ...add_kwargs = self.get_feature_extractor()         audio_tokenizer_add_kwargs = self.get_audio_tokenizer()          processor =...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_tokenizer_checkpoint`

Occurrences: 2

Context: ... self.checkpoint = "AntonV/Dia-1.6B"         self.audio_tokenizer_checkpoint = "descript/dac_44khz"         self.tmpdirname = ...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_tokens`

Occurrences: 9

Context: ...t_processor = self.processor(random_text)         audio_tokens, audio_mask = input_processor["decoder_input_ids"...

[View in documentation](test_processing_dia.py_docs.md)

### `audio_values`

Occurrences: 1

Context: ...o = audio_tokenizer.decode(audio_codes=codebooks).audio_values              self.assertTrue((expected_audio == d...

[View in documentation](test_processing_dia.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._ids"]          decoded_speeches = self.processor.batch_decode(audio_tokens)         for batch_idx, speech in en...

[View in documentation](test_processing_dia.py_docs.md)

### `batch_idx`

Occurrences: 7

Context: ...   sequence_len = audio_mask.shape[1]         for batch_idx, speech in enumerate(raw_speeches):             r...

[View in documentation](test_processing_dia.py_docs.md)

### `bos_id`

Occurrences: 4

Context: ...a and Dac         self.pad_id = 1025         self.bos_id = 1026         self.dac_chunk_len = 512         s...

[View in documentation](test_processing_dia.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ..._input,             pad_token_id=pad,             bos_token_id=bos,             precomputed_idx=precomputed_idx,...

[View in documentation](test_processing_dia.py_docs.md)

### `build_indices`

Occurrences: 1

Context: ...them here         build_indices_fn = DiaProcessor.build_indices         delay_fn = DiaProcessor.apply_audio_delay...

[View in documentation](test_processing_dia.py_docs.md)

### `build_indices_fn`

Occurrences: 3

Context: ...are crucial, hence we also test them here         build_indices_fn = DiaProcessor.build_indices         delay_fn = D...

[View in documentation](test_processing_dia.py_docs.md)

### `channel_idx`

Occurrences: 5

Context: ...ay_pattern),             )         )          for channel_idx, delay in enumerate(self.delay_pattern):         ...

[View in documentation](test_processing_dia.py_docs.md)

### `check_models_equal`

Occurrences: 4

Context: ...h   # Copied from tests.utils.test_modeling_utils.check_models_equal def check_models_equal(model1, model2):     model...

[View in documentation](test_processing_dia.py_docs.md)

### `dac_chunk_len`

Occurrences: 3

Context: ...id = 1025         self.bos_id = 1026         self.dac_chunk_len = 512         self.delay_pattern = [0, 8, 9, 10, ...

[View in documentation](test_processing_dia.py_docs.md)

### `decoded_audio`

Occurrences: 2

Context: ...dio_tokenizer(raw_audio).audio_codes              decoded_audio = decoded_speeches[batch_idx]             expecte...

[View in documentation](test_processing_dia.py_docs.md)

### `decoded_speeches`

Occurrences: 3

Context: ...s = input_processor["decoder_input_ids"]          decoded_speeches = self.processor.batch_decode(audio_tokens)      ...

[View in documentation](test_processing_dia.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ..._processor["decoder_input_ids"], input_processor["decoder_attention_mask"]          # full mask with +1 for bos         se...

[View in documentation](test_processing_dia.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...      audio_tokens, audio_mask = input_processor["decoder_input_ids"], input_processor["decoder_attention_mask"]     ...

[View in documentation](test_processing_dia.py_docs.md)

### `delay_fn`

Occurrences: 3

Context: ...d_indices_fn = DiaProcessor.build_indices         delay_fn = DiaProcessor.apply_audio_delay          bos, pa...

[View in documentation](test_processing_dia.py_docs.md)

### `delay_pattern`

Occurrences: 17

Context: ...026         self.dac_chunk_len = 512         self.delay_pattern = [0, 8, 9, 10, 11, 12, 13, 14, 15]      def get_...

[View in documentation](test_processing_dia.py_docs.md)

### `delayed_audio_out`

Occurrences: 4

Context: ...tern,             revert=False,         )         delayed_audio_out = delay_fn(             audio=audio_input,       ...

[View in documentation](test_processing_dia.py_docs.md)

### `delayed_audio_res`

Occurrences: 4

Context: ...nnel idx is shifted by delay_pattern[idx]         delayed_audio_res = audio_input.clone()         for idx, delay in e...

[View in documentation](test_processing_dia.py_docs.md)

### `encoded_sequence`

Occurrences: 2

Context: ...= start_idx + codebooks.shape[1]                  encoded_sequence = audio_tokens[batch_idx, :, channel_idx]        ...

[View in documentation](test_processing_dia.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...  start_idx = pad_len + delay + 1                 end_idx = start_idx + codebooks.shape[1]                 ...

[View in documentation](test_processing_dia.py_docs.md)

### `expected_audio`

Occurrences: 2

Context: ...d_audio = decoded_speeches[batch_idx]             expected_audio = audio_tokenizer.decode(audio_codes=codebooks).a...

[View in documentation](test_processing_dia.py_docs.md)

### `expected_sequence`

Occurrences: 7

Context: ...lay in enumerate(self.delay_pattern):             expected_sequence = torch.ones(size=(audio_tokens.shape[:-1])) * se...

[View in documentation](test_processing_dia.py_docs.md)

### `feature_extractor`

Occurrences: 14

Context: ...      tokenizer=self.get_tokenizer(),             feature_extractor=self.get_feature_extractor(),             audio_t...

[View in documentation](test_processing_dia.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...kenizer_add_kwargs = self.get_tokenizer()         feature_extractor_add_kwargs = self.get_feature_extractor()         audio_toke...

[View in documentation](test_processing_dia.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...izer(self, **kwargs):         return DiaTokenizer.from_pretrained(self.checkpoint, **kwargs)      def get_feature_e...

[View in documentation](test_processing_dia.py_docs.md)

### `get_audio_tokenizer`

Occurrences: 7

Context: ...ure_extractor(),             audio_tokenizer=self.get_audio_tokenizer(),         )          # Default audio values base...

[View in documentation](test_processing_dia.py_docs.md)

### `get_feature_extractor`

Occurrences: 7

Context: ...t_tokenizer(),             feature_extractor=self.get_feature_extractor(),             audio_tokenizer=self.get_audio_tok...

[View in documentation](test_processing_dia.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...cessor = DiaProcessor(             tokenizer=self.get_tokenizer(),             feature_extractor=self.get_feature...

[View in documentation](test_processing_dia.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_dia.py_docs.md)

### `input_processor`

Occurrences: 10

Context: ..._text, padding=True, return_tensors="pt")         input_processor = self.processor(random_text)          for key in...

[View in documentation](test_processing_dia.py_docs.md)

### `input_tokenizer`

Occurrences: 3

Context: ...n", "[S1] Dia template style [S2] Nice"]          input_tokenizer = tokenizer(random_text, padding=True, return_ten...

[View in documentation](test_processing_dia.py_docs.md)

### `input_values`

Occurrences: 2

Context: ...= feature_extractor(speech, return_tensors="pt")["input_values"]             codebooks = audio_tokenizer(raw_aud...

[View in documentation](test_processing_dia.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port require_torch from transformers.utils import is_torch_available   if is_torch_available:     import torch   # Cop...

[View in documentation](test_processing_dia.py_docs.md)

### `models_are_equal`

Occurrences: 3

Context: ...equal def check_models_equal(model1, model2):     models_are_equal = True     for model1_p, model2_p in zip(model1.p...

[View in documentation](test_processing_dia.py_docs.md)

### `name_or_path`

Occurrences: 4

Context: ...       self.assertEqual(processor.audio_tokenizer.name_or_path, audio_tokenizer.name_or_path)         self.asser...

[View in documentation](test_processing_dia.py_docs.md)

### `new_seq_len`

Occurrences: 2

Context: ...we had (when removing the delay pad)         bsz, new_seq_len, num_channels = delayed_audio_out.shape         p...

[View in documentation](test_processing_dia.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...ly_audio_delay          bos, pad = -2, -1         num_channels = len(delay_pattern)          audio_input = torch...

[View in documentation](test_processing_dia.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np from parameterized import parameterized  fr...

[View in documentation](test_processing_dia.py_docs.md)

### `pad_id`

Occurrences: 3

Context: ...lt audio values based on Dia and Dac         self.pad_id = 1025         self.bos_id = 1026         self.da...

[View in documentation](test_processing_dia.py_docs.md)

### `pad_len`

Occurrences: 2

Context: ...w_audio).audio_codes.transpose(1, 2)              pad_len = sequence_len - audio_mask.sum(dim=-1)[batch_idx...

[View in documentation](test_processing_dia.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ay_fn(             audio=audio_input,             pad_token_id=pad,             bos_token_id=bos,             pr...

[View in documentation](test_processing_dia.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...tempfile import unittest  import numpy as np from parameterized import parameterized  from transformers import Da...

[View in documentation](test_processing_dia.py_docs.md)

### `precomputed_idx`

Occurrences: 6

Context: ...(delay_pattern), num_channels))], dim=1)          precomputed_idx = build_indices_fn(             bsz=bsz,         ...

[View in documentation](test_processing_dia.py_docs.md)

### `random_text`

Occurrences: 11

Context: ...         tokenizer = self.get_tokenizer()         random_text = ["This is a processing test for tokenization", ...

[View in documentation](test_processing_dia.py_docs.md)

### `raw_audio`

Occurrences: 4

Context: ...x, speech in enumerate(raw_speeches):             raw_audio = feature_extractor(speech, return_tensors="pt")[...

[View in documentation](test_processing_dia.py_docs.md)

### `raw_speeches`

Occurrences: 6

Context: ...rom a certain length (ensured via >=1024)         raw_speeches = [np.random.rand(2048).astype(np.float32), np.ra...

[View in documentation](test_processing_dia.py_docs.md)

### `remaining_input`

Occurrences: 2

Context: ...layed_audio_res[:, :delay, idx] = bos             remaining_input = seq_len + max(delay_pattern) - delay           ...

[View in documentation](test_processing_dia.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...aTokenizer from transformers.testing_utils import require_torch from transformers.utils import is_torch_available...

[View in documentation](test_processing_dia.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ..._tokenizer = tokenizer(random_text, padding=True, return_tensors="pt")         input_processor = self.processor(ra...

[View in documentation](test_processing_dia.py_docs.md)

### `reverted_audio_out`

Occurrences: 2

Context: ...ttern,             revert=True,         )         reverted_audio_out = delay_fn(             audio=delayed_audio_out, ...

[View in documentation](test_processing_dia.py_docs.md)

### `reverted_audio_res`

Occurrences: 2

Context: ...ecomputed_idx=precomputed_idx,         )          reverted_audio_res = audio_input.clone()[:, :seq_len]          self....

[View in documentation](test_processing_dia.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...izer=audio_tokenizer         )          processor.save_pretrained(self.tmpdirname)         processor = DiaProcessor...

[View in documentation](test_processing_dia.py_docs.md)

### `seq_len`

Occurrences: 9

Context: ..., 5, 7])])     def test_delay_in_audio(self, bsz, seq_len, delay_pattern):         # static functions which...

[View in documentation](test_processing_dia.py_docs.md)

### `sequence_len`

Occurrences: 3

Context: ...nput_processor["decoder_attention_mask"]          sequence_len = audio_mask.shape[1]         for batch_idx, spee...

[View in documentation](test_processing_dia.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...lass DiaProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = "AntonV/Dia-1.6B...

[View in documentation](test_processing_dia.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_dia.py_docs.md)

### `start_idx`

Occurrences: 4

Context: ...os, right padding (delay) are pad                 start_idx = pad_len + delay + 1                 end_idx = s...

[View in documentation](test_processing_dia.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...lf.audio_tokenizer_checkpoint, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_dia.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np from paramete...

[View in documentation](test_processing_dia.py_docs.md)

### `test_audio`

Occurrences: 1

Context: ...hannel_idx] == expected_sequence).all())      def test_audio(self):         audio_tokenizer = self.get_audio_t...

[View in documentation](test_processing_dia.py_docs.md)

### `test_decode_audio`

Occurrences: 1

Context: ...and([([1, 1],), ([1, 5],), ([2, 4, 6],)])     def test_decode_audio(self, audio_lens):         feature_extractor = se...

[View in documentation](test_processing_dia.py_docs.md)

### `test_delay_in_audio`

Occurrences: 1

Context: ...), (2, 4, [1, 3, 2]), (4, 8, [0, 5, 7])])     def test_delay_in_audio(self, bsz, seq_len, delay_pattern):         # sta...

[View in documentation](test_processing_dia.py_docs.md)

### `test_modeling_utils`

Occurrences: 1

Context: ...ble:     import torch   # Copied from tests.utils.test_modeling_utils.check_models_equal def check_models_equal(model1,...

[View in documentation](test_processing_dia.py_docs.md)

### `test_no_audio`

Occurrences: 1

Context: ...zer[key] == input_processor[key]).all())      def test_no_audio(self):         random_text = ["Dummy Input"] * 2 ...

[View in documentation](test_processing_dia.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...nce(processor.audio_tokenizer, DacModel)      def test_save_load_pretrained_additional_features(self):         processor = DiaProcessor(         ...

[View in documentation](test_processing_dia.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...f.tmpdirname)         del self.processor      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_dia.py_docs.md)

### `test_tokenize`

Occurrences: 1

Context: ...nce(processor.audio_tokenizer, DacModel)      def test_tokenize(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_dia.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tor, DiaProcessor, DiaTokenizer from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_processing_dia.py_docs.md)

### `tests.utils.test_modeling_utils.check_models_equal`

Occurrences: 1

Context: ...torch_available:     import torch   # Copied from tests.utils.test_modeling_utils.check_models_equal def check_models_equal(model1, model2):     model...

[View in documentation](test_processing_dia.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_dia.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer()         feature_extractor_...

[View in documentation](test_processing_dia.py_docs.md)

### `torch`

Occurrences: 6

Context: ...rch_available   if is_torch_available:     import torch   # Copied from tests.utils.test_modeling_utils.c...

[View in documentation](test_processing_dia.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... np from parameterized import parameterized  from transformers import DacModel, DiaFeatureExtractor, DiaProcesso...

[View in documentation](test_processing_dia.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...FeatureExtractor, DiaProcessor, DiaTokenizer from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_processing_dia.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import is_torch_available   if is_torch_available...

[View in documentation](test_processing_dia.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np from parameterized import par...

[View in documentation](test_processing_dia.py_docs.md)

