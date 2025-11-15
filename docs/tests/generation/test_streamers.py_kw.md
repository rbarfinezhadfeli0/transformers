# Keywords: test_streamers.py

**File**: `tests/generation/test_streamers.py`
**Keywords extracted**: 59

---

## Keyword Index

### `AsyncStreamerTester`

Occurrences: 1

Context: ...ch @pytest.mark.asyncio(loop_scope="class") class AsyncStreamerTester(unittest.IsolatedAsyncioTestCase):     async def ...

[View in documentation](test_streamers.py_docs.md)

### `AsyncTextIteratorStreamer`

Occurrences: 3

Context: ...ch  import pytest  from transformers import (     AsyncTextIteratorStreamer,     AutoTokenizer,     TextIteratorStreamer,    ...

[View in documentation](test_streamers.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 8

Context: ...):     import torch      from transformers import AutoModelForCausalLM   @require_torch class StreamerTester(unittest.Te...

[View in documentation](test_streamers.py_docs.md)

### `AutoTokenizer`

Occurrences: 8

Context: ...rmers import (     AsyncTextIteratorStreamer,     AutoTokenizer,     TextIteratorStreamer,     TextStreamer,     ...

[View in documentation](test_streamers.py_docs.md)

### `CaptureStdout`

Occurrences: 4

Context: ...ailable, ) from transformers.testing_utils import CaptureStdout, require_torch, torch_device from transformers.ut...

[View in documentation](test_streamers.py_docs.md)

### `Empty`

Occurrences: 2

Context: ...r the License.  import unittest from queue import Empty from threading import Thread from unittest.mock i...

[View in documentation](test_streamers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_streamers.py_docs.md)

### `IsolatedAsyncioTestCase`

Occurrences: 1

Context: ...scope="class") class AsyncStreamerTester(unittest.IsolatedAsyncioTestCase):     async def test_async_iterator_streamer_matc...

[View in documentation](test_streamers.py_docs.md)

### `StreamerTester`

Occurrences: 1

Context: ...mport AutoModelForCausalLM   @require_torch class StreamerTester(unittest.TestCase):     def test_text_streamer_ma...

[View in documentation](test_streamers.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...LM   @require_torch class StreamerTester(unittest.TestCase):     def test_text_streamer_matches_non_streamin...

[View in documentation](test_streamers.py_docs.md)

### `TextIteratorStreamer`

Occurrences: 3

Context: ...AsyncTextIteratorStreamer,     AutoTokenizer,     TextIteratorStreamer,     TextStreamer,     is_torch_available, ) from...

[View in documentation](test_streamers.py_docs.md)

### `TextStreamer`

Occurrences: 4

Context: ...     AutoTokenizer,     TextIteratorStreamer,     TextStreamer,     is_torch_available, ) from transformers.test...

[View in documentation](test_streamers.py_docs.md)

### `Thread`

Occurrences: 5

Context: ...est from queue import Empty from threading import Thread from unittest.mock import patch  import pytest  f...

[View in documentation](test_streamers.py_docs.md)

### `TimeoutError`

Occurrences: 2

Context: ...The streamer will timeout after 0.001 seconds, so TimeoutError will be raised         with self.assertRaises(Tim...

[View in documentation](test_streamers.py_docs.md)

### `_get_library_root_logger`

Occurrences: 2

Context: ...rch_device from transformers.utils.logging import _get_library_root_logger  from ..test_modeling_common import ids_tensor   ...

[View in documentation](test_streamers.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...1, 5), device=torch_device).long() * model.config.bos_token_id          root = _get_library_root_logger()       ...

[View in documentation](test_streamers.py_docs.md)

### `decode_kwargs`

Occurrences: 1

Context: ...e_kwargs(self):         # Tests that we can pass `decode_kwargs` to the streamer to control how the tokens are de...

[View in documentation](test_streamers.py_docs.md)

### `do_sample`

