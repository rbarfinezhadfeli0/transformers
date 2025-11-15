# Keywords: test_pipelines_automatic_speech_recognition.py

**File**: `tests/pipelines/test_pipelines_automatic_speech_recognition.py`
**Keywords extracted**: 175

---

## Keyword Index

### `Audio`

Occurrences: 4

Context: ...rt numpy as np import pytest from datasets import Audio, load_dataset from huggingface_hub import Automat...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AudioUtilsTest`

Occurrences: 1

Context: ...e, (i + 1) * chunk_size))   @require_ffmpeg class AudioUtilsTest(unittest.TestCase):     def test_chunk_bytes_iter...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 8

Context: ...PING,     MODEL_FOR_SPEECH_SEQ_2_SEQ_MAPPING,     AutoFeatureExtractor,     AutoModelForCausalLM,     AutoModelForSpeech...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AutoProcessor`

Occurrences: 5

Context: ...elForCausalLM,     AutoModelForSpeechSeq2Seq,     AutoProcessor,     AutoTokenizer,     Speech2TextForConditional...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AutoTokenizer`

Occurrences: 7

Context: ...AutoModelForSpeechSeq2Seq,     AutoProcessor,     AutoTokenizer,     Speech2TextForConditionalGeneration,     Wav...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AutomaticSpeechRecognitionOutput`

Occurrences: 2

Context: ...t Audio, load_dataset from huggingface_hub import AutomaticSpeechRecognitionOutput, hf_hub_download, snapshot_download  from transfo...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AutomaticSpeechRecognitionPipeline`

Occurrences: 8

Context: ...lGeneration, ) from transformers.pipelines import AutomaticSpeechRecognitionPipeline, pipeline from transformers.pipelines.audio_utils...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `AutomaticSpeechRecognitionPipelineTests`

Occurrences: 1

Context: ...ble():     import torch   @is_pipeline_test class AutomaticSpeechRecognitionPipelineTests(unittest.TestCase):     model_mapping = dict(    ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ..._sequence(self):         from transformers import GenerationConfig          pipe = pipeline(             "automatic-...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ..., 36), (1, 36), (1, 28)])          inputs = torch.LongTensor([i % 2 for i in range(100)])         input_values...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `StopIteration`

Occurrences: 6

Context: ..."stride": (0, 0)})         with self.assertRaises(StopIteration):             next(iter_)      def test_chunk_byt...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... AutomaticSpeechRecognitionPipelineTests(unittest.TestCase):     model_mapping = dict(         (list(MODEL_F...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ...e_beams` function.         with self.assertRaises(TypeError) as e:             output = speech_recognizer([au...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ... use striding.             with self.assertRaises(ValueError):                 outputs = speech_recognizer(aud...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `Whisper`

Occurrences: 10

Context: ...tEqual(outputs, {"text": ANY(str)})         elif "Whisper" in speech_recognizer.model.__class__.__name__:  ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 5

Context: ...ForConditionalGeneration,     Wav2Vec2ForCTC,     WhisperForConditionalGeneration, ) from transformers.pipelines import AutomaticSp...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `alignment_heads`

Occurrences: 2

Context: ...},         )         pipe.model.generation_config.alignment_heads = [[2, 2], [3, 0], [3, 2], [3, 3], [3, 4], [3, 5]...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `asr_dummy`

Occurrences: 2

Context: ...self):         filename = hf_hub_download("Narsil/asr_dummy", filename="4.flac", repo_type="dataset")        ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `assistant_model`

Occurrences: 7

