# Keywords: test_attention_visualizer.py

**File**: `tests/utils/test_attention_visualizer.py`
**Keywords extracted**: 26

---

## Keyword Index

### `AttentionMaskVisualizer`

Occurrences: 6

Context: ...om transformers.utils.attention_visualizer import AttentionMaskVisualizer   ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")   def _...

[View in documentation](test_attention_visualizer.py_docs.md)

### `AttentionMaskVisualizerTester`

Occurrences: 1

Context: ... in s.split("\n")).strip()   @require_torch class AttentionMaskVisualizerTester(unittest.TestCase):     """Test suite for Attenti...

[View in documentation](test_attention_visualizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_attention_visualizer.py_docs.md)

### `LlamaModel`

Occurrences: 1

Context: ...mespace_meta-llama_repo_name_Llama-2-7b-hf\033[0m LlamaModel                                              ## #...

[View in documentation](test_attention_visualizer.py_docs.md)

### `PaliGemma`

Occurrences: 1

Context: ...lf):         """Test AttentionMaskVisualizer with PaliGemma multimodal model"""         model_name = "hf-inte...

[View in documentation](test_attention_visualizer.py_docs.md)

### `PaliGemmaModel`

Occurrences: 1

Context: ...space_google_repo_name_paligemma-3b-pt-224\033[0m PaliGemmaModel                                                  ...

[View in documentation](test_attention_visualizer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...orch class AttentionMaskVisualizerTester(unittest.TestCase):     """Test suite for AttentionMaskVisualizer""...

[View in documentation](test_attention_visualizer.py_docs.md)

### `_normalize`

Occurrences: 5

Context: ...r   ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")   def _normalize(s: str) -> str:     # drop ANSI (colors may be di...

[View in documentation](test_attention_visualizer.py_docs.md)

### `_print`

Occurrences: 4

Context: ...         orig_print = builtins.print          def _print(*args, **kwargs):             kwargs.setdefault("...

[View in documentation](test_attention_visualizer.py_docs.md)

### `attention_visualizer`

Occurrences: 1

Context: ...read_token, require_torch from transformers.utils.attention_visualizer import AttentionMaskVisualizer   ANSI_RE = re.com...

[View in documentation](test_attention_visualizer.py_docs.md)

### `builtins`

Occurrences: 7

Context: ...ions and # limitations under the License.  import builtins import io import re import unittest  from transfo...

[View in documentation](test_attention_visualizer.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...ig_print         output = buf.getvalue()          expected_output = """ ###########################################...

[View in documentation](test_attention_visualizer.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...ace_google_repo_name_paligemma-3b-pt-224"         input_text = "<img> What is in this image?"          buf = i...

[View in documentation](test_attention_visualizer.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...alizer with PaliGemma multimodal model"""         model_name = "hf-internal-testing/namespace_google_repo_name...

[View in documentation](test_attention_visualizer.py_docs.md)

### `namespace_google_repo_name_paligemma`

Occurrences: 2

Context: ...odel"""         model_name = "hf-internal-testing/namespace_google_repo_name_paligemma-3b-pt-224"         input_text = "<img> What is in...

[View in documentation](test_attention_visualizer.py_docs.md)

### `namespace_meta`

Occurrences: 2

Context: ...odel"""         model_name = "hf-internal-testing/namespace_meta-llama_repo_name_Llama-2-7b-hf"         input_text...

[View in documentation](test_attention_visualizer.py_docs.md)

### `orig_print`

Occurrences: 6

Context: ...this image?"          buf = io.StringIO()         orig_print = builtins.print          def _print(*args, **kwa...

[View in documentation](test_attention_visualizer.py_docs.md)

### `require_read_token`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import require_read_token, require_torch from transformers.utils.attention_...

[View in documentation](test_attention_visualizer.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sformers.testing_utils import require_read_token, require_torch from transformers.utils.attention_visualizer impo...

[View in documentation](test_attention_visualizer.py_docs.md)

### `test_llama_text_only_visualization`

Occurrences: 1

Context: ...xpected_output))      @require_read_token     def test_llama_text_only_visualization(self):         """Test AttentionMaskVisualizer wi...

[View in documentation](test_attention_visualizer.py_docs.md)

### `test_paligemma_multimodal_visualization`

Occurrences: 1

Context: ...askVisualizer"""      @require_read_token     def test_paligemma_multimodal_visualization(self):         """Test AttentionMaskVisualizer wi...

[View in documentation](test_attention_visualizer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t io import re import unittest  from transformers.testing_utils import require_read_token, require_torch from tra...

[View in documentation](test_attention_visualizer.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...2m■\033[0m: i == j (diagonal)   \033[93m■\033[0m: token_type_ids               Attention Matrix     \033[93m'<imag...

[View in documentation](test_attention_visualizer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...uiltins import io import re import unittest  from transformers.testing_utils import require_read_token, require_torch from tra...

[View in documentation](test_attention_visualizer.py_docs.md)

### `transformers.utils.attention_visualizer`

Occurrences: 1

Context: ...ils import require_read_token, require_torch from transformers.utils.attention_visualizer import AttentionMaskVisualizer   ANSI_RE = re.com...

[View in documentation](test_attention_visualizer.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ense.  import builtins import io import re import unittest  from transformers.testing_utils import require_r...

[View in documentation](test_attention_visualizer.py_docs.md)

