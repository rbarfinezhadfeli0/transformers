# Keywords: test_processing_markuplm.py

**File**: `tests/models/markuplm/test_processing_markuplm.py`
**Keywords extracted**: 83

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_markuplm.py_docs.md)

### `MarkupLMFeatureExtractor`

Occurrences: 11

Context: ... is_bs4_available():     from transformers import MarkupLMFeatureExtractor  if is_tokenizers_available():     from transform...

[View in documentation](test_processing_markuplm.py_docs.md)

### `MarkupLMProcessorIntegrationTests`

Occurrences: 1

Context: ...use cases tests @require_bs4 @require_torch class MarkupLMProcessorIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `MarkupLMProcessorTest`

Occurrences: 1

Context: ...izerFast   @require_bs4 @require_tokenizers class MarkupLMProcessorTest(unittest.TestCase):     tokenizer_class = MarkupL...

[View in documentation](test_processing_markuplm.py_docs.md)

### `MarkupLMTokenizerFast`

Occurrences: 5

Context: ...enizers_available():     from transformers import MarkupLMTokenizerFast   @require_bs4 @require_tokenizers class MarkupLM...

[View in documentation](test_processing_markuplm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...    MarkupLMProcessor,     MarkupLMTokenizer,     PreTrainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedToken...

[View in documentation](test_processing_markuplm.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...  MarkupLMTokenizer,     PreTrainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedTokenizerFast, ) from transformers...

[View in documentation](test_processing_markuplm.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...rainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedTokenizerFast, ) from transformers.models.markuplm.tokenization...

[View in documentation](test_processing_markuplm.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...Fast      def setUp(self):         # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_processing_markuplm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...e_tokenizers class MarkupLMProcessorTest(unittest.TestCase):     tokenizer_class = MarkupLMTokenizer     rus...

[View in documentation](test_processing_markuplm.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...mers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES from transformers.testing_utils import require_bs...

[View in documentation](test_processing_markuplm.py_docs.md)

### `actual_keys`

Occurrences: 20

Context: ..., "xpath_subs_seq", "xpath_tags_seq"]             actual_keys = sorted(inputs.keys())             self.assertLi...

[View in documentation](test_processing_markuplm.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...      # verify keys             expected_keys = ["attention_mask", "input_ids", "token_type_ids", "xpath_subs_seq"...

[View in documentation](test_processing_markuplm.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extra...

[View in documentation](test_processing_markuplm.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import (     MarkupLMProcessor...

[View in documentation](test_processing_markuplm.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...extractor_add_kwargs = self.get_feature_extractor(do_resize=False, size=30)          processor = MarkupLMProc...

[View in documentation](test_processing_markuplm.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = s...

[View in documentation](test_processing_markuplm.py_docs.md)

### `expected_decoding`

Occurrences: 14

Context: ...keys)              # verify input_ids             expected_decoding = "<s>helloworldhoware</s>"             decoding ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `expected_ids`

Occurrences: 4

Context: ...keys)              # verify input_ids             expected_ids = [0, 42891, 8331, 9178, 1322, 2]             sel...

[View in documentation](test_processing_markuplm.py_docs.md)

### `expected_keys`

Occurrences: 20

Context: ...sors="pt")              # verify keys             expected_keys = ["attention_mask", "input_ids", "token_type_ids...

[View in documentation](test_processing_markuplm.py_docs.md)

### `expected_labels`

Occurrences: 4

Context: ...ted_ids)              # verify labels             expected_labels = [-100, 1, 2, 2, 1, -100]             self.asser...

[View in documentation](test_processing_markuplm.py_docs.md)

### `expected_xpath_subs_seq`

Occurrences: 4

Context: ...              # verify xpath_subs_seq             expected_xpath_subs_seq = [[1001, 1001, 1001, 1001, 1001, 1001, 1001, 100...

[View in documentation](test_processing_markuplm.py_docs.md)

### `expected_xpaths_tags_seq`

Occurrences: 2

Context: ...              # verify xpath_tags_seq             expected_xpaths_tags_seq = [[216, 216, 216, 216, 216, 216, 216, 216, 216, ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...rom_pretrained("microsoft/markuplm-base")         fast_tokenizer = MarkupLMTokenizerFast.from_pretrained("microsof...

[View in documentation](test_processing_markuplm.py_docs.md)

### `feature_extractor`

Occurrences: 29

Context: ...on.dumps({"tags_dict": self.tags_dict}))          feature_extractor = MarkupLMFeatureExtractor()         processor = ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 4

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = self.get_feature_extractor(do_resize=False, siz...

[View in documentation](test_processing_markuplm.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...nedTokenizer:         return self.tokenizer_class.from_pretrained(self.tmpdirname, **kwargs)      def get_rust_toke...

[View in documentation](test_processing_markuplm.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...erFast.from_pretrained("microsoft/markuplm-base", from_slow=True)         return [slow_tokenizer, fast_tokeni...

[View in documentation](test_processing_markuplm.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `get_feature_extractor`

Occurrences: 5

Context: ...rgs), self.get_rust_tokenizer(**kwargs)]      def get_feature_extractor(self, **kwargs):         return MarkupLMFeatureEx...

[View in documentation](test_processing_markuplm.py_docs.md)

### `get_html_strings`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def get_html_strings(self):         html_string_1 = """         <!DOCT...

[View in documentation](test_processing_markuplm.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_rust_tokenizer(self, **kwargs) -> PreTrainedTokenizerFast:      ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...     processor = MarkupLMProcessor(tokenizer=self.get_tokenizer(), feature_extractor=feature_extractor)         p...

[View in documentation](test_processing_markuplm.py_docs.md)

### `get_tokenizers`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_tokenizers(self, **kwargs) -> list[PreTrainedTokenizerBase]:...

[View in documentation](test_processing_markuplm.py_docs.md)

### `get_vocab`

Occurrences: 6

Context: ...             self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())             self.assert...

[View in documentation](test_processing_markuplm.py_docs.md)

### `html_strings`

Occurrences: 6

Context: ...         tokenizers = self.get_tokenizers         html_strings = self.get_html_strings          for tokenizer in...

[View in documentation](test_processing_markuplm.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...s             expected_keys = ["attention_mask", "input_ids", "token_type_ids", "xpath_subs_seq", "xpath_tags...

[View in documentation](test_processing_markuplm.py_docs.md)

### `is_bs4_available`

Occurrences: 2

Context: ...equire_torch, slow from transformers.utils import is_bs4_available, is_tokenizers_available   if is_bs4_available():...

[View in documentation](test_processing_markuplm.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ... from transformers.utils import is_bs4_available, is_tokenizers_available   if is_bs4_available():     from transformers im...

[View in documentation](test_processing_markuplm.py_docs.md)

### `json`

Occurrences: 4

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_markuplm.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...node_labels=node_labels,                 padding="max_length",                 max_length=20,                 ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...me, VOCAB_FILES_NAMES["vocab_file"])         self.merges_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_markuplm.py_docs.md)

### `node_labels`

Occurrences: 6

Context: .../span", "html/body", "html/body/div"]             node_labels = [1, 2, 2, 1]             inputs = processor(nod...

[View in documentation](test_processing_markuplm.py_docs.md)

### `parse_html`

Occurrences: 8

Context: ...g, inference) + token classification (inference), parse_html=False          feature_extractor = MarkupLMFeatur...

[View in documentation](test_processing_markuplm.py_docs.md)

### `require_bs4`

Occurrences: 3

Context: ...ILES_NAMES from transformers.testing_utils import require_bs4, require_tokenizers, require_torch, slow from tra...

[View in documentation](test_processing_markuplm.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...om transformers.testing_utils import require_bs4, require_tokenizers, require_torch, slow from transformers.utils impo...

[View in documentation](test_processing_markuplm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ing_utils import require_bs4, require_tokenizers, require_torch, slow from transformers.utils import is_bs4_avail...

[View in documentation](test_processing_markuplm.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...d             inputs = processor(html_strings[0], return_tensors="pt")              # verify keys             expe...

[View in documentation](test_processing_markuplm.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...ase):     tokenizer_class = MarkupLMTokenizer     rust_tokenizer_class = MarkupLMTokenizerFast      def setUp(self):    ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...re_extractor=feature_extractor)         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processing_markuplm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._tokenizer_class = MarkupLMTokenizerFast      def setUp(self):         # Adapted from Sennrich et al. 201...

[View in documentation](test_processing_markuplm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest from functools im...

[View in documentation](test_processing_markuplm.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...ed_property     def get_tokenizers(self):         slow_tokenizer = MarkupLMTokenizer.from_pretrained("microsoft/ma...

[View in documentation](test_processing_markuplm.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...bbr": 1, "acronym": 2, "address": 3}         self.special_tokens_map = {"unk_token": "<unk>"}          self.vocab_file...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tags_dict`

Occurrences: 3

Context: ...\u0120l o", "\u0120lo w", "e r", ""]         self.tags_dict = {"a": 0, "abbr": 1, "acronym": 2, "address": 3}...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import json import os import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_processor_case_1`

Occurrences: 1

Context: ...low_tokenizer, fast_tokenizer]      @slow     def test_processor_case_1(self):         # case 1: web page classification ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_processor_case_2`

Occurrences: 1

Context: ...put_ids[1].tolist(), expected)      @slow     def test_processor_case_2(self):         # case 2: web page classification ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_processor_case_3`

Occurrences: 1

Context: ...l(decoding, expected_decoding)      @slow     def test_processor_case_3(self):         # case 3: token classification (tr...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_processor_case_4`

Occurrences: 1

Context: ...[1].tolist(), expected_labels)      @slow     def test_processor_case_4(self):         # case 4: question answering (infe...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_processor_case_5`

Occurrences: 1

Context: ...st(), expected_xpath_subs_seq)      @slow     def test_processor_case_5(self):         # case 5: question answering (infe...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ure_extractor, MarkupLMFeatureExtractor)      def test_save_load_pretrained_additional_features(self):         processor = MarkupLMProcessor(feat...

[View in documentation](test_processing_markuplm.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_markuplm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rkuplm import VOCAB_FILES_NAMES from transformers.testing_utils import require_bs4, require_tokenizers, require_t...

[View in documentation](test_processing_markuplm.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())           ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 10

Context: ... expected_keys = ["attention_mask", "input_ids", "token_type_ids", "xpath_subs_seq", "xpath_tags_seq"]            ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tokenization_markuplm`

Occurrences: 1

Context: ...okenizerFast, ) from transformers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 4

Context: ...elf.tmpdirname)          # slow tokenizer         tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...ass MarkupLMProcessorTest(unittest.TestCase):     tokenizer_class = MarkupLMTokenizer     rust_tokenizer_class = Ma...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...izer_config_file = os.path.join(self.tmpdirname, "tokenizer_config.json")          with open(self.vocab_file, "w", e...

[View in documentation](test_processing_markuplm.py_docs.md)

### `tokenizer_config_file`

Occurrences: 2

Context: ...e, VOCAB_FILES_NAMES["merges_file"])         self.tokenizer_config_file = os.path.join(self.tmpdirname, "tokenizer_config...

[View in documentation](test_processing_markuplm.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ttest from functools import cached_property  from transformers import (     MarkupLMProcessor,     MarkupLMToken...

[View in documentation](test_processing_markuplm.py_docs.md)

### `transformers.models.markuplm.tokenization_markuplm`

Occurrences: 1

Context: ...okenizerBase,     PreTrainedTokenizerFast, ) from transformers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_markuplm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...kenization_markuplm import VOCAB_FILES_NAMES from transformers.testing_utils import require_bs4, require_tokenizers, require_t...

[View in documentation](test_processing_markuplm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...bs4, require_tokenizers, require_torch, slow from transformers.utils import is_bs4_available, is_tokenizers_available ...

[View in documentation](test_processing_markuplm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...on import os import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_processing_markuplm.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ..."address": 3}         self.special_tokens_map = {"unk_token": "<unk>"}          self.vocab_file = os.path.joi...

[View in documentation](test_processing_markuplm.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...sor.from_pretrained(             self.tmpdirname, use_fast=False, bos_token="(BOS)", eos_token="(EOS)", do_r...

[View in documentation](test_processing_markuplm.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...tokens_map = {"unk_token": "<unk>"}          self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_markuplm.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...     self.tmpdirname = tempfile.mkdtemp()         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_processing_markuplm.py_docs.md)

### `xpath_subs_seq`

Occurrences: 14

Context: ..."attention_mask", "input_ids", "token_type_ids", "xpath_subs_seq", "xpath_tags_seq"]             actual_keys = sor...

[View in documentation](test_processing_markuplm.py_docs.md)

### `xpath_tags_seq`

Occurrences: 12

Context: ..."input_ids", "token_type_ids", "xpath_subs_seq", "xpath_tags_seq"]             actual_keys = sorted(inputs.keys())...

[View in documentation](test_processing_markuplm.py_docs.md)

