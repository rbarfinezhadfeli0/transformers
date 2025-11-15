# Keywords: test_logging.py

**File**: `tests/utils/test_logging.py`
**Keywords extracted**: 37

---

## Keyword Index

### `CaptureLogger`

Occurrences: 7

Context: ...rt logging from transformers.testing_utils import CaptureLogger, mockenv, mockenv_context from transformers.utils...

[View in documentation](test_logging.py_docs.md)

### `HfArgumentParserTest`

Occurrences: 1

Context: ...disable_progress_bar, enable_progress_bar   class HfArgumentParserTest(unittest.TestCase):     def test_set_level(self):...

[View in documentation](test_logging.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_logging.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rogress_bar   class HfArgumentParserTest(unittest.TestCase):     def test_set_level(self):         logger = ...

[View in documentation](test_logging.py_docs.md)

### `are_progress_bars_disabled`

Occurrences: 3

Context: ...mport unittest  from huggingface_hub.utils import are_progress_bars_disabled  import transformers.models.bart.tokenization_bar...

[View in documentation](test_logging.py_docs.md)

### `current_level`

Occurrences: 3

Context: ...evel = logging.log_levels[env_level_str]          current_level = logging.get_verbosity()         self.assertEqua...

[View in documentation](test_logging.py_docs.md)

### `disable_progress_bar`

Occurrences: 2

Context: ...nv_context from transformers.utils.logging import disable_progress_bar, enable_progress_bar   class HfArgumentParserTest...

[View in documentation](test_logging.py_docs.md)

### `enable_progress_bar`

Occurrences: 2

Context: ...ormers.utils.logging import disable_progress_bar, enable_progress_bar   class HfArgumentParserTest(unittest.TestCase): ...

[View in documentation](test_logging.py_docs.md)

### `env_level`

Occurrences: 3

Context: ...os.getenv("TRANSFORMERS_VERBOSITY", None)         env_level = logging.log_levels[env_level_str]          curr...

[View in documentation](test_logging.py_docs.md)

### `env_level_str`

Occurrences: 3

Context: ...sformers.models.bart.tokenization_bart")          env_level_str = os.getenv("TRANSFORMERS_VERBOSITY", None)      ...

[View in documentation](test_logging.py_docs.md)

### `get_logger`

Occurrences: 5

Context: ...ef test_set_level(self):         logger = logging.get_logger()          # the current default level is logging...

[View in documentation](test_logging.py_docs.md)

### `get_verbosity`

Occurrences: 7

Context: ...is logging.WARNING         level_origin = logging.get_verbosity()          logging.set_verbosity_error()         ...

[View in documentation](test_logging.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...der the License.  import os import unittest  from huggingface_hub.utils import are_progress_bars_disabled  import t...

[View in documentation](test_logging.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...der the License.  import os import unittest  from huggingface_hub.utils import are_progress_bars_disabled  import transfo...

[View in documentation](test_logging.py_docs.md)

### `level_origin`

Occurrences: 5

Context: ... current default level is logging.WARNING         level_origin = logging.get_verbosity()          logging.set_ve...

[View in documentation](test_logging.py_docs.md)

### `log_levels`

Occurrences: 1

Context: ...ERS_VERBOSITY", None)         env_level = logging.log_levels[env_level_str]          current_level = logging.g...

[View in documentation](test_logging.py_docs.md)

### `logging`

Occurrences: 31

Context: ...s.bart.tokenization_bart from transformers import logging from transformers.testing_utils import CaptureLog...

[View in documentation](test_logging.py_docs.md)

### `mockenv_context`

Occurrences: 3

Context: ...mers.testing_utils import CaptureLogger, mockenv, mockenv_context from transformers.utils.logging import disable_pr...

[View in documentation](test_logging.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...  # restore to the original level         logging.set_verbosity(level_origin)      def test_integration(self):   ...

[View in documentation](test_logging.py_docs.md)

### `set_verbosity_debug`

Occurrences: 1

Context: ...evel(), logging.get_verbosity())          logging.set_verbosity_debug()         self.assertEqual(logger.getEffectiveLev...

[View in documentation](test_logging.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...origin = logging.get_verbosity()          logging.set_verbosity_error()         self.assertEqual(logger.getEffectiveLev...

[View in documentation](test_logging.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...evel(), logging.get_verbosity())          logging.set_verbosity_info()         self.assertEqual(logger.getEffectiveLev...

[View in documentation](test_logging.py_docs.md)

### `set_verbosity_warning`

Occurrences: 2

Context: ...evel(), logging.get_verbosity())          logging.set_verbosity_warning()         self.assertEqual(logger.getEffectiveLev...

[View in documentation](test_logging.py_docs.md)

### `test_advisory_warnings`

Occurrences: 1

Context: ...o need to restore as nothing was changed      def test_advisory_warnings(self):         # testing `logger.warning_advice()...

[View in documentation](test_logging.py_docs.md)

### `test_env_invalid_override`

Occurrences: 1

Context: ...env(TRANSFORMERS_VERBOSITY="super-error")     def test_env_invalid_override(self):         # reset for the env var to take ef...

[View in documentation](test_logging.py_docs.md)

### `test_env_override`

Occurrences: 1

Context: ... @mockenv(TRANSFORMERS_VERBOSITY="error")     def test_env_override(self):         # reset for the env var to take ef...

[View in documentation](test_logging.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...     logging.set_verbosity(level_origin)      def test_integration(self):         level_origin = logging.get_verbosi...

[View in documentation](test_logging.py_docs.md)

### `test_set_level`

Occurrences: 1

Context: ... HfArgumentParserTest(unittest.TestCase):     def test_set_level(self):         logger = logging.get_logger()     ...

[View in documentation](test_logging.py_docs.md)

### `test_set_progress_bar_enabled`

Occurrences: 1

Context: ...       self.assertEqual(cl.out, msg + "\n")   def test_set_progress_bar_enabled():     disable_progress_bar()     assert are_prog...

[View in documentation](test_logging.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rom transformers import logging from transformers.testing_utils import CaptureLogger, mockenv, mockenv_context fr...

[View in documentation](test_logging.py_docs.md)

### `tokenization_bart`

Occurrences: 5

Context: ...ss_bars_disabled  import transformers.models.bart.tokenization_bart from transformers import logging from transformer...

[View in documentation](test_logging.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...b.utils import are_progress_bars_disabled  import transformers.models.bart.tokenization_bart from transformers i...

[View in documentation](test_logging.py_docs.md)

### `transformers.models.bart.tokenization_bart`

Occurrences: 5

Context: ...b.utils import are_progress_bars_disabled  import transformers.models.bart.tokenization_bart from transformers import logging from transformer...

[View in documentation](test_logging.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...zation_bart from transformers import logging from transformers.testing_utils import CaptureLogger, mockenv, mockenv_context fr...

[View in documentation](test_logging.py_docs.md)

### `transformers.utils.logging`

Occurrences: 5

Context: ...port CaptureLogger, mockenv, mockenv_context from transformers.utils.logging import disable_progress_bar, enable_progress_bar ...

[View in documentation](test_logging.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... limitations under the License.  import os import unittest  from huggingface_hub.utils import are_progress_b...

[View in documentation](test_logging.py_docs.md)

### `warning_advice`

Occurrences: 3

Context: ...dvisory_warnings(self):         # testing `logger.warning_advice()`         transformers.utils.logging._reset_libr...

[View in documentation](test_logging.py_docs.md)

