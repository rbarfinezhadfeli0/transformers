# Keywords: test_pipelines_text_to_audio.py

**File**: `tests/pipelines/test_pipelines_text_to_audio.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ort (     MODEL_FOR_TEXT_TO_WAVEFORM_MAPPING,     AutoProcessor,     TextToAudioPipeline,     pipeline, ) from tr...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `BarkProcessor`

Occurrences: 1

Context: ...  }          # atm, must do to stay coherent with BarkProcessor         preprocess_params = {             "max_le...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ire_torch class TextToAudioPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_TEXT_TO_WAVEFORM_...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `TextToAudioPipeline`

Occurrences: 2

Context: ..._TEXT_TO_WAVEFORM_MAPPING,     AutoProcessor,     TextToAudioPipeline,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `TextToAudioPipelineTests`

Occurrences: 1

Context: ...port ANY   @is_pipeline_test @require_torch class TextToAudioPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... outputs["audio"]          with self.assertRaises(TypeError):             # assert error if generate paramete...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...do_sample": True}          with self.assertRaises(ValueError):             # assert error if generate_kwargs w...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...s = {             "max_length": 256,             "add_special_tokens": False,             "return_attention_mask": Tru...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...s a second test"], forward_params=forward_params, batch_size=2         )         audio = [output["audio"] for ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...:         model_test_kwargs = {}         if model.can_generate():  # not all models in this pipeline can generat...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `do_sample`

Occurrences: 12

Context: ..."text-to-audio", model="facebook/musicgen-small", do_sample=False, max_new_tokens=5         )          output...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `forward_param`

Occurrences: 1

Context: ...   # history_prompt is a torch.Tensor passed as a forward_param         # if generation is successful, it means t...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `forward_params`

Occurrences: 41

Context: ...-audio", model="facebook/musicgen-small")         forward_params = {"do_sample": False, "max_new_tokens": 5}      ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...eaker embedding         processor = AutoProcessor.from_pretrained("suno/bark-small")         temp_inp = processor("...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `generate_kwargs`

Occurrences: 7

Context: ...       forward_params = {"speaker_id": 5}         generate_kwargs = {"do_sample": True}          with self.assertRa...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...al(ANY(np.ndarray), outputs[0]["audio"])      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `history_prompt`

Occurrences: 9

Context: ...re you?", voice_preset="v2/en_speaker_5")         history_prompt = temp_inp["history_prompt"]         forward_para...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...cessor         preprocess_params = {             "max_length": 256,             "add_special_tokens": False,  ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...model="facebook/musicgen-small", do_sample=False, max_new_tokens=5         )          outputs = music_generator("T...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ... TextToAudioPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_TEXT_TO_WAVEFORM_MAPPING     # for no...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `model_test_kwargs`

Occurrences: 3

Context: ...sor=None,         dtype="float32",     ):         model_test_kwargs = {}         if model.can_generate():  # not all ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `music_generator`

Occurrences: 8

Context: ...rch     def test_small_musicgen_pt(self):         music_generator = pipeline(             task="text-to-audio", mod...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...udio"])          forward_params = (             {"num_return_sequences": 2, "do_sample": True} if speech_generator.model...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np  from transformers import (     MODEL_FOR_T...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `preprocess_params`

Occurrences: 5

Context: ...st do to stay coherent with BarkProcessor         preprocess_params = {             "max_length": 256,             "a...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ....testing_utils import (     is_pipeline_test,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...rt (     is_pipeline_test,     require_torch,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...        "add_special_tokens": False,             "return_attention_mask": True,             "return_token_type_ids": Fals...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `return_intermediate_token_ids`

Occurrences: 1

Context: ...    for forward_params in [{"tgt_lang": "eng"}, {"return_intermediate_token_ids": True, "tgt_lang": "eng"}]:             outputs ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...      "return_attention_mask": True,             "return_token_type_ids": False,             "padding": "max_length",    ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...ator, ["This is a test", "Another test"]      def run_pipeline_test(self, speech_generator, _):         outputs = spe...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...     self.assertEqual({"audio": ANY(np.ndarray), "sampling_rate": 32000}, outputs)          # test two examples s...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `semantic_max_new_tokens`

Occurrences: 3

Context: ...tput             "do_sample": False,             "semantic_max_new_tokens": 5,         }          outputs = speech_generato...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `semantic_num_return_sequences`

Occurrences: 1

Context: ...       "semantic_max_new_tokens": 5,             "semantic_num_return_sequences": 2,         }          outputs = speech_generato...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `set_seed`

Occurrences: 4

Context: ..._device, ) from transformers.trainer_utils import set_seed  from .test_pipelines_common import ANY   @is_pip...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `speaker_id`

Occurrences: 3

Context: ...eech_generator("This is a test", forward_params={"speaker_id": 5})         audio = outputs["audio"]          w...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `speech_generator`

Occurrences: 30

Context: ...   def test_medium_seamless_m4t_pt(self):         speech_generator = pipeline(task="text-to-audio", model="facebook/...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `temp_inp`

Occurrences: 4

Context: ...cessor.from_pretrained("suno/bark-small")         temp_inp = processor("hey, how are you?", voice_preset="v2...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_conversion_additional_tensor`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_conversion_additional_tensor(self):         speech_generator = pipeline(task="...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_csm_model_pt`

Occurrences: 1

Context: ...o.tolist())      @slow     @require_torch     def test_csm_model_pt(self):         speech_generator = pipeline(task="...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_forward_model_kwargs`

Occurrences: 1

Context: ... outputs[0]["audio"])      @require_torch     def test_forward_model_kwargs(self):         # use vits - a forward model      ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_generative_model_kwargs`

