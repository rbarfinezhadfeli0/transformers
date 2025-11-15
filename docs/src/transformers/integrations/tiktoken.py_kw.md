# Keywords: tiktoken.py

**File**: `src/transformers/integrations/tiktoken.py`
**Keywords extracted**: 25

---

## Keyword Index

### `ImportError`

Occurrences: 1

Context: ...._mergeable_ranks, save_file_absolute)     except ImportError:         raise ValueError("`tiktoken` is required...

[View in documentation](tiktoken.py_docs.md)

### `Path`

Occurrences: 2

Context: ...from pathlib import Path from typing import Any  from transformers.convert...

[View in documentation](tiktoken.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...   """     Converts given `tiktoken` encoding to `PretrainedTokenizerFast` and saves the configuration of converted tokeniz...

[View in documentation](tiktoken.py_docs.md)

### `TIKTOKEN_VOCAB_FILE`

Occurrences: 2

Context: ... from transformers.tokenization_utils_fast import TIKTOKEN_VOCAB_FILE, TOKENIZER_FILE   def convert_tiktoken_to_fast(en...

[View in documentation](tiktoken.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ...  from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.tokenization_utils_fast import ...

[View in documentation](tiktoken.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...e_absolute)     except ImportError:         raise ValueError("`tiktoken` is required to save a `tiktoken` file...

[View in documentation](tiktoken.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...le=save_file_absolute, pattern=encoding._pat_str, additional_special_tokens=encoding._special_tokens     ).converted()     to...

[View in documentation](tiktoken.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...rt Path from typing import Any  from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.tokeni...

[View in documentation](tiktoken.py_docs.md)

### `convert_tiktoken_to_fast`

Occurrences: 1

Context: ... import TIKTOKEN_VOCAB_FILE, TOKENIZER_FILE   def convert_tiktoken_to_fast(encoding: Any, output_dir: str):     """     Conv...

[View in documentation](tiktoken.py_docs.md)

### `dump_tiktoken_bpe`

Occurrences: 2

Context: ...rt get_encoding         from tiktoken.load import dump_tiktoken_bpe          if isinstance(encoding, str):           ...

[View in documentation](tiktoken.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...utput_dir = Path(output_dir)     output_dir.mkdir(exist_ok=True)      save_file = output_dir / "tiktoken" / ...

[View in documentation](tiktoken.py_docs.md)

### `get_encoding`

Occurrences: 3

Context: ...kenizer will be loaded with             `tiktoken.get_encoding(encoding)`.         output_dir (`str`):          ...

[View in documentation](tiktoken.py_docs.md)

### `output_dir`

Occurrences: 7

Context: ...ILE   def convert_tiktoken_to_fast(encoding: Any, output_dir: str):     """     Converts given `tiktoken` enco...

[View in documentation](tiktoken.py_docs.md)

### `output_file_absolute`

Occurrences: 2

Context: ...ave_file_absolute = str(save_file.absolute())     output_file_absolute = str(tokenizer_file.absolute())      try:       ...

[View in documentation](tiktoken.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...from pathlib import Path from typing import Any  from transfor...

[View in documentation](tiktoken.py_docs.md)

### `save_file`

Occurrences: 2

Context: ...put_dir)     output_dir.mkdir(exist_ok=True)      save_file = output_dir / "tiktoken" / TIKTOKEN_VOCAB_FILE  ...

[View in documentation](tiktoken.py_docs.md)

### `save_file_absolute`

Occurrences: 3

Context: ...tokenizer_file = output_dir / TOKENIZER_FILE      save_file_absolute = str(save_file.absolute())     output_file_absol...

[View in documentation](tiktoken.py_docs.md)

### `tiktoken`

Occurrences: 10

Context: ...ny, output_dir: str):     """     Converts given `tiktoken` encoding to `PretrainedTokenizerFast` and saves ...

[View in documentation](tiktoken.py_docs.md)

### `tiktoken.load`

Occurrences: 1

Context: ...   from tiktoken import get_encoding         from tiktoken.load import dump_tiktoken_bpe          if isinstance(e...

[View in documentation](tiktoken.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...enizer import TikTokenConverter from transformers.tokenization_utils_fast import TIKTOKEN_VOCAB_FILE, TOKENIZER_FILE   def ...

[View in documentation](tiktoken.py_docs.md)

### `tokenizer_file`

Occurrences: 2

Context: ...output_dir / "tiktoken" / TIKTOKEN_VOCAB_FILE     tokenizer_file = output_dir / TOKENIZER_FILE      save_file_abso...

[View in documentation](tiktoken.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ... pathlib import Path from typing import Any  from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.tokeni...

[View in documentation](tiktoken.py_docs.md)

### `transformers.tokenization_utils_fast`

Occurrences: 1

Context: ...vert_slow_tokenizer import TikTokenConverter from transformers.tokenization_utils_fast import TIKTOKEN_VOCAB_FILE, TOKENIZER_FILE   def ...

[View in documentation](tiktoken.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from pathlib import Path from typing import Any  from transformers.convert_slow_tokeni...

[View in documentation](tiktoken.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...n`.")      tokenizer = TikTokenConverter(         vocab_file=save_file_absolute, pattern=encoding._pat_str, ad...

[View in documentation](tiktoken.py_docs.md)