Context: ...ssistant_model_id = "openai/whisper-tiny"         assistant_model = AutoModelForSpeechSeq2Seq.from_pretrained(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `assistant_model_id`

Occurrences: 4

Context: ...to",         )          # Load assistant:         assistant_model_id = "openai/whisper-tiny"         assistant_model =...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `audio_arrays`

Occurrences: 2

Context: ...nteresting than his matter."},         ]          audio_arrays = [x.get_all_samples().data for x in ds["audio"]]...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `audio_tiled`

Occurrences: 13

Context: ...["audio"]["array"]          n_repeats = 2         audio_tiled = np.tile(audio, n_repeats)         output = spee...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...ionPipeline, pipeline from transformers.pipelines.audio_utils import chunk_bytes_iter, ffmpeg_microphone_live f...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `automatic_speech_recognition`

Occurrences: 1

Context: ...fmpeg_microphone_live from transformers.pipelines.automatic_speech_recognition import chunk_iter from transformers.testing_utils...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...h_recognizer([ds[40]["audio"]], chunk_length_s=5, batch_size=4)         self.assertEqual(output, [{"text": " A...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `beam_width`

Occurrences: 1

Context: ...speech_recognizer([audio_tiled], decoder_kwargs={"beam_width": 2})      @require_torch     @require_pyctcdecod...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `bytes_iter`

Occurrences: 7

Context: ...p(reason="test requires ffmpeg")(test_case)   def bytes_iter(chunk_size, chunks):     for i in range(chunks): ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...eason="No tokenizer available")          if model.can_generate():             extra_kwargs = {"max_new_tokens": ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...er/meanwhile", "default")["test"]         ds = ds.cast_column("audio", Audio(sampling_rate=16000))         audi...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `check_output`

Occurrences: 1

Context: ...   import subprocess      try:         subprocess.check_output(["ffmpeg", "-h"], stderr=subprocess.DEVNULL)     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `chunk_bytes`

Occurrences: 1

Context: ...de": (1, 1)})         # This is finished, but the chunk_bytes doesn't know it yet.         self.assertEqual(nex...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `chunk_bytes_iter`

Occurrences: 7

Context: ...ne from transformers.pipelines.audio_utils import chunk_bytes_iter, ffmpeg_microphone_live from transformers.pipelin...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `chunk_iter`

Occurrences: 10

Context: ...ers.pipelines.automatic_speech_recognition import chunk_iter from transformers.testing_utils import (     Expe...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `chunk_length_s`

Occurrences: 20

Context: ...)"})         output = speech_recognizer(waveform, chunk_length_s=10)         self.assertEqual(output, {"text": "(A...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `chunk_size`

Occurrences: 9

Context: ...est requires ffmpeg")(test_case)   def bytes_iter(chunk_size, chunks):     for i in range(chunks):         yie...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `chunked_output`

Occurrences: 2

Context: ...audio, "sampling_rate": 16_000, "id": 1}          chunked_output = speech_recognizer(inputs.copy(), chunk_length_s...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     is_torch_available,   ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `ctc_with_lm`

Occurrences: 4

Context: ...        self.assertEqual(speech_recognizer.type, "ctc_with_lm")          output = speech_recognizer(filename)  ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from datasets import Audio, load_dataset from huggingface_hub i...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `decode_beams`

Occurrences: 2

Context: ...result, check the error comes from         # the `decode_beams` function.         with self.assertRaises(TypeErr...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `decoder_kwargs`

Occurrences: 2

Context: ...        output = speech_recognizer([audio_tiled], decoder_kwargs={"num_beams": 2})             self.assertContains...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...id,             use_safetensors=True,             device_map="auto",         )          # Load assistant:     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `dummy_speech`

Occurrences: 4

Context: ...r.from_pretrained("openai/whisper-tiny")          dummy_speech = np.ones(100)          pipe = pipeline(         ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `eating`

Occurrences: 2

Context: ...oast beef looming before us, similarly drawn from eating and its results occur most readily to the mind. H...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `encode_example`

Occurrences: 2

Context: ...E UNIVERSE SIR I EXIST"})          data = Audio().encode_example(ds[40]["audio"])["bytes"]         output = asr(da...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...e in samples])          res = pipe(audio)         expected_output = {             "text": " Concord returned to its...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `expected_text`

Occurrences: 2

Context: ... speech_recognizer([audio], batch_size=2)         expected_text = "A MAN SAID TO THE UNIVERSE SIR I EXIST " * n_r...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `extra_kwargs`

Occurrences: 3

Context: ...e")          if model.can_generate():             extra_kwargs = {"max_new_tokens": 20}         else:           ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `feature_extractor`

Occurrences: 53

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `ffmpeg_additional_args`

Occurrences: 1

Context: ...         mic = ffmpeg_microphone_live(16000, 2.0, ffmpeg_additional_args=["-nostdin"])         mic.close() ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `ffmpeg_microphone_live`

Occurrences: 3

Context: ...rs.pipelines.audio_utils import chunk_bytes_iter, ffmpeg_microphone_live from transformers.pipelines.automatic_speech_reco...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `from_pretrained`

Occurrences: 29

Context: ...d         model = WhisperForConditionalGeneration.from_pretrained("openai/whisper-tiny")         tokenizer = AutoTo...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `generate_kwargs`

Occurrences: 16

Context: ... 34)         output = speech_recognizer(waveform, generate_kwargs={"num_beams": 2})         self.assertEqual(output...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `generation_config`

Occurrences: 6

Context: ...   ],             },         )         pipe.model.generation_config.alignment_heads = [[2, 2], [3, 0], [3, 2], [3, 3]...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `get_all_samples`

Occurrences: 3

Context: ...s matter."},         ]          audio_arrays = [x.get_all_samples().data for x in ds["audio"]]         output = spe...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...mt: on         EXPECTED_RESULT = EXPECTED_RESULTS.get_expectation()          processor = AutoProcessor.from_pretrai...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `get_prompt_ids`

Occurrences: 1

Context: ...r. Quillter."         prompt_ids = pipe.tokenizer.get_prompt_ids(whisper_prompt, return_tensors="pt").to(torch_dev...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ... if MODEL_FOR_CTC_MAPPING else [])     )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...face_hub import AutomaticSpeechRecognitionOutput, hf_hub_download, snapshot_download  from transformers import (   ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...est from datasets import Audio, load_dataset from huggingface_hub import AutomaticSpeechRecognitionOutput, hf_hub_d...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `input_values`

Occurrences: 23

Context: ...uts], [(100, 0, 0)])         self.assertEqual([o["input_values"].shape for o in outs], [(1, 100)])         self....

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `is_last`

Occurrences: 7

Context: ...n outs], [(1, 100)])         self.assertEqual([o["is_last"] for o in outs], [True])          # two chunks n...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `is_multilingual`

