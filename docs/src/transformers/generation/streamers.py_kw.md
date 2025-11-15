# Keywords: streamers.py

**File**: `src/transformers/generation/streamers.py`
**Keywords extracted**: 53

---

## Keyword Index

### `AsyncTextIteratorStreamer`

Occurrences: 4

Context: ...()         else:             return value   class AsyncTextIteratorStreamer(TextStreamer):     """     Streamer that stores p...

[View in documentation](streamers.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoModelForCausalLM, AutoTokenizer, TextStreamer          >>> tok = A...

[View in documentation](streamers.py_docs.md)

### `AutoTokenizer`

Occurrences: 13

Context: ...  if TYPE_CHECKING:     from ..models.auto import AutoTokenizer   class BaseStreamer:     """     Base class from...

[View in documentation](streamers.py_docs.md)

### `BaseStreamer`

Occurrences: 2

Context: ...  from ..models.auto import AutoTokenizer   class BaseStreamer:     """     Base class from which `.generate()` ...

[View in documentation](streamers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](streamers.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...`.generate()` to push new tokens"""         raise NotImplementedError()      def end(self):         """Function that is...

[View in documentation](streamers.py_docs.md)

### `Queue`

Occurrences: 3

Context: ...ort annotations  import asyncio from queue import Queue from typing import TYPE_CHECKING   if TYPE_CHECKI...

[View in documentation](streamers.py_docs.md)

### `StopAsyncIteration`

Occurrences: 1

Context: ... value == self.stop_signal:                 raise StopAsyncIteration()             else:                 return value ...

[View in documentation](streamers.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...  if value == self.stop_signal:             raise StopIteration()         else:             return value   class ...

[View in documentation](streamers.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...syncio from queue import Queue from typing import TYPE_CHECKING   if TYPE_CHECKING:     from ..models.auto import...

[View in documentation](streamers.py_docs.md)

### `TextIteratorStreamer`

Occurrences: 3

Context: ...        return True          return False   class TextIteratorStreamer(TextStreamer):     """     Streamer that stores p...

[View in documentation](streamers.py_docs.md)

### `TextStreamer`

Occurrences: 6

Context: ...on"""         raise NotImplementedError()   class TextStreamer(BaseStreamer):     """     Simple text streamer t...

[View in documentation](streamers.py_docs.md)

### `Thread`

Occurrences: 4

Context: ...teratorStreamer         >>> from threading import Thread          >>> tok = AutoTokenizer.from_pretrained(...

[View in documentation](streamers.py_docs.md)

### `TimeoutError`

Occurrences: 3

Context: ...tokenizer's `decode` method.      Raises:         TimeoutError: If token generation time exceeds timeout value. ...

[View in documentation](streamers.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...pe) > 1 and value.shape[0] > 1:             raise ValueError("TextStreamer only supports batch size 1")       ...

[View in documentation](streamers.py_docs.md)

### `__aiter__`

Occurrences: 1

Context: ...text_queue.put_nowait, self.stop_signal)      def __aiter__(self):         return self      async def __anext...

[View in documentation](streamers.py_docs.md)

### `__anext__`

Occurrences: 1

Context: ...aiter__(self):         return self      async def __anext__(self):         try:             if self.has_async...

