# Keywords: test_cache_utils.py

**File**: `tests/utils/test_cache_utils.py`
**Keywords extracted**: 229

---

## Keyword Index

### `ALL_CACHE_IMPLEMENTATIONS`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import ALL_CACHE_IMPLEMENTATIONS from transformers.testing_utils import (     Capt...

[View in documentation](test_cache_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 11

Context: ...rs import (         AutoModelForCausalLM,         AutoTokenizer,         Cache,         DynamicCache,         Gem...

[View in documentation](test_cache_utils.py_docs.md)

### `CacheExportIntegrationTest`

Occurrences: 1

Context: ...qual(out, EXPECTED_OUTPUT)   @require_torch class CacheExportIntegrationTest(unittest.TestCase):     """Cache tests that rely ...

[View in documentation](test_cache_utils.py_docs.md)

### `CacheHardIntegrationTest`

Occurrences: 1

Context: ...ED_GENERATION)   @require_torch_accelerator class CacheHardIntegrationTest(unittest.TestCase):     """Hard cache integration...

[View in documentation](test_cache_utils.py_docs.md)

### `CacheIntegrationTest`

Occurrences: 2

Context: ...ic caches require exactly 1 accelerator")   class CacheIntegrationTest(unittest.TestCase):     """Fast cache integration...

[View in documentation](test_cache_utils.py_docs.md)

### `CacheTest`

Occurrences: 1

Context: ...me != "offloaded_hybrid" ]   @require_torch class CacheTest(unittest.TestCase):     """Cache tests that don't...

[View in documentation](test_cache_utils.py_docs.md)

### `CaptureStderr`

Occurrences: 2

Context: ...IONS from transformers.testing_utils import (     CaptureStderr,     backend_device_count,     backend_torch_acce...

[View in documentation](test_cache_utils.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...       Tests that the dynamic cache works with nn.DataParallel. Under the hood, `DynamicCache` is rebuilt from  ...

[View in documentation](test_cache_utils.py_docs.md)

### `DynamicCache`

Occurrences: 21

Context: ...LM,         AutoTokenizer,         Cache,         DynamicCache,         Gemma2Config,         GenerationConfig, ...

[View in documentation](test_cache_utils.py_docs.md)

### `ExecuTorch`

Occurrences: 1

Context: ...       attn_implementation = "sdpa"  # Export and ExecuTorch only works for SdpaAttention         batch_size =...

[View in documentation](test_cache_utils.py_docs.md)

### `GenerationConfig`

Occurrences: 6

Context: ...      DynamicCache,         Gemma2Config,         GenerationConfig,         LlamaConfig,         QuantizedCache,    ...

[View in documentation](test_cache_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_cache_utils.py_docs.md)

### `IndexError`

Occurrences: 2

Context: ..._bounds(self):         """Test StaticCache raises IndexError for out-of-bounds positions."""         static_ca...

[View in documentation](test_cache_utils.py_docs.md)

### `InputKind`

Occurrences: 2

Context: ...        if x.kind == torch.export.graph_signature.InputKind.USER_INPUT                 ]             ),      ...

[View in documentation](test_cache_utils.py_docs.md)

### `LlamaConfig`

Occurrences: 4

Context: ...  Gemma2Config,         GenerationConfig,         LlamaConfig,         QuantizedCache,         StaticCache,    ...

[View in documentation](test_cache_utils.py_docs.md)

### `OffloadedHybridCache`

Occurrences: 1

Context: ...thing is off with `offloaded_hybrid_chunked` aka `OffloadedHybridCache`: the             # output sequence (and the corr...

[View in documentation](test_cache_utils.py_docs.md)

### `QuantizedCache`

Occurrences: 3

Context: ...   GenerationConfig,         LlamaConfig,         QuantizedCache,         StaticCache,         convert_and_export_...

[View in documentation](test_cache_utils.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ... = "sdpa"  # Export and ExecuTorch only works for SdpaAttention         batch_size = 1         max_cache_len = 12...

[View in documentation](test_cache_utils.py_docs.md)

### `ShapesCollection`

Occurrences: 1

Context: ...es.past_key_values          shapes = torch.export.ShapesCollection()         dyn = torch.export.Dim.DYNAMIC(max=512)...

[View in documentation](test_cache_utils.py_docs.md)

### `StaticCache`

Occurrences: 27

Context: ...     LlamaConfig,         QuantizedCache,         StaticCache,         convert_and_export_with_cache,         p...

[View in documentation](test_cache_utils.py_docs.md)

### `SyntheticCacheTest`

Occurrences: 1

Context: ...pes,             strict=strict,         )   class SyntheticCacheTest(unittest.TestCase):     """Tests cache behavior w...

[View in documentation](test_cache_utils.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...brid" ]   @require_torch class CacheTest(unittest.TestCase):     """Cache tests that don't require loading m...

[View in documentation](test_cache_utils.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 4

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_cache_utils.py_docs.md)

### `_random_kvs`

Occurrences: 4

Context: ...         attention (MQA)         """          def _random_kvs(config):             # shape for key and values: ...

[View in documentation](test_cache_utils.py_docs.md)

### `_skip_on_failed_cache_prerequisites`

Occurrences: 5

Context: ...rue(cached_values.shape == (1, 1, 10, 128))   def _skip_on_failed_cache_prerequisites(test, cache_implementation):     """Function to s...

[View in documentation](test_cache_utils.py_docs.md)

### `accept_dev`

Occurrences: 1

Context: ...          if not is_torch_greater_or_equal("2.7", accept_dev=True) and device.type == "xpu":             self....

[View in documentation](test_cache_utils.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ... 0 = key, 1 = value                 torch.testing.assert_close(                     actual=parallelism_cache[lay...

[View in documentation](test_cache_utils.py_docs.md)

### `attention_chunk_size`

Occurrences: 3

Context: ...     sliding_window=self.window_size,             attention_chunk_size=self.window_size,             layer_types=["full_...

[View in documentation](test_cache_utils.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ... = tokenizer(prompt, return_tensors="pt")         attention_mask = inputs.attention_mask         input_ids = input...

[View in documentation](test_cache_utils.py_docs.md)

### `attn_implementation`

Occurrences: 9

Context: ... test_static_cache_greedy_decoding_pad_left(self, attn_implementation):         """Tests that different cache implement...

[View in documentation](test_cache_utils.py_docs.md)

### `axis_key`

Occurrences: 4

Context: ...f.skipTest("Quanto is not available")             axis_key, axis_value = 0, 0             # This output is t...

[View in documentation](test_cache_utils.py_docs.md)

### `axis_value`

Occurrences: 4

Context: ...("Quanto is not available")             axis_key, axis_value = 0, 0             # This output is taken from a ...

[View in documentation](test_cache_utils.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...ers.testing_utils import (     CaptureStderr,     backend_device_count,     backend_torch_accelerator_module,     cleanu...

[View in documentation](test_cache_utils.py_docs.md)

### `backend_torch_accelerator_module`

Occurrences: 2

Context: ...     CaptureStderr,     backend_device_count,     backend_torch_accelerator_module,     cleanup,     get_gpu_count,     is_torch_ava...

[View in documentation](test_cache_utils.py_docs.md)

### `batch_decode`

Occurrences: 10

Context: ...hes expectations         decoded = self.tokenizer.batch_decode(gen_out.sequences, skip_special_tokens=True)     ...

[View in documentation](test_cache_utils.py_docs.md)

### `batch_select_indices`

Occurrences: 2

Context: ...     """Select a subset of batches in-place using batch_select_indices."""         cache = DynamicCache()         # Shap...

[View in documentation](test_cache_utils.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...config):             # shape for key and values: (batch_size, num_heads, seq_len, head_dim)             random...

[View in documentation](test_cache_utils.py_docs.md)

### `beam_indices`

Occurrences: 1

Context: ...n_sequence)) > 1 for beams_in_sequence in gen_out.beam_indices))         # Confirm that the output matches expec...

[View in documentation](test_cache_utils.py_docs.md)

### `beams_in_sequence`

Occurrences: 2

Context: ...things around         self.assertTrue(any(len(set(beams_in_sequence)) > 1 for beams_in_sequence in gen_out.beam_indic...

[View in documentation](test_cache_utils.py_docs.md)

### `buffer_name`

Occurrences: 6

Context: ...ey_caches = n_static_value_caches = 0         for buffer_name, buffer in exported_program.named_buffers():     ...

[View in documentation](test_cache_utils.py_docs.md)

### `cache_config`

Occurrences: 6

Context: ...    cache_implementation="quantized",             cache_config={                 "backend": backend,            ...

[View in documentation](test_cache_utils.py_docs.md)

### `cache_implementation`

Occurrences: 34

Context: ...)   def _skip_on_failed_cache_prerequisites(test, cache_implementation):     """Function to skip tests on failed cache p...

[View in documentation](test_cache_utils.py_docs.md)

### `cache_kwargs`

Occurrences: 23

Context: ....update(             *_random_kvs(mha_config), 0, cache_kwargs={"cache_position": torch.arange(1).to(torch_devic...

[View in documentation](test_cache_utils.py_docs.md)

### `cache_name`

Occurrences: 3

Context: ...ynamic_cache   TEST_CACHE_IMPLEMENTATIONS = [     cache_name     for cache_name in ALL_CACHE_IMPLEMENTATIONS  ...

[View in documentation](test_cache_utils.py_docs.md)

### `cache_position`

Occurrences: 35

Context: ...      *_random_kvs(mha_config), 0, cache_kwargs={"cache_position": torch.arange(1).to(torch_device)}         )    ...

[View in documentation](test_cache_utils.py_docs.md)

### `cached_keys`

Occurrences: 6

Context: ...ache(config=mha_config, max_cache_len=10)         cached_keys, cached_values = mha_static_cache.update(        ...

[View in documentation](test_cache_utils.py_docs.md)

### `cached_values`

Occurrences: 6

Context: ...ha_config, max_cache_len=10)         cached_keys, cached_values = mha_static_cache.update(             *_random_k...

[View in documentation](test_cache_utils.py_docs.md)

### `chunked_attention`

Occurrences: 2

Context: ...         config.layer_types = ["full_attention", "chunked_attention"]         config.attention_chunk_size = 2        ...

[View in documentation](test_cache_utils.py_docs.md)

### `chunked_cache`

Occurrences: 10

Context: ...g_window = None         max_cache_len = 4         chunked_cache = StaticCache(config=config, max_cache_len=max_ca...

[View in documentation](test_cache_utils.py_docs.md)

### `configuration_utils`

Occurrences: 2

Context: ...mers import set_seed from transformers.generation.configuration_utils import ALL_CACHE_IMPLEMENTATIONS from transformer...

[View in documentation](test_cache_utils.py_docs.md)

### `convert_and_export_with_cache`

Occurrences: 3

Context: ...     QuantizedCache,         StaticCache,         convert_and_export_with_cache,         pipeline,     )     from transformers.in...

[View in documentation](test_cache_utils.py_docs.md)

### `copy`

Occurrences: 9

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_cache_utils.py_docs.md)

### `device_map`

Occurrences: 10

Context: ...           "HuggingFaceTB/SmolLM2-135M-Instruct", device_map="auto", dtype=torch.float16         )         cls...

[View in documentation](test_cache_utils.py_docs.md)

### `disable_compile`

Occurrences: 7

Context: ..._implementation=cache_implementation,             disable_compile=True,         )         # Sanity check: a cache w...

[View in documentation](test_cache_utils.py_docs.md)

### `do_sample`

Occurrences: 7

Context: ...model.generate(             **inputs,             do_sample=False,             max_new_tokens=10,            ...

[View in documentation](test_cache_utils.py_docs.md)

### `dynamic_shapes`

Occurrences: 9

Context: ...         },             strict=False,             dynamic_shapes=shapes,         )         res_export = ep_second....

[View in documentation](test_cache_utils.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...4,             "max_new_tokens": 20,             "early_stopping": True,         }         original = GenerationCo...

[View in documentation](test_cache_utils.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...retrained(model_id)          device_map = {"model.embed_tokens": 0, "model.norm": 1, "model.rotary_emb": 1, "lm_...

[View in documentation](test_cache_utils.py_docs.md)

### `ep_second`

Occurrences: 3

Context: ...rs[ix].values] = (None, None, dyn, None)          ep_second = torch.export.export(             model,        ...

[View in documentation](test_cache_utils.py_docs.md)

### `example_cache_position`

Occurrences: 1

Context: ...         example_input_ids=input_ids,             example_cache_position=cache_position,             dynamic_shapes=dynami...

[View in documentation](test_cache_utils.py_docs.md)

### `example_input_ids`

Occurrences: 1

Context: ...export_with_cache(             model,             example_input_ids=input_ids,             example_cache_position=cac...

[View in documentation](test_cache_utils.py_docs.md)

### `expected_generation`

Occurrences: 3

Context: ...arameters, and is known to be correct             expected_generation = ["The cat's whiskers are also a sign of anxiety...

[View in documentation](test_cache_utils.py_docs.md)

### `export_with_dynamic_cache`

Occurrences: 3

Context: ... from transformers.integrations.executorch import export_with_dynamic_cache   TEST_CACHE_IMPLEMENTATIONS = [     cache_name  ...

[View in documentation](test_cache_utils.py_docs.md)

### `exportable_module`

Occurrences: 5

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_cache_utils.py_docs.md)

### `exported_program`

Occurrences: 7

Context: ...fig.get("max_cache_len"), max_cache_len)          exported_program = convert_and_export_with_cache(model)          #...

[View in documentation](test_cache_utils.py_docs.md)

### `first_chunk`

Occurrences: 3

Context: ...)          # Step 0 : multi-token prefill         first_chunk = torch.tensor([10.0, 20.0])[None, None, :, None]...

[View in documentation](test_cache_utils.py_docs.md)

### `from_pretrained`

Occurrences: 22

Context: ...cross tests         cls.tokenizer = AutoTokenizer.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct", padding_si...

[View in documentation](test_cache_utils.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ..._size=self.window_size,             layer_types=["full_attention"] * 1,  # Static cache by default         )      ...

[View in documentation](test_cache_utils.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...ut clearing memory.         cleanup(torch_device, gc_collect=True)      @classmethod     def tearDownClass(cls...

[View in documentation](test_cache_utils.py_docs.md)

### `gen_out`

Occurrences: 28

Context: ...   inputs = inputs.to(self.model.device)          gen_out = self.model.generate(             **inputs,     ...

[View in documentation](test_cache_utils.py_docs.md)

### `generated_token_ids`

Occurrences: 1

Context: ...e,             return_tensors=True,         )[0]["generated_token_ids"][-10:]         EXPECTED_OUTPUT = [879, 175, 39, ...

[View in documentation](test_cache_utils.py_docs.md)

### `generation_config`

Occurrences: 10

Context: ..._peak_memory_stats(device)         model.generate(generation_config=original, **inputs)         original_peak_memory ...

[View in documentation](test_cache_utils.py_docs.md)

### `generation_kwargs`

Occurrences: 7

Context: ...eturn_tensors="pt").to(self.model.device)         generation_kwargs = {             "do_sample": False,             "...

[View in documentation](test_cache_utils.py_docs.md)

### `get_gpu_count`

Occurrences: 2

Context: ...ackend_torch_accelerator_module,     cleanup,     get_gpu_count,     is_torch_available,     require_read_token, ...

[View in documentation](test_cache_utils.py_docs.md)

### `gqa_config`

Occurrences: 3

Context: ...cached_values.shape == (1, 32, 10, 128))          gqa_config = LlamaConfig(num_attention_heads=32, num_key_val...

[View in documentation](test_cache_utils.py_docs.md)

### `gqa_static_cache`

Occurrences: 2

Context: ...ttention_heads=32, num_key_value_heads=4)         gqa_static_cache = StaticCache(config=gqa_config, max_cache_len=10...

[View in documentation](test_cache_utils.py_docs.md)

### `graph_signature`

Occurrences: 6

Context: ...al(2 * model.config.num_hidden_layers + 1, len(ep.graph_signature.output_specs))         self.assertEqual(         ...

[View in documentation](test_cache_utils.py_docs.md)

### `has_accelerator`

Occurrences: 2

Context: ...  if "offloaded" in cache_implementation:         has_accelerator = torch_device is not None and torch_device != "c...

[View in documentation](test_cache_utils.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ... key and values: (batch_size, num_heads, seq_len, head_dim)             random_keys = torch.rand(           ...

[View in documentation](test_cache_utils.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...        (1, config.num_key_value_heads, 1, config.hidden_size // config.num_attention_heads),                 d...

[View in documentation](test_cache_utils.py_docs.md)

### `hybrid_cache`

Occurrences: 9

Context: ...ntion"]         config.sliding_window = 2         hybrid_cache = StaticCache(config=config, max_cache_len=self.m...

[View in documentation](test_cache_utils.py_docs.md)

### `hybrid_chunked`

Occurrences: 1

Context: ...e_implementation in ["sliding_window", "hybrid", "hybrid_chunked"] else None         )         out = pipe(        ...

[View in documentation](test_cache_utils.py_docs.md)

### `input_ids`

Occurrences: 37

Context: ...self.model.device)         self.assertTrue(inputs.input_ids.shape[1] < inputs_expanded.input_ids.shape[1])   ...

[View in documentation](test_cache_utils.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...um of the scores for the generated tokens         input_length = inputs.input_ids.shape[1]         score_sum = s...

[View in documentation](test_cache_utils.py_docs.md)

### `input_specs`

Occurrences: 2

Context: ...x                     for x in ep.graph_signature.input_specs                     if x.kind == torch.export.gra...

[View in documentation](test_cache_utils.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...t requires torch >= 2.7 to run on xpu.")          input_text = "Fun fact:"         inputs = tokenizer(input_te...

[View in documentation](test_cache_utils.py_docs.md)

### `inputs_expanded`

Occurrences: 5

Context: ...N)          # Now with extra left-padding         inputs_expanded = self.tokenizer(["The cat"], padding=True, retur...

[View in documentation](test_cache_utils.py_docs.md)

### `inputs_initial_prompt`

Occurrences: 2

Context: ..._PROMPT = "You are a helpful assistant. "         inputs_initial_prompt = tokenizer(INITIAL_PROMPT, return_tensors="pt")....

[View in documentation](test_cache_utils.py_docs.md)

### `is_hqq_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_hqq_available, is_optimum_quanto_available, is_torch_greater_or...

[View in documentation](test_cache_utils.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 3

Context: ... from transformers.utils import is_hqq_available, is_optimum_quanto_available, is_torch_greater_or_equal   if is_torch_availabl...

[View in documentation](test_cache_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rator_module,     cleanup,     get_gpu_count,     is_torch_available,     require_read_token,     require_torch,     r...

[View in documentation](test_cache_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 4

Context: ...rt is_hqq_available, is_optimum_quanto_available, is_torch_greater_or_equal   if is_torch_available():     import torch      ...

[View in documentation](test_cache_utils.py_docs.md)

### `key_cache`

Occurrences: 2

Context: ...buffers():             if buffer_name.startswith("key_cache"):                 self.assertTrue(buffer.shape[0...

[View in documentation](test_cache_utils.py_docs.md)

### `key_states`

Occurrences: 20

Context: ...             static_cache.update(                 key_states=torch.tensor([[[[1.0]]]]),                 value_...

[View in documentation](test_cache_utils.py_docs.md)

### `kv_idx`

Occurrences: 3

Context: ...range(len(no_parallelism_cache)):             for kv_idx in range(2):  # 0 = key, 1 = value               ...

[View in documentation](test_cache_utils.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ... # Check that the caches are the same         for layer_idx in range(len(no_parallelism_cache)):             ...

[View in documentation](test_cache_utils.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...ttention_chunk_size=self.window_size,             layer_types=["full_attention"] * 1,  # Static cache by defaul...

[View in documentation](test_cache_utils.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ens": 0, "model.norm": 1, "model.rotary_emb": 1, "lm_head": 0}         num_hidden_layers = 26         for i...

[View in documentation](test_cache_utils.py_docs.md)

### `long_prefill`

Occurrences: 3

Context: ...config, max_cache_len=self.max_cache_len)         long_prefill = torch.tensor([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])[No...

[View in documentation](test_cache_utils.py_docs.md)

### `max_batch_size`

Occurrences: 4

Context: ...+ hybrid StaticCache         model.eval()         max_batch_size = 1         max_cache_len = 23         # Set gene...

[View in documentation](test_cache_utils.py_docs.md)

### `max_cache_len`

Occurrences: 44

Context: ...mha_static_cache = StaticCache(config=mha_config, max_cache_len=10)         cached_keys, cached_values = mha_stat...

[View in documentation](test_cache_utils.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...lementation=cache_implementation,                 max_length=max_cache_len,                 cache_config={    ...

[View in documentation](test_cache_utils.py_docs.md)

### `max_memory_allocated`

Occurrences: 2

Context: ...  original_peak_memory = torch_accelerator_module.max_memory_allocated(device)         torch_accelerator_module.reset_pe...

[View in documentation](test_cache_utils.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ...*inputs,             do_sample=False,             max_new_tokens=10,             return_dict_in_generate=True,    ...

[View in documentation](test_cache_utils.py_docs.md)

### `mha_config`

Occurrences: 3

Context: ...       return random_keys, random_values          mha_config = LlamaConfig(num_attention_heads=32)         mha...

[View in documentation](test_cache_utils.py_docs.md)

### `mha_static_cache`

Occurrences: 2

Context: ...fig = LlamaConfig(num_attention_heads=32)         mha_static_cache = StaticCache(config=mha_config, max_cache_len=10...

[View in documentation](test_cache_utils.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...: static cache with multi-accelerator"""          model_id = "google/gemma-2-2b-it"         tokenizer = Auto...

[View in documentation](test_cache_utils.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...licas)         num_gpus = get_gpu_count()         model_inputs = tokenizer(["foo bar"] * num_gpus, return_tensor...

[View in documentation](test_cache_utils.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...s memory than the default DynamicCache"""         model_name = "microsoft/Phi-3-mini-4k-instruct"         toke...

[View in documentation](test_cache_utils.py_docs.md)

### `model_repo`

Occurrences: 6

Context: ...icCache` in the gather step.         """          model_repo = "hf-internal-testing/tiny-random-MistralForCaus...

[View in documentation](test_cache_utils.py_docs.md)

### `mqa_config`

Occurrences: 3

Context: ...(cached_values.shape == (1, 4, 10, 128))          mqa_config = LlamaConfig(num_attention_heads=32, num_key_val...

[View in documentation](test_cache_utils.py_docs.md)

### `mqa_static_cache`

Occurrences: 2

Context: ...ttention_heads=32, num_key_value_heads=1)         mqa_static_cache = StaticCache(config=mqa_config, max_cache_len=10...

[View in documentation](test_cache_utils.py_docs.md)

### `multiple`

Occurrences: 4

Context: ...beam indices         (an output sequence contains multiple beam indices).         """         _skip_on_faile...

[View in documentation](test_cache_utils.py_docs.md)

### `n_g_key_caches`

Occurrences: 4

Context: ...rch.long, device=model.device),         )         n_g_key_caches = n_g_value_caches = 0         for buffer_name, b...

[View in documentation](test_cache_utils.py_docs.md)

### `n_g_value_caches`

Occurrences: 4

Context: ...model.device),         )         n_g_key_caches = n_g_value_caches = 0         for buffer_name, buffer in exported_p...

[View in documentation](test_cache_utils.py_docs.md)

### `n_static_key_caches`

Occurrences: 4

Context: ...nfigured with the `StaticCache` correctly         n_static_key_caches = n_static_value_caches = 0         for buffer_na...

[View in documentation](test_cache_utils.py_docs.md)

### `n_static_value_caches`

Occurrences: 4

Context: ...ticCache` correctly         n_static_key_caches = n_static_value_caches = 0         for buffer_name, buffer in exported_p...

[View in documentation](test_cache_utils.py_docs.md)

### `named_buffers`

Occurrences: 2

Context: ...      for buffer_name, buffer in exported_program.named_buffers():             if buffer_name.startswith("key_cac...

[View in documentation](test_cache_utils.py_docs.md)

### `new_inputs`

Occurrences: 2

Context: ...s = []         for prompt in prompts:             new_inputs = tokenizer(INITIAL_PROMPT + prompt, return_tenso...

[View in documentation](test_cache_utils.py_docs.md)

### `new_key_sliding`

Occurrences: 3

Context: ...torch.tensor(5.0)[None, None, None, None]         new_key_sliding = torch.tensor(50.0)[None, None, None, None]     ...

[View in documentation](test_cache_utils.py_docs.md)

### `new_key_static`

Occurrences: 3

Context: ...        )          # Update at position 4         new_key_static = torch.tensor(5.0)[None, None, None, None]      ...

[View in documentation](test_cache_utils.py_docs.md)

### `new_sliding`

Occurrences: 3

Context: ...torch.tensor(5.0)[None, None, None, None]         new_sliding = torch.tensor(50.0)[None, None, None, None]     ...

[View in documentation](test_cache_utils.py_docs.md)

### `new_static`

Occurrences: 3

Context: ...    # 2) ONE-TOKEN UPDATE (normal decode)         new_static = torch.tensor(5.0)[None, None, None, None]      ...

[View in documentation](test_cache_utils.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ithout grad to be able to copy         with torch.no_grad():             prompt_cache = model(**inputs_init...

[View in documentation](test_cache_utils.py_docs.md)

### `no_parallelism_cache`

Occurrences: 4

Context: ...="pt").to(model.device)          # w/o DP         no_parallelism_cache = model(**model_inputs).past_key_values         s...

[View in documentation](test_cache_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..._key_value_heads, 1, config.hidden_size // config.num_attention_heads),                 device=torch_device,           ...

[View in documentation](test_cache_utils.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...False,             max_new_tokens=10,             num_beams=2,             num_return_sequences=2,           ...

[View in documentation](test_cache_utils.py_docs.md)

### `num_gpu`

Occurrences: 1

Context: ...ained(model_repo)          # w/o DP: batch_size = num_gpu         # w DP: batch_size = 1 (with num_gpus rep...

[View in documentation](test_cache_utils.py_docs.md)

### `num_gpus`

Occurrences: 3

Context: ...ze = num_gpu         # w DP: batch_size = 1 (with num_gpus replicas)         num_gpus = get_gpu_count()     ...

[View in documentation](test_cache_utils.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...         # shape for key and values: (batch_size, num_heads, seq_len, head_dim)             random_keys = tor...

[View in documentation](test_cache_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 15

Context: ...: 1, "model.rotary_emb": 1, "lm_head": 0}         num_hidden_layers = 26         for i in range(num_hidden_layers):  ...

[View in documentation](test_cache_utils.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...dom_keys = torch.rand(                 (1, config.num_key_value_heads, 1, config.hidden_size // config.num_attention_he...

[View in documentation](test_cache_utils.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ...w_tokens=10,             num_beams=2,             num_return_sequences=2,             cache_implementation=cache_impleme...

[View in documentation](test_cache_utils.py_docs.md)

### `offloaded_hybrid`

Occurrences: 2

Context: ...e in ALL_CACHE_IMPLEMENTATIONS     # TODO (joao): offloaded_hybrid == offloaded_hybrid_chunked, deprecate one of the...

[View in documentation](test_cache_utils.py_docs.md)

### `offloaded_hybrid_chunked`

Occurrences: 5

Context: ...MENTATIONS     # TODO (joao): offloaded_hybrid == offloaded_hybrid_chunked, deprecate one of them     if cache_name != "offl...

[View in documentation](test_cache_utils.py_docs.md)

### `offloaded_peak_memory`

Occurrences: 2

Context: ...te(generation_config=offloaded, **inputs)         offloaded_peak_memory = torch_accelerator_module.max_memory_allocated(d...

[View in documentation](test_cache_utils.py_docs.md)

### `offloaded_static`

Occurrences: 1

Context: ...ccelerator")         if cache_implementation in ["offloaded_static", "offloaded_hybrid_chunked"]:             if bac...

[View in documentation](test_cache_utils.py_docs.md)

### `original_peak_memory`

Occurrences: 2

Context: ...ate(generation_config=original, **inputs)         original_peak_memory = torch_accelerator_module.max_memory_allocated(d...

[View in documentation](test_cache_utils.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ...ce (and the corresponding beam scores, if we add `output_scores=True`) are significantly             # different ...

[View in documentation](test_cache_utils.py_docs.md)

### `output_specs`

Occurrences: 2

Context: ...fig.num_hidden_layers + 1, len(ep.graph_signature.output_specs))         self.assertEqual(             3,       ...

[View in documentation](test_cache_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...  import copy import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_cache_utils.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...r(["The cat"], padding=True, return_tensors="pt", pad_to_multiple_of=32)         inputs_expanded = inputs_expanded.to(...

[View in documentation](test_cache_utils.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...pretrained("HuggingFaceTB/SmolLM2-135M-Instruct", padding_side="left")         cls.model = AutoModelForCausalLM....

[View in documentation](test_cache_utils.py_docs.md)

### `parallelism_cache`

Occurrences: 3

Context: ...     model = torch.nn.DataParallel(model)         parallelism_cache = model(**model_inputs).past_key_values         s...

[View in documentation](test_cache_utils.py_docs.md)

### `parameterized`

Occurrences: 8

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import se...

[View in documentation](test_cache_utils.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...he was used         self.assertIsInstance(gen_out.past_key_values, Cache)         # Confirm that the output matches...

[View in documentation](test_cache_utils.py_docs.md)

### `past_key_values_eager`

Occurrences: 4

Context: ...              ]             ),         )          past_key_values_eager = DynamicCache(config=model.config)         res_e...

[View in documentation](test_cache_utils.py_docs.md)

### `pos_out_of_bounds`

Occurrences: 2

Context: ...config, max_cache_len=self.max_cache_len)         pos_out_of_bounds = torch.tensor([self.max_cache_len])  # Position ...

[View in documentation](test_cache_utils.py_docs.md)

### `prefill_sliding`

Occurrences: 6

Context: ... 20.0, 30.0], but store only [20.0, 30.0]         prefill_sliding = torch.tensor([10.0, 20.0, 30.0])[None, None, :,...

[View in documentation](test_cache_utils.py_docs.md)

### `prefill_static`

Occurrences: 6

Context: ... Prefill both layers up to cache capacity         prefill_static = torch.tensor([1.0, 2.0, 3.0])[None, None, :, No...

[View in documentation](test_cache_utils.py_docs.md)

### `prompt_cache`

Occurrences: 4

Context: ..._map=torch_device, dtype=torch.bfloat16)          prompt_cache = StaticCache(config=model.config, max_cache_len=...

[View in documentation](test_cache_utils.py_docs.md)

### `prompt_len`

Occurrences: 1

Context: ...ize-1)          Scenario 3: Long prompt handling (prompt_len > window_size)         input:         [1.0, 2.0, ...

[View in documentation](test_cache_utils.py_docs.md)

### `pytest`

Occurrences: 5

Context: ...the License.  import copy import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_cache_utils.py_docs.md)

### `q_group_size`

Occurrences: 1

Context: ...end,                 "nbits": 4,                 "q_group_size": 16,                 "residual_length": 4,      ...

[View in documentation](test_cache_utils.py_docs.md)

### `random_keys`

Occurrences: 2

Context: ...h_size, num_heads, seq_len, head_dim)             random_keys = torch.rand(                 (1, config.num_key_...

[View in documentation](test_cache_utils.py_docs.md)

### `random_values`

Occurrences: 2

Context: ...   device=torch_device,             )             random_values = torch.rand(                 (1, config.num_key_...

[View in documentation](test_cache_utils.py_docs.md)

### `reorder_cache`

Occurrences: 2

Context: ...tion):         """         Sanity check: caches' `reorder_cache` is operational. We can confirm this by looking a...

[View in documentation](test_cache_utils.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...p,     get_gpu_count,     is_torch_available,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_cache_utils.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...  is_torch_available,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_cache_utils.py_docs.md)

### `require_torch_accelerator`

Occurrences: 6

Context: ...e,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_multi_a...

[View in documentation](test_cache_utils.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_multi_accelerator,     require...

[View in documentation](test_cache_utils.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...ire_torch_accelerator,     require_torch_gpu,     require_torch_multi_accelerator,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_cache_utils.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...rch_gpu,     require_torch_multi_accelerator,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_cache_utils.py_docs.md)

### `res_eager`

Occurrences: 7

Context: ...eager = DynamicCache(config=model.config)         res_eager = model(             input_ids=input_ids,        ...

[View in documentation](test_cache_utils.py_docs.md)

### `res_export`

Occurrences: 2

Context: ...         dynamic_shapes=shapes,         )         res_export = ep_second.module()(             input_ids=input...

[View in documentation](test_cache_utils.py_docs.md)

### `res_one`

Occurrences: 2

Context: ..._position": torch.tensor([3])},         )         res_one = chunked_cache.update(             key_states=ne...

[View in documentation](test_cache_utils.py_docs.md)

### `res_sliding`

Occurrences: 4

Context: ...         # Update sliding layer (layer 1)         res_sliding = hybrid_cache.update(             key_states=pre...

[View in documentation](test_cache_utils.py_docs.md)

### `res_static`

Occurrences: 4

Context: ...          # Update static layer (layer 0)         res_static = hybrid_cache.update(             key_states=pre...

[View in documentation](test_cache_utils.py_docs.md)

### `res_two`

Occurrences: 2

Context: ...tensor([60.0, 70.0])[None, None, :, None]         res_two = chunked_cache.update(             key_states=ne...

[View in documentation](test_cache_utils.py_docs.md)

### `reset_peak_memory_stats`

Occurrences: 2

Context: ...le(device.type)          torch_accelerator_module.reset_peak_memory_stats(device)         model.generate(generation_config=...

[View in documentation](test_cache_utils.py_docs.md)

### `residual_length`

Occurrences: 1

Context: ...             "q_group_size": 16,                 "residual_length": 4,                 "axis_key": axis_key,       ...

[View in documentation](test_cache_utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 5

Context: ...False,             max_new_tokens=10,             return_dict_in_generate=True,             cache_implementation=cache_impl...

[View in documentation](test_cache_utils.py_docs.md)

### `return_tensors`

Occurrences: 16

Context: ..., 3, 4, 5", "A sequence: A, B, C"], padding=True, return_tensors="pt"         )         inputs = inputs.to(self.mo...

[View in documentation](test_cache_utils.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...{"model.embed_tokens": 0, "model.norm": 1, "model.rotary_emb": 1, "lm_head": 0}         num_hidden_layers = 26...

[View in documentation](test_cache_utils.py_docs.md)

### `score_sum`

Occurrences: 2

Context: ... input_length = inputs.input_ids.shape[1]         score_sum = sum(score[0][gen_out.sequences[0][input_length ...

[View in documentation](test_cache_utils.py_docs.md)

### `second_chunk`

Occurrences: 3

Context: ...token update crossing the window boundary         second_chunk = torch.tensor([30.0, 40.0])[None, None, :, None]...

[View in documentation](test_cache_utils.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...shape for key and values: (batch_size, num_heads, seq_len, head_dim)             random_keys = torch.rand( ...

[View in documentation](test_cache_utils.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...that require loading different models"""      def setUp(self):         # Clears memory before each test. ...

[View in documentation](test_cache_utils.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...the same small model"""      @classmethod     def setUpClass(cls):         # Load once and reuse across tests ...

[View in documentation](test_cache_utils.py_docs.md)

### `set_seed`

Occurrences: 7

Context: ...ed import parameterized  from transformers import set_seed from transformers.generation.configuration_utils ...

[View in documentation](test_cache_utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ... = self.tokenizer.batch_decode(gen_out.sequences, skip_special_tokens=True)         self.assertListEqual(decoded, EXPEC...

[View in documentation](test_cache_utils.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...pcopy(self.config)         config.layer_types = ["sliding_attention"] * config.num_hidden_layers         sliding_cach...

[View in documentation](test_cache_utils.py_docs.md)

### `sliding_cache`

Occurrences: 11

Context: ...ng_attention"] * config.num_hidden_layers         sliding_cache = StaticCache(config=config, max_cache_len=self.m...

[View in documentation](test_cache_utils.py_docs.md)

### `sliding_window`

Occurrences: 9

Context: ...=torch.float16         )         cls.model.config.sliding_window = 256  # hack to enable the use of caches with sl...

[View in documentation](test_cache_utils.py_docs.md)

### `static_cache`

Occurrences: 8

Context: ...ndexError for out-of-bounds positions."""         static_cache = StaticCache(config=self.config, max_cache_len=s...

[View in documentation](test_cache_utils.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...evice, gc_collect=True)      @classmethod     def tearDownClass(cls):         # Clears memory after the last test...

[View in documentation](test_cache_utils.py_docs.md)

### `test_cache_batched`

Occurrences: 1

Context: ...erized.expand(TEST_CACHE_IMPLEMENTATIONS)     def test_cache_batched(self, cache_implementation):         """Sanity ch...

[View in documentation](test_cache_utils.py_docs.md)

### `test_cache_beam_search`

Occurrences: 1

Context: ...erized.expand(TEST_CACHE_IMPLEMENTATIONS)     def test_cache_beam_search(self, cache_implementation):         """         ...

[View in documentation](test_cache_utils.py_docs.md)

### `test_cache_copy`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_cache_copy(self):         """Tests that we can manually set ...

[View in documentation](test_cache_utils.py_docs.md)

### `test_cache_extra_left_padding`

Occurrences: 1

Context: ...erized.expand(TEST_CACHE_IMPLEMENTATIONS)     def test_cache_extra_left_padding(self, cache_implementation):         """Tests tha...

[View in documentation](test_cache_utils.py_docs.md)

### `test_cache_gptj_model`

Occurrences: 1

Context: ...erized.expand(TEST_CACHE_IMPLEMENTATIONS)     def test_cache_gptj_model(self, cache_implementation):         """Tests cac...

[View in documentation](test_cache_utils.py_docs.md)

### `test_data_parallel_dynamic_cache`

Occurrences: 1

Context: ...CODED_TEXT)      @require_torch_multi_gpu     def test_data_parallel_dynamic_cache(self):         """         Tests that the dynamic...

[View in documentation](test_cache_utils.py_docs.md)

### `test_dynamic_cache`

Occurrences: 1

Context: ...taticCache Scenario 3 failed",         )      def test_dynamic_cache(self):         """Test DynamicCache with manually...

[View in documentation](test_cache_utils.py_docs.md)

### `test_dynamic_cache_batch_select_indices`

Occurrences: 1

Context: ...he Scenario 2 layer 1 failed",         )      def test_dynamic_cache_batch_select_indices(self):         """Select a subset of batches in-p...

[View in documentation](test_cache_utils.py_docs.md)

### `test_dynamic_cache_exportability`

Occurrences: 1

Context: ...ng"""      @pytest.mark.torch_export_test     def test_dynamic_cache_exportability(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_cache_utils.py_docs.md)

### `test_dynamic_cache_exportability_multiple_run`

Occurrences: 1

Context: ...e-5))      @pytest.mark.torch_export_test     def test_dynamic_cache_exportability_multiple_run(self):         # When exporting with DynamicCache...

[View in documentation](test_cache_utils.py_docs.md)

### `test_dynamic_cache_hard`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_dynamic_cache_hard(self):         """Hard test for base cache implem...

[View in documentation](test_cache_utils.py_docs.md)

### `test_hybrid_cache`

Occurrences: 1

Context: ... [[1.0, 2.0], [100.0, 200.0]],         )      def test_hybrid_cache(self):         """         Test hybrid StaticCach...

[View in documentation](test_cache_utils.py_docs.md)

### `test_hybrid_cache_exportability`

Occurrences: 1

Context: ...    )      @pytest.mark.torch_export_test     def test_hybrid_cache_exportability(self):         """         Tests that static cach...

[View in documentation](test_cache_utils.py_docs.md)

### `test_hybrid_chunked_cache`

Occurrences: 1

Context: ...r did not slide as expected.",         )      def test_hybrid_chunked_cache(self):         """         Test hybrid chunked St...

[View in documentation](test_cache_utils.py_docs.md)

### `test_hybrid_chunked_cache_extra_cases`

Occurrences: 1

Context: ..., 0, :, 0].tolist(), [50.0, 60.0, 70.0])      def test_hybrid_chunked_cache_extra_cases(self):         """         Covers the new cases t...

[View in documentation](test_cache_utils.py_docs.md)

### `test_offloaded_cache_uses_less_memory_than_dynamic_cache`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_offloaded_cache_uses_less_memory_than_dynamic_cache(self):         """Tests that offloading uses less...

[View in documentation](test_cache_utils.py_docs.md)

### `test_quantized_cache_generation`

Occurrences: 1

Context: ...rameterized.expand([("quanto"), ("HQQ")])     def test_quantized_cache_generation(self, backend):         """Tests that QuantizedCa...

[View in documentation](test_cache_utils.py_docs.md)

### `test_sliding_window_cache`

Occurrences: 1

Context: ...StaticCache Scenario 2 failed"         )      def test_sliding_window_cache(self):         """Test fully sliding StaticCache ...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache`

Occurrences: 1

Context: ...tion": pos_out_of_bounds},             )      def test_static_cache(self):         """Test StaticCache with manually ...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache_exportability`

Occurrences: 1

Context: ...line")     @pytest.mark.torch_export_test     def test_static_cache_exportability(self):         """         Tests that static cach...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache_greedy_decoding_pad_left`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_static_cache_greedy_decoding_pad_left(self, attn_implementation):         """Tests that...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache_mha_mqa_gqa`

Occurrences: 1

Context: ...sts that don't require loading models"""      def test_static_cache_mha_mqa_gqa(self):         """         Tests that static cach...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache_multi_accelerator`

Occurrences: 1

Context: ...lerator     @slow     @require_read_token     def test_static_cache_multi_accelerator(self):         """Regression test for #35164: sta...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache_no_cuda_graph_skips`

Occurrences: 1

Context: ...                )      @require_torch_gpu     def test_static_cache_no_cuda_graph_skips(self):         """         Tests generating with ...

[View in documentation](test_cache_utils.py_docs.md)

### `test_static_cache_out_of_bounds`

Occurrences: 1

Context: ... 1,  # Static cache by default         )      def test_static_cache_out_of_bounds(self):         """Test StaticCache raises IndexEr...

[View in documentation](test_cache_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport ALL_CACHE_IMPLEMENTATIONS from transformers.testing_utils import (     CaptureStderr,     backend_device_co...

[View in documentation](test_cache_utils.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...l.generate(             **inputs, do_sample=True, top_k=5, max_new_tokens=256, return_dict_in_generate=Tr...

[View in documentation](test_cache_utils.py_docs.md)

### `torch`

Occurrences: 102

Context: ...er_or_equal   if is_torch_available():     import torch      from transformers import (         AutoModel...

[View in documentation](test_cache_utils.py_docs.md)

### `torch_accelerator_module`

Occurrences: 5

Context: ...he_implementation="offloaded", **common)          torch_accelerator_module = backend_torch_accelerator_module(device.type)  ...

[View in documentation](test_cache_utils.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...rator,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_hqq_availabl...

[View in documentation](test_cache_utils.py_docs.md)

### `torch_export_test`

Occurrences: 4

Context: ....export()` and model loading"""      @pytest.mark.torch_export_test     def test_dynamic_cache_exportability(self):  ...

[View in documentation](test_cache_utils.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...ion from parameterized import parameterized  from transformers import set_seed from transformers.generation.conf...

[View in documentation](test_cache_utils.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 2

Context: ...meterized  from transformers import set_seed from transformers.generation.configuration_utils import ALL_CACHE_IMPLEMENTATIONS from transformer...

[View in documentation](test_cache_utils.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 3

Context: ...port_with_cache,         pipeline,     )     from transformers.integrations.executorch import export_with_dynamic_cache   TEST_CACHE_IMP...

[View in documentation](test_cache_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ation_utils import ALL_CACHE_IMPLEMENTATIONS from transformers.testing_utils import (     CaptureStderr,     backend_device_co...

[View in documentation](test_cache_utils.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_hqq_available, is_optimum_quanto_availa...

[View in documentation](test_cache_utils.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...imitations under the License.  import copy import unittest  import pytest from packaging import version from...

[View in documentation](test_cache_utils.py_docs.md)

### `update_len`

Occurrences: 5

Context: ... Not full multi-token update (cache_position[0] + update_len <= max_cache_len)         2) Multi-token update c...

[View in documentation](test_cache_utils.py_docs.md)

### `use_cache`

Occurrences: 13

Context: ...es=DynamicCache(config=model.config),             use_cache=True,         )         self.assertTrue(len(res.p...

[View in documentation](test_cache_utils.py_docs.md)

### `value_cache`

Occurrences: 2

Context: ...caches + 1             if buffer_name.startswith("value_cache"):                 self.assertTrue(buffer.shape[0...

[View in documentation](test_cache_utils.py_docs.md)

### `value_states`

Occurrences: 20

Context: ...states=torch.tensor([[[[1.0]]]]),                 value_states=torch.tensor([[[[1.0]]]]),                 layer_...

[View in documentation](test_cache_utils.py_docs.md)

### `version`

Occurrences: 5

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_cache_utils.py_docs.md)

### `window_size`

Occurrences: 7

Context: ...nd cache instances for all tests."""         self.window_size = 4         self.max_cache_len = 4         self.c...

[View in documentation](test_cache_utils.py_docs.md)

