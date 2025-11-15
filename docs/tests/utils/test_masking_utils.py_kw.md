# Keywords: test_masking_utils.py

**File**: `tests/utils/test_masking_utils.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BlockMask`

Occurrences: 1

Context: ...    # We compatre the str representations, as the BlockMask objects themselves cannot easily be compared     ...

[View in documentation](test_masking_utils.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...t create_block_mask      from transformers import DynamicCache, LlamaConfig     from transformers.cache_utils im...

[View in documentation](test_masking_utils.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 2

Context: ...maConfig     from transformers.cache_utils import DynamicSlidingWindowLayer     from transformers.masking_utils import (     ...

[View in documentation](test_masking_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_masking_utils.py_docs.md)

### `LlamaConfig`

Occurrences: 7

Context: ..._mask      from transformers import DynamicCache, LlamaConfig     from transformers.cache_utils import DynamicS...

[View in documentation](test_masking_utils.py_docs.md)

### `MaskTest`

Occurrences: 1

Context: ...type=torch.bool) # fmt: on   @require_torch class MaskTest(unittest.TestCase):     def setup(self):         ...

[View in documentation](test_masking_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... fmt: on   @require_torch class MaskTest(unittest.TestCase):     def setup(self):         cleanup(torch_devi...

[View in documentation](test_masking_utils.py_docs.md)

### `attention_chunk_size`

Occurrences: 4

Context: ...rge_prefill(self):         # Make sure we have an attention_chunk_size in the config         config = LlamaConfig(attent...

[View in documentation](test_masking_utils.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...quence_length), dtype=torch.float16),             attention_mask=None,             cache_position=cache_position, ...

[View in documentation](test_masking_utils.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...     config = LlamaConfig(attention_chunk_size=3, attn_implementation="sdpa")          batch_size = 2         sequence_...

[View in documentation](test_masking_utils.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...    config._attn_implementation = "sdpa"          batch_size = 2         sequence_length = 10         cache_po...

[View in documentation](test_masking_utils.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ...tch_size = 2         sequence_length = 10         cache_position = torch.arange(sequence_length)          # First ...

[View in documentation](test_masking_utils.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...t DynamicCache, LlamaConfig     from transformers.cache_utils import DynamicSlidingWindowLayer     from transfo...

[View in documentation](test_masking_utils.py_docs.md)

### `causal_mask`

Occurrences: 6

Context: ... 2, 3], [0, 1, 2, 3, 4, 5, 0, 1, 2, 3]])          causal_mask = create_causal_mask(             config=config, ...

[View in documentation](test_masking_utils.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...therwise, with 4 padding             # tokens are chunk_size=3, the first chunk is from indices 0-2, then 3-6 ...

[View in documentation](test_masking_utils.py_docs.md)

### `chunked_attention_mask`

Occurrences: 4

Context: ...     position_ids[1, :] = cache_position          chunked_attention_mask = create_chunked_causal_mask(             config=...

[View in documentation](test_masking_utils.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ... from transformers.masking_utils import (         create_bidirectional_mask,         create_causal_mask,         create_chunk...

[View in documentation](test_masking_utils.py_docs.md)

### `create_block_mask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import create_block_mask      from transformers import DynamicCache, Llama...

[View in documentation](test_masking_utils.py_docs.md)

### `create_causal_mask`

Occurrences: 4

Context: ...port (         create_bidirectional_mask,         create_causal_mask,         create_chunked_causal_mask,         find...

[View in documentation](test_masking_utils.py_docs.md)

### `create_chunked_causal_mask`

Occurrences: 3

Context: ...ctional_mask,         create_causal_mask,         create_chunked_causal_mask,         find_packed_sequence_indices,     )   # ...

[View in documentation](test_masking_utils.py_docs.md)

### `cross_mask`

Occurrences: 9

Context: ...tion(mask_fn, config, input_embeds, encoder_mask, cross_mask, encoder_hidden_states):             _ = mask_fn(...

[View in documentation](test_masking_utils.py_docs.md)

### `dummy_mask_mod`

Occurrences: 2

Context: ...position_ids=position_ids,         )          def dummy_mask_mod(b, h, q, kv):             return EXPECTED_PACKED_...

[View in documentation](test_masking_utils.py_docs.md)

### `empty_like`

Occurrences: 2

Context: ...e_length]         )         inputs_embeds = torch.empty_like(input_ids, dtype=torch.float16)         cache_pos...

[View in documentation](test_masking_utils.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ..., config, input_embeds, encoder_mask, cross_mask, encoder_hidden_states):             _ = mask_fn(                 config...

[View in documentation](test_masking_utils.py_docs.md)

### `encoder_mask`

Occurrences: 9

Context: ... run_mask_creation(mask_fn, config, input_embeds, encoder_mask, cross_mask, encoder_hidden_states):             ...

[View in documentation](test_masking_utils.py_docs.md)

### `fake_kv`

Occurrences: 3

Context: ...  prefill_size = 8         pad_tokens = 7         fake_kv = torch.rand(batch_size, 32, prefill_size, 32)   ...

[View in documentation](test_masking_utils.py_docs.md)

### `find_packed_sequence_indices`

Occurrences: 2

Context: ...mask,         create_chunked_causal_mask,         find_packed_sequence_indices,     )   # fmt: off EXPECTED_PACKED_MASK = torch....

[View in documentation](test_masking_utils.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ...e():     import torch     from torch.nn.attention.flex_attention import create_block_mask      from transformers i...

[View in documentation](test_masking_utils.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setup(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_masking_utils.py_docs.md)

### `indices`

Occurrences: 2

Context: ... tokens are chunk_size=3, the first chunk is from indices 0-2, then 3-6 if we don't account for the padding...

[View in documentation](test_masking_utils.py_docs.md)

### `input_embeds`

Occurrences: 18

Context: ...re about the values of the embeddings             input_embeds=torch.empty((batch_size, sequence_length), dtype=...

[View in documentation](test_masking_utils.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...quence_length = 8         pad_tokens = 4          input_ids = torch.randint(100, 200, (batch_size, sequence_l...

[View in documentation](test_masking_utils.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...ength)], [1] * sequence_length]         )         inputs_embeds = torch.empty_like(input_ids, dtype=torch.float16...

[View in documentation](test_masking_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     is_torch_available,     require_torch,     require_torch_accelerator...

[View in documentation](test_masking_utils.py_docs.md)

### `kv_length`

Occurrences: 2

Context: ...     batch_size = 2         q_length = 10         kv_length = 5          input_embeds = torch.ones((batch_siz...

[View in documentation](test_masking_utils.py_docs.md)

### `mask_creation_function`

Occurrences: 4

Context: ...ones_like(encoder_hidden_states)[..., 0]          mask_creation_function = torch.compile(create_bidirectional_mask, mode="...

[View in documentation](test_masking_utils.py_docs.md)

### `mask_fn`

Occurrences: 6

Context: ... test.         """          def run_mask_creation(mask_fn, config, input_embeds, encoder_mask, cross_mask, ...

[View in documentation](test_masking_utils.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t DynamicSlidingWindowLayer     from transformers.masking_utils import (         create_bidirectional_mask,      ...

[View in documentation](test_masking_utils.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ...    position_ids=position_ids,         )          min_dtype = torch.finfo(torch.float16).min         self.ass...

[View in documentation](test_masking_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...tention_chunk_size=4, attn_implementation="sdpa", num_hidden_layers=1)          cache = DynamicCache(config=config)  ...

[View in documentation](test_masking_utils.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...type=torch.float16)          encoder_mask = torch.ones_like(input_embeds)[..., 0]         cross_mask = torch....

[View in documentation](test_masking_utils.py_docs.md)

### `pad_tokens`

Occurrences: 8

Context: ...atch_size = 2         sequence_length = 8         pad_tokens = 4          input_ids = torch.randint(100, 200, ...

[View in documentation](test_masking_utils.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...       cache_position=cache_position,             past_key_values=None,             position_ids=position_ids,     ...

[View in documentation](test_masking_utils.py_docs.md)

### `position_ids`

Occurrences: 20

Context: ...pectively, second has 2 of 6 and 4 tokens         position_ids = torch.tensor([[0, 1, 2, 3, 0, 1, 0, 1, 2, 3], [...

[View in documentation](test_masking_utils.py_docs.md)

### `prefill_size`

Occurrences: 8

Context: ...n chunk size here)         batch_size = 2         prefill_size = 8         pad_tokens = 7         fake_kv = torc...

[View in documentation](test_masking_utils.py_docs.md)

### `q_length`

Occurrences: 2

Context: ...       # Meta data         batch_size = 2         q_length = 10         kv_length = 5          input_embeds ...

[View in documentation](test_masking_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     is_torch_available,     require_torch,     require_torch_accelerator,     torch_device,...

[View in documentation](test_masking_utils.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...p,     is_torch_available,     require_torch,     require_torch_accelerator,     torch_device, )   if is_torch_available():  ...

[View in documentation](test_masking_utils.py_docs.md)

### `run_mask_creation`

Occurrences: 4

Context: ...       during this test.         """          def run_mask_creation(mask_fn, config, input_embeds, encoder_mask, cros...

[View in documentation](test_masking_utils.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...ig=config,             # we only need batch size, seq_length and dtype here - we don't care about the values o...

[View in documentation](test_masking_utils.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...entation = "sdpa"          batch_size = 2         sequence_length = 10         cache_position = torch.arange(sequen...

[View in documentation](test_masking_utils.py_docs.md)

### `setup`

Occurrences: 1

Context: ..._torch class MaskTest(unittest.TestCase):     def setup(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_masking_utils.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_masking_utils.py_docs.md)

### `test_bidirectional_mask_cudagraphs`

Occurrences: 1

Context: ...K).all())      @require_torch_accelerator     def test_bidirectional_mask_cudagraphs(self):         """         Checks whether the bid...

[View in documentation](test_masking_utils.py_docs.md)

### `test_chunked_mask_with_left_padding_and_large_prefill`

Occurrences: 1

Context: ...ds) == EXPECTED_SEQUENCE_INDICES).all())      def test_chunked_mask_with_left_padding_and_large_prefill(self):         # Make sure we have an attention_c...

[View in documentation](test_masking_utils.py_docs.md)

### `test_chunked_mask_with_left_padding_decoding`

Occurrences: 1

Context: ...on_mask == EXPECTED_CHUNKED_MASK).all())      def test_chunked_mask_with_left_padding_decoding(self):         # Make sure we have an attention_c...

[View in documentation](test_masking_utils.py_docs.md)

### `test_find_packed_sequence_indices`

Occurrences: 1

Context: ...ring(), EXPECTED_BLOCK_MASK.to_string())      def test_find_packed_sequence_indices(self):         position_ids = torch.tensor([[0, 1...

[View in documentation](test_masking_utils.py_docs.md)

### `test_packed_sequence_mask_eager`

Occurrences: 1

Context: ...sal_mask == EXPECTED_PACKED_MASK).all())      def test_packed_sequence_mask_eager(self):         config = LlamaConfig()         con...

[View in documentation](test_masking_utils.py_docs.md)

### `test_packed_sequence_mask_flex_attention`

Occurrences: 1

Context: ...TED_PACKED_MASK, 0.0, min_dtype)).all())      def test_packed_sequence_mask_flex_attention(self):         config = LlamaConfig()         con...

[View in documentation](test_masking_utils.py_docs.md)

### `test_packed_sequence_mask_sdpa`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_packed_sequence_mask_sdpa(self):         config = LlamaConfig()         con...

[View in documentation](test_masking_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... the License.  import unittest  from transformers.testing_utils import (     cleanup,     is_torch_available,    ...

[View in documentation](test_masking_utils.py_docs.md)

### `to_string`

Occurrences: 2

Context: ... be compared         self.assertEqual(causal_mask.to_string(), EXPECTED_BLOCK_MASK.to_string())      def test...

[View in documentation](test_masking_utils.py_docs.md)

### `torch`

Occurrences: 47

Context: ...h_device, )   if is_torch_available():     import torch     from torch.nn.attention.flex_attention import...

[View in documentation](test_masking_utils.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from torch.nn.attention.flex_attention import create_block_mask      from transformers i...

[View in documentation](test_masking_utils.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...require_torch,     require_torch_accelerator,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_masking_utils.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers.testing_utils import (     cleanup,     is_torch_...

[View in documentation](test_masking_utils.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...formers import DynamicCache, LlamaConfig     from transformers.cache_utils import DynamicSlidingWindowLayer     from transfo...

[View in documentation](test_masking_utils.py_docs.md)

### `transformers.masking_utils`

Occurrences: 1

Context: ...e_utils import DynamicSlidingWindowLayer     from transformers.masking_utils import (         create_bidirectional_mask,      ...

[View in documentation](test_masking_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.testing_utils import (     cleanup,     is_torch_available,    ...

[View in documentation](test_masking_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.testing_utils import (     cle...

[View in documentation](test_masking_utils.py_docs.md)