Occurrences: 11

Context: ...ds = model.generate(input_ids, max_new_tokens=10, do_sample=False)         greedy_text = tokenizer.decode(gre...

[View in documentation](test_streamers.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...ndom-gpt2").to(torch_device)         model.config.eos_token_id = -1          input_ids = ids_tensor((1, 5), voca...

[View in documentation](test_streamers.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...treaming(self):         tokenizer = AutoTokenizer.from_pretrained("hf-internal-testing/tiny-random-gpt2")         m...

[View in documentation](test_streamers.py_docs.md)

### `generation_kwargs`

Occurrences: 8

Context: ...treamer = TextIteratorStreamer(tokenizer)         generation_kwargs = {"input_ids": input_ids, "max_new_tokens": 10, ...

[View in documentation](test_streamers.py_docs.md)

### `greedy_ids`

Occurrences: 8

Context: ...model.config.vocab_size).to(torch_device)         greedy_ids = model.generate(input_ids, max_new_tokens=10, do...

[View in documentation](test_streamers.py_docs.md)

### `greedy_text`

Occurrences: 6

Context: ..._ids, max_new_tokens=10, do_sample=False)         greedy_text = tokenizer.decode(greedy_ids[0])          with C...

[View in documentation](test_streamers.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...y_root_logger  from ..test_modeling_common import ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_streamers.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...)         model.config.eos_token_id = -1          input_ids = ids_tensor((1, 5), vocab_size=model.config.voca...

[View in documentation](test_streamers.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...,     TextIteratorStreamer,     TextStreamer,     is_torch_available, ) from transformers.testing_utils import Capture...

[View in documentation](test_streamers.py_docs.md)

### `loop_scope`

Occurrences: 1

Context: ...+= new_text   @require_torch @pytest.mark.asyncio(loop_scope="class") class AsyncStreamerTester(unittest.Isola...

[View in documentation](test_streamers.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ...e)         greedy_ids = model.generate(input_ids, max_new_tokens=10, do_sample=False)         greedy_text = tokeni...

[View in documentation](test_streamers.py_docs.md)

### `new_greedy_ids`

Occurrences: 2

Context: ..._ids, max_new_tokens=10, do_sample=False)         new_greedy_ids = greedy_ids[:, input_ids.shape[1] :]         new...

[View in documentation](test_streamers.py_docs.md)

### `new_greedy_text`

Occurrences: 2

Context: ...ids = greedy_ids[:, input_ids.shape[1] :]         new_greedy_text = tokenizer.decode(new_greedy_ids[0])          wi...

[View in documentation](test_streamers.py_docs.md)

### `new_text`

Occurrences: 8

Context: ...ad.start()         streamer_text = ""         for new_text in streamer:             streamer_text += new_tex...

[View in documentation](test_streamers.py_docs.md)

### `patch`

Occurrences: 2

Context: ...threading import Thread from unittest.mock import patch  import pytest  from transformers import (     As...

[View in documentation](test_streamers.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt Thread from unittest.mock import patch  import pytest  from transformers import (     AsyncTextIterator...

[View in documentation](test_streamers.py_docs.md)

### `queue`

Occurrences: 1

Context: ...itations under the License.  import unittest from queue import Empty from threading import Thread from un...

[View in documentation](test_streamers.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... transformers.testing_utils import CaptureStdout, require_torch, torch_device from transformers.utils.logging imp...

[View in documentation](test_streamers.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...treamer_text_tokenized = tokenizer(streamer_text, return_tensors="pt")         self.assertEqual(streamer_text_toke...

[View in documentation](test_streamers.py_docs.md)

### `skip_prompt`

Occurrences: 1

Context: ...s:             streamer = TextStreamer(tokenizer, skip_prompt=True)             model.generate(input_ids, max_n...

[View in documentation](test_streamers.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...are not aligned with their models, and         # `skip_special_tokens=True` has no effect on them         tokenizer = A...

[View in documentation](test_streamers.py_docs.md)

### `streamer_text`

Occurrences: 16

Context: ...except for the final "\n" in the streamer         streamer_text = cs.out[:-1]          self.assertEqual(streamer_...

[View in documentation](test_streamers.py_docs.md)

### `streamer_text_tokenized`

Occurrences: 2

Context: ...xt = cs.out[:-1]  # Remove the final "\n"         streamer_text_tokenized = tokenizer(streamer_text, return_tensors="pt")  ...

[View in documentation](test_streamers.py_docs.md)

### `test_async_iterator_streamer_matches_non_streaming`

Occurrences: 1

Context: ...(unittest.IsolatedAsyncioTestCase):     async def test_async_iterator_streamer_matches_non_streaming(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_streamers.py_docs.md)

### `test_async_iterator_streamer_timeout`

Occurrences: 1

Context: ...tEqual(streamer_text, greedy_text)      async def test_async_iterator_streamer_timeout(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_streamers.py_docs.md)

### `test_iterator_streamer_matches_non_streaming`

Occurrences: 1

Context: ....assertEqual(streamer_text, greedy_text)      def test_iterator_streamer_matches_non_streaming(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_streamers.py_docs.md)

### `test_iterator_streamer_timeout`

Occurrences: 1

Context: ..._text_tokenized.input_ids.shape, (1, 1))      def test_iterator_streamer_timeout(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_streamers.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...s.logging import _get_library_root_logger  from ..test_modeling_common import ids_tensor   if is_torch_available():     ...

[View in documentation](test_streamers.py_docs.md)

### `test_text_streamer_decode_kwargs`

Occurrences: 1

Context: ...ertEqual(streamer_text, new_greedy_text)      def test_text_streamer_decode_kwargs(self):         # Tests that we can pass `decode_k...

[View in documentation](test_streamers.py_docs.md)

### `test_text_streamer_matches_non_streaming`

Occurrences: 1

Context: ... class StreamerTester(unittest.TestCase):     def test_text_streamer_matches_non_streaming(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_streamers.py_docs.md)

### `test_text_streamer_skip_prompt`

Occurrences: 1

Context: ....assertEqual(streamer_text, greedy_text)      def test_text_streamer_skip_prompt(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_streamers.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...amer,     is_torch_available, ) from transformers.testing_utils import CaptureStdout, require_torch, torch_device...

[View in documentation](test_streamers.py_docs.md)

### `threading`

Occurrences: 1

Context: ...se.  import unittest from queue import Empty from threading import Thread from unittest.mock import patch  im...

[View in documentation](test_streamers.py_docs.md)

### `torch`

Occurrences: 2

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import AutoModelForCausalL...

[View in documentation](test_streamers.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...esting_utils import CaptureStdout, require_torch, torch_device from transformers.utils.logging import _get_libra...

[View in documentation](test_streamers.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...m unittest.mock import patch  import pytest  from transformers import (     AsyncTextIteratorStreamer,     AutoT...

[View in documentation](test_streamers.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...     TextStreamer,     is_torch_available, ) from transformers.testing_utils import CaptureStdout, require_torch, torch_device...

[View in documentation](test_streamers.py_docs.md)

### `transformers.utils.logging`

Occurrences: 1

Context: ...t CaptureStdout, require_torch, torch_device from transformers.utils.logging import _get_library_root_logger  from ..test_mode...

[View in documentation](test_streamers.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ions and # limitations under the License.  import unittest from queue import Empty from threading import Thr...

[View in documentation](test_streamers.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...ue import Empty from threading import Thread from unittest.mock import patch  import pytest  from transformers im...

[View in documentation](test_streamers.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...n_id = -1          input_ids = ids_tensor((1, 5), vocab_size=model.config.vocab_size).to(torch_device)        ...

[View in documentation](test_streamers.py_docs.md)

