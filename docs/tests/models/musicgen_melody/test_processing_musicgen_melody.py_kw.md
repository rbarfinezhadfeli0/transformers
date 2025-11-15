# Keywords: test_processing_musicgen_melody.py

**File**: `tests/models/musicgen_melody/test_processing_musicgen_melody.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `MusicGen`

Occurrences: 1

Context: ...# limitations under the License. """Tests for the MusicGen processor."""  import random import shutil import...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `MusicgenMelody`

Occurrences: 2

Context: ...ing_musicgen.MusicgenProcessorTest with Musicgen->MusicgenMelody, Encodec->MusicgenMelody, padding_mask->attention...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `MusicgenMelodyFeatureExtractor`

Occurrences: 4

Context: ...chaudio_available():     from transformers import MusicgenMelodyFeatureExtractor, MusicgenMelodyProcessor   global_rng = random.Ra...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `MusicgenMelodyProcessor`

Occurrences: 9

Context: ...ansformers import MusicgenMelodyFeatureExtractor, MusicgenMelodyProcessor   global_rng = random.Random()   # Copied from te...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `MusicgenMelodyProcessorTest`

Occurrences: 1

Context: ...ttention_mask, input_values->input_features class MusicgenMelodyProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `MusicgenProcessorTest`

Occurrences: 1

Context: ...om tests.models.musicgen.test_processing_musicgen.MusicgenProcessorTest with Musicgen->MusicgenMelody, Encodec->MusicgenM...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `T5Tokenizer`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import T5Tokenizer, T5TokenizerFast from transformers.testing_utils ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...atures class MusicgenMelodyProcessorTest(unittest.TestCase):     def setUp(self):         # Ignore copy     ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...genMelody, Encodec->MusicgenMelody, padding_mask->attention_mask, input_values->input_features class MusicgenMelod...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(sequences=predicted_ids)         decoded_tok = to...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extra...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `decoded_audios`

Occurrences: 6

Context: ...asarray(floats_list((3, 20)))[:, None, :]         decoded_audios = processor.batch_decode(generated_speech, attent...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(sequences=predicted_ids)...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...sor.batch_decode(sequences=predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...extractor_add_kwargs = self.get_feature_extractor(do_normalize=False, padding_value=1.0)          processor = Mu...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = s...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `feature_extractor`

Occurrences: 22

Context: ...         tokenizer = self.get_tokenizer()         feature_extractor = self.get_feature_extractor()          processor...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = self.get_feature_extractor(do_normalize=False, ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `floats_list`

Occurrences: 4

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...nizer(self, **kwargs):         return T5Tokenizer.from_pretrained(self.checkpoint, **kwargs)      def get_feature_e...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `generated_speech`

Occurrences: 2

Context: ... = 1         attention_mask[2, -10:] = 1          generated_speech = np.asarray(floats_list((3, 20)))[:, None, :]   ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `get_feature_extractor`

Occurrences: 8

Context: ...om_pretrained(self.checkpoint, **kwargs)      def get_feature_extractor(self, **kwargs):         return MusicgenMelodyFea...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...    self.tmpdirname = tempfile.mkdtemp()      def get_tokenizer(self, **kwargs):         return T5Tokenizer.from_...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...MelodyFeatureExtractor, MusicgenMelodyProcessor   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...torch, require_torchaudio from transformers.utils.import_utils import is_torchaudio_available   if is_torchaudio...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...lody, padding_mask->attention_mask, input_values->input_features class MusicgenMelodyProcessorTest(unittest.TestCa...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(raw_speech, return_tensors="np")     ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...ec->MusicgenMelody, padding_mask->attention_mask, input_values->input_features class MusicgenMelodyProcessorTest...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...audio from transformers.utils.import_utils import is_torchaudio_available   if is_torchaudio_available():     from transfor...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import T5Tokenizer, T5To...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `padding_mask`

Occurrences: 1

Context: ...usicgen->MusicgenMelody, Encodec->MusicgenMelody, padding_mask->attention_mask, input_values->input_features cla...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...   feature_extractor = self.get_feature_extractor(padding_side="left")         tokenizer = self.get_tokenizer() ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ... = self.get_feature_extractor(do_normalize=False, padding_value=1.0)          processor = MusicgenMelodyProcessor...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `random`

Occurrences: 4

Context: .... """Tests for the MusicGen processor."""  import random import shutil import tempfile import unittest  im...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_sentencepiece, require_torch, require_torchaudio from transform...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_torch, require_torchaudio from transformers.utils.impor...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...tils import require_sentencepiece, require_torch, require_torchaudio from transformers.utils.import_utils import is_to...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(raw_spe...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...e_extractor=feature_extractor)          processor.save_pretrained(self.tmpdirname)         processor = MusicgenMelo...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...enMelodyProcessorTest(unittest.TestCase):     def setUp(self):         # Ignore copy         self.checkpo...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... the MusicGen processor."""  import random import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.checkpoint, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...processor."""  import random import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_decode_audio`

Occurrences: 1

Context: ...ok, decoded_processor)      # Ignore copy     def test_decode_audio(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...tractor, MusicgenMelodyFeatureExtractor)      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_processing_musicgen`

Occurrences: 1

Context: ...re_torchaudio # Copied from tests.models.musicgen.test_processing_musicgen.MusicgenProcessorTest with Musicgen->MusicgenMelo...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...tractor, MusicgenMelodyFeatureExtractor)      def test_save_load_pretrained_additional_features(self):         processor = MusicgenMelodyProcesso...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt T5Tokenizer, T5TokenizerFast from transformers.testing_utils import require_sentencepiece, require_torch, requ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `tests.models.musicgen.test_processing_musicgen.MusicgenProcessorTest`

Occurrences: 1

Context: ...e_sentencepiece @require_torchaudio # Copied from tests.models.musicgen.test_processing_musicgen.MusicgenProcessorTest with Musicgen->MusicgenMelody, Encodec->MusicgenM...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...or   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import T5Tokenizer, T5TokenizerFast from transfor...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sformers import T5Tokenizer, T5TokenizerFast from transformers.testing_utils import require_sentencepiece, require_torch, requ...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...encepiece, require_torch, require_torchaudio from transformers.utils.import_utils import is_torchaudio_available   if is_torchaudio...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...mport random import shutil import tempfile import unittest  import numpy as np  from transformers import T5T...

[View in documentation](test_processing_musicgen_melody.py_docs.md)

