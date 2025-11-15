# Keywords: test_chat.py

**File**: `tests/cli/test_chat.py`
**Keywords extracted**: 16

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_chat.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...def test_save_and_clear_chat():     with tempfile.TemporaryDirectory() as tmp_path:         filename = os.path.join(tm...

[View in documentation](test_chat.py_docs.md)

### `chat_history`

Occurrences: 1

Context: ...     data = json.load(f)             assert data["chat_history"] == [{"role": "user", "content": "hi"}]         ...

[View in documentation](test_chat.py_docs.md)

### `exit_code`

Occurrences: 1

Context: ... output = cli("chat", "--help")     assert output.exit_code == 0     assert "Chat with a model from the comma...

[View in documentation](test_chat.py_docs.md)

### `json`

Occurrences: 3

Context: ...sions and # limitations under the License. import json import os import tempfile  from transformers.cli....

[View in documentation](test_chat.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...arsed = parse_generate_flags(["temperature=0.5", "max_new_tokens=10"])     assert parsed["temperature"] == 0.5    ...

[View in documentation](test_chat.py_docs.md)

### `new_chat_history`

Occurrences: 3

Context: ...mport tempfile  from transformers.cli.chat import new_chat_history, parse_generate_flags, save_chat   def test_help(...

[View in documentation](test_chat.py_docs.md)

### `parse_generate_flags`

Occurrences: 2

Context: ...om transformers.cli.chat import new_chat_history, parse_generate_flags, save_chat   def test_help(cli):     output = cli...

[View in documentation](test_chat.py_docs.md)

### `save_chat`

Occurrences: 2

Context: ...at import new_chat_history, parse_generate_flags, save_chat   def test_help(cli):     output = cli("chat", "-...

[View in documentation](test_chat.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...s under the License. import json import os import tempfile  from transformers.cli.chat import new_chat_histo...

[View in documentation](test_chat.py_docs.md)

### `test_help`

Occurrences: 1

Context: ...at_history, parse_generate_flags, save_chat   def test_help(cli):     output = cli("chat", "--help")     asse...

[View in documentation](test_chat.py_docs.md)

### `test_new_chat_history`

Occurrences: 1

Context: ...  assert data["settings"] == {"foo": "bar"}   def test_new_chat_history():     assert new_chat_history() == []     assert...

[View in documentation](test_chat.py_docs.md)

### `test_parse_generate_flags`

Occurrences: 1

Context: ...= [{"role": "system", "content": "prompt"}]   def test_parse_generate_flags():     parsed = parse_generate_flags(["temperatur...

[View in documentation](test_chat.py_docs.md)

### `test_save_and_clear_chat`

Occurrences: 1

Context: ...el from the command line." in output.output   def test_save_and_clear_chat():     with tempfile.TemporaryDirectory() as tmp_...

[View in documentation](test_chat.py_docs.md)

### `tmp_path`

Occurrences: 2

Context: ...chat():     with tempfile.TemporaryDirectory() as tmp_path:         filename = os.path.join(tmp_path, "chat....

[View in documentation](test_chat.py_docs.md)

### `transformers.cli.chat`

Occurrences: 1

Context: ...ense. import json import os import tempfile  from transformers.cli.chat import new_chat_history, parse_generate_flags, sa...

[View in documentation](test_chat.py_docs.md)

