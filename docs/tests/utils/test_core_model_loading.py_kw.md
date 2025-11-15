# Keywords: test_core_model_loading.py

**File**: `tests/utils/test_core_model_loading.py`
**Keywords extracted**: 101

---

## Keyword Index

### `DummyExperts`

Occurrences: 2

Context: ...   self.v_proj = DummyParamModule((1, 2))   class DummyExperts(nn.Module):     def __init__(self):         super...

[View in documentation](test_core_model_loading.py_docs.md)

### `DummyLayer`

Occurrences: 3

Context: ...f.down_proj = DummyParamModule((2, 2, 2))   class DummyLayer(nn.Module):     def __init__(self):         super...

[View in documentation](test_core_model_loading.py_docs.md)

### `DummyMLP`

Occurrences: 2

Context: ....ModuleList([DummyLayer(), DummyLayer()])   class DummyMLP(nn.Module):     def __init__(self):         super...

[View in documentation](test_core_model_loading.py_docs.md)

### `DummyParamModule`

Occurrences: 7

Context: ...ng), "model.layers.*.mlp.block57.weight")   class DummyParamModule(nn.Module):     def __init__(self, shape):       ...

[View in documentation](test_core_model_loading.py_docs.md)

### `DummyRoot`

Occurrences: 2

Context: ...self.down_proj = DummyParamModule((2, 2))   class DummyRoot(nn.Module):     base_model_prefix = "model"      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `DummySelfAttn`

Occurrences: 2

Context: ...weight = nn.Parameter(torch.zeros(shape))   class DummySelfAttn(nn.Module):     def __init__(self):         super...

[View in documentation](test_core_model_loading.py_docs.md)

### `DummyTopModel`

Occurrences: 2

Context: ...n()         self.experts = DummyExperts()   class DummyTopModel(nn.Module):     def __init__(self):         super...

[View in documentation](test_core_model_loading.py_docs.md)

### `Fp8Dequantize`

Occurrences: 2

