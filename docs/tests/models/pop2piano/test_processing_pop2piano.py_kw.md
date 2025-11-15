# Keywords: test_processing_pop2piano.py

**File**: `tests/models/pop2piano/test_processing_pop2piano.py`
**Keywords extracted**: 78

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...ch, ) from transformers.tokenization_utils import BatchEncoding from transformers.utils.import_utils import (    ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `Pop2PianoProcessorTest`

Occurrences: 1

Context: ...rosa @require_essentia @require_pretty_midi class Pop2PianoProcessorTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = Pop2PianoPro...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...pretty_midi class Pop2PianoProcessorTest(unittest.TestCase):     @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor() ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...sors="pt")          encoded_processor = processor.batch_decode(             token_ids=token_ids,             fea...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...",                 pad_token="0",                 bos_token="2",             )             feature_extractor_...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from datasets import load_dataset  from transformers.testing_ut...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `dummy_notes`

Occurrences: 2

Context: ...["input_features"], composer="composer1")         dummy_notes = [             [                 pretty_midi.Not...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_processor`

Occurrences: 7

Context: ...rate=sampling_rate, return_tensors="pt")          encoded_processor = processor.batch_decode(             token_ids=t...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_processor_end_timings`

Occurrences: 2

Context: ...art_timings)          # check end timings         encoded_processor_end_timings = [token.end for token in encoded_processor["note...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_processor_pitch`

Occurrences: 2

Context: ...nizer_end_timings)          # check pitch         encoded_processor_pitch = [token.pitch for token in encoded_processor["no...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_processor_start_timings`

Occurrences: 2

Context: ...,         )         # check start timings         encoded_processor_start_timings = [token.start for token in encoded_processor["no...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_processor_velocity`

Occurrences: 2

Context: ...okenizer_pitch)          # check velocity         encoded_processor_velocity = [token.velocity for token in encoded_processor[...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_tokenizer`

Occurrences: 5

