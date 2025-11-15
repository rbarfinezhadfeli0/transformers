# Keywords: check_tokenizers.py

**File**: `scripts/check_tokenizers.py`
**Keywords extracted**: 41

---

## Keyword Index

### `Counter`

Occurrences: 3

Context: ...from collections import Counter  import datasets  import transformers from transf...

[View in documentation](check_tokenizers.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 10

Context: ... from transformers.tokenization_utils_base import PreTrainedTokenizerBase from transformers.utils import logging   logging....

[View in documentation](check_tokenizers.py_docs.md)

### `SLOW_TO_FAST_CONVERTERS`

Occurrences: 2

Context: ...s from transformers.convert_slow_tokenizer import SLOW_TO_FAST_CONVERTERS from transformers.tokenization_utils_base import ...

[View in documentation](check_tokenizers.py_docs.md)

### `batch_total`

Occurrences: 1

Context: ...ast: PreTrainedTokenizerBase) -> None:     global batch_total     for i in range(len(dataset)):         # premi...

[View in documentation](check_tokenizers.py_docs.md)

### `check_LTR_mark`

Occurrences: 2

Context: ...ver...         return True     return False   def check_LTR_mark(line: str, idx: int, fast: PreTrainedTokenizerBas...

[View in documentation](check_tokenizers.py_docs.md)

### `check_details`

Occurrences: 3

Context: ...200f":         return True     return False   def check_details(     line: str, spm_ids: list[int], tok_ids: list...

[View in documentation](check_tokenizers.py_docs.md)

### `check_diff`

Occurrences: 3

Context: ...tal = 0 perfect = 0 imperfect = 0 wrong = 0   def check_diff(     spm_diff: list[int], tok_diff: list[int], sl...

[View in documentation](check_tokenizers.py_docs.md)

### `checkpoint_names`

Occurrences: 2

Context: ...fast_class) in TOKENIZER_CLASSES.items():         checkpoint_names = list(slow_class.max_model_input_sizes.keys())  ...

[View in documentation](check_tokenizers.py_docs.md)

### `collections`

Occurrences: 1

Context: ...from collections import Counter  import datasets  import transform...

[View in documentation](check_tokenizers.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...t datasets  import transformers from transformers.convert_slow_tokenizer import SLOW_TO_FAST_CONVERTERS from transformers....

[View in documentation](check_tokenizers.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...from collections import Counter  import datasets  import transformers from transformers.convert_sl...

[View in documentation](check_tokenizers.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ... PreTrainedTokenizerBase) -> bool:     enc = fast.encode_plus(line)[0]     offsets = enc.offsets     curr, prev...

[View in documentation](check_tokenizers.py_docs.md)

### `fast_class`

Occurrences: 2

Context: ..._name__ == "__main__":     for name, (slow_class, fast_class) in TOKENIZER_CLASSES.items():         checkpoint...

[View in documentation](check_tokenizers.py_docs.md)

### `fast_ids`

Occurrences: 5

Context: ...lobal total      slow_ids = slow.encode(text)     fast_ids = fast.encode(text)      skip_assert = False     ...

[View in documentation](check_tokenizers.py_docs.md)

### `force_download`

Occurrences: 2

Context: ...    slow = slow_class.from_pretrained(checkpoint, force_download=True)             fast = fast_class.from_pretrain...

[View in documentation](check_tokenizers.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...=================")             slow = slow_class.from_pretrained(checkpoint, force_download=True)             fast...

[View in documentation](check_tokenizers.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ... in SLOW_TO_FAST_CONVERTERS }  dataset = datasets.load_dataset("facebook/xnli", split="test+validation")  # no-s...

[View in documentation](check_tokenizers.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ainedTokenizerBase from transformers.utils import logging   logging.set_verbosity_info()  TOKENIZER_CLASSES...

[View in documentation](check_tokenizers.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ...ems():         checkpoint_names = list(slow_class.max_model_input_sizes.keys())         for checkpoint in checkpoint_name...

[View in documentation](check_tokenizers.py_docs.md)

### `min_width`

Occurrences: 6

Context: ... spms.items() if toks.get(spm_, 0) == si}         min_width = 3         for i in range(last - first - min_wid...

[View in documentation](check_tokenizers.py_docs.md)

### `possible_matches`

Occurrences: 2

Context: ...okens for j in range(min_width)):                 possible_matches = [                     k                     for...

[View in documentation](check_tokenizers.py_docs.md)

### `removable_tokens`

Occurrences: 2

Context: ...     toks = Counter(tok_ids[first:last])          removable_tokens = {spm_ for (spm_, si) in spms.items() if toks.ge...

[View in documentation](check_tokenizers.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info()  TOKENIZER_CLASSES = {     name: (getattr(trans...

[View in documentation](check_tokenizers.py_docs.md)

### `skip_assert`

Occurrences: 3

Context: ...ncode(text)     fast_ids = fast.encode(text)      skip_assert = False     total += 1      if slow_ids != fast_i...

[View in documentation](check_tokenizers.py_docs.md)

### `slow_class`

Occurrences: 3

Context: ...text)   if __name__ == "__main__":     for name, (slow_class, fast_class) in TOKENIZER_CLASSES.items():       ...

[View in documentation](check_tokenizers.py_docs.md)

### `slow_ids`

Occurrences: 5

Context: ... imperfect     global wrong     global total      slow_ids = slow.encode(text)     fast_ids = fast.encode(te...

[View in documentation](check_tokenizers.py_docs.md)

### `spm_diff`

Occurrences: 9

Context: ...= 0 imperfect = 0 wrong = 0   def check_diff(     spm_diff: list[int], tok_diff: list[int], slow: PreTrained...

[View in documentation](check_tokenizers.py_docs.md)

### `spm_id`

Occurrences: 4

Context: ...st exactly the same number of tokens.     for i, (spm_id, tok_id) in enumerate(zip(spm_ids, tok_ids)):    ...

[View in documentation](check_tokenizers.py_docs.md)

### `spm_ids`

Occurrences: 14

Context: ... return False   def check_details(     line: str, spm_ids: list[int], tok_ids: list[int], slow: PreTrainedT...

[View in documentation](check_tokenizers.py_docs.md)

### `spm_reencoded`

Occurrences: 3

Context: ... Barr + ich vs Bar + rich         return True     spm_reencoded = slow.encode(slow.decode(spm_diff))     tok_reen...

[View in documentation](check_tokenizers.py_docs.md)

### `test_string`

Occurrences: 3

Context: ...  print()     print(wrong)     return False   def test_string(slow: PreTrainedTokenizerBase, fast: PreTrainedTo...

[View in documentation](check_tokenizers.py_docs.md)

### `test_tokenizer`

Occurrences: 2

Context: ...kenize(text)}\n{fast.tokenize(text)}"     )   def test_tokenizer(slow: PreTrainedTokenizerBase, fast: PreTrainedTo...

[View in documentation](check_tokenizers.py_docs.md)

### `tok_diff`

Occurrences: 6

Context: ...ng = 0   def check_diff(     spm_diff: list[int], tok_diff: list[int], slow: PreTrainedTokenizerBase, fast: ...

[View in documentation](check_tokenizers.py_docs.md)

### `tok_id`

Occurrences: 4

Context: ...ly the same number of tokens.     for i, (spm_id, tok_id) in enumerate(zip(spm_ids, tok_ids)):         if ...

[View in documentation](check_tokenizers.py_docs.md)

### `tok_ids`

Occurrences: 9

Context: ...check_details(     line: str, spm_ids: list[int], tok_ids: list[int], slow: PreTrainedTokenizerBase, fast: ...

[View in documentation](check_tokenizers.py_docs.md)

### `tok_reencoded`

Occurrences: 2

Context: ...eencoded = slow.encode(slow.decode(spm_diff))     tok_reencoded = fast.encode(fast.decode(spm_diff))     if spm_r...

[View in documentation](check_tokenizers.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... import SLOW_TO_FAST_CONVERTERS from transformers.tokenization_utils_base import PreTrainedTokenizerBase from transformers....

[View in documentation](check_tokenizers.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...llections import Counter  import datasets  import transformers from transformers.convert_slow_tokenizer import S...

[View in documentation](check_tokenizers.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...ounter  import datasets  import transformers from transformers.convert_slow_tokenizer import SLOW_TO_FAST_CONVERTERS from transformers....

[View in documentation](check_tokenizers.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...low_tokenizer import SLOW_TO_FAST_CONVERTERS from transformers.tokenization_utils_base import PreTrainedTokenizerBase from transformers....

[View in documentation](check_tokenizers.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...on_utils_base import PreTrainedTokenizerBase from transformers.utils import logging   logging.set_verbosity_info()  TO...

[View in documentation](check_tokenizers.py_docs.md)

