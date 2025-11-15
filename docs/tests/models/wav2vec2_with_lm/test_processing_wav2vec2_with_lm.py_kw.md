# Keywords: test_processing_wav2vec2_with_lm.py

**File**: `tests/models/wav2vec2_with_lm/test_processing_wav2vec2_with_lm.py`
**Keywords extracted**: 152

---

## Keyword Index

### `AutoFeatureExtractor`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoFeatureExtractor, AutoProcessor from transformers.models.wav2vec2 ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...d  from transformers import AutoFeatureExtractor, AutoProcessor from transformers.models.wav2vec2 import Wav2Vec2...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `BeamSearchDecoderCTC`

Occurrences: 3

Context: ...ort snapshot_download     from pyctcdecode import BeamSearchDecoderCTC      from transformers.models.wav2vec2_with_lm im...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `Path`

Occurrences: 3

Context: ...processing import get_context from pathlib import Path  import datasets import numpy as np from datasets...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...decode class Wav2Vec2ProcessorWithLMTest(unittest.TestCase):     def setUp(self):         vocab = "| <pad> <...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...mers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_py...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...okens(["xx"])         with self.assertRaisesRegex(ValueError, "include"):             Wav2Vec2ProcessorWithLM(...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `Wav2Vec2CTCTokenizer`

Occurrences: 3

Context: ...rocessor from transformers.models.wav2vec2 import Wav2Vec2CTCTokenizer, Wav2Vec2FeatureExtractor from transformers.model...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `Wav2Vec2DecoderWithLMOutput`

Occurrences: 3

Context: ...v2vec2_with_lm.processing_wav2vec2_with_lm import Wav2Vec2DecoderWithLMOutput  if is_torch_available():     from transformers i...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `Wav2Vec2ForCTC`

Occurrences: 2

Context: ...s_torch_available():     from transformers import Wav2Vec2ForCTC   @require_pyctcdecode class Wav2Vec2ProcessorWit...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `Wav2Vec2ProcessorWithLM`

Occurrences: 21

Context: ... from transformers.models.wav2vec2_with_lm import Wav2Vec2ProcessorWithLM     from transformers.models.wav2vec2_with_lm.pro...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `Wav2Vec2ProcessorWithLMTest`

Occurrences: 1

Context: ...mport Wav2Vec2ForCTC   @require_pyctcdecode class Wav2Vec2ProcessorWithLMTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `_get_dummy_logits`

Occurrences: 8

Context: ...ncoded_tok[key], encoded_processor[key])      def _get_dummy_logits(self, shape=(2, 10, 16), seed=77):         np.ran...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `add_kwargs_tokens_map`

Occurrences: 2

Context: ...dict(zip(vocab, range(len(vocab))))          self.add_kwargs_tokens_map = {             "unk_token": "<unk>",            ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...   # add token to trigger raise         tokenizer.add_tokens(["xx"])         with self.assertRaisesRegex(Value...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `array_equal`

Occurrences: 2

Context: ...], decoded_processor)          self.assertTrue(np.array_equal(logit_scores, decoded_processor_out.logit_score))...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...4.2800])         # fmt: on          torch.testing.assert_close(start_times, expected_start_tensor, rtol=0.01, at...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ...s None:             decoded_processor = processor.batch_decode(logits)         else:             with get_contex...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `beam_prune_logp`

Occurrences: 5

Context: ...t_dummy_logits()          beam_width = 15         beam_prune_logp = -20.0         token_min_logp = -4.0          de...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `beam_width`

Occurrences: 5