Occurrences: 1

Context: ... audio).max() < 1e-5)      @require_torch     def test_generative_model_kwargs(self):         # use musicgen - a generative mode...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_medium_seamless_m4t_pt`

Occurrences: 1

Context: ...y)], audio)      @slow     @require_torch     def test_medium_seamless_m4t_pt(self):         speech_generator = pipeline(task="...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...transformers.trainer_utils import set_seed  from .test_pipelines_common import ANY   @is_pipeline_test @require_torch cla...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_small_bark_pt`

Occurrences: 1

Context: ...y)], audio)      @slow     @require_torch     def test_small_bark_pt(self):         speech_generator = pipeline(task="...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_small_musicgen_pt`

Occurrences: 1

Context: ...t text_to_spectrogram      @require_torch     def test_small_musicgen_pt(self):         music_generator = pipeline(       ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `test_vits_model_pt`

Occurrences: 1

Context: ...   outputs,         )      @require_torch     def test_vits_model_pt(self):         speech_generator = pipeline(task="...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...oAudioPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `text_to_spectrogram`

Occurrences: 1

Context: ...     # for now only test text_to_waveform and not text_to_spectrogram      @require_torch     def test_small_musicgen_p...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `text_to_waveform`

Occurrences: 1

Context: ..._TEXT_TO_WAVEFORM_MAPPING     # for now only test text_to_waveform and not text_to_spectrogram      @require_torch  ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `tgt_lang`

Occurrences: 2

Context: ...x_new_tokens=5)          for forward_params in [{"tgt_lang": "eng"}, {"return_intermediate_token_ids": True,...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, ) from transformers.trainer_utils import set_see...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_utils import set_seed  from .test_pipelines_common impo...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...cense.  import unittest  import numpy as np  from transformers import (     MODEL_FOR_TEXT_TO_WAVEFORM_MAPPING, ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...or,     TextToAudioPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.trainer_utils import set_seed  from .test_pipelines_common impo...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

### `voice_preset`

Occurrences: 2

Context: ...        temp_inp = processor("hey, how are you?", voice_preset="v2/en_speaker_5")         history_prompt = temp_...

[View in documentation](test_pipelines_text_to_audio.py_docs.md)

