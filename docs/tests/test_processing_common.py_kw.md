# Keywords: test_processing_common.py

**File**: `tests/test_processing_common.py`
**Keywords extracted**: 200

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_common.py_docs.md)

### `Image`

Occurrences: 2

Context: ...()  if is_vision_available():     from PIL import Image  if is_torch_available():     import torch  MODAL...

[View in documentation](test_processing_common.py_docs.md)

### `Path`

Occurrences: 9

Context: ...om import sys import tempfile from pathlib import Path  import numpy as np from huggingface_hub import h...

[View in documentation](test_processing_common.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 1

Context: ...urn values   @require_torch @require_vision class ProcessorTesterMixin:     processor_class = None     text_input_name =...

[View in documentation](test_processing_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 6

Context: ...rst = self.get_processor()          with tempfile.TemporaryDirectory() as tmpdirname:             saved_files = proces...

[View in documentation](test_processing_common.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...d}"          if batch_size < 1:             raise ValueError("batch_size must be greater than 0")          if ...

[View in documentation](test_processing_common.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 5

Context: ...enizer.chat_template)      @require_torch     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processing_common.py_docs.md)

### `add_generation_prompt`

Occurrences: 16

Context: ...mplate(                 messages,                 add_generation_prompt=False,                 tokenize=True,            ...

[View in documentation](test_processing_common.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ..., return_tensors=return_tensors         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processing_common.py_docs.md)

### `add_system_prompt`

Occurrences: 2

Context: ...{% for message in messages %}"             "{% if add_system_prompt %}"             "{{'You are a helpful assistant.'...

[View in documentation](test_processing_common.py_docs.md)

### `additional_chat_templates`

Occurrences: 2

Context: ...))             self.assertFalse(Path(tmpdirname, "additional_chat_templates").is_dir())             reloaded_processor = self...

[View in documentation](test_processing_common.py_docs.md)

### `all_kwargs`

Occurrences: 10

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_common.py_docs.md)

### `apply_chat_template`

Occurrences: 18

Context: ...  ]              inputs_chat_template = processor.apply_chat_template(                 messages,                 add_ge...

[View in documentation](test_processing_common.py_docs.md)

### `assistant_ids`

Occurrences: 3

Context: ...  mask = inputs["assistant_masks"].bool()         assistant_ids = inputs["input_ids"][mask]          assistant_te...

[View in documentation](test_processing_common.py_docs.md)

### `assistant_masks`

Occurrences: 3

Context: ...ummy_template,         )         self.assertTrue("assistant_masks" in inputs)         self.assertEqual(len(inputs["...

[View in documentation](test_processing_common.py_docs.md)

### `assistant_message`

Occurrences: 2

Context: ...       # Test continue from final message         assistant_message = {             "role": "assistant",             ...

[View in documentation](test_processing_common.py_docs.md)

### `assistant_text`

Occurrences: 3

Context: ...ssistant_ids = inputs["input_ids"][mask]          assistant_text = (             "The capital of France is Paris.<...

[View in documentation](test_processing_common.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...ll(key in out_dict_text for key in ["input_ids", "attention_mask"]))         self.assertEqual(len(out_dict_text["i...

[View in documentation](test_processing_common.py_docs.md)

### `attribute_first`

Occurrences: 4

Context: ...essor_first.get_attributes():                     attribute_first = getattr(processor_first, attribute)            ...

[View in documentation](test_processing_common.py_docs.md)

### `attribute_reloaded`

Occurrences: 3

Context: ...ROCESSOR_MAPPING["tokenizer"]                     attribute_reloaded = auto_processor_class.from_pretrained(tmpdirname...

[View in documentation](test_processing_common.py_docs.md)

### `attribute_second`

Occurrences: 2

Context: ...r(processor_first, attribute)                     attribute_second = getattr(processor_second, attribute)           ...

[View in documentation](test_processing_common.py_docs.md)

### `audio_input_name`

Occurrences: 4

Context: ...    videos_input_name = "pixel_values_videos"     audio_input_name = "input_features"      @staticmethod     def pre...

[View in documentation](test_processing_common.py_docs.md)

### `audio_inputs`

Occurrences: 2

Context: ...ideo_inputs = self.prepare_video_inputs()         audio_inputs = self.prepare_audio_inputs()         inputs_dict...

[View in documentation](test_processing_common.py_docs.md)

### `audio_kwargs`

Occurrences: 1

Context: ...g": "max_length", "max_length": 76},             "audio_kwargs": {"padding": "max_length", "max_length": 300},  ...

[View in documentation](test_processing_common.py_docs.md)

### `audio_lengths`

Occurrences: 2

Context: ..._inputs(batch_size=3, modalities="audio")         audio_lengths = [4000, 8000, 16000, 32000]         raw_speech =...

[View in documentation](test_processing_common.py_docs.md)

### `auto_processor_class`

Occurrences: 8

Context: ...MAPPING and "tokenizer" in attribute:             auto_processor_class = MODALITY_TO_AUTOPROCESSOR_MAPPING["tokenizer"] ...

[View in documentation](test_processing_common.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_processing_common.py_docs.md)

### `batch_messages`

Occurrences: 11

Context: ...ast"):             return_tensors = "pt"          batch_messages = [             [                 {"role": "syste...

[View in documentation](test_processing_common.py_docs.md)

### `batch_size`

Occurrences: 53

Context: ...turn processor      def prepare_text_inputs(self, batch_size: int | None = None, modalities: str | list | None...

[View in documentation](test_processing_common.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...cial_tokens = True         if processor.tokenizer.bos_token is not None and formatted_prompt[0].startswith(pr...

[View in documentation](test_processing_common.py_docs.md)

### `call_signature`

Occurrences: 6

Context: ...s": video_inputs, "audio": audio_inputs}          call_signature = inspect.signature(processor.__call__)         i...

[View in documentation](test_processing_common.py_docs.md)

### `chat_template`

Occurrences: 30

Context: ...ved as a separate file             if key not in "chat_template":                 # json converts dict keys to st...

[View in documentation](test_processing_common.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 3

Context: ...k, ) from transformers.testing_utils import (     check_json_file_has_correct_format,     require_av,     require_librosa,     require...

[View in documentation](test_processing_common.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...assistant_text == processor.decode(assistant_ids, clean_up_tokenization_spaces=True)         ids_is_same = processor.tokenizer.e...

[View in documentation](test_processing_common.py_docs.md)

### `coco_sample`

Occurrences: 3

Context: ...ets/huggingface/documentation-images/resolve/main/coco_sample.png",         "https://huggingface.co/datasets/hu...

[View in documentation](test_processing_common.py_docs.md)

### `common_kwargs`

Occurrences: 5

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_k...

[View in documentation](test_processing_common.py_docs.md)

### `continue_final_message`

Occurrences: 1

Context: ...t = processor.apply_chat_template(batch_messages, continue_final_message=True, tokenize=False)         for prompt in conti...

[View in documentation](test_processing_common.py_docs.md)

### `continue_prompt`

Occurrences: 2

Context: ...batch_messages[idx] + [assistant_message]         continue_prompt = processor.apply_chat_template(batch_messages, c...

[View in documentation](test_processing_common.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...length",                 text_kwargs={"padding": "do_not_pad"},             )      def test_overlapping_text_a...

[View in documentation](test_processing_common.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...by_image_kwargs(self):         """         We use do_rescale=True, rescale_factor=-1.0 to ensure that image_pr...

[View in documentation](test_processing_common.py_docs.md)

### `do_sample_frames`

Occurrences: 14

Context: ...s" in inputs_dict:             processing_kwargs["do_sample_frames"] = False          # First call processor with al...

[View in documentation](test_processing_common.py_docs.md)

### `dummy_preloaded_video`

Occurrences: 2

Context: ...f, batch_size: int, return_tensors: str):         dummy_preloaded_video = np.array(self.prepare_video_inputs())         i...

[View in documentation](test_processing_common.py_docs.md)

### `dummy_template`

Occurrences: 4

Context: ...t is a cow."}],             },         ]          dummy_template = (             "{% for message in messages %}"  ...

[View in documentation](test_processing_common.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...ecial_tokens=add_special_tokens         )         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processing_common.py_docs.md)

### `expected_prompt`

Occurrences: 2

Context: ...e, chat_template=dummy_template         )         expected_prompt = "You are a helpful assistant.<|special_start|>u...

[View in documentation](test_processing_common.py_docs.md)

### `feature_extractor`

Occurrences: 35

Context: ...ults_preserved_by_kwargs_audio(self):         if "feature_extractor" not in self.processor_class.get_attributes():   ...

[View in documentation](test_processing_common.py_docs.md)

### `fetch_hub_objects_for_ci`

Occurrences: 1

Context: ...th.append(os.path.join(parent_dir, "utils")) from fetch_hub_objects_for_ci import url_to_local_path  # noqa: E402   global_r...

[View in documentation](test_processing_common.py_docs.md)

### `final`

Occurrences: 2

Context: ...h no placeholder tokens and no images/videos. The final format would be `images = [[], [image2], [image3]...

[View in documentation](test_processing_common.py_docs.md)

### `floats_list`

Occurrences: 4

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_processing_common.py_docs.md)

### `formatted_prompt`

Occurrences: 8

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processing_common.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 2

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processing_common.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...er"]             component = auto_processor_class.from_pretrained(self.tmpdirname, subfolder=attribute, **kwargs)  ...

[View in documentation](test_processing_common.py_docs.md)

### `get_attributes`

Occurrences: 31

Context: ... {}         for attribute in self.processor_class.get_attributes():             component = self.get_component(att...

[View in documentation](test_processing_common.py_docs.md)

### `get_component`

Occurrences: 24

Context: ...pare_processor_dict():         return {}      def get_component(self, attribute, **kwargs):         if attribute ...

[View in documentation](test_processing_common.py_docs.md)

### `get_processor`

Occurrences: 12

Context: ...] = component          return components      def get_processor(self):         components = self.prepare_componen...

[View in documentation](test_processing_common.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...s_for_ci import url_to_local_path  # noqa: E402   global_rng = random.Random()  if is_vision_available():     ...

[View in documentation](test_processing_common.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...h  import numpy as np from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_processing_common.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...from pathlib import Path  import numpy as np from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_processing_common.py_docs.md)

### `ids_is_same`

Occurrences: 2

Context: ...t_ids, clean_up_tokenization_spaces=True)         ids_is_same = processor.tokenizer.encode(assistant_text, add_...

[View in documentation](test_processing_common.py_docs.md)

### `image_input`

Occurrences: 22

Context: ...s(modalities=["image", "video", "audio"])         image_input = self.prepare_image_inputs()         video_input...

[View in documentation](test_processing_common.py_docs.md)

### `image_inputs`

Occurrences: 7

Context: ...his function prepares a list of PIL images"""     image_inputs = [np.random.randint(255, size=(3, 30, 400), dtyp...

[View in documentation](test_processing_common.py_docs.md)

### `image_inputs_nested`

Occurrences: 4

Context: ...at supported by all multimodal processors         image_inputs_nested = [[image] if not isinstance(image, list) else im...

[View in documentation](test_processing_common.py_docs.md)

### `image_processor`

Occurrences: 36

Context: ...ntiated.     # they need to be applied only if an image_processor exists.      def skip_processor_without_typed_kwa...

[View in documentation](test_processing_common.py_docs.md)

### `images_input_name`

Occurrences: 8

Context: ...lass = None     text_input_name = "input_ids"     images_input_name = "pixel_values"     videos_input_name = "pixel_v...

[View in documentation](test_processing_common.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...              images=image_input,                 images_kwargs={"do_rescale": True, "rescale_factor": -1.0},    ...

[View in documentation](test_processing_common.py_docs.md)

### `input`

Occurrences: 8

Context: ...h text.")          # Prepare inputs and filter by input signature. Make sure to use a high batch size, we...

[View in documentation](test_processing_common.py_docs.md)

### `input_args`

Occurrences: 9

Context: ...e = inspect.signature(processor.__call__)         input_args = [param.name for param in call_signature.paramet...

[View in documentation](test_processing_common.py_docs.md)

### `input_data`

Occurrences: 5

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         processor = self.get_p...

[View in documentation](test_processing_common.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...e = "pixel_values_videos"     audio_input_name = "input_features"      @staticmethod     def prepare_processor_dic...

[View in documentation](test_processing_common.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...    processor_class = None     text_input_name = "input_ids"     images_input_name = "pixel_values"     video...

[View in documentation](test_processing_common.py_docs.md)

### `input_name`

Occurrences: 5

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processing_common.py_docs.md)

### `input_str`

Occurrences: 50

Context: ...processor_without_typed_kwargs(processor)         input_str = self.prepare_text_inputs(modalities="image")   ...

[View in documentation](test_processing_common.py_docs.md)

### `inputs_chat_template`

Occurrences: 2

Context: ... },                 ],             ]              inputs_chat_template = processor.apply_chat_template(                 ...

[View in documentation](test_processing_common.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...udio_inputs = self.prepare_audio_inputs()         inputs_dict = {"text": text, "images": image_input, "videos":...

[View in documentation](test_processing_common.py_docs.md)

### `inputs_dict_nested`

Occurrences: 4

Context: ...ted = [[video] for video in video_inputs]         inputs_dict_nested = {"text": text, "images": image_inputs_nested, "...

[View in documentation](test_processing_common.py_docs.md)

### `inputs_dict_no_vision`

Occurrences: 4

Context: ...sted[0] = []         text[0] = plain_text         inputs_dict_no_vision = {"text": text, "images": image_inputs_nested, "...

[View in documentation](test_processing_common.py_docs.md)

### `inputs_nested`

Occurrences: 2

Context: ...ict_no_vision.items() if k in input_args}         inputs_nested = processor(**inputs_dict_no_vision, **processing...

[View in documentation](test_processing_common.py_docs.md)

### `inspect`

Occurrences: 9

Context: ...ons and # limitations under the License.   import inspect import json import os import random import sys im...

[View in documentation](test_processing_common.py_docs.md)

### `is_dir`

Occurrences: 2

Context: ...lse(Path(tmpdirname, "additional_chat_templates").is_dir())             reloaded_processor = self.processo...

[View in documentation](test_processing_common.py_docs.md)

### `is_file`

Occurrences: 4

Context: ...ssertTrue(Path(tmpdirname, "chat_template.jinja").is_file())             self.assertFalse(Path(tmpdirname, ...

[View in documentation](test_processing_common.py_docs.md)

### `is_kwargs_typed_dict`

Occurrences: 3

Context: ...       # Once all are updated, remove it.         is_kwargs_typed_dict = False         call_signature = inspect.signatur...

[View in documentation](test_processing_common.py_docs.md)

### `is_override`

Occurrences: 2

Context: ...sor_first.image_processor         image_processor.is_override = True          with tempfile.TemporaryDirectory(...

[View in documentation](test_processing_common.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_torch_available, is_vision_available   parent_dir = os.path.abspa...

[View in documentation](test_processing_common.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available   parent_dir = os.path.abspath(os.path.join(os.pa...

[View in documentation](test_processing_common.py_docs.md)

### `json`

Occurrences: 7

Context: ...ations under the License.   import inspect import json import os import random import sys import tempfil...

[View in documentation](test_processing_common.py_docs.md)

### `load_audio_from_video`

Occurrences: 1

Context: ...rue,             return_tensors="np",             load_audio_from_video=True,         )         self.assertTrue(self.audi...

[View in documentation](test_processing_common.py_docs.md)

### `max_length`

Occurrences: 47

Context: ...ts["tokenizer"] = self.get_component("tokenizer", max_length=117, padding="max_length")         processor_kwar...

[View in documentation](test_processing_common.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ....assertSetEqual(set(inputs.keys()), set(processor.model_input_names))      def test_processor_text_has_no_visual(self...

[View in documentation](test_processing_common.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...       return_tensors=return_tensors,             num_frames=2,  # by default no more than 2 frames, otherwise...

[View in documentation](test_processing_common.py_docs.md)

### `numpy`

Occurrences: 3

Context: ... import tempfile from pathlib import Path  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_processing_common.py_docs.md)

### `out_dict`

Occurrences: 14

Context: ...nt"][0], {"type": modality, "url": url}]          out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processing_common.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processing_common.py_docs.md)

### `out_dict_with_video`

Occurrences: 22

Context: ...      ]         ]          num_frames = 3         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processing_common.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...    if "tokenizer" in attribute and not component.pad_token:             component.pad_token = "[TEST_PAD]"  ...

[View in documentation](test_processing_common.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...pad_token = "[TEST_PAD]"             if component.pad_token_id is None:                 component.pad_token_id =...

[View in documentation](test_processing_common.py_docs.md)

### `parameterized`

Occurrences: 6

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers.processin...

[View in documentation](test_processing_common.py_docs.md)

### `parent_dir`

Occurrences: 2

Context: ... import is_torch_available, is_vision_available   parent_dir = os.path.abspath(os.path.join(os.path.dirname(__...

[View in documentation](test_processing_common.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... os import random import sys import tempfile from pathlib import Path  import numpy as np from huggingface_...

[View in documentation](test_processing_common.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...input_name = "input_ids"     images_input_name = "pixel_values"     videos_input_name = "pixel_values_videos"   ...

[View in documentation](test_processing_common.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...ut_name = "pixel_values"     videos_input_name = "pixel_values_videos"     audio_input_name = "input_features"      @st...

[View in documentation](test_processing_common.py_docs.md)

### `plain_text`

Occurrences: 2

Context: ...ld be `images = [[], [image2], [image3]]`         plain_text = "lower newer"         image_inputs_nested[0] = ...

[View in documentation](test_processing_common.py_docs.md)

### `prepare_audio_inputs`

Occurrences: 7

Context: ...       return [video_input] * batch_size      def prepare_audio_inputs(self, batch_size: int | None = None):         """...

[View in documentation](test_processing_common.py_docs.md)

### `prepare_components`

Occurrences: 22

Context: ...d_token_id = 0          return component      def prepare_components(self):         components = {}         for attrib...

[View in documentation](test_processing_common.py_docs.md)

### `prepare_image_inputs`

Occurrences: 16

Context: ... = [url_to_local_path(url) for url in urls]   def prepare_image_inputs():     """This function prepares a list of PIL im...

[View in documentation](test_processing_common.py_docs.md)

### `prepare_processor_dict`

Occurrences: 28

Context: ...ame = "input_features"      @staticmethod     def prepare_processor_dict():         return {}      def get_component(self,...

[View in documentation](test_processing_common.py_docs.md)

### `prepare_text_inputs`

Occurrences: 28

Context: ...ocessor_dict())         return processor      def prepare_text_inputs(self, batch_size: int | None = None, modalities: ...

[View in documentation](test_processing_common.py_docs.md)

### `prepare_video_inputs`

Occurrences: 13

Context: ...nputs() * batch_size      @require_vision     def prepare_video_inputs(self, batch_size: int | None = None):         """...

[View in documentation](test_processing_common.py_docs.md)

### `processing_kwargs`

Occurrences: 4

Context: ... inputs_dict.items() if k in input_args}          processing_kwargs = {"return_tensors": "pt", "padding": True}      ...

[View in documentation](test_processing_common.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...meterized import parameterized  from transformers.processing_utils import (     MODALITY_TO_AUTOPROCESSOR_MAPPING,  ...

[View in documentation](test_processing_common.py_docs.md)

### `processor_class`

Occurrences: 94

Context: ...h @require_vision class ProcessorTesterMixin:     processor_class = None     text_input_name = "input_ids"     imag...

[View in documentation](test_processing_common.py_docs.md)

### `processor_components`

Occurrences: 52

Context: ...e not present in {self.processor_class}")         processor_components = self.prepare_components()         processor_com...

[View in documentation](test_processing_common.py_docs.md)

### `processor_first`

Occurrences: 13

Context: ...processor_from_and_save_pretrained(self):         processor_first = self.get_processor()          with tempfile.Tem...

[View in documentation](test_processing_common.py_docs.md)

### `processor_kwargs`

Occurrences: 50

Context: ...r", max_length=117, padding="max_length")         processor_kwargs = self.prepare_processor_dict()          processo...

[View in documentation](test_processing_common.py_docs.md)

### `processor_name`

Occurrences: 4

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processing_common.py_docs.md)

### `processor_second`

Occurrences: 7

Context: ...as_correct_format(saved_files[0])                 processor_second = self.processor_class.from_pretrained(tmpdirname...

[View in documentation](test_processing_common.py_docs.md)

### `random`

Occurrences: 6

Context: ...se.   import inspect import json import os import random import sys import tempfile from pathlib import Pa...

[View in documentation](test_processing_common.py_docs.md)

### `raw_speech`

Occurrences: 17

Context: ...nction prepares a list of numpy audio."""         raw_speech = floats_list((1, 1000))         raw_speech = [np...

[View in documentation](test_processing_common.py_docs.md)

### `reloaded_processor`

Occurrences: 10

Context: ...(tmpdirname, "chat_template.jinja"))              reloaded_processor = self.processor_class.from_pretrained(tmpdirname...

[View in documentation](test_processing_common.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...   video_file_path = hf_hub_download(             repo_id="raushan-testing-hf/videos-test", filename="sampl...

[View in documentation](test_processing_common.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ng-hf/videos-test", filename="sample_demo_1.mp4", repo_type="dataset"         )         messages = [         ...

[View in documentation](test_processing_common.py_docs.md)

### `require_av`

Occurrences: 4

Context: ...ort (     check_json_file_has_correct_format,     require_av,     require_librosa,     require_torch,     requ...

[View in documentation](test_processing_common.py_docs.md)

### `require_librosa`

Occurrences: 3

Context: ...json_file_has_correct_format,     require_av,     require_librosa,     require_torch,     require_vision, ) from tr...

[View in documentation](test_processing_common.py_docs.md)

### `require_torch`

Occurrences: 10

Context: ..._format,     require_av,     require_librosa,     require_torch,     require_vision, ) from transformers.utils im...

[View in documentation](test_processing_common.py_docs.md)

### `require_vision`

Occurrences: 5

Context: ...e_av,     require_librosa,     require_torch,     require_vision, ) from transformers.utils import is_torch_availa...

[View in documentation](test_processing_common.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...elf):         """         We use do_rescale=True, rescale_factor=-1.0 to ensure that image_processor kwargs are pr...

[View in documentation](test_processing_common.py_docs.md)

### `return_assistant_tokens_mask`

Occurrences: 1

Context: ...rue,             return_tensors="pt",             return_assistant_tokens_mask=True,             chat_template=dummy_template,  ...

[View in documentation](test_processing_common.py_docs.md)

### `return_dict`

Occurrences: 14

Context: ...e,                 tokenize=True,                 return_dict=True,                 return_tensors="pt",       ...

[View in documentation](test_processing_common.py_docs.md)

### `return_tensor_to_type`

Occurrences: 2

Context: ...l(len(out_dict[input_name]), batch_size)          return_tensor_to_type = {"pt": torch.Tensor, "np": np.ndarray, None: li...

[View in documentation](test_processing_common.py_docs.md)

### `return_tensors`

Occurrences: 53

Context: ..._args}          inputs = processor(**inputs_dict, return_tensors="pt")          self.assertSetEqual(set(inputs.key...

[View in documentation](test_processing_common.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...irname:             saved_files = processor_first.save_pretrained(tmpdirname)             if len(saved_files) > 0: ...

[View in documentation](test_processing_common.py_docs.md)

### `saved`

Occurrences: 2

Context: ...or_dict().items():             # Chat template is saved as a separate file             if key not in "cha...

[View in documentation](test_processing_common.py_docs.md)

### `saved_files`

Occurrences: 5

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_files = processor_first.save_pretrained(tmpdirname)    ...

[View in documentation](test_processing_common.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 28

Context: ...plied only if an image_processor exists.      def skip_processor_without_typed_kwargs(self, processor):         # TODO this signature c...

[View in documentation](test_processing_common.py_docs.md)

### `special_end`

Occurrences: 8

Context: ...ole'] + '\n' + message['content'][0]['text'] + '<|special_end|>' + '\n'}}"             "{% elif (message['role'...

[View in documentation](test_processing_common.py_docs.md)

### `special_start`

Occurrences: 6

Context: ...age['role'] != 'assistant') %}"             "{{'<|special_start|>' + message['role'] + '\n' + message['content'][...

[View in documentation](test_processing_common.py_docs.md)

### `special_token_to_add`

Occurrences: 7

Context: ...):             modalities = [modalities]          special_token_to_add = ""         if modalities is not None:          ...

[View in documentation](test_processing_common.py_docs.md)

### `tempfile`

Occurrences: 7

Context: ...rt json import os import random import sys import tempfile from pathlib import Path  import numpy as np from...

[View in documentation](test_processing_common.py_docs.md)

### `test_apply_chat_template_assistant_mask`

Occurrences: 1

Context: ...mpt, expected_prompt)      @require_torch     def test_apply_chat_template_assistant_mask(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_common.py_docs.md)

### `test_apply_chat_template_audio`

Occurrences: 1

Context: ... "np"), (1, "pt"), (2, "np"), (2, "pt")])     def test_apply_chat_template_audio(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_common.py_docs.md)

### `test_apply_chat_template_decoded_video`

Occurrences: 1

Context: ...av     @parameterized.expand([(1, "pt")])     def test_apply_chat_template_decoded_video(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_common.py_docs.md)

### `test_apply_chat_template_image`

Occurrences: 1

Context: ...mage processors supports only torchvision     def test_apply_chat_template_image(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_common.py_docs.md)

### `test_apply_chat_template_video`

Occurrences: 1

Context: ...video processor supports only torchvision     def test_apply_chat_template_video(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_common.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...A["images"]         )      @require_torch     def test_apply_chat_template_video_frame_sampling(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_common.py_docs.md)

### `test_args_overlap_kwargs`

Occurrences: 1

Context: ...      return_tensors="pt",             )      def test_args_overlap_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_chat_template_audio_from_video`

Occurrences: 1

Context: ...  )      @require_librosa     @require_av     def test_chat_template_audio_from_video(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_common.py_docs.md)

### `test_chat_template_jinja_kwargs`

Occurrences: 1

Context: ...ame]), 1)  # 1 video in the conversation      def test_chat_template_jinja_kwargs(self):         """Tests that users can pass any k...

[View in documentation](test_processing_common.py_docs.md)

### `test_chat_template_save_loading`

Occurrences: 1

Context: ...eech, padding=True, return_tensors="pt")      def test_chat_template_save_loading(self):         processor = self.processor_class.f...

[View in documentation](test_processing_common.py_docs.md)

### `test_doubly_passed_kwargs`

Occurrences: 1

Context: ...self.text_input_name][1]) < 76         )      def test_doubly_passed_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_doubly_passed_kwargs_audio`

Occurrences: 1

Context: ...input_name][0]), 300)      @require_torch     def test_doubly_passed_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_common.py_docs.md)

### `test_doubly_passed_kwargs_video`

Occurrences: 1

Context: ...elf.text_input_name][1]) < 176         )      def test_doubly_passed_kwargs_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...image_inputs   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_processing_common.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 117)      def test_image_processor_defaults_preserved_by_image_kwargs(self):         """         We use do_rescale=True...

[View in documentation](test_processing_common.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 112)      def test_kwargs_overrides_default_image_processor_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ...self.images_input_name][0][0].mean(), 0)      def test_kwargs_overrides_default_tokenizer_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs_audio`

Occurrences: 1

Context: ...input_name][0]), 300)      @require_torch     def test_kwargs_overrides_default_tokenizer_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_common.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs_video`

Occurrences: 1

Context: ...ts[self.videos_input_name][0].mean(), 0)      def test_kwargs_overrides_default_tokenizer_kwargs_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_kwargs_overrides_default_video_processor_kwargs`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 162)      def test_kwargs_overrides_default_video_processor_kwargs(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...ribute_first), repr(attribute_reloaded))      def test_model_input_names(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_common.py_docs.md)

### `test_overlapping_text_audio_kwargs_handling`

Occurrences: 1

Context: ...{"padding": "do_not_pad"},             )      def test_overlapping_text_audio_kwargs_handling(self):         """         Checks that `padding`,...

[View in documentation](test_processing_common.py_docs.md)

### `test_overlapping_text_image_kwargs_handling`

Occurrences: 1

Context: ...args for other tests to avoid duplication     def test_overlapping_text_image_kwargs_handling(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_processor_from_and_save_pretrained`

Occurrences: 1

Context: ...al(getattr(processor, key, None), value)      def test_processor_from_and_save_pretrained(self):         processor_first = self.get_process...

[View in documentation](test_processing_common.py_docs.md)

### `test_processor_from_and_save_pretrained_as_nested_dict`

Occurrences: 1

Context: ...ttribute_first), repr(attribute_second))      def test_processor_from_and_save_pretrained_as_nested_dict(self):         processor_first = self.get_process...

[View in documentation](test_processing_common.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ...ys()), set(processor.model_input_names))      def test_processor_text_has_no_visual(self):         """         Tests that multimodal ...

[View in documentation](test_processing_common.py_docs.md)

### `test_processor_to_json_string`

Occurrences: 1

Context: ...h         return raw_speech * batch_size      def test_processor_to_json_string(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_common.py_docs.md)

### `test_structured_kwargs_audio_nested`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_audio_nested(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_common.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...ssor_second.image_processor.is_override)      def test_structured_kwargs_nested(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...uts[self.text_input_name].shape[-1], 76)      def test_structured_kwargs_nested_from_dict(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_structured_kwargs_nested_from_dict_video`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 176)      def test_structured_kwargs_nested_from_dict_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_structured_kwargs_nested_video`

Occurrences: 1

Context: ...      return_tensors="pt",             )      def test_structured_kwargs_nested_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ...ssor_class} doesn't have typed kwargs.")      def test_tokenizer_defaults_preserved_by_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs_audio`

Occurrences: 1

Context: ...+ audio kwargs testing     @require_torch     def test_tokenizer_defaults_preserved_by_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_common.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs_video`

Occurrences: 1

Context: ...en(inputs[self.text_input_name][0]), 76)      def test_tokenizer_defaults_preserved_by_kwargs_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...self.images_input_name][0][0].mean(), 0)      def test_unstructured_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_unstructured_kwargs_audio`

Occurrences: 1

Context: ...input_name][0]), 300)      @require_torch     def test_unstructured_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_common.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...uts[self.text_input_name].shape[-1], 76)      def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_unstructured_kwargs_batched_video`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 176)      def test_unstructured_kwargs_batched_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_unstructured_kwargs_video`

Occurrences: 1

Context: ...ts[self.videos_input_name][0].mean(), 0)      def test_unstructured_kwargs_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_common.py_docs.md)

### `test_video_processor_defaults_preserved_by_video_kwargs`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 167)      def test_video_processor_defaults_preserved_by_video_kwargs(self):         """         We use do_rescale=True...

[View in documentation](test_processing_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ROCESSOR_MAPPING,     Unpack, ) from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_processing_common.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...e_inputs]     return image_inputs   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_processing_common.py_docs.md)

### `text_input_name`

Occurrences: 25

Context: ...cessorTesterMixin:     processor_class = None     text_input_name = "input_ids"     images_input_name = "pixel_valu...

[View in documentation](test_processing_common.py_docs.md)

### `text_is_same`

Occurrences: 2

Context: ... # if we can't get identical text outputs         text_is_same = assistant_text == processor.decode(assistant_id...

[View in documentation](test_processing_common.py_docs.md)

### `text_kwargs`

Occurrences: 7

Context: ...ale": True, "rescale_factor": -1.0},             "text_kwargs": {"padding": "max_length", "max_length": 76},   ...

[View in documentation](test_processing_common.py_docs.md)

### `tiny_video`

Occurrences: 1

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4"                             ),              ...

[View in documentation](test_processing_common.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...                self.assertEqual(processor_second.to_dict(), processor_first.to_dict())                  fo...

[View in documentation](test_processing_common.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...et_processor()         obj = json.loads(processor.to_json_string())         for key, value in self.prepare_process...

[View in documentation](test_processing_common.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(             formatted_prom...

[View in documentation](test_processing_common.py_docs.md)

### `torch`

Occurrences: 2

Context: ...import Image  if is_torch_available():     import torch  MODALITY_INPUT_DATA = {     "images": [         ...

[View in documentation](test_processing_common.py_docs.md)

### `transformers.processing_utils`

Occurrences: 1

Context: ...oad from parameterized import parameterized  from transformers.processing_utils import (     MODALITY_TO_AUTOPROCESSOR_MAPPING,  ...

[View in documentation](test_processing_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...LITY_TO_AUTOPROCESSOR_MAPPING,     Unpack, ) from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_processing_common.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sa,     require_torch,     require_vision, ) from transformers.utils import is_torch_available, is_vision_available   ...

[View in documentation](test_processing_common.py_docs.md)

### `url_to_local_path`

Occurrences: 5

Context: ...r, "utils")) from fetch_hub_objects_for_ci import url_to_local_path  # noqa: E402   global_rng = random.Random()  if ...

[View in documentation](test_processing_common.py_docs.md)

### `video_file_path`

Occurrences: 2

Context: ... not present in {self.processor_class}")          video_file_path = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_processing_common.py_docs.md)

### `video_input`

Occurrences: 23

Context: ...ction prepares a list of numpy videos."""         video_input = [np.random.randint(255, size=(3, 30, 400), dtyp...

[View in documentation](test_processing_common.py_docs.md)

### `video_inputs`

Occurrences: 5

Context: ...image_input = self.prepare_image_inputs()         video_inputs = self.prepare_video_inputs()         audio_input...

[View in documentation](test_processing_common.py_docs.md)

### `video_inputs_nested`

Occurrences: 4

Context: ...st) else image for image in image_inputs]         video_inputs_nested = [[video] for video in video_inputs]         inp...

[View in documentation](test_processing_common.py_docs.md)

### `video_processor`

Occurrences: 24

Context: ...ults_preserved_by_kwargs_video(self):         if "video_processor" not in self.processor_class.get_attributes():   ...

[View in documentation](test_processing_common.py_docs.md)

### `videos_input_name`

Occurrences: 26

Context: ...t_ids"     images_input_name = "pixel_values"     videos_input_name = "pixel_values_videos"     audio_input_name = "i...

[View in documentation](test_processing_common.py_docs.md)

### `videos_kwargs`

Occurrences: 3

Context: ...          do_sample_frames=False,                 videos_kwargs={"do_rescale": True, "rescale_factor": -1.0},    ...

[View in documentation](test_processing_common.py_docs.md)

### `where`

Occurrences: 3

Context: ...        # tokenizer repr contains model-path from where we loaded                     if "tokenizer" not ...

[View in documentation](test_processing_common.py_docs.md)