Context: ...       logits = self._get_dummy_logits()          beam_width = 15         beam_prune_logp = -20.0         toke...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ... {             "unk_token": "<unk>",             "bos_token": "<s>",             "eos_token": "</s>",        ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...", split="train", streaming=True)         ds = ds.cast_column("audio", datasets.Audio(sampling_rate=16_000))   ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...port get_context from pathlib import Path  import datasets import numpy as np from datasets import load_data...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decode_beams`

Occurrences: 1

Context: ...decode(logits)          decoded_decoder = decoder.decode_beams(logits)[0]          self.assertEqual(decoded_deco...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decode_beams_batch`

Occurrences: 3

Context: ....Pool() as p:             decoded_beams = decoder.decode_beams_batch(p, logits_list)          texts_decoder, logit_sco...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoded_auto`

Occurrences: 2

Context: ...= processor_wav2vec2.batch_decode(logits)         decoded_auto = processor_auto.batch_decode(logits)          se...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoded_beams`

Occurrences: 2

Context: ...with get_context("fork").Pool() as p:             decoded_beams = decoder.decode_beams_batch(p, logits_list)     ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoded_decoder`

Occurrences: 8

Context: ...ded_processor = processor.decode(logits)          decoded_decoder = decoder.decode_beams(logits)[0]          self.a...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoded_decoder_out`

Occurrences: 6

Context: ...h get_context("fork").Pool() as pool:             decoded_decoder_out = decoder.decode_beams_batch(                 poo...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoded_processor`

Occurrences: 17

Context: ...et_dummy_logits(shape=(10, 16), seed=13)          decoded_processor = processor.decode(logits)          decoded_decod...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoded_processor_out`

Occurrences: 6

Context: ...gp = -20.0         token_min_logp = -4.0          decoded_processor_out = processor.batch_decode(             logits,    ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `decoder_name`

Occurrences: 2

Context: ...n")          # load decoder from hub         self.decoder_name = "hf-internal-testing/ngram-beam-search-decoder"...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...     "return_attention_mask": False,             "do_normalize": True,         }          self.tmpdirname = temp...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `downloaded_decoder_files`

Occurrences: 3

Context: ...ecode("utf-8")).parent.parent.absolute()          downloaded_decoder_files = os.listdir(path_to_cached_dir)         expected...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `ds_iter`

Occurrences: 2

Context: ...o", datasets.Audio(sampling_rate=16_000))         ds_iter = iter(ds)         sample = next(ds_iter)        ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `end_offset`

Occurrences: 3

Context: ...l(self.get_from_offsets(outputs["word_offsets"], "end_offset"), [1, 3, 5])      def test_offsets_integration_f...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `end_time`

Occurrences: 2

Context: ...d["start_offset"] * time_offset,                 "end_time": d["end_offset"] * time_offset,                 ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `end_times`

Occurrences: 2

Context: ..._offsets(word_time_stamps, "start_time"))         end_times = torch.tensor(self.get_from_offsets(word_time_st...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...k>",             "bos_token": "<s>",             "eos_token": "</s>",         }         feature_extractor_map...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `expected_decoder_files`

Occurrences: 6

Context: ...er_files = os.listdir(path_to_cached_dir)         expected_decoder_files = ["alphabet.json", "language_model"]          do...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `expected_end_tensor`

Occurrences: 2

Context: ... 1.9600, 2.1000, 3.0000, 3.5600, 3.9800])         expected_end_tensor = torch.tensor([0.7800, 1.1000, 1.6600, 1.9200, 2...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `expected_start_tensor`

Occurrences: 2

Context: ..._stamps, "end_time"))          # fmt: off         expected_start_tensor = torch.tensor([0.6800, 0.8800, 1.1800, 1.8600, 1...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `feature_extractor`

Occurrences: 40

Context: ...ternal-testing/ngram-beam-search-decoder"         feature_extractor = Wav2Vec2FeatureExtractor(**feature_extractor_ma...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `feature_extractor_map`

Occurrences: 2

Context: ...           "eos_token": "</s>",         }         feature_extractor_map = {             "feature_size": 1,             "p...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ... }         feature_extractor_map = {             "feature_size": 1,             "padding_value": 0.0,           ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `floats_list`

Occurrences: 4

Context: ....wav2vec2.test_feature_extraction_wav2vec2 import floats_list   if is_pyctcdecode_available():     from hugging...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...(kwargs_init)         return Wav2Vec2CTCTokenizer.from_pretrained(self.tmpdirname, **kwargs)      def get_feature_e...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `get_context`

Occurrences: 5

Context: ...pfile import unittest from multiprocessing import get_context from pathlib import Path  import datasets import ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `get_decoder`

Occurrences: 13

Context: ...feature_extractor=feature_extractor, decoder=self.get_decoder()         )         processor.save_pretrained(sel...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `get_feature_extractor`

Occurrences: 10

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_feature_extractor(self, **kwargs):         return Wav2Vec2FeatureEx...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `get_from_offsets`

Occurrences: 13

Context: ...xt, decoded_auto.text)      @staticmethod     def get_from_offsets(offsets, key):         retrieved_list = [d[key] f...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `get_tokenizer`

Occurrences: 13

Context: ...v2Vec2ProcessorWithLM(             tokenizer=self.get_tokenizer(), feature_extractor=feature_extractor, decoder=s...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...izer         self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ts_list   if is_pyctcdecode_available():     from huggingface_hub import snapshot_download     from pyctcdecode imp...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `input_auto`

Occurrences: 2

Context: ...wav2vec2(raw_speech, return_tensors="np")         input_auto = processor_auto(raw_speech, return_tensors="np")...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `input_feat_extract`

Occurrences: 6

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `input_processor`

Occurrences: 4

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(raw_speech, return_tensors="np")     ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...ctor=feature_extractor, decoder=decoder)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `input_values`

Occurrences: 3

Context: ...ckvonplaten/wav2vec2-base-100h-with-lm")          input_values = processor(sample["audio"]["array"], return_tens...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 1

Context: ...offsets=True)          time_offset = model.config.inputs_to_logits_ratio / processor.feature_extractor.sampling_rate      ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `is_pyctcdecode_available`

Occurrences: 2

Context: ...e_torchaudio, slow from transformers.utils import is_pyctcdecode_available, is_torch_available  from ..wav2vec2.test_feature...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ansformers.utils import is_pyctcdecode_available, is_torch_available  from ..wav2vec2.test_feature_extraction_wav2vec2...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `json`

Occurrences: 3

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `kwargs_init`

Occurrences: 2

Context: ...d(self.tmpdirname)      def get_tokenizer(self, **kwargs_init):         kwargs = self.add_kwargs_tokens_map.cop...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...     # decoder         self.assertEqual(processor.language_model.alpha, 5.0)         self.assertEqual(processor.la...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `lm_model`

Occurrences: 5

Context: ... </s> <s> </s> </s>"], decoded_processor)         lm_model = processor.decoder.model_container[processor.dec...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `lm_score`

Occurrences: 3

Context: ...ssertEqual(decoded_decoder[-1], decoded_processor.lm_score)      @parameterized.expand([[None], ["fork"], ["...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `lm_score_boundary`

Occurrences: 5

Context: ...ta = 5.0         unk_score_offset = -20.0         lm_score_boundary = True          decoded_processor_out = processor...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `lm_scores`

Occurrences: 3

Context: ... = [d[0][2] for d in decoded_decoder_out]         lm_scores = [d[0][3] for d in decoded_decoder_out]         ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `lm_scores_decoder`

Occurrences: 3

Context: ...st)          texts_decoder, logit_scores_decoder, lm_scores_decoder = [], [], []         for beams in decoded_beams: ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ... datasets import numpy as np from datasets import load_dataset from parameterized import parameterized  from tra...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `load_from_hf_hub`

Occurrences: 1

Context: ...f, **kwargs):         return BeamSearchDecoderCTC.load_from_hf_hub(self.decoder_name, **kwargs)      def tearDown(se...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `local_decoder_files`

Occurrences: 3

Context: ...ecode("utf-8")).parent.parent.absolute()          local_decoder_files = os.listdir(local_dir)         expected_decoder_...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `local_dir`

Occurrences: 3

Context: ...      def test_decoder_local_files(self):         local_dir = snapshot_download("hf-internal-testing/processo...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `logit_score`

Occurrences: 3

Context: ...ssertEqual(decoded_decoder[-2], decoded_processor.logit_score)         self.assertEqual(decoded_decoder[-1], de...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `logit_scores`

Occurrences: 3

Context: ... = [d[0][0] for d in decoded_decoder_out]         logit_scores = [d[0][2] for d in decoded_decoder_out]         ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `logit_scores_decoder`

Occurrences: 3

Context: ...ams_batch(p, logits_list)          texts_decoder, logit_scores_decoder, lm_scores_decoder = [], [], []         for beams...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `logits_list`

Occurrences: 6

Context: ...r = processor.batch_decode(logits, pool)          logits_list = list(logits)          with get_context("fork")....

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `model_container`

Occurrences: 5

Context: ...  self.assertEqual(             processor.decoder.model_container[decoder._model_key]._unigram_set,             dec...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...      self.assertListEqual(             processor.model_input_names,             feature_extractor.model_input_names,...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `multiprocessing`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from multiprocessing import get_context from pathlib import Path  impo...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...rn_tensors="pt").input_values          with torch.no_grad():             logits = model(input_values).logit...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... from pathlib import Path  import datasets import numpy as np from datasets import load_dataset from para...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `output_word_offsets`

Occurrences: 3

Context: ...()[0]          outputs = processor.decode(logits, output_word_offsets=True)         # check Wav2Vec2CTCTokenizerOutput ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...p = {             "feature_size": 1,             "padding_value": 0.0,             "sampling_rate": 16000,       ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...umpy as np from datasets import load_dataset from parameterized import parameterized  from transformers import Au...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `path_to_cached_dir`

Occurrences: 4

Context: ...l_container[processor.decoder._model_key]         path_to_cached_dir = Path(language_model._kenlm_model.path.decode("u...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...test from multiprocessing import get_context from pathlib import Path  import datasets import numpy as np f...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `pool_context`

Occurrences: 3

Context: ...k"], ["spawn"]])     def test_decoder_batch(self, pool_context):         feature_extractor = self.get_feature_ex...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `processor_auto`

Occurrences: 3

Context: ...("hf-internal-testing/processor_with_lm")         processor_auto = AutoProcessor.from_pretrained("hf-internal-test...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `processor_with_lm`

Occurrences: 7

Context: ...cessorWithLM.from_pretrained("hf-internal-testing/processor_with_lm")          language_model = processor.decoder.mod...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `pyctcdecode`

Occurrences: 1

Context: ...huggingface_hub import snapshot_download     from pyctcdecode import BeamSearchDecoderCTC      from transformer...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `raw_speech`

Occurrences: 9

Context: ...ctor=feature_extractor, decoder=decoder)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `require_pyctcdecode`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_pyctcdecode, require_torch, require_torchaudio, slow from tra...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...formers.testing_utils import require_pyctcdecode, require_torch, require_torchaudio, slow from transformers.utils...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ..._utils import require_pyctcdecode, require_torch, require_torchaudio, slow from transformers.utils import is_pyctcdeco...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `reset_params`

Occurrences: 1

Context: ...       logits_list = list(logits)         decoder.reset_params(             alpha=alpha,             beta=beta, ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `retrieved_list`

Occurrences: 2

Context: ...d     def get_from_offsets(offsets, key):         retrieved_list = [d[key] for d in offsets]         return retrie...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...             "sampling_rate": 16000,             "return_attention_mask": False,             "do_normalize": True,       ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(raw_spe...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...1,             "padding_value": 0.0,             "sampling_rate": 16000,             "return_attention_mask": Fal...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...er=self.get_decoder()         )         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `score_boundary`

Occurrences: 3

Context: ...            self.tmpdirname, alpha=5.0, beta=3.0, score_boundary=-7.0, unk_score_offset=3         )          # dec...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...c2ProcessorWithLMTest(unittest.TestCase):     def setUp(self):         vocab = "| <pad> <unk> <s> </s> a ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest from multiprocess...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...code_available():     from huggingface_hub import snapshot_download     from pyctcdecode import BeamSearchDecoderCTC ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `start_offset`

Occurrences: 3

Context: ...l(self.get_from_offsets(outputs["word_offsets"], "start_offset"), [0, 2, 4])         self.assertListEqual(self.g...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `start_time`

Occurrences: 2

Context: ...rd_time_stamps = [             {                 "start_time": d["start_offset"] * time_offset,               ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `start_times`

Occurrences: 2

Context: ...")), output.text)          # output times         start_times = torch.tensor(self.get_from_offsets(word_time_st...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...from_hf_hub(self.decoder_name, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import json import os import shutil import tempfile import unittest from multiprocessing import get_c...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_another_feature_extractor`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_another_feature_extractor(self):         feature_extractor = AutoFeatureExt...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_decoder`

Occurrences: 1

Context: ...d)         return np.random.rand(*shape)      def test_decoder(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_decoder_batch`

Occurrences: 1

Context: ...zed.expand([[None], ["fork"], ["spawn"]])     def test_decoder_batch(self, pool_context):         feature_extractor = ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_decoder_download_ignores_files`

Occurrences: 1

Context: ...sertEqual(lm_model.score_boundary, True)      def test_decoder_download_ignores_files(self):         processor = Wav2Vec2ProcessorWithL...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_decoder_local_files`

Occurrences: 1

Context: ...d_decoder_files, expected_decoder_files)      def test_decoder_local_files(self):         local_dir = snapshot_download("hf-...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_decoder_with_params`

Occurrences: 1

Context: ...res_decoder, decoded_processor.lm_score)      def test_decoder_with_params(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_decoder_with_params_of_lm`

Occurrences: 1

Context: ...5.554, -13.9474], lm_scores, atol=1e-3))      def test_decoder_with_params_of_lm(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...decoder=self.get_decoder()             )      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_load_decoder_tokenizer_mismatch_content`

Occurrences: 1

Context: ...ssor.language_model.unk_score_offset, 3)      def test_load_decoder_tokenizer_mismatch_content(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_offsets_integration_fast`

Occurrences: 1

Context: ...n offsets]         return retrieved_list      def test_offsets_integration_fast(self):         processor = Wav2Vec2ProcessorWithL...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_offsets_integration_fast_batch`

Occurrences: 1

Context: ...ord_offsets"], "end_offset"), [1, 3, 5])      def test_offsets_integration_fast_batch(self):         processor = Wav2Vec2ProcessorWithL...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_processor_from_auto_processor`

Occurrences: 1

Context: ...l_decoder_files, expected_decoder_files)      def test_processor_from_auto_processor(self):         processor_wav2vec2 = Wav2Vec2Proce...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...processor.decoder, BeamSearchDecoderCTC)      def test_save_load_pretrained_additional_features(self):         processor = Wav2Vec2ProcessorWithL...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ...ctor=feature_extractor, decoder=decoder)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_word_time_stamp_integration`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_word_time_stamp_integration(self):         import torch          ds = load_da...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `test_wrong_feature_extractor_raises_error`

Occurrences: 1

Context: ...del input names do not match",         )      def test_wrong_feature_extractor_raises_error(self):         feature_extractor = AutoFeatureExt...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...v2vec2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_pyctcdecode, require_torch, requir...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `texts_decoder`

Occurrences: 3

Context: ...coder.decode_beams_batch(p, logits_list)          texts_decoder, logit_scores_decoder, lm_scores_decoder = [], []...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `time_offset`

Occurrences: 3

Context: ...ode(logits[0], output_word_offsets=True)          time_offset = model.config.inputs_to_logits_ratio / processor...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `token_min_logp`

Occurrences: 5

Context: ...idth = 15         beam_prune_logp = -20.0         token_min_logp = -4.0          decoded_processor_out = processor...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `torch`

Occurrences: 8

Context: ...word_time_stamp_integration(self):         import torch          ds = load_dataset("mozilla-foundation/co...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...set from parameterized import parameterized  from transformers import AutoFeatureExtractor, AutoProcessor from t...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers.models.wav2vec2`

