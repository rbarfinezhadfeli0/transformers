# Keywords: tokenization_parakeet_fast.py

**File**: `src/transformers/models/parakeet/tokenization_parakeet_fast.py`
**Keywords extracted**: 15

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...the License.  import itertools from typing import Optional, Union  from ...tokenization_utils_fast import Pr...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `ParakeetTokenizerFast`

Occurrences: 2

Context: ...utils_fast import PreTrainedTokenizerFast   class ParakeetTokenizerFast(PreTrainedTokenizerFast):     """     Inherits al...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...al, Union  from ...tokenization_utils_fast import PreTrainedTokenizerFast   class ParakeetTokenizerFast(PreTrainedTokenizer...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `_decode`

Occurrences: 3

Context: ...ormation regarding those methods,     except for `_decode` which is overridden to adapt it to CTC decoding:...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 3

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         group_tokens: boo...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `group_tokens`

Occurrences: 2

Context: ...kenization_spaces: Optional[bool] = None,         group_tokens: bool = True,         **kwargs,     ) -> str:    ...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import itertools from typing import Optional, Union  from ...token...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... = [token for token in token_ids if token != self.pad_token_id]          return super()._decode(             tok...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...        token_ids: Union[int, list[int]],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `token_group`

Occurrences: 2

Context: ...        if group_tokens:             token_ids = [token_group[0] for token_group in itertools.groupby(token_ids...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `token_ids`

Occurrences: 10

Context: ...n     """      def _decode(         self,         token_ids: Union[int, list[int]],         skip_special_toke...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...tools from typing import Optional, Union  from ...tokenization_utils_fast import PreTrainedTokenizerFast   class ParakeetTo...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tations under the License.  import itertools from typing import Optional, Union  from ...tokenization_util...

[View in documentation](tokenization_parakeet_fast.py_docs.md)

