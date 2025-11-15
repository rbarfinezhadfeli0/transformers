# Keywords: test_tokenization_auto.py

**File**: `tests/models/auto/test_tokenization_auto.py`
**Keywords extracted**: 129

---

## Keyword Index

### `AutoConfig`

Occurrences: 6

Context: ...ls.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transformers.models.auto.tokenization_auto i...

[View in documentation](test_tokenization_auto.py_docs.md)

### `AutoTokenizer`

Occurrences: 59

Context: ...mport transformers from transformers import (     AutoTokenizer,     BertConfig,     BertTokenizer,     BertToken...

[View in documentation](test_tokenization_auto.py_docs.md)

### `AutoTokenizerTest`

Occurrences: 1

Context: ...enization_fast import CustomTokenizerFast   class AutoTokenizerTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `BertConfig`

Occurrences: 3

Context: ...from transformers import (     AutoTokenizer,     BertConfig,     BertTokenizer,     BertTokenizerFast,     CT...

[View in documentation](test_tokenization_auto.py_docs.md)

### `BertTokenizer`

Occurrences: 14

Context: ...s import (     AutoTokenizer,     BertConfig,     BertTokenizer,     BertTokenizerFast,     CTRLTokenizer,     GP...

[View in documentation](test_tokenization_auto.py_docs.md)

### `BertTokenizerFast`

Occurrences: 13

Context: ...Tokenizer,     BertConfig,     BertTokenizer,     BertTokenizerFast,     CTRLTokenizer,     GPT2Tokenizer,     GPT2To...

[View in documentation](test_tokenization_auto.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 7

Context: ...ransformers.models.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transformers.models.auto.tokeniz...

[View in documentation](test_tokenization_auto.py_docs.md)

### `CustomConfig`

Occurrences: 20

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module.custom_tokenization...

[View in documentation](test_tokenization_auto.py_docs.md)

### `CustomTokenizer`

Occurrences: 10

Context: ... E402 from test_module.custom_tokenization import CustomTokenizer  # noqa E402   if is_tokenizers_available():     ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `CustomTokenizerFast`

Occurrences: 7

Context: ... from test_module.custom_tokenization_fast import CustomTokenizerFast   class AutoTokenizerTest(unittest.TestCase):    ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `EnvironmentError`

Occurrences: 3

Context: ...     with self.assertRaisesRegex(                 EnvironmentError,                 "julien-c/herlolip-not-exists is...

[View in documentation](test_tokenization_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_auto.py_docs.md)

### `NewTokenizer`

Occurrences: 13

Context: ...  self.assertEqual(tokenizer.__class__.__name__, "NewTokenizer")             # Test tokenizer can be reloaded.  ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `NewTokenizerFast`

Occurrences: 8

Context: ...  self.assertEqual(tokenizer.__class__.__name__, "NewTokenizerFast")             self.assertEqual(reloaded_tokenizer...

[View in documentation](test_tokenization_auto.py_docs.md)

### `NopConfig`

Occurrences: 2

Context: ... from transformers import PreTrainedConfig  class NopConfig(PreTrainedConfig):     model_type = "test_unregis...

[View in documentation](test_tokenization_auto.py_docs.md)

### `NopTokenizer`

Occurrences: 2

Context: ...p_tokenizer_code = """ import transformers  class NopTokenizer(transformers.PreTrainedTokenizer):     def get_vo...

[View in documentation](test_tokenization_auto.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path  import pytest  import transformers from transfor...

[View in documentation](test_tokenization_auto.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...   nop_config_code = """ from transformers import PreTrainedConfig  class NopConfig(PreTrainedConfig):     model_typ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ort transformers  class NopTokenizer(transformers.PreTrainedTokenizer):     def get_vocab(self):         return {} """ ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...er,     GPT2Tokenizer,     GPT2TokenizerFast,     PreTrainedTokenizerFast,     RobertaTokenizer,     RobertaTokenizerFast, ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `RequestCounter`

Occurrences: 2

Context: ...KNOWN_IDENTIFIER,     SMALL_MODEL_IDENTIFIER,     RequestCounter,     is_flaky,     require_tokenizers,     slow, ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `RobertaConfig`

Occurrences: 2

Context: ...rmers.models.roberta.configuration_roberta import RobertaConfig from transformers.testing_utils import (     DUMM...

[View in documentation](test_tokenization_auto.py_docs.md)

### `RobertaTokenizer`

Occurrences: 2

Context: ...T2TokenizerFast,     PreTrainedTokenizerFast,     RobertaTokenizer,     RobertaTokenizerFast,     is_tokenizers_avai...

[View in documentation](test_tokenization_auto.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 2

Context: ...reTrainedTokenizerFast,     RobertaTokenizer,     RobertaTokenizerFast,     is_tokenizers_available, ) from transformers...

[View in documentation](test_tokenization_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 12

Context: ..._tokenizer_from_type(self):         with tempfile.TemporaryDirectory() as tmp_dir:             shutil.copy("./tests/fi...

[View in documentation](test_tokenization_auto.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...mTokenizerFast   class AutoTokenizerTest(unittest.TestCase):     def setUp(self):         transformers.dynam...

[View in documentation](test_tokenization_auto.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ..._incorrect_name(self):         with pytest.raises(ValueError):             AutoTokenizer.from_pretrained("./",...

[View in documentation](test_tokenization_auto.py_docs.md)

### `ValueException`

Occurrences: 1

Context: ...trained with trust_remote_code=False should raise ValueException")                 except ValueError:             ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...model_type = "test_unregistered_dynamic"      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](test_tokenization_auto.py_docs.md)

### `auto_map`

Occurrences: 3

Context: ...               self.assertEqual(tokenizer_config["auto_map"]["AutoTokenizer"], ["tokenization.NewTokenizer",...

[View in documentation](test_tokenization_auto.py_docs.md)

### `basic_tokenizer`

Occurrences: 1

Context: ...izer):                 self.assertEqual(tokenizer.basic_tokenizer.do_lower_case, False)             else:          ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `bert_tokenizer`

Occurrences: 2

Context: ....TemporaryDirectory() as tmp_dir:                 bert_tokenizer = BertTokenizerFast.from_pretrained(SMALL_MODEL_I...

[View in documentation](test_tokenization_auto.py_docs.md)

### `config_file`

Occurrences: 2

Context: ...}--config.NopConfig"},             }              config_file = os.path.join(fake_repo, "config.json")         ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...nizers_available, ) from transformers.models.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transforme...

[View in documentation](test_tokenization_auto.py_docs.md)

### `configuration_roberta`

Occurrences: 1

Context: ...ass_from_name, ) from transformers.models.roberta.configuration_roberta import RobertaConfig from transformers.testing_ut...

[View in documentation](test_tokenization_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_tokenization_auto.py_docs.md)

### `custom_tokenization`

Occurrences: 1

Context: ...import CustomConfig  # noqa E402 from test_module.custom_tokenization import CustomTokenizer  # noqa E402   if is_token...

[View in documentation](test_tokenization_auto.py_docs.md)

### `custom_tokenization_fast`

Occurrences: 1

Context: ...f is_tokenizers_available():     from test_module.custom_tokenization_fast import CustomTokenizerFast   class AutoTokenizerT...

[View in documentation](test_tokenization_auto.py_docs.md)

### `do_lower_case`

Occurrences: 5

Context: ...       self.assertEqual(tokenizer.basic_tokenizer.do_lower_case, False)             else:                 self.as...

[View in documentation](test_tokenization_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tCase):     def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      @slow     def test_...

[View in documentation](test_tokenization_auto.py_docs.md)

### `fake_model_id`

Occurrences: 6

Context: ...file.TemporaryDirectory() as tmp_dir:             fake_model_id = "hf-internal-testing/test_unregistered_dynamic"...

[View in documentation](test_tokenization_auto.py_docs.md)

### `fake_repo`

Occurrences: 6

Context: ...al-testing/test_unregistered_dynamic"             fake_repo = os.path.join(tmp_dir, fake_model_id)           ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `fast_tok`

Occurrences: 3

Context: ...      tokenizer_names = []          for slow_tok, fast_tok in tokenizers:             if slow_tok is not Non...

[View in documentation](test_tokenization_auto.py_docs.md)

### `fast_tokenizer_class`

Occurrences: 4

Context: ...             AutoTokenizer.register(CustomConfig, fast_tokenizer_class=CustomTokenizerFast)             self.assertEqual...

[View in documentation](test_tokenization_auto.py_docs.md)

### `force_download`

Occurrences: 1

Context: .../test_dynamic_tokenizer", trust_remote_code=True, force_download=True         )         self.assertIsNot(tokenizer...

[View in documentation](test_tokenization_auto.py_docs.md)

### `from_pretrained`

Occurrences: 52

Context: ...se-cased"):             tokenizer = AutoTokenizer.from_pretrained(model_name)             self.assertIsNotNone(toke...

[View in documentation](test_tokenization_auto.py_docs.md)

### `get_tokenizer_config`

Occurrences: 4

Context: ...nization_auto import (     TOKENIZER_MAPPING,     get_tokenizer_config,     tokenizer_class_from_name, ) from transforme...

[View in documentation](test_tokenization_auto.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...enizer(transformers.PreTrainedTokenizer):     def get_vocab(self):         return {} """          nop_config_...

[View in documentation](test_tokenization_auto.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...  SMALL_MODEL_IDENTIFIER,     RequestCounter,     is_flaky,     require_tokenizers,     slow, )   sys.path.a...

[View in documentation](test_tokenization_auto.py_docs.md)

### `is_tokenizers_available`

Occurrences: 4

Context: ...  RobertaTokenizer,     RobertaTokenizerFast,     is_tokenizers_available, ) from transformers.models.auto.configuration_au...

[View in documentation](test_tokenization_auto.py_docs.md)

### `json`

Occurrences: 12

Context: ...ions and # limitations under the License.  import json import os import shutil import sys import tempfil...

[View in documentation](test_tokenization_auto.py_docs.md)

### `local_files_only`

Occurrences: 2

Context: ... _ = AutoTokenizer.from_pretrained(fake_model_id, local_files_only=True, trust_remote_code=True)                 try...

[View in documentation](test_tokenization_auto.py_docs.md)

### `model`

Occurrences: 9

Context: ...t-exists is not a local folder and is not a valid model identifier",             ):                 _ = t...

[View in documentation](test_tokenization_auto.py_docs.md)

### `model_config_src_file`

Occurrences: 2

Context: ...       wfp.write(nop_tokenizer_code)              model_config_src_file = os.path.join(fake_repo, "config.py")           ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `model_max_length`

Occurrences: 3

Context: ...e, False)              self.assertEqual(tokenizer.model_max_length, 512)      @require_tokenizers     @is_flaky()  #...

[View in documentation](test_tokenization_auto.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...test_tokenizer_from_pretrained(self):         for model_name in ("google-bert/bert-base-uncased", "google-bert...

[View in documentation](test_tokenization_auto.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...ertaConfig)         # Check that tokenizer_type ≠ model_type         tokenizer = AutoTokenizer.from_pretrained...

[View in documentation](test_tokenization_auto.py_docs.md)

### `new_tokenizer`

Occurrences: 6

Context: ...kenizer.save_pretrained(tmp_dir)                  new_tokenizer = AutoTokenizer.from_pretrained(tmp_dir)         ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `nop_config_code`

Occurrences: 2

Context: ...f get_vocab(self):         return {} """          nop_config_code = """ from transformers import PreTrainedConfig  ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `nop_tokenizer_code`

Occurrences: 2

Context: ...def test_init_tokenizer_with_trust(self):         nop_tokenizer_code = """ import transformers  class NopTokenizer(tra...

[View in documentation](test_tokenization_auto.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...oken, "[UNK]")         self.assertEqual(tokenizer.padding_side, "right")         self.assertEqual(tokenizer.trun...

[View in documentation](test_tokenization_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...l import sys import tempfile import unittest from pathlib import Path  import pytest  import transformers f...

[View in documentation](test_tokenization_auto.py_docs.md)

### `prev_dir`

Occurrences: 2

Context: ...ump(tokenizer_config, wfp, indent=2)              prev_dir = os.getcwd()             try:                 # ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `pytest`

Occurrences: 2

Context: ... import unittest from pathlib import Path  import pytest  import transformers from transformers import (  ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `reloaded_tokenizer`

Occurrences: 13

Context: ...t the dynamic module is loaded only once.         reloaded_tokenizer = AutoTokenizer.from_pretrained(             "hf-...

[View in documentation](test_tokenization_auto.py_docs.md)

### `require_tokenizers`

Occurrences: 9

Context: ...IDENTIFIER,     RequestCounter,     is_flaky,     require_tokenizers,     slow, )   sys.path.append(str(Path(__file__)...

[View in documentation](test_tokenization_auto.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...raryDirectory() as tmp_dir:             tokenizer.save_pretrained(tmp_dir)             tokenizer2 = AutoTokenizer.f...

[View in documentation](test_tokenization_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ass AutoTokenizerTest(unittest.TestCase):     def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_tokenization_auto.py_docs.md)

### `shutil`

Occurrences: 7

Context: ... under the License.  import json import os import shutil import sys import tempfile import unittest from p...

[View in documentation](test_tokenization_auto.py_docs.md)

### `slow_tok`

Occurrences: 3

Context: ...alues()         tokenizer_names = []          for slow_tok, fast_tok in tokenizers:             if slow_tok ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 6

Context: ...             AutoTokenizer.register(CustomConfig, slow_tokenizer_class=CustomTokenizer)             # Trying to register...

[View in documentation](test_tokenization_auto.py_docs.md)

### `special_attribute_present`

Occurrences: 15

Context: ...mote_code=True)         self.assertTrue(tokenizer.special_attribute_present)          # Test the dynamic module is loaded onl...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tempfile`

Occurrences: 13

Context: ...rt json import os import shutil import sys import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_PreTrainedTokenizerFast_from_pretrained`

Occurrences: 1

Context: ...NK]", tokens[0])      @require_tokenizers     def test_PreTrainedTokenizerFast_from_pretrained(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_auto_tokenizer_fast_no_slow`

Occurrences: 1

Context: ...f.assertEqual(tokenizer2.vocab_size, 12)      def test_auto_tokenizer_fast_no_slow(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_auto_tokenizer_from_local_folder`

Occurrences: 1

Context: ...qual(tokenizer.truncation_side, "right")      def test_auto_tokenizer_from_local_folder(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_cached_tokenizer_has_minimum_calls_to_head`

Occurrences: 1

Context: ...in")  # TODO Matt/ydshieh, fix this test!     def test_cached_tokenizer_has_minimum_calls_to_head(self):         # Make sure we have cached the tok...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_do_lower_case`

Occurrences: 1

Context: ...rtTokenizerFast)      @require_tokenizers     def test_do_lower_case(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_dynamic_tokenizer`

Occurrences: 12

Context: ...utoTokenizer.from_pretrained("hf-internal-testing/test_dynamic_tokenizer")         # If remote code is disabled, we can't ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_dynamic_tokenizer_legacy`

Occurrences: 2

Context: ...from_pretrained(             "hf-internal-testing/test_dynamic_tokenizer_legacy", trust_remote_code=True         )         self.a...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_from_pretrained_dynamic_tokenizer`

Occurrences: 1

Context: ...ZER_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_tokenizer(self):         # If remote code is not set, we wi...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_from_pretrained_dynamic_tokenizer_conflict`

Occurrences: 1

Context: ...tribute_present)      @require_tokenizers     def test_from_pretrained_dynamic_tokenizer_conflict(self):         class NewTokenizer(BertTokenizer):...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_from_pretrained_dynamic_tokenizer_legacy_format`

Occurrences: 1

Context: ...ZER_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_tokenizer_legacy_format(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_from_pretrained_use_fast_toggle`

Occurrences: 1

Context: ...(tokenizer_name)      @require_tokenizers     def test_from_pretrained_use_fast_toggle(self):         self.assertIsInstance(            ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_get_tokenizer_config`

Occurrences: 1

Context: ...sertIsInstance(tokenizer, CTRLTokenizer)      def test_get_tokenizer_config(self):         # Check we can load the tokenizer ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_init_tokenizer_with_trust`

Occurrences: 1

Context: ...self.assertEqual(counter.total_calls, 1)      def test_init_tokenizer_with_trust(self):         nop_tokenizer_code = """ import tr...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_model_name_edge_cases_in_mappings`

Occurrences: 1

Context: ...etrained("julien-c/herlolip-not-exists")      def test_model_name_edge_cases_in_mappings(self):         # tests: https://github.com/huggin...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_module`

Occurrences: 3

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_module.custom_tokenization`

Occurrences: 1

Context: ...nfiguration import CustomConfig  # noqa E402 from test_module.custom_tokenization import CustomTokenizer  # noqa E402   if is_token...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_module.custom_tokenization_fast`

Occurrences: 1

Context: ...oqa E402   if is_tokenizers_available():     from test_module.custom_tokenization_fast import CustomTokenizerFast   class AutoTokenizerT...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_new_tokenizer_fast_registration`

Occurrences: 1

Context: ...nt[CustomConfig]      @require_tokenizers     def test_new_tokenizer_fast_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_new_tokenizer_registration`

Occurrences: 1

Context: ...fig["tokenizer_class"], "BertTokenizer")      def test_new_tokenizer_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_repo_not_found`

Occurrences: 1

Context: ...izer.__class__.__name__, "NewTokenizer")      def test_repo_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_revision_not_found`

Occurrences: 1

Context: ...toTokenizer.from_pretrained("bert-base")      def test_revision_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_model_type`

Occurrences: 1

Context: ...lf.assertEqual(tokenizer.vocab_size, 12)      def test_tokenizer_from_model_type(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_pretrained`

Occurrences: 1

Context: ...utils.TIME_OUT_REMOTE_CODE = 0      @slow     def test_tokenizer_from_pretrained(self):         for model_name in ("google-bert/be...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_pretrained_identifier`

Occurrences: 1

Context: ...   self.assertGreater(len(tokenizer), 0)      def test_tokenizer_from_pretrained_identifier(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_tokenizer_class`

Occurrences: 1

Context: ...lf.assertEqual(tokenizer.vocab_size, 20)      def test_tokenizer_from_tokenizer_class(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_type`

Occurrences: 1

Context: ...lf.assertEqual(tokenizer.vocab_size, 12)      def test_tokenizer_from_type(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_type_fast`

Occurrences: 1

Context: ..., GPT2Tokenizer)      @require_tokenizers     def test_tokenizer_from_type_fast(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_from_type_incorrect_name`

Occurrences: 1

Context: ...IsInstance(tokenizer, GPT2TokenizerFast)      def test_tokenizer_from_type_incorrect_name(self):         with pytest.raises(ValueError):   ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_identifier_non_existent`

Occurrences: 1

Context: ... logic because it raises an unusual error     def test_tokenizer_identifier_non_existent(self):         for tokenizer_class in [BertTokeni...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_tokenizer_identifier_with_correct_config`

Occurrences: 1

Context: ...izer_type="xxx")      @require_tokenizers     def test_tokenizer_identifier_with_correct_config(self):         for tokenizer_class in [BertTokeni...

[View in documentation](test_tokenization_auto.py_docs.md)

### `test_unregistered_dynamic`

Occurrences: 3

Context: ...ss NopConfig(PreTrainedConfig):     model_type = "test_unregistered_dynamic"      def __init__(self, **kwargs):         super...

[View in documentation](test_tokenization_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...on_roberta import RobertaConfig from transformers.testing_utils import (     DUMMY_DIFF_TOKENIZER_IDENTIFIER,    ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tmp_dir`

Occurrences: 41

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_dir:             shutil.copy("./tests/fixtures/vocab....

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...MAPPING, AutoConfig from transformers.models.auto.tokenization_auto import (     TOKENIZER_MAPPING,     get_tokenizer...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_class`

Occurrences: 5

Context: ...identifier_with_correct_config(self):         for tokenizer_class in [BertTokenizer, BertTokenizerFast, AutoTokeniz...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_class_from_name`

Occurrences: 2

Context: ... TOKENIZER_MAPPING,     get_tokenizer_config,     tokenizer_class_from_name, ) from transformers.models.roberta.configuration...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_config`

Occurrences: 7

Context: ...gth": 512})          # This model does not have a tokenizer_config so we get back an empty dict.         config = ge...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_config_file`

Occurrences: 2

Context: ...   ]                 }             }              tokenizer_config_file = os.path.join(fake_repo, "tokenizer_config.json"...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...izer_names.append(fast_tok.__name__)          for tokenizer_name in tokenizer_names:             # must find the r...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_names`

Occurrences: 4

Context: ...  tokenizers = TOKENIZER_MAPPING.values()         tokenizer_names = []          for slow_tok, fast_tok in tokenizer...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_src_file`

Occurrences: 2

Context: ...)             os.makedirs(fake_repo)              tokenizer_src_file = os.path.join(fake_repo, "tokenizer.py")        ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `tokenizer_type`

Occurrences: 6

Context: ...tance(config, RobertaConfig)         # Check that tokenizer_type ≠ model_type         tokenizer = AutoTokenizer.fr...

[View in documentation](test_tokenization_auto.py_docs.md)

### `total_calls`

Occurrences: 1

Context: ...nter["HEAD"], 1)         self.assertEqual(counter.total_calls, 1)      def test_init_tokenizer_with_trust(self)...

[View in documentation](test_tokenization_auto.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...t from pathlib import Path  import pytest  import transformers from transformers import (     AutoTokenizer,    ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...okenizerFast,     is_tokenizers_available, ) from transformers.models.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transforme...

[View in documentation](test_tokenization_auto.py_docs.md)

### `transformers.models.auto.tokenization_auto`

Occurrences: 1

Context: ...ation_auto import CONFIG_MAPPING, AutoConfig from transformers.models.auto.tokenization_auto import (     TOKENIZER_MAPPING,     get_tokenizer...

[View in documentation](test_tokenization_auto.py_docs.md)

### `transformers.models.roberta.configuration_roberta`

Occurrences: 1

Context: ...zer_config,     tokenizer_class_from_name, ) from transformers.models.roberta.configuration_roberta import RobertaConfig from transformers.testing_ut...

[View in documentation](test_tokenization_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...a.configuration_roberta import RobertaConfig from transformers.testing_utils import (     DUMMY_DIFF_TOKENIZER_IDENTIFIER,    ...

[View in documentation](test_tokenization_auto.py_docs.md)

### `truncation_side`

Occurrences: 1

Context: ...side, "right")         self.assertEqual(tokenizer.truncation_side, "right")      def test_auto_tokenizer_from_local...

[View in documentation](test_tokenization_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 16

Context: ...    "hf-internal-testing/test_dynamic_tokenizer", trust_remote_code=False             )          tokenizer = AutoToke...

[View in documentation](test_tokenization_auto.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...s import shutil import sys import tempfile import unittest from pathlib import Path  import pytest  import t...

[View in documentation](test_tokenization_auto.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...b_size, 30000)         self.assertEqual(tokenizer.unk_token, "[UNK]")         self.assertEqual(tokenizer.padd...

[View in documentation](test_tokenization_auto.py_docs.md)

### `use_fast`

Occurrences: 10

Context: ...r.from_pretrained(tmp_dir, tokenizer_type="bert", use_fast=False)             self.assertIsInstance(tokenize...

[View in documentation](test_tokenization_auto.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...okenizerFast))         self.assertEqual(tokenizer.vocab_size, 12)      def test_tokenizer_from_model_type(self...

[View in documentation](test_tokenization_auto.py_docs.md)

### `xlm_roberta`

Occurrences: 1

Context: ...        # 1. models with `-`, e.g. xlm-roberta -> xlm_roberta         # 2. models that don't remap 1-1 from mod...

[View in documentation](test_tokenization_auto.py_docs.md)