Occurrences: 2

Context: ...s import AutoFeatureExtractor, AutoProcessor from transformers.models.wav2vec2 import Wav2Vec2CTCTokenizer, Wav2Vec2FeatureExtra...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers.models.wav2vec2.tokenization_wav2vec2`

Occurrences: 1

Context: ...v2Vec2CTCTokenizer, Wav2Vec2FeatureExtractor from transformers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers.models.wav2vec2_with_lm`

Occurrences: 2

Context: ...pyctcdecode import BeamSearchDecoderCTC      from transformers.models.wav2vec2_with_lm import Wav2Vec2ProcessorWithLM     from transform...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers.models.wav2vec2_with_lm.processing_wav2vec2_with_lm`

Occurrences: 1

Context: ...2_with_lm import Wav2Vec2ProcessorWithLM     from transformers.models.wav2vec2_with_lm.processing_wav2vec2_with_lm import Wav2Vec2DecoderWithLMOutput  if is_torch_a...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...kenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_pyctcdecode, require_torch, requir...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ode, require_torch, require_torchaudio, slow from transformers.utils import is_pyctcdecode_available, is_torch_availab...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...on import os import shutil import tempfile import unittest from multiprocessing import get_context from path...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `unk_score_offset`

Occurrences: 8

Context: ...irname, alpha=5.0, beta=3.0, score_boundary=-7.0, unk_score_offset=3         )          # decoder         self.asser...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...      self.add_kwargs_tokens_map = {             "unk_token": "<unk>",             "bos_token": "<s>",       ...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...self.tmpdirname = tempfile.mkdtemp()         self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...> <s> </s> a b c d e f g h i j k".split()         vocab_tokens = dict(zip(vocab, range(len(vocab))))          se...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `word_offsets`

Occurrences: 11

Context: ...tTrue("text" in outputs)         self.assertTrue("word_offsets" in outputs)         self.assertTrue(isinstance(o...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

### `word_time_stamps`

Occurrences: 5

Context: ...processor.feature_extractor.sampling_rate         word_time_stamps = [             {                 "start_time": d...

[View in documentation](test_processing_wav2vec2_with_lm.py_docs.md)

