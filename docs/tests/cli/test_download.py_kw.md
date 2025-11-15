# Keywords: test_download.py

**File**: `tests/cli/test_download.py`
**Keywords extracted**: 12

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025-present, the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_download.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...rch def test_cli_download(cli):     with tempfile.TemporaryDirectory() as tmpdir:         output = cli("download", "hf...

[View in documentation](test_download.py_docs.md)

### `exit_code`

Occurrences: 2

Context: ...tj", "--cache-dir", tmpdir)         assert output.exit_code == 0          # check if the model files are down...

[View in documentation](test_download.py_docs.md)

### `model_dir`

Occurrences: 8

Context: ... the model files are downloaded correctly         model_dir = os.path.join(tmpdir, "models--hf-internal-testi...

[View in documentation](test_download.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... tempfile  from transformers.testing_utils import require_torch   @require_torch def test_cli_download(cli):     ...

[View in documentation](test_download.py_docs.md)

### `set_level`

Occurrences: 1

Context: ...oad_trust_remote(cli, caplog, capsys):     caplog.set_level(100000)     # ^ hack to avoid an issue happening ...

[View in documentation](test_download.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...# limitations under the License. import os import tempfile  from transformers.testing_utils import require_t...

[View in documentation](test_download.py_docs.md)

### `test_cli_download`

Occurrences: 1

Context: ...g_utils import require_torch   @require_torch def test_cli_download(cli):     with tempfile.TemporaryDirectory() as t...

[View in documentation](test_download.py_docs.md)

### `test_cli_download_trust_remote`

Occurrences: 1

Context: ...oin(model_dir, "snapshots"))   @require_torch def test_cli_download_trust_remote(cli, caplog, capsys):     caplog.set_level(100000...

[View in documentation](test_download.py_docs.md)

### `test_dynamic_model_with_tokenizer`

Occurrences: 2

Context: ... "download",                 "hf-internal-testing/test_dynamic_model_with_tokenizer",                 "--trust-remote-code",         ...

[View in documentation](test_download.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nse. import os import tempfile  from transformers.testing_utils import require_torch   @require_torch def test_cl...

[View in documentation](test_download.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nder the License. import os import tempfile  from transformers.testing_utils import require_torch   @require_torch def test_cl...

[View in documentation](test_download.py_docs.md)

