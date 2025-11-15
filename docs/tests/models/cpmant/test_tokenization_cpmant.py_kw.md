# Keywords: test_tokenization_cpmant.py

**File**: `tests/models/cpmant/test_tokenization_cpmant.py`
**Keywords extracted**: 30

---

## Keyword Index

### `CPMAntTokenizationTest`

Occurrences: 1

Context: ...port TokenizerTesterMixin   @require_rjieba class CPMAntTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `CpmAntTokenizer`

Occurrences: 3

Context: ...ant.tokenization_cpmant import VOCAB_FILES_NAMES, CpmAntTokenizer from transformers.testing_utils import require_rj...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The OpenBMB Team and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ntTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openbmb/cpm-ant-10b" ...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ... tooslow  from ...test_tokenization_common import TokenizerTesterMixin   @require_rjieba class CPMAntTokenizationTest(To...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...sformers.models.cpmant.tokenization_cpmant import VOCAB_FILES_NAMES, CpmAntTokenizer from transformers.testing_utils ...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...ext = "今天天气真好！"         input_tokens = [tokenizer.bos_token] + tokens          input_rjieba_tokens = [6, 9802...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... 831, 244]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_rjieba_tokens)          reco...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...zation(self):         tokenizer = CpmAntTokenizer.from_pretrained("openbmb/cpm-ant-10b")         texts = "今天天气真好！" ...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openbmb/cpm-ant-10b"     tokenizer_class = Cpm...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `input_rjieba_tokens`

Occurrences: 3

Context: ..._tokens = [tokenizer.bos_token] + tokens          input_rjieba_tokens = [6, 9802, 14962, 2082, 831, 244]         self.a...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...kens)         normalized_text = "今天天气真好！"         input_tokens = [tokenizer.bos_token] + tokens          input_r...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `normalized_text`

Occurrences: 2

Context: ...lf.assertListEqual(tokens, rjieba_tokens)         normalized_text = "今天天气真好！"         input_tokens = [tokenizer.bos...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `reconstructed_text`

Occurrences: 2

Context: ..._ids(input_tokens), input_rjieba_tokens)          reconstructed_text = tokenizer.decode(input_rjieba_tokens)         s...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `require_rjieba`

Occurrences: 2

Context: ...tTokenizer from transformers.testing_utils import require_rjieba, tooslow  from ...test_tokenization_common import...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `rjieba_tokens`

Occurrences: 2

Context: ...b/cpm-ant-10b")         texts = "今天天气真好！"         rjieba_tokens = ["今天", "天气", "真", "好", "！"]         tokens = to...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `test_pre_tokenization`

Occurrences: 1

Context: ...n" for x in vocab_tokens]))      @tooslow     def test_pre_tokenization(self):         tokenizer = CpmAntTokenizer.from_p...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...nt-10b"     tokenizer_class = CpmAntTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ing_utils import require_rjieba, tooslow  from ...test_tokenization_common import TokenizerTesterMixin   @require_rjieba cla...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...AB_FILES_NAMES, CpmAntTokenizer from transformers.testing_utils import require_rjieba, tooslow  from ...test_toke...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `tokenization_cpmant`

Occurrences: 1

Context: ... import unittest  from transformers.models.cpmant.tokenization_cpmant import VOCAB_FILES_NAMES, CpmAntTokenizer from tr...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...   from_pretrained_id = "openbmb/cpm-ant-10b"     tokenizer_class = CpmAntTokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `transformers.models.cpmant.tokenization_cpmant`

Occurrences: 1

Context: ...der the License.  import os import unittest  from transformers.models.cpmant.tokenization_cpmant import VOCAB_FILES_NAMES, CpmAntTokenizer from tr...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nt import VOCAB_FILES_NAMES, CpmAntTokenizer from transformers.testing_utils import require_rjieba, tooslow  from ...test_toke...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... limitations under the License.  import os import unittest  from transformers.models.cpmant.tokenization_cpm...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...      "n",             "t",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "<d>",             "</d>",       ...

[View in documentation](test_tokenization_cpmant.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_cpmant.py_docs.md)

