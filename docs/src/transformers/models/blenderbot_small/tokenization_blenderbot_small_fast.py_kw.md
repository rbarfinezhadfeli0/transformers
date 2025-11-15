# Keywords: tokenization_blenderbot_small_fast.py

**File**: `src/transformers/models/blenderbot_small/tokenization_blenderbot_small_fast.py`
**Keywords extracted**: 34

---

## Keyword Index

### `BlenderbotSmall`

Occurrences: 3

Context: ...under the License. """Fast tokenization class for BlenderbotSmall."""  from typing import Optional  from tokenizers...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `BlenderbotSmallTokenizer`

Occurrences: 2

Context: ...ogging from .tokenization_blenderbot_small import BlenderbotSmallTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `BlenderbotSmallTokenizerFast`

Occurrences: 2

Context: ..._config_file": "tokenizer_config.json", }   class BlenderbotSmallTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `ByteLevelBPETokenizer`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import ByteLevelBPETokenizer  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...tf-8 # Copyright 2021, The Facebook, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...class for BlenderbotSmall."""  from typing import Optional  from tokenizers import ByteLevelBPETokenizer  fr...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...Tokenizer  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_b...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...kenizer_class = BlenderbotSmallTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 5

Context: ...xt|>",         eos_token="<|endoftext|>",         add_prefix_space=False,         trim_offsets=True,         **kwarg...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...=None,         unk_token="<|endoftext|>",         bos_token="<|endoftext|>",         eos_token="<|endoftext|>...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._ids_0, token_ids_1=None):         output = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if t...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...self.add_prefix_space = add_prefix_space      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         out...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ..._id] + token_ids_1 + [self.eos_token_id]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...xt|>",         bos_token="<|endoftext|>",         eos_token="<|endoftext|>",         add_prefix_space=False, ...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...utput = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport BlenderbotSmallTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_blenderbot_small import Blende...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt",     "tokenizer_config_file": "tok...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...`: List of zeros.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = BlenderbotSmallTokenizer      def __init__(    ...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `tokenization_blenderbot_small`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_blenderbot_small import BlenderbotSmallTokenizer   logger = loggin...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ... tokenizers import ByteLevelBPETokenizer  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...ile": "merges.txt",     "tokenizer_config_file": "tokenizer_config.json", }   class BlenderbotSmallTokenizerFast(Pre...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...ocab.json",     "merges_file": "merges.txt",     "tokenizer_config_file": "tokenizer_config.json", }   class BlenderbotSm...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...erbotSmall."""  from typing import Optional  from tokenizers import ByteLevelBPETokenizer  from ...tokenizatio...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `trim_offsets`

Occurrences: 3

Context: ...ftext|>",         add_prefix_space=False,         trim_offsets=True,         **kwargs,     ):         super().__...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... tokenization class for BlenderbotSmall."""  from typing import Optional  from tokenizers import ByteLevel...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...ocab_file=None,         merges_file=None,         unk_token="<|endoftext|>",         bos_token="<|endoftext|>...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...        Path to the vocabulary file.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Bl...

[View in documentation](tokenization_blenderbot_small_fast.py_docs.md)

