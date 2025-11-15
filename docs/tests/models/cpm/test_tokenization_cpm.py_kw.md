# Keywords: test_tokenization_cpm.py

**File**: `tests/models/cpm/test_tokenization_cpm.py`
**Keywords extracted**: 28

---

## Keyword Index

### `CpmModel`

Occurrences: 1

Context: ...zationTest(unittest.TestCase):     # There is no `CpmModel`     def is_pipeline_test_to_skip(         self, ...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `CpmTokenizationTest`

Occurrences: 1

Context: ...port custom_tokenizers   @custom_tokenizers class CpmTokenizationTest(unittest.TestCase):     # There is no `CpmModel` ...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `CpmTokenizer`

Occurrences: 2

Context: ...m transformers.models.cpm.tokenization_cpm import CpmTokenizer from transformers.testing_utils import custom_tok...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...tom_tokenizers class CpmTokenizationTest(unittest.TestCase):     # There is no `CpmModel`     def is_pipelin...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...ized_text = "Hugging Face大法好,谁用谁知道。<unk>"         bpe_tokens = "▁Hu gg ing ▁ ▂ ▁F ace ▁大法 ▁好 ▁ , ▁谁 ▁用 ▁谁 ▁知 道...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... 8, 12, 0]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)          reconst...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `custom_tokenizers`

Occurrences: 2

Context: ...mTokenizer from transformers.testing_utils import custom_tokenizers   @custom_tokenizers class CpmTokenizationTest(un...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...enization(self):         tokenizer = CpmTokenizer.from_pretrained("TsinghuaAI/CPM-Generate")         text = "Huggin...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `input_bpe_tokens`

Occurrences: 3

Context: ..._tokens = tokens + [tokenizer.unk_token]          input_bpe_tokens = [13789, 13283, 1421, 8, 10, 1164, 13608, 16528,...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]          input_b...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...t.TestCase):     # There is no `CpmModel`     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `normalized_text`

Occurrences: 2

Context: ...)         text = "Hugging Face大法好，谁用谁知道。"         normalized_text = "Hugging Face大法好,谁用谁知道。<unk>"         bpe_token...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def test_pre_tok...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `reconstructed_text`

Occurrences: 2

Context: ..._to_ids(input_tokens), input_bpe_tokens)          reconstructed_text = tokenizer.decode(input_bpe_tokens)         self...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `test_pre_tokenization`

Occurrences: 1

Context: ...ocessor_name,     ):         return True      def test_pre_tokenization(self):         tokenizer = CpmTokenizer.from_pret...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ization_cpm import CpmTokenizer from transformers.testing_utils import custom_tokenizers   @custom_tokenizers cla...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `tokenization_cpm`

Occurrences: 1

Context: ...e.  import unittest  from transformers.models.cpm.tokenization_cpm import CpmTokenizer from transformers.testing_uti...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `transformers.models.cpm.tokenization_cpm`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.models.cpm.tokenization_cpm import CpmTokenizer from transformers.testing_uti...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...els.cpm.tokenization_cpm import CpmTokenizer from transformers.testing_utils import custom_tokenizers   @custom_tokenizers cla...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.models.cpm.tokenization_cpm im...

[View in documentation](test_tokenization_cpm.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...kens)          input_tokens = tokens + [tokenizer.unk_token]          input_bpe_tokens = [13789, 13283, 1421,...

[View in documentation](test_tokenization_cpm.py_docs.md)

