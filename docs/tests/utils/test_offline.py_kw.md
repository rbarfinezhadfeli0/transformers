# Keywords: test_offline.py

**File**: `tests/utils/test_offline.py`
**Keywords extracted**: 34

---

## Keyword Index

### `AutoModel`

Occurrences: 2

Context: ...elf):         load = """ from transformers import AutoModel         """         run = """ mname = "hf-interna...

[View in documentation](test_offline.py_docs.md)

### `BertConfig`

Occurrences: 9

Context: ...ort sys import unittest  from transformers import BertConfig, BertModel, BertTokenizer, pipeline from transfor...

[View in documentation](test_offline.py_docs.md)

### `BertModel`

Occurrences: 9

Context: ...rt unittest  from transformers import BertConfig, BertModel, BertTokenizer, pipeline from transformers.testin...

[View in documentation](test_offline.py_docs.md)

### `BertTokenizer`

Occurrences: 8

Context: ...  from transformers import BertConfig, BertModel, BertTokenizer, pipeline from transformers.testing_utils import ...

[View in documentation](test_offline.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_offline.py_docs.md)

### `OfflineTests`

Occurrences: 1

Context: ..._utils import TestCasePlus, require_torch   class OfflineTests(TestCasePlus):     @require_torch     @unittest.s...

[View in documentation](test_offline.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...socket def offline_socket(*args, **kwargs): raise RuntimeError("Offline mode is enabled, we shouldn't access int...

[View in documentation](test_offline.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ..., pipeline from transformers.testing_utils import TestCasePlus, require_torch   class OfflineTests(TestCasePlus)...

[View in documentation](test_offline.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...socket def offline_socket(*args, **kwargs): raise ValueError("Offline mode is enabled") socket.socket = offlin...

[View in documentation](test_offline.py_docs.md)

### `_execute_with_env`

Occurrences: 12

Context: ...ls it to use local files         stdout, _ = self._execute_with_env(load, run, mock, TRANSFORMERS_OFFLINE="1")       ...

[View in documentation](test_offline.py_docs.md)

### `capture_output`

Occurrences: 1

Context: ...t = subprocess.run(cmd, env=new_env, check=False, capture_output=True)          # Check execution         if shoul...

[View in documentation](test_offline.py_docs.md)

### `from_pretrained`

Occurrences: 19

Context: ..."hf-internal-testing/tiny-random-bert" BertConfig.from_pretrained(mname) BertModel.from_pretrained(mname) BertToken...

[View in documentation](test_offline.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...]          # Configure env         new_env = self.get_env()         new_env.update(env)          # Run comm...

[View in documentation](test_offline.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...""         load = "from transformers.utils import is_offline_mode"         run = "print(is_offline_mode())"        ...

[View in documentation](test_offline.py_docs.md)

### `new_env`

Occurrences: 3

Context: ....join(commands)]          # Configure env         new_env = self.get_env()         new_env.update(env)     ...

[View in documentation](test_offline.py_docs.md)

### `offline_socket`

Occurrences: 8

Context: ...        """          mock = """ import socket def offline_socket(*args, **kwargs): raise RuntimeError("Offline mod...

[View in documentation](test_offline.py_docs.md)

### `pipeline`

Occurrences: 10

Context: ...mers import BertConfig, BertModel, BertTokenizer, pipeline from transformers.testing_utils import TestCasePl...

[View in documentation](test_offline.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...m transformers.testing_utils import TestCasePlus, require_torch   class OfflineTests(TestCasePlus):     @require_...

[View in documentation](test_offline.py_docs.md)

### `should_fail`

Occurrences: 5

Context: ...        # self._execute_with_env(load, mock, run, should_fail=True, TRANSFORMERS_OFFLINE="0")          # should...

[View in documentation](test_offline.py_docs.md)

### `socket`

Occurrences: 20

Context: ...er segments          # this must be loaded before socket.socket is monkey-patched         load = """ from ...

[View in documentation](test_offline.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...ions and # limitations under the License.  import subprocess import sys import unittest  from transformers imp...

[View in documentation](test_offline.py_docs.md)

### `test_dynamic_model`

Occurrences: 1

Context: ...""         run = """ mname = "hf-internal-testing/test_dynamic_model" AutoModel.from_pretrained(mname, trust_remote_co...

[View in documentation](test_offline.py_docs.md)

### `test_is_offline_mode`

Occurrences: 1

Context: ...        self.assertIn("success", stdout)      def test_is_offline_mode(self):         """         Test `_is_offline_mode...

[View in documentation](test_offline.py_docs.md)

### `test_offline_mode`

Occurrences: 1

Context: ...matt/ydshieh, this test needs to be fixed     def test_offline_mode(self):         # this test is a bit tricky since ...

[View in documentation](test_offline.py_docs.md)

### `test_offline_mode_no_internet`

Occurrences: 1

Context: ...In("success", stdout)      @require_torch     def test_offline_mode_no_internet(self):         # python one-liner segments       ...

[View in documentation](test_offline.py_docs.md)

### `test_offline_mode_pipeline_exception`

Occurrences: 1

Context: ...In("success", stdout)      @require_torch     def test_offline_mode_pipeline_exception(self):         load = """ from transformers impor...

[View in documentation](test_offline.py_docs.md)

### `test_offline_mode_sharded_checkpoint`

Occurrences: 1

Context: ...In("success", stdout)      @require_torch     def test_offline_mode_sharded_checkpoint(self):         # this test is a bit tricky since ...

[View in documentation](test_offline.py_docs.md)

### `test_offline_model_dynamic_model`

Occurrences: 1

Context: ...("\n", ""),         )      @require_torch     def test_offline_model_dynamic_model(self):         load = """ from transformers impor...

[View in documentation](test_offline.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tModel, BertTokenizer, pipeline from transformers.testing_utils import TestCasePlus, require_torch   class Offlin...

[View in documentation](test_offline.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...mport subprocess import sys import unittest  from transformers import BertConfig, BertModel, BertTokenizer, pipe...

[View in documentation](test_offline.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rtConfig, BertModel, BertTokenizer, pipeline from transformers.testing_utils import TestCasePlus, require_torch   class Offlin...

[View in documentation](test_offline.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...FFLINE env vars)         """         load = "from transformers.utils import is_offline_mode"         run = "print(is_o...

[View in documentation](test_offline.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...t_dynamic_model" AutoModel.from_pretrained(mname, trust_remote_code=True) print("success")         """          # bas...

[View in documentation](test_offline.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License.  import subprocess import sys import unittest  from transformers import BertConfig, BertModel, ...

[View in documentation](test_offline.py_docs.md)