Context: ...             return_midi=True,         )          encoded_tokenizer = tokenizer.batch_decode(             token_ids=t...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_tokenizer_end_timings`

Occurrences: 2

Context: ... for token in encoded_processor["notes"]]         encoded_tokenizer_end_timings = [token.end for token in encoded_tokenizer["note...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_tokenizer_pitch`

Occurrences: 2

Context: ... for token in encoded_processor["notes"]]         encoded_tokenizer_pitch = [token.pitch for token in encoded_tokenizer["no...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_tokenizer_start_timings`

Occurrences: 2

Context: ... for token in encoded_processor["notes"]]         encoded_tokenizer_start_timings = [token.start for token in encoded_tokenizer["no...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `encoded_tokenizer_velocity`

Occurrences: 2

Context: ... for token in encoded_processor["notes"]]         encoded_tokenizer_velocity = [token.velocity for token in encoded_tokenizer[...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...(                 unk_token="-1",                 eos_token="1",                 pad_token="0",              ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `extrapolated_beatstep`

Occurrences: 1

Context: ...()),             ["input_features", "beatsteps", "extrapolated_beatstep", "token_ids"],         )          # test if it r...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          feature_extractor = Pop2PianoFeatureExtractor.from_pretrained("swee...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...         bos_token="2",             )             feature_extractor_add_kwargs = self.get_feature_extractor()              proce...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `feature_extractor_output`

Occurrences: 5

Context: ...ng_rate, token_ids, _ = self.get_inputs()         feature_extractor_output = feature_extractor(audio=audio, sampling_rate=sa...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `feature_extractor_outputs`

Occurrences: 5

Context: ...pling_rate"] for x in speech_samples][0]          feature_extractor_outputs = self.get_feature_extractor()(             audio...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...    feature_extractor = Pop2PianoFeatureExtractor.from_pretrained("sweetcocoa/pop2piano")         tokenizer = Pop2P...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `get_feature_extractor`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_feature_extractor(self, **kwargs):         return Pop2PianoFeatureE...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `get_inputs`

Occurrences: 5

Context: ...re_extractor, Pop2PianoFeatureExtractor)      def get_inputs(self):         """get inputs for both feature ext...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return Pop2PianoTokenize...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_addition...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import BatchEncoding from transformers.utils.import_utils import (     is_essentia_available,     is_libros...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...oa/pop2piano")         token_ids = model.generate(input_features=feature_extractor_outputs["input_features"], comp...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...ples = ds.sort("id").select([0])["audio"]         input_speech = [x["array"] for x in speech_samples][0]        ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `is_essentia_available`

Occurrences: 2

Context: ...from transformers.utils.import_utils import (     is_essentia_available,     is_librosa_available,     is_pretty_midi_ava...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...ort_utils import (     is_essentia_available,     is_librosa_available,     is_pretty_midi_available,     is_scipy_avail...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `is_pretty_midi_available`

Occurrences: 2

Context: ...essentia_available,     is_librosa_available,     is_pretty_midi_available,     is_scipy_available,     is_torch_available, ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...rosa_available,     is_pretty_midi_available,     is_scipy_available,     is_torch_available, )   requirements_availab...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...retty_midi_available,     is_scipy_available,     is_torch_available, )   requirements_available = (     is_torch_avai...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...""         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         speech_sam...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...rt numpy as np import pytest from datasets import load_dataset  from transformers.testing_utils import (     req...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest from datasets import load_dat...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...",                 eos_token="1",                 pad_token="0",                 bos_token="2",             )...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `pretty_midi`

Occurrences: 7

Context: ...ilable() )  if requirements_available:     import pretty_midi      from transformers import (         Pop2Piano...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `processor_outputs`

Occurrences: 2

Context: ...pling_rate, return_tensors="np"         )         processor_outputs = processor(audio=input_speech, sampling_rate=sam...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import pytest from datasets import load_dataset  from transform...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `require_essentia`

Occurrences: 2

Context: ...set  from transformers.testing_utils import (     require_essentia,     require_librosa,     require_pretty_midi,   ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `require_librosa`

Occurrences: 2

Context: ....testing_utils import (     require_essentia,     require_librosa,     require_pretty_midi,     require_scipy,     ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `require_pretty_midi`

Occurrences: 2

Context: ... (     require_essentia,     require_librosa,     require_pretty_midi,     require_scipy,     require_torch, ) from tra...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `require_scipy`

Occurrences: 2

Context: ...    require_librosa,     require_pretty_midi,     require_scipy,     require_torch, ) from transformers.tokenizat...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...,     require_pretty_midi,     require_scipy,     require_torch, ) from transformers.tokenization_utils import Ba...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `requirements_available`

Occurrences: 2

Context: ...  is_scipy_available,     is_torch_available, )   requirements_available = (     is_torch_available()     and is_essentia_...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `return_midi`

Occurrences: 2

Context: ...ctor_output=feature_extractor_output,             return_midi=True,         )          encoded_tokenizer = toke...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... audio=input_speech, sampling_rate=sampling_rate, return_tensors="pt"         )         model = Pop2PianoForCondit...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `sampling_rate`

Occurrences: 16

Context: ...= [x["array"] for x in speech_samples][0]         sampling_rate = [x["sampling_rate"] for x in speech_samples][0]...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...(feature_extractor, tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `speech_samples`

Occurrences: 3

Context: ..._asr_dummy", "clean", split="validation")         speech_samples = ds.sort("id").select([0])["audio"]         inpu...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...h, sampling_rate, token_ids, dummy_notes      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...tance(encoded_processor, BatchEncoding))      def test_processor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `test_processor_batch_decode`

Occurrences: 1

Context: ...ey], processor_outputs[key], atol=1e-4))      def test_processor_batch_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `test_tokenizer_call`

Occurrences: 1

Context: ...or_velocity, encoded_tokenizer_velocity)      def test_tokenizer_call(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.testing_utils import (     require_essentia,     require_libros...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor_add_kwargs.to_json_string())...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `token_ids`

Occurrences: 8

Context: ...n.from_pretrained("sweetcocoa/pop2piano")         token_ids = model.generate(input_features=feature_extractor...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ire_scipy,     require_torch, ) from transformers.tokenization_utils import BatchEncoding from transformers.utils.impo...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(                 unk_token="...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rt pytest from datasets import load_dataset  from transformers.testing_utils import (     require_essentia,     ...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rt pytest from datasets import load_dataset  from transformers.testing_utils import (     require_essentia,     require_libros...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...idi,     require_scipy,     require_torch, ) from transformers.tokenization_utils import BatchEncoding from transformers.utils.impo...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...mers.tokenization_utils import BatchEncoding from transformers.utils.import_utils import (     is_essentia_available,     is_libros...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np import pytest from datasets i...

[View in documentation](test_processing_pop2piano.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ..._add_kwargs = self.get_tokenizer(                 unk_token="-1",                 eos_token="1",             ...

[View in documentation](test_processing_pop2piano.py_docs.md)

