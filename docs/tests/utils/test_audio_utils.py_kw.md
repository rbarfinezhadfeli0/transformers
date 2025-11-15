# Keywords: test_audio_utils.py

**File**: `tests/utils/test_audio_utils.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AudioUtilsFunctionTester`

Occurrences: 1

Context: ...):     from librosa.filters import chroma   class AudioUtilsFunctionTester(unittest.TestCase):     # will be set in `def _lo...

[View in documentation](test_audio_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_audio_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... chroma   class AudioUtilsFunctionTester(unittest.TestCase):     # will be set in `def _load_datasamples`   ...

[View in documentation](test_audio_utils.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ... "kaldi"), expected))          with pytest.raises(ValueError):             hertz_to_mel(100, mel_scale=None)  ...

[View in documentation](test_audio_utils.py_docs.md)

### `_load_datasamples`

Occurrences: 12

Context: ...ter(unittest.TestCase):     # will be set in `def _load_datasamples`     _dataset = None      def test_hertz_to_mel(s...

[View in documentation](test_audio_utils.py_docs.md)

### `amplitude_to_db`

Occurrences: 11

Context: ...ytest  from transformers.audio_utils import (     amplitude_to_db,     amplitude_to_db_batch,     chroma_filter_ban...

[View in documentation](test_audio_utils.py_docs.md)

### `amplitude_to_db_batch`

Occurrences: 10

Context: ...ers.audio_utils import (     amplitude_to_db,     amplitude_to_db_batch,     chroma_filter_bank,     hertz_to_mel,     me...

[View in documentation](test_audio_utils.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...port numpy as np import pytest  from transformers.audio_utils import (     amplitude_to_db,     amplitude_to_db...

[View in documentation](test_audio_utils.py_docs.md)

### `base_c`

Occurrences: 1

Context: ...requency_bins,             norm=None,             base_c=None,             octwidth=1.0,             ctroc...

[View in documentation](test_audio_utils.py_docs.md)

### `batch_spectrogram`

Occurrences: 36

Context: ...ctrograms with varying values and lengths         batch_spectrogram = np.zeros((3, 2, 3))         batch_spectrogram[0...

[View in documentation](test_audio_utils.py_docs.md)

### `chroma`

Occurrences: 6

Context: ...rosa_available():     from librosa.filters import chroma   class AudioUtilsFunctionTester(unittest.TestCas...

[View in documentation](test_audio_utils.py_docs.md)

### `chroma_filter_bank`

Occurrences: 5

Context: ...  amplitude_to_db,     amplitude_to_db_batch,     chroma_filter_bank,     hertz_to_mel,     mel_filter_bank,     mel_t...

[View in documentation](test_audio_utils.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          if self._dataset is ...

[View in documentation](test_audio_utils.py_docs.md)

### `db_range`

Occurrences: 16

Context: ...cted))          output = power_to_db(spectrogram, db_range=80)         expected = np.array([[3.01029996, -3....

[View in documentation](test_audio_utils.py_docs.md)

### `fft_length`

Occurrences: 6

Context: ...ngth=400,             hop_length=128,             fft_length=512,             power=1.0,             center=Tr...

[View in documentation](test_audio_utils.py_docs.md)

### `frame_length`

Occurrences: 52

Context: ...waveform,             window_function(12, "hann", frame_length=16),             frame_length=16,             hop...

[View in documentation](test_audio_utils.py_docs.md)

### `get_mel_banks`

Occurrences: 1

Context: ... expected values from torchaudio.compliance.kaldi.get_mel_banks         # note that we compute values in float64 ...

[View in documentation](test_audio_utils.py_docs.md)

### `hertz_to_mel`

Occurrences: 9

Context: ...mplitude_to_db_batch,     chroma_filter_bank,     hertz_to_mel,     mel_filter_bank,     mel_to_hertz,     power...

[View in documentation](test_audio_utils.py_docs.md)

### `hop_length`

Occurrences: 36

Context: ...gth=16),             frame_length=16,             hop_length=4,             power=1.0,             center=True...

[View in documentation](test_audio_utils.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...unction, ) from transformers.testing_utils import is_librosa_available, require_librosa   if is_librosa_available():    ...

[View in documentation](test_audio_utils.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...self._dataset = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         speech_sam...

[View in documentation](test_audio_utils.py_docs.md)

### `librosa.filters`

Occurrences: 1

Context: ...ire_librosa   if is_librosa_available():     from librosa.filters import chroma   class AudioUtilsFunctionTester(un...

[View in documentation](test_audio_utils.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...(self, num_samples):         from datasets import load_dataset          if self._dataset is None:             se...

[View in documentation](test_audio_utils.py_docs.md)

### `log_mel`

Occurrences: 2

Context: ...             mel_filters=mel_filters,             log_mel="log",             mel_floor=1.1920928955078125e-...

[View in documentation](test_audio_utils.py_docs.md)

### `max_frequency`

Occurrences: 12

Context: ...rs=13,             min_frequency=100,             max_frequency=4000,             sampling_rate=16000,           ...

[View in documentation](test_audio_utils.py_docs.md)

### `mel_filter_bank`

Occurrences: 13

Context: ...ch,     chroma_filter_bank,     hertz_to_mel,     mel_filter_bank,     mel_to_hertz,     power_to_db,     power_to_...

[View in documentation](test_audio_utils.py_docs.md)

### `mel_filters`

Occurrences: 28

Context: ...    def test_mel_filter_bank_shape(self):         mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](test_audio_utils.py_docs.md)

### `mel_floor`

Occurrences: 2

Context: ...l_filters,             log_mel="log",             mel_floor=1.1920928955078125e-07,             remove_dc_off...

[View in documentation](test_audio_utils.py_docs.md)

### `mel_scale`

Occurrences: 13

Context: ...raises(ValueError):             hertz_to_mel(100, mel_scale=None)      def test_mel_to_hertz(self):         s...

[View in documentation](test_audio_utils.py_docs.md)

### `mel_to_hertz`

Occurrences: 9

Context: ..._bank,     hertz_to_mel,     mel_filter_bank,     mel_to_hertz,     power_to_db,     power_to_db_batch,     spec...

[View in documentation](test_audio_utils.py_docs.md)

### `min_frequency`

Occurrences: 11

Context: ...=513,             num_mel_filters=13,             min_frequency=100,             max_frequency=4000,             ...

[View in documentation](test_audio_utils.py_docs.md)

### `min_value`

Occurrences: 12

Context: ...cted))          output = power_to_db(spectrogram, min_value=1e-6)         expected = np.array([[3.01029996, -...

[View in documentation](test_audio_utils.py_docs.md)

### `n_chroma`

Occurrences: 4

Context: ...       original_chroma = chroma(sr=sampling_rate, n_chroma=num_chroma, n_fft=num_frequency_bins)         uti...

[View in documentation](test_audio_utils.py_docs.md)

### `n_fft`

Occurrences: 4

Context: ...a = chroma(sr=sampling_rate, n_chroma=num_chroma, n_fft=num_frequency_bins)         utils_chroma = chroma...

[View in documentation](test_audio_utils.py_docs.md)

### `num_chroma`

Occurrences: 13

Context: ...ce(self):         num_frequency_bins = 25         num_chroma = 6         sampling_rate = 24000          # test...

[View in documentation](test_audio_utils.py_docs.md)

### `num_frequency_bins`

Occurrences: 24

Context: ...       mel_filters = mel_filter_bank(             num_frequency_bins=513,             num_mel_filters=13,             ...

[View in documentation](test_audio_utils.py_docs.md)

### `num_mel_filters`

Occurrences: 11

Context: ...(             num_frequency_bins=513,             num_mel_filters=13,             min_frequency=100,             ma...

[View in documentation](test_audio_utils.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...ndow, expected))      def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_audio_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np import pytest  from transformers.audio_util...

[View in documentation](test_audio_utils.py_docs.md)

### `original_chroma`

Occurrences: 8

Context: ... 24000          # test default parameters         original_chroma = chroma(sr=sampling_rate, n_chroma=num_chroma, n...

[View in documentation](test_audio_utils.py_docs.md)

### `pad_mode`

Occurrences: 24

Context: ...  power=1.0,             center=True,             pad_mode="reflect",             onesided=True,         )  ...

[View in documentation](test_audio_utils.py_docs.md)

### `power_to_db`

Occurrences: 11

Context: ...o_mel,     mel_filter_bank,     mel_to_hertz,     power_to_db,     power_to_db_batch,     spectrogram,     spec...

[View in documentation](test_audio_utils.py_docs.md)

### `power_to_db_batch`

Occurrences: 10

Context: ...lter_bank,     mel_to_hertz,     power_to_db,     power_to_db_batch,     spectrogram,     spectrogram_batch,     wind...

[View in documentation](test_audio_utils.py_docs.md)

### `pytest`

Occurrences: 15

Context: ...ense.  import unittest  import numpy as np import pytest  from transformers.audio_utils import (     ampli...

[View in documentation](test_audio_utils.py_docs.md)

### `remove_dc_offset`

Occurrences: 2

Context: ...    mel_floor=1.1920928955078125e-07,             remove_dc_offset=True,         )         self.assertEqual(spec.sha...

[View in documentation](test_audio_utils.py_docs.md)

### `require_librosa`

Occurrences: 2

Context: ...ormers.testing_utils import is_librosa_available, require_librosa   if is_librosa_available():     from librosa.fil...

[View in documentation](test_audio_utils.py_docs.md)

### `sampling_rate`

Occurrences: 25

Context: ...=100,             max_frequency=4000,             sampling_rate=16000,             norm=None,             mel_sca...

[View in documentation](test_audio_utils.py_docs.md)

### `spec_list`

Occurrences: 114

Context: ...list = [waveform1, waveform2, waveform3]          spec_list = spectrogram_batch(             waveform_list,  ...

[View in documentation](test_audio_utils.py_docs.md)

### `spectrogram_batch`

Occurrences: 19

Context: ...o_db,     power_to_db_batch,     spectrogram,     spectrogram_batch,     window_function, ) from transformers.testing...

[View in documentation](test_audio_utils.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ..._asr_dummy", "clean", split="validation")         speech_samples = self._dataset.sort("id")[:num_samples]["audio"]...

[View in documentation](test_audio_utils.py_docs.md)

### `start_at_c_chroma`

Occurrences: 1

Context: ...ampling_rate,             power=None,             start_at_c_chroma=False,             weighting_parameters=(4.0, 1.0...

[View in documentation](test_audio_utils.py_docs.md)

### `test_amplitude_to_db`

Occurrences: 1

Context: ...b_batch(batch_spectrogram, db_range=-80)      def test_amplitude_to_db(self):         spectrogram = np.zeros((2, 3))    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_amplitude_to_db_batch`

Occurrences: 1

Context: ...plitude_to_db(spectrogram, db_range=-80)      def test_amplitude_to_db_batch(self):         # Setup a batch of spectrograms wi...

[View in documentation](test_audio_utils.py_docs.md)

### `test_chroma_equivalence`

Occurrences: 1

Context: ...gram, db_range=-80)      @require_librosa     def test_chroma_equivalence(self):         num_frequency_bins = 25         nu...

[View in documentation](test_audio_utils.py_docs.md)

### `test_hertz_to_mel`

Occurrences: 1

Context: ...f _load_datasamples`     _dataset = None      def test_hertz_to_mel(self):         self.assertEqual(hertz_to_mel(0.0)...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_filter_bank_htk`

Occurrences: 1

Context: ...ssertEqual(mel_filters.shape, (513, 13))      def test_mel_filter_bank_htk(self):         mel_filters = mel_filter_bank(    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_filter_bank_kaldi`

Occurrences: 1

Context: ...True(np.allclose(mel_filters, expected))      def test_mel_filter_bank_kaldi(self):         mel_filters = mel_filter_bank(    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_filter_bank_shape`

Occurrences: 1

Context: ...       mel_to_hertz(100, mel_scale=None)      def test_mel_filter_bank_shape(self):         mel_filters = mel_filter_bank(    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_filter_bank_slaney`

Occurrences: 1

Context: ...True(np.allclose(mel_filters, expected))      def test_mel_filter_bank_slaney(self):         mel_filters = mel_filter_bank(    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_filter_bank_slaney_norm`

Occurrences: 1

Context: ...True(np.allclose(mel_filters, expected))      def test_mel_filter_bank_slaney_norm(self):         mel_filters = mel_filter_bank(    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_spectrogram`

Occurrences: 1

Context: ...ertEqual(spec_list[2].shape, (512, 391))      def test_mel_spectrogram(self):         waveform = self._load_datasamples(...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_spectrogram_batch`

Occurrences: 1

Context: ...rue(np.allclose(spec[:, 300], expected))      def test_mel_spectrogram_batch(self):         waveform_list = self._load_datasam...

[View in documentation](test_audio_utils.py_docs.md)

### `test_mel_to_hertz`

Occurrences: 1

Context: ...       hertz_to_mel(100, mel_scale=None)      def test_mel_to_hertz(self):         self.assertEqual(mel_to_hertz(0.0)...

[View in documentation](test_audio_utils.py_docs.md)

### `test_power_to_db`

Occurrences: 1

Context: ...e(spec_list[2][64:128, 321], expected3))      def test_power_to_db(self):         spectrogram = np.zeros((2, 3))    ...

[View in documentation](test_audio_utils.py_docs.md)

### `test_power_to_db_batch`

Occurrences: 1

Context: ...  power_to_db(spectrogram, db_range=-80)      def test_power_to_db_batch(self):         # Setup a batch of spectrograms wi...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_batch_center_padding`

Occurrences: 1

Context: ...rue(np.allclose(spec[:64, 0], expected))      def test_spectrogram_batch_center_padding(self):         waveform_list = self._load_datasam...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_batch_impulse`

Occurrences: 1

Context: ....assertTrue(np.allclose(spec, expected))      def test_spectrogram_batch_impulse(self):         waveform1 = np.zeros(40)         w...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_batch_integration_test`

Occurrences: 1

Context: ...se(spec[:64, 400], expected, atol=1e-5))      def test_spectrogram_batch_integration_test(self):         waveform_list = self._load_datasam...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_batch_power`

Occurrences: 1

Context: ...p.allclose(spec[64:128, 321], expected))      def test_spectrogram_batch_power(self):         waveform_list = self._load_datasam...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_batch_shapes`

Occurrences: 1

Context: ...self.assertEqual(spec.shape, (512, 183))      def test_spectrogram_batch_shapes(self):         waveform_list = self._load_datasam...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_center_padding`

Occurrences: 1

Context: ...ist[2][:64, 400], expected3, atol=1e-5))      def test_spectrogram_center_padding(self):         waveform = self._load_datasamples(...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_impulse`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def test_spectrogram_impulse(self):         waveform = np.zeros(40)         wa...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_integration_test`

Occurrences: 1

Context: ...ue(np.allclose(spec_list[2], expected3))      def test_spectrogram_integration_test(self):         waveform = self._load_datasamples(...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_power`

Occurrences: 1

Context: ...lclose(spec_list[2][:, 300], expected3))      def test_spectrogram_power(self):         waveform = self._load_datasamples(...

[View in documentation](test_audio_utils.py_docs.md)

### `test_spectrogram_shapes`

Occurrences: 1

Context: ...lclose(spec_list[2][:64, 0], expected3))      def test_spectrogram_shapes(self):         waveform = self._load_datasamples(...

[View in documentation](test_audio_utils.py_docs.md)

### `test_window_function`

Occurrences: 1

Context: ...True(np.allclose(mel_filters, expected))      def test_window_function(self):         window = window_function(16, "hann...

[View in documentation](test_audio_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m_batch,     window_function, ) from transformers.testing_utils import is_librosa_available, require_librosa   if...

[View in documentation](test_audio_utils.py_docs.md)

### `torchaudio.compliance.kaldi.get_mel_banks`

Occurrences: 1

Context: ... fmt: off         # here the expected values from torchaudio.compliance.kaldi.get_mel_banks         # note that we compute values in float64 ...

[View in documentation](test_audio_utils.py_docs.md)

### `transformers.audio_utils`

Occurrences: 1

Context: ... unittest  import numpy as np import pytest  from transformers.audio_utils import (     amplitude_to_db,     amplitude_to_db...

[View in documentation](test_audio_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...   spectrogram_batch,     window_function, ) from transformers.testing_utils import is_librosa_available, require_librosa   if...

[View in documentation](test_audio_utils.py_docs.md)

### `triangularize_in_mel_space`

Occurrences: 4

Context: ...ney",             mel_scale="slaney",             triangularize_in_mel_space=True,         )         self.assertEqual(mel_filt...

[View in documentation](test_audio_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np import pytest  from transform...

[View in documentation](test_audio_utils.py_docs.md)

### `utils_chroma`

Occurrences: 8

Context: ...oma=num_chroma, n_fft=num_frequency_bins)         utils_chroma = chroma_filter_bank(             num_frequency_b...

[View in documentation](test_audio_utils.py_docs.md)

### `waveform_list`

Occurrences: 24

Context: ...np.zeros(51)         waveform3[26] = 4.5          waveform_list = [waveform1, waveform2, waveform3]          spec...

[View in documentation](test_audio_utils.py_docs.md)

### `weighting_parameters`

Occurrences: 4

Context: ...riginal_chroma, utils_chroma))          # test no weighting_parameters         original_chroma = chroma(sr=sampling_rate...

[View in documentation](test_audio_utils.py_docs.md)

### `window_function`

Occurrences: 38

Context: ...atch,     spectrogram,     spectrogram_batch,     window_function, ) from transformers.testing_utils import is_libr...

[View in documentation](test_audio_utils.py_docs.md)

