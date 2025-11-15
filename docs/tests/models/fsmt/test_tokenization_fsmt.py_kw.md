# Keywords: test_tokenization_fsmt.py

**File**: `tests/models/fsmt/test_tokenization_fsmt.py`
**Keywords extracted**: 60

---

## Keyword Index

### `FSMTTokenizationTest`

Occurrences: 1

Context: ...ting FSMT_TINY2 = "stas/tiny-wmt19-en-ru"   class FSMTTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `Sennrich`

Occurrences: 2

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...MTTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "stas/tiny-wmt19-en-de...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ort slow  from ...test_tokenization_common import TokenizerTesterMixin   # using a different tiny model than the one use...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 4

Context: ...transformers.models.fsmt.tokenization_fsmt import VOCAB_FILES_NAMES, FSMTTokenizer from transformers.testing_utils im...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...self.merges_file)          text = "lower"         bpe_tokens = ["low", "er</w>"]         tokens = tokenizer.to...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...n import os import unittest from functools import cached_property  from transformers.models.fsmt.tokenization_fsmt ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `checkpoint_file`

Occurrences: 1

Context: ...oad("pytorch/fairseq", "transformer.wmt19.en-ru", checkpoint_file="model4.pt", tokenizer="moses", bpe="fastbpe")   ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `config_file`

Occurrences: 2

Context: ...ame, VOCAB_FILES_NAMES["tgt_vocab_file"])         config_file = os.path.join(cls.tmpdirname, "tokenizer_config....

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...4, 15, 20]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @slow     d...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `decoded_text`

Occurrences: 2

Context: ...d, using the reversed languages model             decoded_text = tokenizer_dec.decode(encoded_ids, skip_special_...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...Tokenizer.from_pretrained("facebook/wmt19-ru-en", do_lower_case=True)         tokens = tokenizer.tokenize("USA is...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `encoded_ids`

Occurrences: 3

Context: ...r src_text, tgt_input_ids in targets:             encoded_ids = tokenizer_enc.encode(src_text, return_tensors=N...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...kenizer_ru_en(self):         return FSMTTokenizer.from_pretrained("facebook/wmt19-ru-en")      @cached_property    ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "stas/tiny-wmt19-en-de"     tokenizer_class = F...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `functools`

Occurrences: 1

Context: ...nse.   import json import os import unittest from functools import cached_property  from transformers.models....

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...        input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [14, 15, 20]         self.assertListEqual(token...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `json`

Occurrences: 6

Context: ...ons and # limitations under the License.   import json import os import unittest from functools import c...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ....tmpdirname, "tokenizer_config.json")         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     encoded_ids = tokenizer_enc.encode(src_text, return_tensors=None)             self.assertListEqual(encoded_id...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ... decoded_text = tokenizer_dec.decode(encoded_ids, skip_special_tokens=True)             self.assertEqual(decoded_text, ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `slow`

Occurrences: 5

Context: ...TTokenizer from transformers.testing_utils import slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `src_lang`

Occurrences: 1

Context: ...MT_TINY2)         self.assertListEqual([tokenizer.src_lang, tokenizer.tgt_lang], ["en", "ru"])         self....

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `src_text`

Occurrences: 6

Context: ..., tokenizer="moses", bpe="fastbpe")         # for src_text, _ in targets: print(f"""[\n"{src_text}",\n {mode...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `src_vocab_file`

Occurrences: 4

Context: ...     "tgt_vocab_size": 20,         }          cls.src_vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `src_vocab_size`

Occurrences: 2

Context: ... = {             "langs": cls.langs,             "src_vocab_size": 10,             "tgt_vocab_size": 20,         }...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...ssertEqual(tokenizer.tgt_vocab_size, 21)      def test_full_tokenizer(self):         """Adapted from Sennrich et al. 20...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_match_encode_decode`

Occurrences: 1

Context: ...r == text + [2] + text_2 + [2]      @slow     def test_match_encode_decode(self):         tokenizer_enc = self.tokenizer_en_...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_np_encode_plus_sent_to_model`

Occurrences: 1

Context: ...ig.__init__  requires non-optional args")     def test_np_encode_plus_sent_to_model(self):         pass ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_online_tokenizer_config`

Occurrences: 1

Context: ....from_pretrained("facebook/wmt19-en-ru")      def test_online_tokenizer_config(self):         """this just tests that the online...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...19-en-de"     tokenizer_class = FSMTTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...put_tokens), input_bpe_tokens)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_ru_en  ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...m transformers.testing_utils import slow  from ...test_tokenization_common import TokenizerTesterMixin   # using a different...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_tokenizer_lower`

Occurrences: 1

Context: ...tEqual(decoded_text, src_text)      @slow     def test_tokenizer_lower(self):         tokenizer = FSMTTokenizer.from_pre...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...ig.__init__  requires non-optional args")     def test_torch_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...OCAB_FILES_NAMES, FSMTTokenizer from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tgt_input_ids`

Occurrences: 2

Context: ...rc_text).tolist()}\n],""")          for src_text, tgt_input_ids in targets:             encoded_ids = tokenizer_e...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tgt_lang`

Occurrences: 1

Context: ...lf.assertListEqual([tokenizer.src_lang, tokenizer.tgt_lang], ["en", "ru"])         self.assertEqual(tokenize...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tgt_vocab_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES["src_vocab_file"])         cls.tgt_vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tgt_vocab_size`

Occurrences: 2

Context: ...s,             "src_vocab_size": 10,             "tgt_vocab_size": 20,         }          cls.src_vocab_file = os....

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenization_fsmt`

Occurrences: 1

Context: ...rt cached_property  from transformers.models.fsmt.tokenization_fsmt import VOCAB_FILES_NAMES, FSMTTokenizer from tran...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ... from_pretrained_id = "stas/tiny-wmt19-en-de"     tokenizer_class = FSMTTokenizer     test_rust_tokenizer = False  ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenizer_config`

Occurrences: 2

Context: ...      config_file = os.path.join(cls.tmpdirname, "tokenizer_config.json")         cls.merges_file = os.path.join(cls...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenizer_dec`

Occurrences: 2

Context: ...     tokenizer_enc = self.tokenizer_en_ru         tokenizer_dec = self.tokenizer_ru_en          targets = [      ...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenizer_en_ru`

Occurrences: 2

Context: ...ebook/wmt19-ru-en")      @cached_property     def tokenizer_en_ru(self):         return FSMTTokenizer.from_pretrain...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenizer_enc`

Occurrences: 2

Context: ...w     def test_match_encode_decode(self):         tokenizer_enc = self.tokenizer_en_ru         tokenizer_dec = se...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `tokenizer_ru_en`

Occurrences: 3

Context: ...json.dumps(config))      @cached_property     def tokenizer_ru_en(self):         return FSMTTokenizer.from_pretrain...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `torch`

Occurrences: 2

Context: ...s to be recreated or added, run:         # import torch         # model = torch.hub.load("pytorch/fairseq...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `transformers.models.fsmt.tokenization_fsmt`

Occurrences: 1

Context: ...ttest from functools import cached_property  from transformers.models.fsmt.tokenization_fsmt import VOCAB_FILES_NAMES, FSMTTokenizer from tran...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fsmt import VOCAB_FILES_NAMES, FSMTTokenizer from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...under the License.   import json import os import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_fsmt.py_docs.md)

### `vocab_tokens`

Occurrences: 3

Context: ...ider</w>",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_fsmt.py_docs.md)

