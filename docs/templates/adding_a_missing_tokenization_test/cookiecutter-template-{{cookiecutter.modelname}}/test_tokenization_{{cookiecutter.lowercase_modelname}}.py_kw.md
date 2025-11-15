# Keywords: test_tokenization_{{cookiecutter.lowercase_modelname}}.py

**File**: `templates/adding_a_missing_tokenization_test/cookiecutter-template-{{cookiecutter.modelname}}/test_tokenization_{{cookiecutter.lowercase_modelname}}.py`
**Keywords extracted**: 23

---

## Keyword Index

### `NotImplementedError`

Occurrences: 1

Context: ...tUp(self):         super().setUp()          raise NotImplementedError(             "Here you have to implement the savi...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...}}TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     {% if cookiecutter.has_slow_class == "True"...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `TokenizationTest`

Occurrences: 1

Context: ...dif -%} class {{cookiecutter.camelcase_modelname}}TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     {% ...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `TokenizerFast`

Occurrences: 3

Context: ...e}}Tokenizer, {{cookiecutter.camelcase_modelname}}TokenizerFast {% elif  cookiecutter.has_slow_class == "True" -%...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 6

Context: ...okenizers from ...test_tokenization_common import TokenizerTesterMixin   @require_sentencepiece @require_tokenizers {% e...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `camelcase_modelname`

Occurrences: 7

Context: ...True" -%} from transformers import {{cookiecutter.camelcase_modelname}}Tokenizer, {{cookiecutter.camelcase_modelname}}T...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `has_fast_class`

Occurrences: 5

Context: ...cutter.has_slow_class == "True" and  cookiecutter.has_fast_class == "True" -%} from transformers import {{cookiecu...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `has_slow_class`

Occurrences: 3

Context: ...enizer. """   import unittest  {% if cookiecutter.has_slow_class == "True" and  cookiecutter.has_fast_class == "Tr...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ..."True" -%} from transformers.testing_utils import require_sentencepiece, require_tokenizers from ...test_tokenization_com...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers from ...test_tokenization_common import Tokenizer...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ... if cookiecutter.has_fast_class == "True" -%}     rust_tokenizer_class = {{cookiecutter.camelcase_modelname}}TokenizerFa...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...n` if other attributes need to be changed     def setUp(self):         super().setUp()          raise Not...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `slow_tokenizer_use_sentencepiece`

Occurrences: 3

Context: ...cutter.has_fast_class == "True" and  cookiecutter.slow_tokenizer_use_sentencepiece == "True" -%} from transformers.testing_utils imp...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...okiecutter.camelcase_modelname}}TokenizerFast     test_rust_tokenizer = True     {% else -%}     rust_tokenizer_class =...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...low_tokenizer_use_sentencepiece == "True" -%}     test_sentencepiece = True     {% endif -%}     # TODO: Check in `Tok...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 2

Context: ...{{cookiecutter.camelcase_modelname}}Tokenizer     test_slow_tokenizer = True     {% else -%}     tokenizer_class = None...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `test_tokenization_common`

Occurrences: 4

Context: ...require_sentencepiece, require_tokenizers from ...test_tokenization_common import TokenizerTesterMixin   @require_sentencepi...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `testing_utils`

Occurrences: 3

Context: ...use_sentencepiece == "True" -%} from transformers.testing_utils import require_sentencepiece, require_tokenizers ...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ... if cookiecutter.has_slow_class == "True" -%}     tokenizer_class = {{cookiecutter.camelcase_modelname}}Tokenizer  ...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...d  cookiecutter.has_fast_class == "True" -%} from transformers import {{cookiecutter.camelcase_modelname}}Tokeni...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `transformers.testing_utils`

Occurrences: 3

Context: ...ow_tokenizer_use_sentencepiece == "True" -%} from transformers.testing_utils import require_sentencepiece, require_tokenizers ...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...{cookiecutter.modelname}} tokenizer. """   import unittest  {% if cookiecutter.has_slow_class == "True" and ...

[View in documentation](test_tokenization_{{cookiecutter.lowercase_modelname}}.py_docs.md)