Context: ... transformers.integrations.finegrained_fp8 import Fp8Dequantize         else:             self.skipTest("Fine-gra...

[View in documentation](test_core_model_loading.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_core_model_loading.py_docs.md)

### `MergeModulelist`

Occurrences: 3

Context: ..._loading import (     Chunk,     Concatenate,     MergeModulelist,     PermuteForRope,     WeightConverter,     bui...

[View in documentation](test_core_model_loading.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...      super().__init__()         self.layers = nn.ModuleList([DummyLayer(), DummyLayer()])   class DummyMLP(nn...

[View in documentation](test_core_model_loading.py_docs.md)

### `PermuteForRope`

Occurrences: 3

Context: ... Chunk,     Concatenate,     MergeModulelist,     PermuteForRope,     WeightConverter,     build_glob_alt,     con...

[View in documentation](test_core_model_loading.py_docs.md)

### `PretrainedConfig`

Occurrences: 3

Context: ...h import torch.nn as nn  from transformers import PretrainedConfig from transformers.core_model_loading import (    ...

[View in documentation](test_core_model_loading.py_docs.md)

### `RopeLayer`

Occurrences: 2

Context: ...     self.v_proj = RopeProjector()          class RopeLayer(nn.Module):             def __init__(self):      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `RopeModel`

Occurrences: 2

Context: ...   self.self_attn = RopeSelfAttn()          class RopeModel(nn.Module):             base_model_prefix = "mode...

[View in documentation](test_core_model_loading.py_docs.md)

### `RopeProjector`

Occurrences: 4

Context: ...ad_dim         block_size = (4, 4)          class RopeProjector(nn.Module):             def __init__(self, *, wit...

[View in documentation](test_core_model_loading.py_docs.md)

### `RopeSelfAttn`

Occurrences: 2

Context: ...Parameter(torch.ones(scale_shape))          class RopeSelfAttn(nn.Module):             def __init__(self):      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `SimpleNamespace`

Occurrences: 2

Context: ...er the License. import unittest from types import SimpleNamespace  import torch import torch.nn as nn  from transfo...

[View in documentation](test_core_model_loading.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...available   class TestWeightGlobMatching(unittest.TestCase):     def setUp(self):         self.weight_globs_...

[View in documentation](test_core_model_loading.py_docs.md)

### `TestConvertAndLoadStateDict`

Occurrences: 1

Context: ...yTopModel()         self.mlp = DummyMLP()   class TestConvertAndLoadStateDict(unittest.TestCase):     def test_moe_and_qkv_conv...

[View in documentation](test_core_model_loading.py_docs.md)

### `TestWeightGlobMatching`

Occurrences: 1

Context: ...s.import_utils import is_triton_available   class TestWeightGlobMatching(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_core_model_loading.py_docs.md)

### `WeightConverter`

Occurrences: 6

Context: ...ate,     MergeModulelist,     PermuteForRope,     WeightConverter,     build_glob_alt,     convert_and_load_state_d...

[View in documentation](test_core_model_loading.py_docs.md)

### `__init__`

Occurrences: 23

Context: ...ht")   class DummyParamModule(nn.Module):     def __init__(self, shape):         super().__init__()         ...

[View in documentation](test_core_model_loading.py_docs.md)

### `alt_any`

Occurrences: 4

Context: ...    "embed_tokens.weight",         ]         self.alt_any, self.map_any = build_glob_alt(self.weight_globs_...

[View in documentation](test_core_model_loading.py_docs.md)

### `alt_digits`

Occurrences: 5

Context: ...    "embed_tokens.weight",         ]         self.alt_digits, self.map_digits = build_glob_alt(self.weight_glo...

[View in documentation](test_core_model_loading.py_docs.md)

### `assert_close`

Occurrences: 11

Context: ....stack(w3, dim=0)], dim=1)          torch.testing.assert_close(             model_state["model.layers.0.experts....

[View in documentation](test_core_model_loading.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...mModule((2, 2))   class DummyRoot(nn.Module):     base_model_prefix = "model"      def __init__(self):         super(...

[View in documentation](test_core_model_loading.py_docs.md)

### `block_size`

Occurrences: 8

Context: ... = 4         out_dim = n_heads * head_dim         block_size = (4, 4)          class RopeProjector(nn.Module):...

[View in documentation](test_core_model_loading.py_docs.md)

### `build_glob_alt`

Occurrences: 6

Context: ...ist,     PermuteForRope,     WeightConverter,     build_glob_alt,     convert_and_load_state_dict_in_model,     ma...

[View in documentation](test_core_model_loading.py_docs.md)

### `cat_gate`

Occurrences: 3

Context: ...    model_state = model.state_dict()          def cat_gate(layer_prefix: str) -> torch.Tensor:             w...

[View in documentation](test_core_model_loading.py_docs.md)

### `convert_and_load_state_dict_in_model`

Occurrences: 3

Context: ...ope,     WeightConverter,     build_glob_alt,     convert_and_load_state_dict_in_model,     match_glob, ) from transformers.utils.import...

[View in documentation](test_core_model_loading.py_docs.md)

### `core_model_loading`

Occurrences: 1

Context: ...formers import PretrainedConfig from transformers.core_model_loading import (     Chunk,     Concatenate,     MergeMod...

[View in documentation](test_core_model_loading.py_docs.md)

### `dequantized_q`

Occurrences: 2

Context: ...nt = Fp8Dequantize(block_size=block_size)         dequantized_q = dequant.convert(             [model_state[q_wei...

[View in documentation](test_core_model_loading.py_docs.md)

### `down_proj`

Occurrences: 7

Context: ...p_proj = DummyParamModule((2, 4, 2))         self.down_proj = DummyParamModule((2, 2, 2))   class DummyLayer(...

[View in documentation](test_core_model_loading.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...l.layers.*.self_attn.q_proj.weight",             "embed_tokens.weight",         ]         self.alt_digits, self....

[View in documentation](test_core_model_loading.py_docs.md)

### `expected_dtype`

Occurrences: 2

Context: ...    self.assertIn(scale_key, model_state)         expected_dtype = torch.float8_e4m3fn if hasattr(torch, "float8_e...

[View in documentation](test_core_model_loading.py_docs.md)

### `expected_k`

Occurrences: 5

Context: ...elf_attn.qkv_proj.weight"             expected_q, expected_k, expected_v = torch.chunk(raw_tensors[key], chunk...

[View in documentation](test_core_model_loading.py_docs.md)

### `expected_q`

Occurrences: 4

Context: ...layer_idx}.self_attn.qkv_proj.weight"             expected_q, expected_k, expected_v = torch.chunk(raw_tensors...

[View in documentation](test_core_model_loading.py_docs.md)

### `expected_v`

Occurrences: 4

Context: ..._proj.weight"             expected_q, expected_k, expected_v = torch.chunk(raw_tensors[key], chunks=3, dim=0) ...

[View in documentation](test_core_model_loading.py_docs.md)

### `gate_up_proj`

Occurrences: 15

Context: ..._globs_digits = [             "model.layers.*.mlp.gate_up_proj.weight",             "model.layers.*.self_attn.q_...

[View in documentation](test_core_model_loading.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...on to be installed.")         n_heads = 2         head_dim = 4         in_dim = 4         out_dim = n_heads ...

[View in documentation](test_core_model_loading.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ..._model,     match_glob, ) from transformers.utils.import_utils import is_triton_available   class TestWeightGlob...

[View in documentation](test_core_model_loading.py_docs.md)

### `in_dim`

Occurrences: 9

Context: ...         n_heads = 2         head_dim = 4         in_dim = 4         out_dim = n_heads * head_dim         ...

[View in documentation](test_core_model_loading.py_docs.md)

### `is_triton_available`

Occurrences: 2

Context: ...ob, ) from transformers.utils.import_utils import is_triton_available   class TestWeightGlobMatching(unittest.TestCase)...

[View in documentation](test_core_model_loading.py_docs.md)

### `k_proj`

Occurrences: 10

Context: ...oj.weight",             "model.layers.*.self_attn.k_proj.weight",             "model.layers.*.self_attn.v_...

[View in documentation](test_core_model_loading.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...ack_down("model.layers.1")         )          for layer_idx in range(2):             key = f"model.layers.{la...

[View in documentation](test_core_model_loading.py_docs.md)

### `layer_prefix`

Occurrences: 8

Context: ..._state = model.state_dict()          def cat_gate(layer_prefix: str) -> torch.Tensor:             w1 = [        ...

[View in documentation](test_core_model_loading.py_docs.md)

### `map_any`

Occurrences: 4

Context: ...ens.weight",         ]         self.alt_any, self.map_any = build_glob_alt(self.weight_globs_any)      def ...

[View in documentation](test_core_model_loading.py_docs.md)

### `map_digits`

Occurrences: 5

Context: ....weight",         ]         self.alt_digits, self.map_digits = build_glob_alt(self.weight_globs_digits)       ...

[View in documentation](test_core_model_loading.py_docs.md)

### `match_glob`

Occurrences: 13

Context: ...lt,     convert_and_load_state_dict_in_model,     match_glob, ) from transformers.utils.import_utils import is...

[View in documentation](test_core_model_loading.py_docs.md)

### `model_state`

Occurrences: 19

Context: ...et())         self.assertEqual(misc, {})          model_state = model.state_dict()          def cat_gate(layer_...

[View in documentation](test_core_model_loading.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ...n tests require Triton to be installed.")         n_heads = 2         head_dim = 4         in_dim = 4      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ....config = PretrainedConfig()         model.config.num_attention_heads = n_heads          raw_q = torch.tensor(         ...

[View in documentation](test_core_model_loading.py_docs.md)

### `out_dim`

Occurrences: 9

Context: ...2         head_dim = 4         in_dim = 4         out_dim = n_heads * head_dim         block_size = (4, 4) ...

[View in documentation](test_core_model_loading.py_docs.md)

### `param_name`

Occurrences: 2

Context: ... "param_needs_quantization": lambda self, _model, param_name: param_name.endswith("q_proj.weight"),           ...

[View in documentation](test_core_model_loading.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...lock_size=bs)                 ),                 "param_needs_quantization": lambda self, _model, param_name: param_name.end...

[View in documentation](test_core_model_loading.py_docs.md)

### `permute_op`

Occurrences: 5

Context: ...et())         self.assertEqual(misc, {})          permute_op = PermuteForRope()         permute_op.config = mo...

[View in documentation](test_core_model_loading.py_docs.md)

### `pre_quantized`

Occurrences: 1

Context: ..._name.endswith("q_proj.weight"),                 "pre_quantized": False,             },         )         quantiz...

[View in documentation](test_core_model_loading.py_docs.md)

### `q_proj`

Occurrences: 16

Context: ...oj.weight",             "model.layers.*.self_attn.q_proj.weight",             "embed_tokens.weight",      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `q_weight_key`

Occurrences: 4

Context: ...0.self_attn.v_proj.weight"], expected_v)          q_weight_key = "model.layers.0.self_attn.q_proj.weight"       ...

[View in documentation](test_core_model_loading.py_docs.md)

### `qkv_proj`

Occurrences: 7

Context: ...0, 53.0]]),             "model.layers.0.self_attn.qkv_proj.weight": torch.tensor([[1.0, 2.0], [3.0, 4.0], [5...

[View in documentation](test_core_model_loading.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...s=block_size: setattr(                     self, "quantization_config", SimpleNamespace(weight_block_size=bs)          ...

[View in documentation](test_core_model_loading.py_docs.md)

### `quantizer_cls`

Occurrences: 2

Context: ..._attn.qkv_proj.weight": raw_qkv.clone()}          quantizer_cls = type(             "FineGrainedFP8HfQuantizer", ...

[View in documentation](test_core_model_loading.py_docs.md)

### `raw_k`

Occurrences: 4

Context: ...           dtype=torch.float32,         )         raw_k = torch.arange(out_dim * in_dim, dtype=torch.floa...

[View in documentation](test_core_model_loading.py_docs.md)

### `raw_q`

Occurrences: 3

Context: ...del.config.num_attention_heads = n_heads          raw_q = torch.tensor(             [                 [1....

[View in documentation](test_core_model_loading.py_docs.md)

### `raw_qkv`

Occurrences: 2

Context: ...float32).reshape(out_dim, in_dim) + 100.0         raw_qkv = torch.cat([raw_q, raw_k, raw_v], dim=0)        ...

[View in documentation](test_core_model_loading.py_docs.md)

### `raw_tensors`

Occurrences: 10

Context: ...       model.config = PretrainedConfig()          raw_tensors = {             "model.layers.0.experts.0.w1.weig...

[View in documentation](test_core_model_loading.py_docs.md)

### `raw_v`

Occurrences: 3

Context: ...e=torch.float32).reshape(out_dim, in_dim)         raw_v = torch.arange(out_dim * in_dim, dtype=torch.floa...

[View in documentation](test_core_model_loading.py_docs.md)

### `scale_key`

Occurrences: 5

Context: ... "model.layers.0.self_attn.q_proj.weight"         scale_key = "model.layers.0.self_attn.q_proj.weight_scale_i...

[View in documentation](test_core_model_loading.py_docs.md)

### `scale_shape`

Occurrences: 2

Context: ...               if with_scale:                     scale_shape = (out_dim // block_size[0], in_dim // block_size...

[View in documentation](test_core_model_loading.py_docs.md)

### `self_attn`

Occurrences: 36

Context: ...gate_up_proj.weight",             "model.layers.*.self_attn.q_proj.weight",             "embed_tokens.weight"...

[View in documentation](test_core_model_loading.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...estWeightGlobMatching(unittest.TestCase):     def setUp(self):         self.weight_globs_digits = [      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `stack_down`

Occurrences: 3

Context: ...cat_gate("model.layers.1")         )          def stack_down(layer_prefix: str) -> torch.Tensor:             r...

[View in documentation](test_core_model_loading.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...([[60.0, 61.0], [62.0, 63.0]]),         }         state_dict = {k: v.clone() for k, v in raw_tensors.items()} ...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_anchor_full_match_only`

Occurrences: 1

Context: ...rs.*.self_attn.v_proj.weight",         )      def test_anchor_full_match_only(self):         self.assertIsNotNone(match_glob("m...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_anychar_star_accepts_nondigits`

Occurrences: 1

Context: ...rs.*.self_attn.q_proj.weight",         )      def test_anychar_star_accepts_nondigits(self):         self.assertEqual(             matc...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_digits_only_star_accepts_digits`

Occurrences: 1

Context: ...self.map_digits), "embed_tokens.weight")      def test_digits_only_star_accepts_digits(self):         self.assertEqual(             matc...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_exact_match`

Occurrences: 1

Context: ... = build_glob_alt(self.weight_globs_any)      def test_exact_match(self):         self.assertEqual(match_glob("embed...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_large_batch_performance_smoke`

Occurrences: 1

Context: ...eight.bar", self.alt_any, self.map_any))      def test_large_batch_performance_smoke(self):         # Not a perf benchmark, but ensure...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_leftmost_alternative_wins_for_overlapping_patterns`

Occurrences: 1

Context: ...ght", self.alt_digits, self.map_digits))      def test_leftmost_alternative_wins_for_overlapping_patterns(self):         # Overlapping patterns: both could...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_moe_and_qkv_conversion`

Occurrences: 1

Context: ...nvertAndLoadStateDict(unittest.TestCase):     def test_moe_and_qkv_conversion(self):         model = DummyRoot()         model....

[View in documentation](test_core_model_loading.py_docs.md)

### `test_multiple_patterns_same_prefix`

Occurrences: 1

Context: ... "model.layers.*.mlp.*.weight"         )      def test_multiple_patterns_same_prefix(self):         globs = [             "model.layer...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_no_match`

Occurrences: 1

Context: ...rs.*.mlp.gate_up_proj.weight",         )      def test_no_match(self):         self.assertIsNone(match_glob("mode...

[View in documentation](test_core_model_loading.py_docs.md)

### `test_qkv_chunk_rope_permute_with_fp8_quantization`

Occurrences: 1

Context: ....weight"], raw_tensors["mlp.w2.weight"])      def test_qkv_chunk_rope_permute_with_fp8_quantization(self):         if is_triton_available():         ...

[View in documentation](test_core_model_loading.py_docs.md)

### `torch`

Occurrences: 52

Context: ...nittest from types import SimpleNamespace  import torch import torch.nn as nn  from transformers import P...

[View in documentation](test_core_model_loading.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...types import SimpleNamespace  import torch import torch.nn as nn  from transformers import PretrainedConfig ...

[View in documentation](test_core_model_loading.py_docs.md)

### `tp_plan`

Occurrences: 2

Context: ...l(             model, state_dict, weight_mapping, tp_plan=None, quantizer=None         )          self.asse...

[View in documentation](test_core_model_loading.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mespace  import torch import torch.nn as nn  from transformers import PretrainedConfig from transformers.core_mo...

[View in documentation](test_core_model_loading.py_docs.md)

### `transformers.core_model_loading`

Occurrences: 1

Context: ...n  from transformers import PretrainedConfig from transformers.core_model_loading import (     Chunk,     Concatenate,     MergeMod...

[View in documentation](test_core_model_loading.py_docs.md)

### `transformers.integrations.finegrained_fp8`

Occurrences: 1

Context: ...       if is_triton_available():             from transformers.integrations.finegrained_fp8 import Fp8Dequantize         else:             se...

[View in documentation](test_core_model_loading.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ..._load_state_dict_in_model,     match_glob, ) from transformers.utils.import_utils import is_triton_available   class TestWeightGlob...

[View in documentation](test_core_model_loading.py_docs.md)

### `types`

Occurrences: 1

Context: ...mitations under the License. import unittest from types import SimpleNamespace  import torch import torch...

[View in documentation](test_core_model_loading.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...sions and # limitations under the License. import unittest from types import SimpleNamespace  import torch i...

[View in documentation](test_core_model_loading.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.assertIsNone(match_glob("model.layers.0.mlp.up_proj.weight", self.alt_digits, self.map_digits))      ...

[View in documentation](test_core_model_loading.py_docs.md)

### `v_proj`

Occurrences: 10

Context: ...oj.weight",             "model.layers.*.self_attn.v_proj.weight",         ]         alt, mapping = build_g...

[View in documentation](test_core_model_loading.py_docs.md)

### `weight_block_size`

Occurrences: 1

Context: ...     self, "quantization_config", SimpleNamespace(weight_block_size=bs)                 ),                 "param_nee...

[View in documentation](test_core_model_loading.py_docs.md)

### `weight_globs_any`

Occurrences: 2

Context: ..._glob_alt(self.weight_globs_digits)          self.weight_globs_any = [             "model.layers.*.mlp.gate_up_proj....

[View in documentation](test_core_model_loading.py_docs.md)

### `weight_globs_digits`

Occurrences: 2

Context: ...test.TestCase):     def setUp(self):         self.weight_globs_digits = [             "model.layers.*.mlp.gate_up_proj....

[View in documentation](test_core_model_loading.py_docs.md)

### `weight_mapping`

Occurrences: 4

Context: ...clone() for k, v in raw_tensors.items()}          weight_mapping = [             WeightConverter(                 ...

[View in documentation](test_core_model_loading.py_docs.md)

### `weight_scale_inv`

Occurrences: 2

Context: ...in_dim // block_size[1])                     self.weight_scale_inv = nn.Parameter(torch.ones(scale_shape))          ...

[View in documentation](test_core_model_loading.py_docs.md)

### `with_scale`

Occurrences: 3

Context: ...tor(nn.Module):             def __init__(self, *, with_scale: bool = False):                 super().__init__(...

[View in documentation](test_core_model_loading.py_docs.md)