[View in documentation](streamers.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from __future__ import annotations  import asyncio from queue imp...

[View in documentation](streamers.py_docs.md)

### `__init__`

Occurrences: 5

Context: ..., nine, ten, eleven,         ```     """      def __init__(self, tokenizer: AutoTokenizer, skip_prompt: bool...

[View in documentation](streamers.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...(self.stop_signal, timeout=self.timeout)      def __iter__(self):         return self      def __next__(self...

[View in documentation](streamers.py_docs.md)

### `__next__`

Occurrences: 1

Context: ... def __iter__(self):         return self      def __next__(self):         value = self.text_queue.get(timeou...

[View in documentation](streamers.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...e characters.         elif len(text) > 0 and self._is_chinese_char(ord(text[-1])):             printable_text = text...

[View in documentation](streamers.py_docs.md)

### `accessing`

Occurrences: 2

Context: ... is     useful for applications that benefit from accessing the generated text in a non-blocking way (e.g. in...

[View in documentation](streamers.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...ations under the License.  from __future__ import annotations  import asyncio from queue import Queue from typi...

[View in documentation](streamers.py_docs.md)

### `asyncio`

Occurrences: 9

Context: ...ense.  from __future__ import annotations  import asyncio from queue import Queue from typing import TYPE_C...

[View in documentation](streamers.py_docs.md)

### `call_soon_threadsafe`

Occurrences: 2

Context: ... a stop signal in the queue."""         self.loop.call_soon_threadsafe(self.text_queue.put_nowait, text)         if stre...

[View in documentation](streamers.py_docs.md)

### `decode_kwargs`

Occurrences: 12

Context: ...rate()` or not. Useful e.g. for chatbots.         decode_kwargs (`dict`, *optional*):             Additional keyw...

[View in documentation](streamers.py_docs.md)

### `from`

Occurrences: 12

Context: ...permissions and # limitations under the License.  from __future__ import annotations  import asyncio fro...

[View in documentation](streamers.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...er, TextStreamer          >>> tok = AutoTokenizer.from_pretrained("openai-community/gpt2")         >>> model = Auto...

[View in documentation](streamers.py_docs.md)

### `generated_text`

Occurrences: 6

Context: ...on_kwargs)         >>> thread.start()         >>> generated_text = ""         >>> for new_text in streamer:       ...

[View in documentation](streamers.py_docs.md)

### `generation_kwargs`

Occurrences: 4

Context: ...generated text in a non-blocking way.         >>> generation_kwargs = dict(inputs, streamer=streamer, max_new_tokens=...

[View in documentation](streamers.py_docs.md)

### `get_running_loop`

Occurrences: 1

Context: ...elf.timeout = timeout         self.loop = asyncio.get_running_loop()         self.has_asyncio_timeout = hasattr(asyn...

[View in documentation](streamers.py_docs.md)

### `has_asyncio_timeout`

Occurrences: 2

Context: ...lf.loop = asyncio.get_running_loop()         self.has_asyncio_timeout = hasattr(asyncio, "timeout")      def on_finaliz...

[View in documentation](streamers.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...> _ = model.generate(**inputs, streamer=streamer, max_new_tokens=20)         An increasing sequence: one, two, thr...

[View in documentation](streamers.py_docs.md)

### `new_text`

Occurrences: 4

Context: ...)         >>> generated_text = ""         >>> for new_text in streamer:         ...     generated_text += ne...

[View in documentation](streamers.py_docs.md)

### `next_tokens_are_prompt`

Occurrences: 4

Context: ...ache = []         self.print_len = 0         self.next_tokens_are_prompt = True      def put(self, value):         """    ...

[View in documentation](streamers.py_docs.md)

### `on_finalized_text`

Occurrences: 5

Context: ...lf.print_len += len(printable_text)          self.on_finalized_text(printable_text)      def end(self):         """Fl...

[View in documentation](streamers.py_docs.md)

### `print_len`

Occurrences: 9

Context: ...rocess         self.token_cache = []         self.print_len = 0         self.next_tokens_are_prompt = True   ...

[View in documentation](streamers.py_docs.md)

### `printable_text`

Occurrences: 9

Context: ...ache.         if text.endswith("\n"):             printable_text = text[self.print_len :]             self.token_c...

[View in documentation](streamers.py_docs.md)

### `put_nowait`

Occurrences: 2

Context: ...   self.loop.call_soon_threadsafe(self.text_queue.put_nowait, text)         if stream_end:             self.lo...

[View in documentation](streamers.py_docs.md)

### `queue`

Occurrences: 11

Context: ..._future__ import annotations  import asyncio from queue import Queue from typing import TYPE_CHECKING   i...

[View in documentation](streamers.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...>> inputs = tok(["An increasing sequence: one,"], return_tensors="pt")         >>> streamer = TextStreamer(tok)   ...

[View in documentation](streamers.py_docs.md)

### `skip_prompt`

Occurrences: 11

Context: ... The tokenized used to decode the tokens.         skip_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](streamers.py_docs.md)

### `stop_signal`

Occurrences: 6

Context: ...s)         self.text_queue = Queue()         self.stop_signal = None         self.timeout = timeout      def on...

[View in documentation](streamers.py_docs.md)

### `stream_end`

Occurrences: 7

Context: ...ue         self.on_finalized_text(printable_text, stream_end=True)      def on_finalized_text(self, text: str,...

[View in documentation](streamers.py_docs.md)

### `text_queue`

Occurrences: 9

Context: ...nizer, skip_prompt, **decode_kwargs)         self.text_queue = Queue()         self.stop_signal = None        ...

[View in documentation](streamers.py_docs.md)

### `threading`

Occurrences: 2

Context: ...oTokenizer, TextIteratorStreamer         >>> from threading import Thread          >>> tok = AutoTokenizer.fr...

[View in documentation](streamers.py_docs.md)

### `token_cache`

Occurrences: 7

Context: ...iables used in the streaming process         self.token_cache = []         self.print_len = 0         self.next...

[View in documentation](streamers.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from transformers import AutoModelForCausalLM, AutoTokenizer, TextS...

[View in documentation](streamers.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ions  import asyncio from queue import Queue from typing import TYPE_CHECKING   if TYPE_CHECKING:     from...

[View in documentation](streamers.py_docs.md)

### `wait_for`

Occurrences: 1

Context: ...      else:                 value = await asyncio.wait_for(self.text_queue.get(), timeout=self.timeout)     ...

[View in documentation](streamers.py_docs.md)

### `which`

Occurrences: 2

Context: ...  class BaseStreamer:     """     Base class from which `.generate()` streamers should inherit.     """  ...

[View in documentation](streamers.py_docs.md)

