# Keywords: test_processor_auto.py

**File**: `tests/models/auto/test_processor_auto.py`
**Keywords extracted**: 132

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...    PROCESSOR_MAPPING,     TOKENIZER_MAPPING,     AutoConfig,     AutoFeatureExtractor,     AutoProcessor,    ...

[View in documentation](test_processor_auto.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 6

Context: ...PPING,     TOKENIZER_MAPPING,     AutoConfig,     AutoFeatureExtractor,     AutoProcessor,     AutoTokenizer,     BaseVi...

[View in documentation](test_processor_auto.py_docs.md)

### `AutoFeatureExtractorTest`

Occurrences: 1

Context: ...OR_CONFIG_DIR = get_tests_dir("fixtures")   class AutoFeatureExtractorTest(unittest.TestCase):     vocab_tokens = ["[UNK]", ...

[View in documentation](test_processor_auto.py_docs.md)

### `AutoProcessor`

Occurrences: 33

Context: ...NG,     AutoConfig,     AutoFeatureExtractor,     AutoProcessor,     AutoTokenizer,     BaseVideoProcessor,     B...

[View in documentation](test_processor_auto.py_docs.md)

### `AutoTokenizer`

Occurrences: 8

Context: ...     AutoFeatureExtractor,     AutoProcessor,     AutoTokenizer,     BaseVideoProcessor,     BertTokenizer,     F...

[View in documentation](test_processor_auto.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 2

Context: ...ractor,     AutoProcessor,     AutoTokenizer,     BaseVideoProcessor,     BertTokenizer,     FeatureExtractionMixin,  ...

[View in documentation](test_processor_auto.py_docs.md)

### `BertTokenizer`

Occurrences: 4

Context: ...r,     AutoTokenizer,     BaseVideoProcessor,     BertTokenizer,     FeatureExtractionMixin,     ImageProcessingM...

[View in documentation](test_processor_auto.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ...  self.assertEqual(processor.__class__.__name__, "BertTokenizerFast")      def test_auto_processor_creates_image_proc...

[View in documentation](test_processor_auto.py_docs.md)

### `ConvNextImageProcessor`

Occurrences: 1

Context: ...  self.assertEqual(processor.__class__.__name__, "ConvNextImageProcessor")      def test_auto_processor_save_load(self):  ...

[View in documentation](test_processor_auto.py_docs.md)

### `CustomConfig`

Occurrences: 49

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module.custom_feature_extr...

[View in documentation](test_processor_auto.py_docs.md)

### `CustomFeatureExtractor`

Occurrences: 6

Context: ...from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402 from test_module.custom_processing i...

[View in documentation](test_processor_auto.py_docs.md)

### `CustomProcessor`

Occurrences: 10

Context: ...qa E402 from test_module.custom_processing import CustomProcessor  # noqa E402 from test_module.custom_tokenization...

[View in documentation](test_processor_auto.py_docs.md)

### `CustomTokenizer`

Occurrences: 6

Context: ... E402 from test_module.custom_tokenization import CustomTokenizer  # noqa E402   SAMPLE_PROCESSOR_CONFIG = get_test...

[View in documentation](test_processor_auto.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 2

Context: ...r,     BaseVideoProcessor,     BertTokenizer,     FeatureExtractionMixin,     ImageProcessingMixin,     LlamaTokenizer,   ...

[View in documentation](test_processor_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_processor_auto.py_docs.md)

### `ImageProcessingMixin`

Occurrences: 2

Context: ...   BertTokenizer,     FeatureExtractionMixin,     ImageProcessingMixin,     LlamaTokenizer,     LlavaOnevisionVideoProce...

[View in documentation](test_processor_auto.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...ureExtractionMixin,     ImageProcessingMixin,     LlamaTokenizer,     LlavaOnevisionVideoProcessor,     LlavaProce...

[View in documentation](test_processor_auto.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 5

Context: ...    ImageProcessingMixin,     LlamaTokenizer,     LlavaOnevisionVideoProcessor,     LlavaProcessor,     ProcessorMixin,     Sigl...

[View in documentation](test_processor_auto.py_docs.md)

### `LlavaProcessor`

Occurrences: 4

Context: ...aTokenizer,     LlavaOnevisionVideoProcessor,     LlavaProcessor,     ProcessorMixin,     SiglipImageProcessor,   ...

[View in documentation](test_processor_auto.py_docs.md)

### `NewFeatureExtractor`

Occurrences: 7

Context: ...ssertEqual(feature_extractor.__class__.__name__, "NewFeatureExtractor")          tokenizer = processor.tokenizer       ...

[View in documentation](test_processor_auto.py_docs.md)

### `NewProcessor`

Occurrences: 12

Context: ...  self.assertEqual(processor.__class__.__name__, "NewProcessor")          feature_extractor = processor.feature_...

[View in documentation](test_processor_auto.py_docs.md)

### `NewTokenizer`

Occurrences: 8

Context: ...lf.assertEqual(new_tokenizer.__class__.__name__, "NewTokenizer")         else:             self.assertEqual(toke...

[View in documentation](test_processor_auto.py_docs.md)

### `NewTokenizerFast`

Occurrences: 1

Context: ...  self.assertEqual(tokenizer.__class__.__name__, "NewTokenizerFast")              # Test we can also load the slow v...

[View in documentation](test_processor_auto.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path from shutil import copyfile  from huggingface_hub...

[View in documentation](test_processor_auto.py_docs.md)

### `ProcessorMixin`

Occurrences: 4

Context: ...aOnevisionVideoProcessor,     LlavaProcessor,     ProcessorMixin,     SiglipImageProcessor,     Wav2Vec2Config,   ...

[View in documentation](test_processor_auto.py_docs.md)

### `ProcessorPushToHubTester`

Occurrences: 1

Context: ...ssor.__class__.__name__)   @is_staging_test class ProcessorPushToHubTester(unittest.TestCase):     vocab_tokens = ["[UNK]", ...

[View in documentation](test_processor_auto.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 6

Context: ...ssor,     LlavaProcessor,     ProcessorMixin,     SiglipImageProcessor,     Wav2Vec2Config,     Wav2Vec2FeatureExtractor...

[View in documentation](test_processor_auto.py_docs.md)

### `TOKEN`

Occurrences: 2

Context: ...sor_config from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test...

[View in documentation](test_processor_auto.py_docs.md)

### `TOKENIZER_CONFIG_FILE`

Occurrences: 3

Context: ..._test from transformers.tokenization_utils import TOKENIZER_CONFIG_FILE from transformers.utils import (     FEATURE_EXTR...

[View in documentation](test_processor_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 16

Context: ..._directory_from_repo(self):         with tempfile.TemporaryDirectory() as tmpdirname:             model_config = Wav2V...

[View in documentation](test_processor_auto.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 6

Context: ...fig from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test from transformers...

[View in documentation](test_processor_auto.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...tures")   class AutoFeatureExtractorTest(unittest.TestCase):     vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", ...

[View in documentation](test_processor_auto.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...to load the model.         with self.assertRaises(ValueError):             processor = AutoProcessor.from_pret...

[View in documentation](test_processor_auto.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...pecial_attribute_present = False              def __init__(self, feature_extractor, tokenizer):             ...

[View in documentation](test_processor_auto.py_docs.md)

### `auto_map`

Occurrences: 4

Context: ...dir)                  # This has added the proper auto_map field to the feature extractor config            ...

[View in documentation](test_processor_auto.py_docs.md)

### `chat_template`

Occurrences: 14

Context: ...ge_processor = SiglipImageProcessor()             chat_template = "default dummy template for testing purposes on...

[View in documentation](test_processor_auto.py_docs.md)

### `config_dict`

Occurrences: 8

Context: ... to perform this test's objective                 config_dict = {"processor_class": "Wav2Vec2Processor"}       ...

[View in documentation](test_processor_auto.py_docs.md)

### `copyfile`

Occurrences: 5

Context: ...ttest from pathlib import Path from shutil import copyfile  from huggingface_hub import snapshot_download, u...

[View in documentation](test_processor_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_processor_auto.py_docs.md)

### `custom_feature_extraction`

Occurrences: 3

Context: ...import CustomConfig  # noqa E402 from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402 from t...

[View in documentation](test_processor_auto.py_docs.md)

### `custom_processing`

Occurrences: 4

Context: ...tomFeatureExtractor  # noqa E402 from test_module.custom_processing import CustomProcessor  # noqa E402 from test_mod...

[View in documentation](test_processor_auto.py_docs.md)

### `custom_tokenization`

Occurrences: 3

Context: ...ort CustomProcessor  # noqa E402 from test_module.custom_tokenization import CustomTokenizer  # noqa E402   SAMPLE_PROC...

[View in documentation](test_processor_auto.py_docs.md)

### `dummy_feature_extractor_config`

Occurrences: 1

Context: ...SAMPLE_PROCESSOR_CONFIG = get_tests_dir("fixtures/dummy_feature_extractor_config.json") SAMPLE_VOCAB_LLAMA = get_tests_dir("fixtur...

[View in documentation](test_processor_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...blou"]      def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_processor_...

[View in documentation](test_processor_auto.py_docs.md)

### `feature_extraction_auto`

Occurrences: 1

Context: ...av2Vec2Processor, ) from transformers.models.auto.feature_extraction_auto import get_feature_extractor_config from transfor...

[View in documentation](test_processor_auto.py_docs.md)

### `feature_extractor`

Occurrences: 26

Context: ...e.TemporaryDirectory() as tmpdirname:             feature_extractor = Wav2Vec2FeatureExtractor()             tokenize...

[View in documentation](test_processor_auto.py_docs.md)

### `fixtures`

Occurrences: 6

Context: ...a E402   SAMPLE_PROCESSOR_CONFIG = get_tests_dir("fixtures/dummy_feature_extractor_config.json") SAMPLE_VOCA...

[View in documentation](test_processor_auto.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...          upload_folder(repo_id=tmp_repo.repo_id, folder_path=tmp_dir, token=self._token)                  new_...

[View in documentation](test_processor_auto.py_docs.md)

### `from_pretrained`

Occurrences: 36

Context: ...shortcut(self):         processor = AutoProcessor.from_pretrained("facebook/wav2vec2-base-960h")         self.asser...

[View in documentation](test_processor_auto.py_docs.md)

### `get_feature_extractor_config`

Occurrences: 2

Context: ...ormers.models.auto.feature_extraction_auto import get_feature_extractor_config from transformers.models.auto.image_processing_au...

[View in documentation](test_processor_auto.py_docs.md)

### `get_feature_extractor_dict`

Occurrences: 1

Context: ...        config_dict_2, _ = FeatureExtractionMixin.get_feature_extractor_dict(tmpdirname)             feature_extractor_2 = Wav...

[View in documentation](test_processor_auto.py_docs.md)

### `get_image_processor_config`

Occurrences: 2

Context: ...sformers.models.auto.image_processing_auto import get_image_processor_config from transformers.models.auto.video_processing_au...

[View in documentation](test_processor_auto.py_docs.md)

### `get_image_processor_dict`

Occurrences: 1

Context: ...          config_dict_2, _ = ImageProcessingMixin.get_image_processor_dict(tmpdirname)             image_processor_2 = Sigli...

[View in documentation](test_processor_auto.py_docs.md)

### `get_tests_dir`

Occurrences: 6

Context: ...ers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test from transformers.tokenization_u...

[View in documentation](test_processor_auto.py_docs.md)

### `get_video_processor_config`

Occurrences: 2

Context: ...sformers.models.auto.video_processing_auto import get_video_processor_config from transformers.testing_utils import TOKEN, Tem...

[View in documentation](test_processor_auto.py_docs.md)

### `get_video_processor_dict`

Occurrences: 1

Context: ...            config_dict_2, _ = BaseVideoProcessor.get_video_processor_dict(tmpdirname)             video_processor_2 = Llava...

[View in documentation](test_processor_auto.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...     self.assertDictEqual(new_processor.tokenizer.get_vocab(), processor.tokenizer.get_vocab())      def test...

[View in documentation](test_processor_auto.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...lib import Path from shutil import copyfile  from huggingface_hub import snapshot_download, upload_folder  import t...

[View in documentation](test_processor_auto.py_docs.md)

### `image_processing_auto`

Occurrences: 1

Context: ...re_extractor_config from transformers.models.auto.image_processing_auto import get_image_processor_config from transforme...

[View in documentation](test_processor_auto.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...AMPLE_VOCAB_LLAMA, keep_accents=True)             image_processor = SiglipImageProcessor()             chat_templat...

[View in documentation](test_processor_auto.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...ls import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test from transformers.tokenization_utils import TOKEN...

[View in documentation](test_processor_auto.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...  FEATURE_EXTRACTOR_NAME,     PROCESSOR_NAME,     is_tokenizers_available, )   sys.path.append(str(Path(__file__).parent.pa...

[View in documentation](test_processor_auto.py_docs.md)

### `json`

Occurrences: 15

Context: ...ions and # limitations under the License.  import json import os import sys import tempfile import unitt...

[View in documentation](test_processor_auto.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...   tokenizer = LlamaTokenizer(SAMPLE_VOCAB_LLAMA, keep_accents=True)             image_processor = SiglipImagePr...

[View in documentation](test_processor_auto.py_docs.md)

### `model_config`

Occurrences: 4

Context: ...e.TemporaryDirectory() as tmpdirname:             model_config = Wav2Vec2Config()             processor = AutoPr...

[View in documentation](test_processor_auto.py_docs.md)

### `new_processor`

Occurrences: 13

Context: ...est we can also load the slow version             new_processor = AutoProcessor.from_pretrained(                 ...

[View in documentation](test_processor_auto.py_docs.md)

### `new_tokenizer`

Occurrences: 3

Context: ...de=True, use_fast=False             )             new_tokenizer = new_processor.tokenizer             self.assert...

[View in documentation](test_processor_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s import sys import tempfile import unittest from pathlib import Path from shutil import copyfile  from hug...

[View in documentation](test_processor_auto.py_docs.md)

### `processor_class`

Occurrences: 6

Context: ... test's objective                 config_dict = {"processor_class": "Wav2Vec2Processor"}                 with open(...

[View in documentation](test_processor_auto.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...       even if they were saved as nested dict in `processor_config.json`         """         # Test feature extracto...

[View in documentation](test_processor_auto.py_docs.md)

### `processor_subfolder`

Occurrences: 2

Context: ...         processor.save_pretrained(f"{tmpdirname}/processor_subfolder")              processor = Wav2Vec2Processor.from...

[View in documentation](test_processor_auto.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...ave_pretrained(tmp_dir, repo_id=tmp_repo.repo_id, push_to_hub=True, token=self._token)              new_process...

[View in documentation](test_processor_auto.py_docs.md)

### `register_for_auto_class`

Occurrences: 3

Context: ...) as tmp_repo:             CustomFeatureExtractor.register_for_auto_class()             CustomTokenizer.register_for_auto_c...

[View in documentation](test_processor_auto.py_docs.md)

### `reloaded_processor`

Occurrences: 8

Context: ...en=self._token, push_to_hub=True)                 reloaded_processor = LlavaProcessor.from_pretrained(tmp_repo.repo_id...

[View in documentation](test_processor_auto.py_docs.md)

### `repo_id`

Occurrences: 16

Context: ...               processor.save_pretrained(tmp_dir, repo_id=tmp_repo.repo_id, push_to_hub=True, token=self._t...

[View in documentation](test_processor_auto.py_docs.md)

### `save_pretrained`

Occurrences: 17

Context: ...    # save in new folder             model_config.save_pretrained(tmpdirname)             processor.save_pretrained...

[View in documentation](test_processor_auto.py_docs.md)

### `second_processor`

Occurrences: 2

Context: ...   processor.save_pretrained(tmp_dir)             second_processor = AutoProcessor.from_pretrained(tmp_dir)         ...

[View in documentation](test_processor_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...SEP]", "[PAD]", "[MASK]", "bla", "blou"]      def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_processor_auto.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...[MASK]", "bla", "blou"]      @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_processor_auto.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ile import unittest from pathlib import Path from shutil import copyfile  from huggingface_hub import snap...

[View in documentation](test_processor_auto.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 4

Context: ...             AutoTokenizer.register(CustomConfig, slow_tokenizer_class=CustomTokenizer)             AutoProcessor.regist...

[View in documentation](test_processor_auto.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...util import copyfile  from huggingface_hub import snapshot_download, upload_folder  import transformers from transfor...

[View in documentation](test_processor_auto.py_docs.md)

### `special_attribute_present`

Occurrences: 16

Context: ...=True         )         self.assertTrue(processor.special_attribute_present)         self.assertEqual(processor.__class__.__n...

[View in documentation](test_processor_auto.py_docs.md)

### `tempfile`

Occurrences: 17

Context: ...License.  import json import os import sys import tempfile import unittest from pathlib import Path from shu...

[View in documentation](test_processor_auto.py_docs.md)

### `test_auto_processor_creates_image_processor`

Occurrences: 1

Context: ...__class__.__name__, "BertTokenizerFast")      def test_auto_processor_creates_image_processor(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processor_auto.py_docs.md)

### `test_auto_processor_creates_tokenizer`

Occurrences: 1

Context: ...ION_MAPPING._extra_content[CustomConfig]      def test_auto_processor_creates_tokenizer(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processor_auto.py_docs.md)

### `test_auto_processor_save_load`

Occurrences: 1

Context: ...ss__.__name__, "ConvNextImageProcessor")      def test_auto_processor_save_load(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processor_auto.py_docs.md)

### `test_dynamic_processor_updated`

Occurrences: 9

Context: ...utoProcessor.from_pretrained("hf-internal-testing/test_dynamic_processor_updated")         # If remote code is disabled, we can't ...

[View in documentation](test_processor_auto.py_docs.md)

### `test_dynamic_processor_with_specific_dynamic_subcomponents`

Occurrences: 1

Context: ...ION_MAPPING._extra_content[CustomConfig]      def test_dynamic_processor_with_specific_dynamic_subcomponents(self):         class NewFeatureExtractor(Wav2Vec2...

[View in documentation](test_processor_auto.py_docs.md)

### `test_from_pretrained_dynamic_processor`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_from_pretrained_dynamic_processor(self):         # If remote code is not set, we wi...

[View in documentation](test_processor_auto.py_docs.md)

### `test_from_pretrained_dynamic_processor_conflict`

Occurrences: 1

Context: ...ION_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_processor_conflict(self):         class NewFeatureExtractor(Wav2Vec2...

[View in documentation](test_processor_auto.py_docs.md)

### `test_from_pretrained_dynamic_processor_with_extra_attributes`

Occurrences: 1

Context: ...ION_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_processor_with_extra_attributes(self):         class NewFeatureExtractor(Wav2Vec2...

[View in documentation](test_processor_auto.py_docs.md)

### `test_module`

Occurrences: 4

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_processor_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_processor_auto.py_docs.md)

### `test_module.custom_feature_extraction`

Occurrences: 1

Context: ...nfiguration import CustomConfig  # noqa E402 from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402 from t...

[View in documentation](test_processor_auto.py_docs.md)

### `test_module.custom_processing`

Occurrences: 1

Context: ...n import CustomFeatureExtractor  # noqa E402 from test_module.custom_processing import CustomProcessor  # noqa E402 from test_mod...

[View in documentation](test_processor_auto.py_docs.md)

### `test_module.custom_tokenization`

Occurrences: 1

Context: ...ocessing import CustomProcessor  # noqa E402 from test_module.custom_tokenization import CustomTokenizer  # noqa E402   SAMPLE_PROC...

[View in documentation](test_processor_auto.py_docs.md)

### `test_new_processor_registration`

Occurrences: 1

Context: ...izer.__class__.__name__, "NewTokenizer")      def test_new_processor_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_local_directory_from_extractor_config`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_processor_from_local_directory_from_extractor_config(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_local_directory_from_model_config`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_processor_from_local_directory_from_model_config(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_local_directory_from_repo`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_processor_from_local_directory_from_repo(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_local_subfolder_from_repo`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_processor_from_local_subfolder_from_repo(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_model_shortcut`

Occurrences: 1

Context: ...ic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_processor_from_model_shortcut(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_processor_class`

Occurrences: 1

Context: ...ssertEqual(config_dict_1, config_dict_2)      def test_processor_from_processor_class(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_processor_from_tokenizer_processor_class`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_processor_from_tokenizer_processor_class(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_push_to_hub_dynamic_processor`

Occurrences: 1

Context: ...ocab(), processor.tokenizer.get_vocab())      def test_push_to_hub_dynamic_processor(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_processor_auto.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...ocab(), processor.tokenizer.get_vocab())      def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_processor_auto.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_processor_auto.py_docs.md)

### `test_push_to_hub_with_chat_templates`

Occurrences: 1

Context: ...r.__class__.__name__, "CustomProcessor")      def test_push_to_hub_with_chat_templates(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processor_auto.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...on") SAMPLE_VOCAB_LLAMA = get_tests_dir("fixtures/test_sentencepiece.model") SAMPLE_VOCAB = get_tests_dir("fixtures/vo...

[View in documentation](test_processor_auto.py_docs.md)

### `test_subcomponent_get_config_dict_saved_as_nested_config`

Occurrences: 1

Context: ...IsInstance(processor, Wav2Vec2Processor)      def test_subcomponent_get_config_dict_saved_as_nested_config(self):         """         Tests that we can get ...

[View in documentation](test_processor_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...port get_video_processor_config from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is...

[View in documentation](test_processor_auto.py_docs.md)

### `tmp_dir`

Occurrences: 24

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 vocab_file = os.path.join(tmp_di...

[View in documentation](test_processor_auto.py_docs.md)

### `tmp_repo`

Occurrences: 16

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             processor = Wav2Vec2Processor.from_p...

[View in documentation](test_processor_auto.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... get_tests_dir, is_staging_test from transformers.tokenization_utils import TOKENIZER_CONFIG_FILE from transformers.ut...

[View in documentation](test_processor_auto.py_docs.md)

### `tokenizer_config`

Occurrences: 3

Context: ...                 with open(os.path.join(tmp_dir, "tokenizer_config.json")) as f:                     tokenizer_confi...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...b import snapshot_download, upload_folder  import transformers from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers.models.auto.feature_extraction_auto`

Occurrences: 1

Context: ...c2FeatureExtractor,     Wav2Vec2Processor, ) from transformers.models.auto.feature_extraction_auto import get_feature_extractor_config from transfor...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers.models.auto.image_processing_auto`

Occurrences: 1

Context: ...ion_auto import get_feature_extractor_config from transformers.models.auto.image_processing_auto import get_image_processor_config from transforme...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers.models.auto.video_processing_auto`

Occurrences: 1

Context: ...ssing_auto import get_image_processor_config from transformers.models.auto.video_processing_auto import get_video_processor_config from transforme...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ssing_auto import get_video_processor_config from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...oraryHubRepo, get_tests_dir, is_staging_test from transformers.tokenization_utils import TOKENIZER_CONFIG_FILE from transformers.ut...

[View in documentation](test_processor_auto.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...enization_utils import TOKENIZER_CONFIG_FILE from transformers.utils import (     FEATURE_EXTRACTOR_NAME,     PROCESSO...

[View in documentation](test_processor_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 6

Context: ...internal-testing/test_dynamic_processor_updated", trust_remote_code=False             )          processor = AutoProc...

[View in documentation](test_processor_auto.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... json import os import sys import tempfile import unittest from pathlib import Path from shutil import copyf...

[View in documentation](test_processor_auto.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...e  from huggingface_hub import snapshot_download, upload_folder  import transformers from transformers import (  ...

[View in documentation](test_processor_auto.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...namic_processor_updated", trust_remote_code=True, use_fast=False             )             new_tokenizer = n...

[View in documentation](test_processor_auto.py_docs.md)

### `valid_org`

Occurrences: 1

Context: ...d(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             pro...

[View in documentation](test_processor_auto.py_docs.md)

### `video_processing_auto`

Occurrences: 1

Context: ...ge_processor_config from transformers.models.auto.video_processing_auto import get_video_processor_config from transforme...

[View in documentation](test_processor_auto.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ....TemporaryDirectory() as tmp_dir:                 vocab_file = os.path.join(tmp_dir, "vocab.txt")             ...

[View in documentation](test_processor_auto.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ... AutoFeatureExtractorTest(unittest.TestCase):     vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", ...

[View in documentation](test_processor_auto.py_docs.md)

### `vocab_writer`

Occurrences: 4

Context: ...  with open(vocab_file, "w", encoding="utf-8") as vocab_writer:                     vocab_writer.write("".join([...

[View in documentation](test_processor_auto.py_docs.md)