Occurrences: 1

Context: ...intended to be multilingual, "             "pass `is_multilingual=True` to generate, or update the generation confi...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ons,     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     is_torch_available,     nested_simplify,     require_pyctcdecode,   ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `librispeech_asr`

Occurrences: 3

Context: ...1,         )         data = load_dataset("openslr/librispeech_asr", "clean", split="test", streaming=True)         ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 31

Context: ...)          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation").sort("id")        ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `librispeech_long`

Occurrences: 1

Context: ...)          dataset = load_dataset("distil-whisper/librispeech_long", "clean", split="validation")         sample = d...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `load_dataset`

Occurrences: 37

Context: ...y as np import pytest from datasets import Audio, load_dataset from huggingface_hub import AutomaticSpeechRecogn...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `local_dir`

Occurrences: 2

Context: ...de     def test_with_local_lm_fast(self):         local_dir = snapshot_download("hf-internal-testing/processo...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `max_new_tokens`

Occurrences: 16

Context: ...odel.can_generate():             extra_kwargs = {"max_new_tokens": 20}         else:             extra_kwargs = {}...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...all_samples().data          # Load model:         model_id = "openai/whisper-large-v2"         processor = A...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...hRecognitionPipelineTests(unittest.TestCase):     model_mapping = dict(         (list(MODEL_FOR_SPEECH_SEQ_2_SEQ_...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `n_repeats`

Occurrences: 14

Context: ...        audio = ds[40]["audio"]["array"]          n_repeats = 2         audio_tiled = np.tile(audio, n_repeat...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `nb_chunks`

Occurrences: 3

Context: ...rtIsInstance(outputs["chunks"], list)             nb_chunks = len(outputs["chunks"])             self.assertG...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `nested_simplify`

Occurrences: 13

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_pyctcdecode,     require_torch,     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `non_chunked_output`

Occurrences: 2

Context: ...ognizer(inputs.copy(), chunk_length_s=30)         non_chunked_output = speech_recognizer(inputs.copy())         assert...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `num_beams`

Occurrences: 14

Context: ...oder",             max_new_tokens=19,             num_beams=1,         )          waveform = np.tile(np.arang...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np import pytest from datasets import Audio, l...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `processor_with_lm`

Occurrences: 3

Context: ... pipeline(             model="hf-internal-testing/processor_with_lm",             chunk_length_s=10.0,         )     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `prompt_ids`

Occurrences: 3

Context: ...         whisper_prompt = "Mr. Quillter."         prompt_ids = pipe.tokenizer.get_prompt_ids(whisper_prompt, r...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `prompted_result`

Occurrences: 2

Context: ...t = pipe(sample.clone().detach())["text"]         prompted_result = pipe(sample, generate_kwargs={"prompt_ids": pro...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ense.  import unittest  import numpy as np import pytest from datasets import Audio, load_dataset from hug...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...b_download("Narsil/asr_dummy", filename="4.flac", repo_type="dataset")          speech_recognizer = pipeline(...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `require_ffmpeg`

Occurrences: 2

Context: ... are glad to welcome his gospel."         )   def require_ffmpeg(test_case):     """     Decorator marking a test ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `require_pyctcdecode`

Occurrences: 5

Context: ...     is_torch_available,     nested_simplify,     require_pyctcdecode,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `require_torch`

Occurrences: 46

Context: ...    nested_simplify,     require_pyctcdecode,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...,     require_pyctcdecode,     require_torch,     require_torch_accelerator,     require_torchaudio,     slow,     torch_devi...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `require_torchaudio`

Occurrences: 7

Context: ...require_torch,     require_torch_accelerator,     require_torchaudio,     slow,     torch_device, )  from .test_pipeli...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `return_language`

Occurrences: 1

Context: ...h_s=8,             stride_length_s=1,             return_language=True,         )         data = load_dataset("open...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...s = pipe.tokenizer.get_prompt_ids(whisper_prompt, return_tensors="pt").to(torch_device)          unprompted_result...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `return_timestamps`

Occurrences: 51

Context: ...":             outputs = speech_recognizer(audio, return_timestamps="char")             self.assertIsInstance(outputs...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...eturn speech_recognizer, [audio, audio2]      def run_pipeline_test(self, speech_recognizer, examples):         audio...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `sampling_rate`

Occurrences: 13

Context: ...     audio = {"raw": audio, "stride": (0, 4000), "sampling_rate": speech_recognizer.feature_extractor.sampling_ra...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...utomaticSpeechRecognitionOutput, hf_hub_download, snapshot_download  from transformers import (     MODEL_FOR_CTC_MAP...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `speech_recognizer`

Occurrences: 109

Context: ...     else:             extra_kwargs = {}          speech_recognizer = AutomaticSpeechRecognitionPipeline(            ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `speech_translator`

Occurrences: 2

Context: ...# model.generation_config.lang = "<|it|>"         speech_translator = AutomaticSpeechRecognitionPipeline(            ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `stride_length_s`

Occurrences: 5

Context: ...-tiny",             chunk_length_s=8,             stride_length_s=1,         )         data = load_dataset("openslr...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `subprocess`

Occurrences: 3

Context: ... when FFmpeg isn't installed.      """     import subprocess      try:         subprocess.check_output(["ffmpe...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_case`

Occurrences: 3

Context: ...lcome his gospel."         )   def require_ffmpeg(test_case):     """     Decorator marking a test that requi...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunk_bytes_iter`

Occurrences: 1

Context: ...(StopIteration):             next(iter_)      def test_chunk_bytes_iter(self):         iter_ = iter(chunk_bytes_iter(byte...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunk_bytes_iter_stride`

Occurrences: 1

Context: ...(StopIteration):             next(iter_)      def test_chunk_bytes_iter_stride(self):         iter_ = iter(chunk_bytes_iter(byte...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunk_bytes_iter_stride_stream`

Occurrences: 1

Context: ...(StopIteration):             next(iter_)      def test_chunk_bytes_iter_stride_stream(self):         iter_ = iter(chunk_bytes_iter(byte...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunk_bytes_iter_too_big`

Occurrences: 1

Context: ... class AudioUtilsTest(unittest.TestCase):     def test_chunk_bytes_iter_too_big(self):         iter_ = iter(chunk_bytes_iter(byte...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunk_iterator`

Occurrences: 1

Context: ...ual(output, expected)      @require_torch     def test_chunk_iterator(self):         feature_extractor = AutoFeatureExt...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunk_iterator_stride`

Occurrences: 1

Context: ...r o in outs], [True])      @require_torch     def test_chunk_iterator_stride(self):         feature_extractor = AutoFeatureExt...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunking_and_timestamps`

Occurrences: 1

Context: ...CTED_RESULT      @require_torch     @slow     def test_chunking_and_timestamps(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunking_fast`

Occurrences: 1

Context: ...S GOSPEL"},         )      @require_torch     def test_chunking_fast(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunking_fast_with_lm`

Occurrences: 1

Context: ...  @require_torch     @require_pyctcdecode     def test_chunking_fast_with_lm(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_chunking_with_lm`

Occurrences: 1

Context: ...tamps=True)      @require_torch     @slow     def test_chunking_with_lm(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_ffmpeg_additional_args`

Occurrences: 1

Context: ...one_live(16000, 2.0)         mic.close()      def test_ffmpeg_additional_args(self):         mic = ffmpeg_microphone_live(16000...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_ffmpeg_no_additional_args`

Occurrences: 1

Context: ...(StopIteration):             next(iter_)      def test_ffmpeg_no_additional_args(self):         mic = ffmpeg_microphone_live(16000...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_input_parameter_passthrough`

Occurrences: 1

Context: ...text"][:6], "ZBT ZC")      @require_torch     def test_input_parameter_passthrough(self):         """Test that chunked vs non chunke...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_large_model_pt_with_lm`

Occurrences: 1

Context: ...  @require_torch     @require_pyctcdecode     def test_large_model_pt_with_lm(self):         filename = hf_hub_download("Narsil...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_pipeline_assisted_generation`

Occurrences: 1

Context: ...         },         )      @require_torch     def test_pipeline_assisted_generation(self):         """Tests that we can run assisted ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_pipeline_generation_kwargs`

Occurrences: 1

Context: ...rgs={"num_beams": 2})      @require_torch     def test_pipeline_generation_kwargs(self):         """Tests that we can pass kwargs t...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ..._torchaudio,     slow,     torch_device, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_pt_defaults`

Occurrences: 1

Context: ...rn_timestamps="char")      @require_torch     def test_pt_defaults(self):         pipeline("automatic-speech-recogni...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_return_timestamps_and_language_in_preprocess`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_return_timestamps_and_language_in_preprocess(self):         pipe = pipeline(             task=...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_return_timestamps_ctc_fast`

Occurrences: 1

Context: ...pipelines."         )      @require_torch     def test_return_timestamps_ctc_fast(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_return_timestamps_in_init`

Occurrences: 1

Context: ...  )         # fmt: on      @require_torch     def test_return_timestamps_in_init(self):         # segment-level timestamps are acc...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_return_timestamps_in_preprocess`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_return_timestamps_in_preprocess(self):         pipe = pipeline(             task=...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_return_timestamps_in_preprocess_longform`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_return_timestamps_in_preprocess_longform(self):         pipe = pipeline(             task=...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_seamless_v2`

Occurrences: 1

Context: ...CTED_RESULT      @require_torch     @slow     def test_seamless_v2(self):         pipe = pipeline(             "auto...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_simple_s2t`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_simple_s2t(self):         model = Speech2TextForConditionalG...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_simple_wav2vec2`

Occurrences: 1

Context: ...tiert! "'})      @slow     @require_torch     def test_simple_wav2vec2(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_simple_whisper_asr`

Occurrences: 3

Context: ...ata[0]["audio"]          # not the same output as test_simple_whisper_asr because of chunking         EXPECTED_OUTPUT = {  ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_simple_whisper_translation`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_simple_whisper_translation(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_slow_unfinished_sequence`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_slow_unfinished_sequence(self):         from transformers import Generatio...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...-speech-recognition")      @require_torch     def test_small_model_pt(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_small_model_pt_bf16`

Occurrences: 1

Context: ...rn_timestamps="char")      @require_torch     def test_small_model_pt_bf16(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...rn_timestamps="char")      @require_torch     def test_small_model_pt_fp16(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_small_model_pt_seq2seq`

Occurrences: 1

Context: ..._recognizer(waveform)      @require_torch     def test_small_model_pt_seq2seq(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_small_model_pt_seq2seq_gen_kwargs`

Occurrences: 1

Context: ... लᆨしث ल eか u w 全 u"})      @require_torch     def test_small_model_pt_seq2seq_gen_kwargs(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_speculative_decoding_whisper_distil`

Occurrences: 1

Context: ...elcome his gospel.",         )      @slow     def test_speculative_decoding_whisper_distil(self):         # Load data:         dataset = loa...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_speculative_decoding_whisper_non_distil`

Occurrences: 1

Context: ...lcome his gospel."},         )      @slow     def test_speculative_decoding_whisper_non_distil(self):         # Load data:         dataset = loa...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_speech_to_text_leveraged`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_speech_to_text_leveraged(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_stride`

Occurrences: 1

Context: ...[4]["input_values"]))      @require_torch     def test_stride(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_torch_large`

Occurrences: 1

Context: ...          )      @require_torch     @slow     def test_torch_large(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_torch_large_with_input_features`

Occurrences: 1

Context: ... I EXIST"})      @require_torch     @slow     def test_torch_large_with_input_features(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_torch_small_no_tokenizer_files`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_torch_small_no_tokenizer_files(self):         # test that model without tokenize...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_torch_speech_encoder_decoder`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_torch_speech_encoder_decoder(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_torch_whisper`

Occurrences: 1

Context: ...mmy_speech)      @require_torch     @slow     def test_torch_whisper(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_torch_whisper_batched`

Occurrences: 1

Context: ... exist."}])      @require_torch     @slow     def test_torch_whisper_batched(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_wav2vec2_conformer_float16`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_wav2vec2_conformer_float16(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_fp16`

Occurrences: 1

Context: ...s="char")      @require_torch_accelerator     def test_whisper_fp16(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_language`

Occurrences: 1

Context: ... esiste."})      @slow     @require_torch     def test_whisper_language(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_large_timestamp_prediction`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_whisper_large_timestamp_prediction(self):         ds = load_dataset("hf-internal-tes...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_large_word_timestamps_batched`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_whisper_large_word_timestamps_batched(self):         pipe = pipeline(             task=...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_longform`

Occurrences: 1

Context: ...TED_RESULT)      @require_torch     @slow     def test_whisper_longform(self):         # fmt: off         EXPECTED_RESULT...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_prompted`

Occurrences: 1

Context: ..., "<s> <s")      @require_torch     @slow     def test_whisper_prompted(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_timestamp_prediction`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_whisper_timestamp_prediction(self):         ds = load_dataset("hf-internal-tes...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_whisper_word_timestamps_batched`

Occurrences: 1

Context: ...eaking PR and fix the cause or the test")     def test_whisper_word_timestamps_batched(self):         pipe = pipeline(             task=...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_with_lm_fast`

Occurrences: 1

Context: ...  @require_torch     @require_pyctcdecode     def test_with_lm_fast(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_with_local_lm_fast`

Occurrences: 1

Context: ...  @require_torch     @require_pyctcdecode     def test_with_local_lm_fast(self):         local_dir = snapshot_download("hf-...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_xls_r_from_en`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_xls_r_from_en(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `test_xls_r_to_en`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_xls_r_to_en(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...h_recognition import chunk_iter from transformers.testing_utils import (     Expectations,     compare_pipeline_o...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `tgt_lang`

Occurrences: 1

Context: ...          result = pipe(sample, generate_kwargs={"tgt_lang": "eng"})         EXPECTED_RESULT = "mister quilt...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `torch`

Occurrences: 8

Context: ... import ANY   if is_torch_available():     import torch   @is_pipeline_test class AutomaticSpeechRecognit...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...ccelerator,     require_torchaudio,     slow,     torch_device, )  from .test_pipelines_common import ANY   if i...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transcription_ass`

Occurrences: 6

Context: ...s=21,             num_beams=1,         )          transcription_ass = pipe(sample.clone().detach(), generate_kwargs={...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transcription_non_ass`

Occurrences: 4

Context: ...sistant_model": assistant_model})["text"]         transcription_non_ass = pipe(sample)["text"]          self.assertEqual(...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...nOutput, hf_hub_download, snapshot_download  from transformers import (     MODEL_FOR_CTC_MAPPING,     MODEL_FOR...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transformers.pipelines`

Occurrences: 3

Context: ...rCTC,     WhisperForConditionalGeneration, ) from transformers.pipelines import AutomaticSpeechRecognitionPipeline, pipeli...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transformers.pipelines.audio_utils`

Occurrences: 1

Context: ...AutomaticSpeechRecognitionPipeline, pipeline from transformers.pipelines.audio_utils import chunk_bytes_iter, ffmpeg_microphone_live f...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transformers.pipelines.automatic_speech_recognition`

Occurrences: 1

Context: ...ort chunk_bytes_iter, ffmpeg_microphone_live from transformers.pipelines.automatic_speech_recognition import chunk_iter from transformers.testing_utils...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tomatic_speech_recognition import chunk_iter from transformers.testing_utils import (     Expectations,     compare_pipeline_o...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `unittest`

Occurrences: 13

Context: ...ions and # limitations under the License.  import unittest  import numpy as np import pytest from datasets i...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `unprompted_result`

Occurrences: 2

Context: ...t, return_tensors="pt").to(torch_device)          unprompted_result = pipe(sample.clone().detach())["text"]         p...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `use_safetensors`

Occurrences: 4

Context: ...rom_pretrained(             model_id,             use_safetensors=True,             device_map="auto",         )   ...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

### `whisper_prompt`

Occurrences: 2

Context: ...to misspell "Mr Quilter" as "Mr Quillter"         whisper_prompt = "Mr. Quillter."         prompt_ids = pipe.token...

[View in documentation](test_pipelines_automatic_speech_recognition.py_docs.md)

