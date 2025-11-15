# Keywords: test_tokenization_distilbert.py

**File**: `tests/models/distilbert/test_tokenization_distilbert.py`
**Keywords extracted**: 23

---

## Keyword Index

### `BertTokenizationTest`

Occurrences: 1

Context: ...DistilBertTokenizationTest(test_tokenization_bert.BertTokenizationTest):     tokenizer_class = DistilBertTokenizer     r...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `DistilBertTokenizationTest`

Occurrences: 1

Context: ...est_tokenization_bert   @require_tokenizers class DistilBertTokenizationTest(test_tokenization_bert.BertTokenizationTest):    ...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `DistilBertTokenizer`

Occurrences: 3

Context: ...ons under the License.   from transformers import DistilBertTokenizer, DistilBertTokenizerFast from transformers.testin...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `DistilBertTokenizerFast`

Occurrences: 2

Context: ....   from transformers import DistilBertTokenizer, DistilBertTokenizerFast from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...2)          assert encoded_sentence == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rs(self):         tokenizer = DistilBertTokenizer.from_pretrained("distilbert-base-uncased")          text = tokeni...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     from_pretrained_id = "distilbert/distilbert-base-uncased"      @slow...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_tokenizers, slow  from ..bert import test_tokenization_bert ...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...t):     tokenizer_class = DistilBertTokenizer     rust_tokenizer_class = DistilBertTokenizerFast     test_rust_tokenizer...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...e == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert encoded_pair == [tokenizer.cls_to...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ust_tokenizer_class = DistilBertTokenizerFast     test_rust_tokenizer = True     from_pretrained_id = "distilbert/disti...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...lbert/distilbert-base-uncased"      @slow     def test_sequence_builders(self):         tokenizer = DistilBertTokenizer.fr...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `test_tokenization_bert`

Occurrences: 2

Context: ...port require_tokenizers, slow  from ..bert import test_tokenization_bert   @require_tokenizers class DistilBertTokenizatio...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizer, DistilBertTokenizerFast from transformers.testing_utils import require_tokenizers, slow  from ..bert impo...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...test_tokenization_bert.BertTokenizationTest):     tokenizer_class = DistilBertTokenizer     rust_tokenizer_class = ...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...sions and # limitations under the License.   from transformers import DistilBertTokenizer, DistilBertTokenizerFa...

[View in documentation](test_tokenization_distilbert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...DistilBertTokenizer, DistilBertTokenizerFast from transformers.testing_utils import require_tokenizers, slow  from ..bert impo...

[View in documentation](test_tokenization_distilbert.py_docs.md)

