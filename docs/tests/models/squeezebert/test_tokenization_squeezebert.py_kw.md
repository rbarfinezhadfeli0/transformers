# Keywords: test_tokenization_squeezebert.py

**File**: `tests/models/squeezebert/test_tokenization_squeezebert.py`
**Keywords extracted**: 27

---

## Keyword Index

### `BertTokenizationTest`

Occurrences: 4

Context: ... import require_tokenizers, slow  # Avoid import `BertTokenizationTest` directly as it will run as `test_tokenization_sq...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `SqueezeBert`

Occurrences: 1

Context: ...# Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licens...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `SqueezeBertTokenizationTest`

Occurrences: 1

Context: ...est_tokenization_bert   @require_tokenizers class SqueezeBertTokenizationTest(test_tokenization_bert.BertTokenizationTest):    ...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `SqueezeBertTokenizer`

Occurrences: 3

Context: ...ons under the License.   from transformers import SqueezeBertTokenizer, SqueezeBertTokenizerFast from transformers.testi...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `SqueezeBertTokenizerFast`

Occurrences: 3

Context: ...   from transformers import SqueezeBertTokenizer, SqueezeBertTokenizerFast from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...2)          assert encoded_sentence == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...mpdirname         return SqueezeBertTokenizerFast.from_pretrained(pretrained_name, **kwargs)      @slow     def tes...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     from_pretrained_id = "squeezebert/squeezebert-uncased"      @classme...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...rt/squeezebert-uncased"      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...     @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         pretrained_name = pretra...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_tokenizers, slow  # Avoid import `BertTokenizationTest` dire...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...):     tokenizer_class = SqueezeBertTokenizer     rust_tokenizer_class = SqueezeBertTokenizerFast     test_rust_tokenize...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...e == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert encoded_pair == [tokenizer.cls_to...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...st_tokenizer_class = SqueezeBertTokenizerFast     test_rust_tokenizer = True     from_pretrained_id = "squeezebert/sque...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...ned(pretrained_name, **kwargs)      @slow     def test_sequence_builders(self):         tokenizer = SqueezeBertTokenizer.f...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `test_tokenization_bert`

Occurrences: 3

Context: ...zebert.py::BertTokenizationTest` # together with `test_tokenization_bert.py::BertTokenizationTest`. from ..bert import tes...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `test_tokenization_squeezebert`

Occurrences: 1

Context: ...BertTokenizationTest` directly as it will run as `test_tokenization_squeezebert.py::BertTokenizationTest` # together with `test_t...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nizer, SqueezeBertTokenizerFast from transformers.testing_utils import require_tokenizers, slow  # Avoid import `...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...test_tokenization_bert.BertTokenizationTest):     tokenizer_class = SqueezeBertTokenizer     rust_tokenizer_class =...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...sions and # limitations under the License.   from transformers import SqueezeBertTokenizer, SqueezeBertTokenizer...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ueezeBertTokenizer, SqueezeBertTokenizerFast from transformers.testing_utils import require_tokenizers, slow  # Avoid import `...

[View in documentation](test_tokenization_squeezebert.py_docs.md)

