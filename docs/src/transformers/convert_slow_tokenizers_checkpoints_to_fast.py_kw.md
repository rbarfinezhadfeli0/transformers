# Keywords: convert_slow_tokenizers_checkpoints_to_fast.py

**File**: `src/transformers/convert_slow_tokenizers_checkpoints_to_fast.py`
**Keywords extracted**: 42

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 1

Context: ... Llama tokenizer     name: getattr(transformers, "LlamaTokenizerFast" if name == "Phi3Tokenizer" else name + "Fast")  ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `Path`

Occurrences: 4

Context: ...""  import argparse import os from pathlib import Path  import transformers  from .convert_slow_tokenize...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `SLOW_TO_FAST_CONVERTERS`

Occurrences: 2

Context: ...transformers  from .convert_slow_tokenizer import SLOW_TO_FAST_CONVERTERS from .utils import logging   logging.set_verbosit...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...izer_name not in TOKENIZER_CLASSES:         raise ValueError(f"Unrecognized tokenizer name, should be one of {...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--dump_path", default=None, type=str, r...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `add_prefix`

Occurrences: 8

Context: ...lass = TOKENIZER_CLASSES[tokenizer_name]          add_prefix = True         if checkpoint_name is None:       ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...on format of the `tokenizers` library)"""  import argparse import os from pathlib import Path  import transf...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `checkpoint_directory`

Occurrences: 2

Context: ...            if "/" in checkpoint:                 checkpoint_directory, checkpoint_prefix_name = checkpoint.split("/")  ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `checkpoint_name`

Occurrences: 5

Context: ...f convert_slow_checkpoint_to_fast(tokenizer_name, checkpoint_name, dump_path, force_download):     if tokenizer_nam...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `checkpoint_names`

Occurrences: 4

Context: ...e         if checkpoint_name is None:             checkpoint_names = list(tokenizer_class.max_model_input_sizes.keys...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `checkpoint_prefix_name`

Occurrences: 8

Context: ...checkpoint:                 checkpoint_directory, checkpoint_prefix_name = checkpoint.split("/")                 dump_path...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `convert_slow_checkpoint_to_fast`

Occurrences: 2

Context: ...)     for name in SLOW_TO_FAST_CONVERTERS }   def convert_slow_checkpoint_to_fast(tokenizer_name, checkpoint_name, dump_path, force...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...m pathlib import Path  import transformers  from .convert_slow_tokenizer import SLOW_TO_FAST_CONVERTERS from .utils import...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `dump_path`

Occurrences: 10

Context: ...eckpoint_to_fast(tokenizer_name, checkpoint_name, dump_path, force_download):     if tokenizer_name is not No...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `dump_path_full`

Occurrences: 9

Context: ...efix_name = checkpoint.split("/")                 dump_path_full = os.path.join(dump_path, checkpoint_directory)  ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `file_name`

Occurrences: 4

Context: ...o(f"=> File names {file_names}")              for file_name in file_names:                 if not file_name.e...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `file_names`

Occurrences: 3

Context: ...fix_name}, add_prefix {add_prefix}")              file_names = tokenizer.save_pretrained(                 dump...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...ned_vocab_files_map.values())[0]:                 file_path = list(tokenizer.pretrained_vocab_files_map.value...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `filename_prefix`

Occurrences: 1

Context: ...             dump_path_full, legacy_format=False, filename_prefix=checkpoint_prefix_name             )             ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `force_download`

Occurrences: 5

Context: ..._fast(tokenizer_name, checkpoint_name, dump_path, force_download):     if tokenizer_name is not None and tokenizer...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...tokenizer             tokenizer = tokenizer_class.from_pretrained(checkpoint, force_download=force_download)       ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...   logging.set_verbosity_info()  logger = logging.get_logger(__name__)   TOKENIZER_CLASSES = {     # Phi3 uses...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `legacy_format`

Occurrences: 1

Context: ....save_pretrained(                 dump_path_full, legacy_format=False, filename_prefix=checkpoint_prefix_name    ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `logging`

Occurrences: 3

Context: ...import SLOW_TO_FAST_CONVERTERS from .utils import logging   logging.set_verbosity_info()  logger = logging....

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ...          checkpoint_names = list(tokenizer_class.max_model_input_sizes.keys())         else:             checkpoint_name...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `next_char`

Occurrences: 2

Context: ...iles_map.values())[0][checkpoint]                 next_char = file_path.split(checkpoint)[-1][0]             ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e-download checkpoints.",     )     args = parser.parse_args()      convert_slow_checkpoint_to_fast(args.token...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...zers` library)"""  import argparse import os from pathlib import Path  import transformers  from .convert_s...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 2

Context: ...x}")              if checkpoint in list(tokenizer.pretrained_vocab_files_map.values())[0]:                 file_path = list(to...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `relative_to`

Occurrences: 1

Context: ...                   Path(dump_path_full).resolve().relative_to(Path(dump_path).resolve())                 except...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...add_prefix}")              file_names = tokenizer.save_pretrained(                 dump_path_full, legacy_format=Fa...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...T_CONVERTERS from .utils import logging   logging.set_verbosity_info()  logger = logging.get_logger(__name__)   TOKENI...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...ment(         "--force_download",         action="store_true",         help="Re-download checkpoints.",     ) ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `tokenizer_class`

Occurrences: 5

Context: ...   for tokenizer_name in tokenizer_names:         tokenizer_class = TOKENIZER_CLASSES[tokenizer_name]          add_...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `tokenizer_name`

Occurrences: 10

Context: ...ONVERTERS }   def convert_slow_checkpoint_to_fast(tokenizer_name, checkpoint_name, dump_path, force_download):    ...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `tokenizer_names`

Occurrences: 4

Context: ...ys())}.")      if tokenizer_name is None:         tokenizer_names = TOKENIZER_CLASSES     else:         tokenizer_n...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...gparse import os from pathlib import Path  import transformers  from .convert_slow_tokenizer import SLOW_TO_FAST...

[View in documentation](convert_slow_tokenizers_checkpoints_to_fast.py_docs.md)

