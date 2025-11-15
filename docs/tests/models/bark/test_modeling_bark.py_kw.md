# Keywords: test_modeling_bark.py

**File**: `tests/models/bark/test_modeling_bark.py`
**Keywords extracted**: 226

---

## Keyword Index

### `BarkCausalModel`

Occurrences: 7

Context: ...t cached_property  from transformers import (     BarkCausalModel,     BarkCoarseConfig,     BarkConfig,     BarkFi...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkCoarseConfig`

Occurrences: 3

Context: ...om transformers import (     BarkCausalModel,     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSema...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkCoarseGenerationConfig`

Occurrences: 3

Context: ...s.bark.generation_configuration_bark import (     BarkCoarseGenerationConfig,     BarkFineGenerationConfig,     BarkSemanticGe...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkCoarseModel`

Occurrences: 4

Context: ...ort torch      from transformers import (         BarkCoarseModel,         BarkFineModel,         BarkModel,       ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkCoarseModelTest`

Occurrences: 1

Context: ...e, num_return_sequences=3)   @require_torch class BarkCoarseModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkCoarseModelTester`

Occurrences: 3

Context: ...e, output_from_no_past_slice, atol=1e-3))   class BarkCoarseModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkConfig`

Occurrences: 2

Context: ... (     BarkCausalModel,     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig,     ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkFineConfig`

Occurrences: 3

Context: ...lModel,     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig,     is_torch_available, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkFineGenerationConfig`

Occurrences: 3

Context: ...bark import (     BarkCoarseGenerationConfig,     BarkFineGenerationConfig,     BarkSemanticGenerationConfig, ) from transfo...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkFineModel`

Occurrences: 9

Context: ...formers import (         BarkCoarseModel,         BarkFineModel,         BarkModel,         BarkProcessor,       ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkFineModelTest`

Occurrences: 1

Context: ...e, num_return_sequences=3)   @require_torch class BarkFineModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkFineModelTester`

Occurrences: 3

Context: ...e, output_from_no_past_slice, atol=1e-3))   class BarkFineModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkModel`

Occurrences: 2

Context: ...  BarkCoarseModel,         BarkFineModel,         BarkModel,         BarkProcessor,         BarkSemanticModel...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkModelIntegrationTests`

Occurrences: 1

Context: ...inputs_dict, model_class))   @require_torch class BarkModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkModelTester`

Occurrences: 1

Context: ...e, output_from_no_past_slice, atol=1e-3))   class BarkModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkProcessor`

Occurrences: 2

Context: ...        BarkFineModel,         BarkModel,         BarkProcessor,         BarkSemanticModel,     )   class BarkSem...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkSemanticConfig`

Occurrences: 3

Context: ...seConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig,     is_torch_available, ) from transformers.mode...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkSemanticGenerationConfig`

Occurrences: 3

Context: ...nerationConfig,     BarkFineGenerationConfig,     BarkSemanticGenerationConfig, ) from transformers.testing_utils import (     b...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkSemanticModel`

Occurrences: 4

Context: ...        BarkModel,         BarkProcessor,         BarkSemanticModel,     )   class BarkSemanticModelTester:     def _...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkSemanticModelTest`

Occurrences: 1

Context: ...300          return config   @require_torch class BarkSemanticModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_bark.py_docs.md)

### `BarkSemanticModelTester`

Occurrences: 3

Context: ...ocessor,         BarkSemanticModel,     )   class BarkSemanticModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bark.py_docs.md)

### `EncodecModelTester`

Occurrences: 2

Context: ..._mask from ..encodec.test_modeling_encodec import EncodecModelTester   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bark.py_docs.md)

### `FineModel`

Occurrences: 1

Context: ...   model(**inputs)[0]      @unittest.skip(reason="FineModel relies on codebook idx and does not return same l...

[View in documentation](test_modeling_bark.py_docs.md)

### `GenerationMixin`

Occurrences: 1

Context: ...    # Bark has custom generate without inheriting GenerationMixin. This test could prevent regression.         self...

[View in documentation](test_modeling_bark.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bark.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bark.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ..encodec...

[View in documentation](test_modeling_bark.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...el.set_input_embeddings(                 torch.nn.ModuleList([torch.nn.Embedding(10, 10) for _ in range(config...

[View in documentation](test_modeling_bark.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_bark.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Bark model."""  import copy import inspect import...

[View in documentation](test_modeling_bark.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_bark.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (BarkSemanticModel,) if...

[View in documentation](test_modeling_bark.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...l,     )   class BarkSemanticModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bark.py_docs.md)

### `all_generative_model_classes`

Occurrences: 4

Context: ...` does not, so we run generation tests there.     all_generative_model_classes = (BarkCausalModel,) if is_torch_available() else...

[View in documentation](test_modeling_bark.py_docs.md)

### `all_model_classes`

Occurrences: 16

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (BarkSemanticModel,) if is_torch_available() el...

[View in documentation](test_modeling_bark.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_bark.py_docs.md)

### `assertListAlmostEqual`

Occurrences: 2

Context: ....0)          # checks if same output         self.assertListAlmostEqual(output_with_no_offload.squeeze().tolist(), output...

[View in documentation](test_modeling_bark.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...s = model(**inputs)[0]              torch.testing.assert_close(out_embeds, out_ids)      @require_torch_fp16    ...

[View in documentation](test_modeling_bark.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...             "input_ids": input_ids,             "attention_mask": input_mask,         }          return config, i...

[View in documentation](test_modeling_bark.py_docs.md)

### `audio_lengths`

Occurrences: 4

Context: ...ce)          # generate in batch         outputs, audio_lengths = self.model.generate(**input_ids, **args, return...

[View in documentation](test_modeling_bark.py_docs.md)

### `backend_torch_accelerator_module`

Occurrences: 2

Context: ...g, ) from transformers.testing_utils import (     backend_torch_accelerator_module,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_bark.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...f __init__(         self,         parent,         batch_size=3,  # need batch_size != num_hidden_layers       ...

[View in documentation](test_modeling_bark.py_docs.md)

### `block_size`

Occurrences: 2

Context: ...onfig(             max_fine_history_length=config.block_size // 2,             max_fine_input_length=config.bl...

[View in documentation](test_modeling_bark.py_docs.md)

### `bos_token_id`

Occurrences: 9

Context: ...nitializer_range = initializer_range         self.bos_token_id = output_vocab_size - 1         self.eos_token_id...

[View in documentation](test_modeling_bark.py_docs.md)

### `cached_property`

Occurrences: 7

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import (     BarkCausalModel, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...nt regression.         self.assertTrue(self.model.can_generate())      @slow     def test_generate_semantic(self...

[View in documentation](test_modeling_bark.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ix for each codebook             for model_embed, cloned_embeddings in zip(model_embed_list, cloned_embeddings_list):...

[View in documentation](test_modeling_bark.py_docs.md)

### `cloned_embeddings_list`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings_list = [model_embed.weight.clone() for model_embed in ...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_acoustics`

Occurrences: 2

Context: ...           )              output_ids = self.model.coarse_acoustics.generate(                 output_ids,            ...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_acoustics_config`

Occurrences: 3

Context: ...g.semantic_config.vocab_size = 300         config.coarse_acoustics_config.vocab_size = 300         config.fine_acoustics_co...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_acoustics_kwargs`

Occurrences: 4

Context: ...    parent,         semantic_kwargs=None,         coarse_acoustics_kwargs=None,         fine_acoustics_kwargs=None,        ...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_acoustics_model_tester`

Occurrences: 2

Context: ...delTester(parent, **semantic_kwargs)         self.coarse_acoustics_model_tester = BarkCoarseModelTester(parent, **coarse_acoustic...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_do_sample`

Occurrences: 2

Context: ...   **input_ids, do_sample=False, temperature=1.0, coarse_do_sample=True, coarse_temperature=0.7             )       ...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_generation_config`

Occurrences: 14

Context: ...icGenerationConfig(semantic_vocab_size=0)         coarse_generation_config = BarkCoarseGenerationConfig(n_coarse_codebooks=c...

[View in documentation](test_modeling_bark.py_docs.md)

### `coarse_temperature`

Occurrences: 3

Context: ...le=False, temperature=1.0, coarse_do_sample=True, coarse_temperature=0.7             )             output_ids_without_...

[View in documentation](test_modeling_bark.py_docs.md)

### `codebook_idx`

Occurrences: 6

Context: ...odes_given - 1 and self.n_codes_total - 1         codebook_idx = ids_tensor((1,), self.n_codes_total - self.n_co...

[View in documentation](test_modeling_bark.py_docs.md)

### `codebook_size`

Occurrences: 11

Context: ...codebooks=config.n_codes_total,         )         codebook_size = config.vocab_size - 1          model.generate( ...

[View in documentation](test_modeling_bark.py_docs.md)

### `codec_kwargs`

Occurrences: 4

Context: ...None,         fine_acoustics_kwargs=None,         codec_kwargs=None,         is_training=False,  # for now train...

[View in documentation](test_modeling_bark.py_docs.md)

### `codec_model_tester`

Occurrences: 2

Context: ...ter(parent, **fine_acoustics_kwargs)         self.codec_model_tester = EncodecModelTester(parent, **codec_kwargs)     ...

[View in documentation](test_modeling_bark.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_bark.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)         self.config_tester = ConfigTester(self, config_class=BarkSemanticConfig, n_embd=37)      def test_conf...

[View in documentation](test_modeling_bark.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ster = BarkSemanticModelTester(self)         self.config_tester = ConfigTester(self, config_class=BarkSemanticCon...

[View in documentation](test_modeling_bark.py_docs.md)

### `copy`

Occurrences: 9

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_bark.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 5

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = BarkS...

[View in documentation](test_modeling_bark.py_docs.md)

### `do_sample`

Occurrences: 18

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_bark.py_docs.md)

### `early_stopping`

Occurrences: 2

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)   @require_torch c...

[View in documentation](test_modeling_bark.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ...rch_device)              torch_accelerator_module.empty_cache()              memory_before_offload = torch_acce...

[View in documentation](test_modeling_bark.py_docs.md)

### `enable_cpu_offload`

Occurrences: 1

Context: ...    # activate cpu offload             self.model.enable_cpu_offload()              memory_after_offload = torch_accel...

[View in documentation](test_modeling_bark.py_docs.md)

### `eos_token_id`

Occurrences: 9

Context: ...bos_token_id = output_vocab_size - 1         self.eos_token_id = output_vocab_size - 1         self.pad_token_id...

[View in documentation](test_modeling_bark.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["codebook_idx", "input_ids"]             self....

[View in documentation](test_modeling_bark.py_docs.md)

### `expected_output_ids`

Occurrences: 14

Context: ... = self.inputs          # check first ids         expected_output_ids = [7363, 321, 41, 1461, 6915, 952, 326, 41, 41, 9...

[View in documentation](test_modeling_bark.py_docs.md)

### `fine_acoustics`

Occurrences: 1

Context: ...eedy decoding             output_ids = self.model.fine_acoustics.generate(                 output_ids,            ...

[View in documentation](test_modeling_bark.py_docs.md)

### `fine_acoustics_config`

Occurrences: 3

Context: ..._acoustics_config.vocab_size = 300         config.fine_acoustics_config.vocab_size = 300          config.semantic_config....

[View in documentation](test_modeling_bark.py_docs.md)

### `fine_acoustics_kwargs`

Occurrences: 4

Context: ...ne,         coarse_acoustics_kwargs=None,         fine_acoustics_kwargs=None,         codec_kwargs=None,         is_train...

[View in documentation](test_modeling_bark.py_docs.md)

### `fine_acoustics_model_tester`

Occurrences: 2

Context: ...r(parent, **coarse_acoustics_kwargs)         self.fine_acoustics_model_tester = BarkFineModelTester(parent, **fine_acoustics_kw...

[View in documentation](test_modeling_bark.py_docs.md)

### `fine_generation_config`

Occurrences: 10

Context: ...(n_coarse_codebooks=config.n_codes_given)         fine_generation_config = BarkFineGenerationConfig(             max_fine_...

[View in documentation](test_modeling_bark.py_docs.md)

### `fine_temperature`

Occurrences: 2

Context: ...          coarse_temperature=0.7,                 fine_temperature=0.3,             )              output_ids_with_m...

[View in documentation](test_modeling_bark.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...rname)                 model2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)            ...

[View in documentation](test_modeling_bark.py_docs.md)

### `functools`

Occurrences: 1

Context: ...port inspect import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_bark.py_docs.md)

### `generation_config`

Occurrences: 6

Context: ...onfig = BarkSemanticGenerationConfig(**self.model.generation_config.semantic_config)         return semantic_generati...

[View in documentation](test_modeling_bark.py_docs.md)

### `generation_configs`

Occurrences: 1

Context: ...torch_device)         model.half()          # toy generation_configs         semantic_generation_config = BarkSemantic...

[View in documentation](test_modeling_bark.py_docs.md)

### `generation_configuration_bark`

Occurrences: 1

Context: ..._torch_available, ) from transformers.models.bark.generation_configuration_bark import (     BarkCoarseGenerationConfig,     Bark...

[View in documentation](test_modeling_bark.py_docs.md)

### `get_config`

Occurrences: 15

Context: ...ch_size, self.seq_length])          config = self.get_config()          inputs_dict = {             "input_ids...

[View in documentation](test_modeling_bark.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ... del inputs["input_ids"]              wte = model.get_input_embeddings()             inputs["input_embeds"] = wte(input_...

[View in documentation](test_modeling_bark.py_docs.md)

### `get_memory_footprint`

Occurrences: 1

Context: ...)             model_memory_footprint = self.model.get_memory_footprint()              # activate cpu offload            ...

[View in documentation](test_modeling_bark.py_docs.md)

### `get_output_embeddings`

Occurrences: 4

Context: ...odes_total)])             )             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_bark.py_docs.md)

### `get_pipeline_config`

Occurrences: 5

Context: ... window_size=self.window_size,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_bark.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...ab_size=33,         output_vocab_size=33,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bark.py_docs.md)

### `history_prompt`

Occurrences: 13

Context: ...odel.generate(             input_ids,             history_prompt=None,             temperature=None,             s...

[View in documentation](test_modeling_bark.py_docs.md)

### `ids_tensor`

Occurrences: 17

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ..encodec.test_modeli...

[View in documentation](test_modeling_bark.py_docs.md)

### `initializer_range`

Occurrences: 9

Context: ...    dropout=0.1,         window_size=256,         initializer_range=0.02,         n_codes_total=8,  # for BarkFineMod...

[View in documentation](test_modeling_bark.py_docs.md)

### `input_dict`

Occurrences: 6

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_bark.py_docs.md)

### `input_embeds`

Occurrences: 7

Context: ... model.get_input_embeddings()             inputs["input_embeds"] = wte(input_ids)              with torch.no_gra...

[View in documentation](test_modeling_bark.py_docs.md)

### `input_ids`

Occurrences: 93

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bark.py_docs.md)

### `input_mask`

Occurrences: 9

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_bark.py_docs.md)

### `inputs`

Occurrences: 36

Context: ...rch_device)             model.eval()              inputs = copy.deepcopy(self._prepare_for_class(inputs_di...

[View in documentation](test_modeling_bark.py_docs.md)

### `inputs_dict`

Occurrences: 45

Context: ...th])          config = self.get_config()          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_bark.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...e as the input arg is called "input_embeds", not "inputs_embeds"     def test_inputs_embeds_matches_input_ids(sel...

[View in documentation](test_modeling_bark.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...or the PyTorch Bark model."""  import copy import inspect import tempfile import unittest from functools im...

[View in documentation](test_modeling_bark.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=15,         dropout=0.1,         window_size=256,...

[View in documentation](test_modeling_bark.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ... self.n_codes_given = n_codes_given          self.is_encoder_decoder = False      def prepare_config_and_inputs(self):...

[View in documentation](test_modeling_bark.py_docs.md)

### `is_torch_available`

Occurrences: 7

Context: ...,     BarkFineConfig,     BarkSemanticConfig,     is_torch_available, ) from transformers.models.bark.generation_confi...

[View in documentation](test_modeling_bark.py_docs.md)

### `is_training`

Occurrences: 13

Context: ...= num_hidden_layers         seq_length=4,         is_training=False,  # for now training is not supported      ...

[View in documentation](test_modeling_bark.py_docs.md)

### `kwargs`

Occurrences: 1

Context: ...          # Should be able to read min_eos_p from kwargs         with torch.no_grad():             torch.m...

[View in documentation](test_modeling_bark.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...s         with torch.no_grad():             torch.manual_seed(0)             output_ids_without_min_eos_p = sel...

[View in documentation](test_modeling_bark.py_docs.md)

### `max_fine_history_length`

Occurrences: 1

Context: ...on_config = BarkFineGenerationConfig(             max_fine_history_length=config.block_size // 2,             max_fine_inpu...

[View in documentation](test_modeling_bark.py_docs.md)

### `max_fine_input_length`

Occurrences: 1

Context: ...istory_length=config.block_size // 2,             max_fine_input_length=config.block_size,             n_fine_codebooks=c...

[View in documentation](test_modeling_bark.py_docs.md)

### `memory_after_offload`

Occurrences: 2

Context: ...     self.model.enable_cpu_offload()              memory_after_offload = torch_accelerator_module.memory_allocated()    ...

[View in documentation](test_modeling_bark.py_docs.md)

### `memory_allocated`

Occurrences: 2

Context: ... memory_before_offload = torch_accelerator_module.memory_allocated()             model_memory_footprint = self.model...

[View in documentation](test_modeling_bark.py_docs.md)

### `memory_before_offload`

Occurrences: 2

Context: ...rch_accelerator_module.empty_cache()              memory_before_offload = torch_accelerator_module.memory_allocated()    ...

[View in documentation](test_modeling_bark.py_docs.md)

### `min_eos_p`

Occurrences: 8

Context: ...op(self):         input_ids = self.inputs         min_eos_p = 0.01          # check first ids         expecte...

[View in documentation](test_modeling_bark.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_bark.py_docs.md)

### `model`

Occurrences: 141

Context: ...he License. """Testing suite for the PyTorch Bark model."""  import copy import inspect import tempfile i...

[View in documentation](test_modeling_bark.py_docs.md)

### `model_class`

Occurrences: 36

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_bark.py_docs.md)

### `model_embed`

Occurrences: 6

Context: ...vocab_size)             cloned_embeddings_list = [model_embed.weight.clone() for model_embed in model_embed_lis...

[View in documentation](test_modeling_bark.py_docs.md)

### `model_embed_list`

Occurrences: 7

Context: ...trieve the embeddings and clone theme             model_embed_list = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_bark.py_docs.md)

### `model_memory_footprint`

Occurrences: 2

Context: ...accelerator_module.memory_allocated()             model_memory_footprint = self.model.get_memory_footprint()              ...

[View in documentation](test_modeling_bark.py_docs.md)

### `model_tester`

Occurrences: 23

Context: ...eddings = True      def setUp(self):         self.model_tester = BarkSemanticModelTester(self)         self.conf...

[View in documentation](test_modeling_bark.py_docs.md)

### `model_vocab_size`

Occurrences: 17

Context: ... False:                 model.eval()              model_vocab_size = config.vocab_size             # Retrieve the em...

[View in documentation](test_modeling_bark.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ... check for the first embedding matrix             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_bark.py_docs.md)

### `n_coarse_codebooks`

Occurrences: 1

Context: ...se_generation_config = BarkCoarseGenerationConfig(n_coarse_codebooks=config.n_codes_given)         fine_generation_con...

[View in documentation](test_modeling_bark.py_docs.md)

### `n_codes_given`

Occurrences: 13

Context: ...    n_codes_total=8,  # for BarkFineModel         n_codes_given=1,  # for BarkFineModel     ):         self.paren...

[View in documentation](test_modeling_bark.py_docs.md)

### `n_codes_total`

Occurrences: 14

Context: ...size=256,         initializer_range=0.02,         n_codes_total=8,  # for BarkFineModel         n_codes_given=1, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `n_embd`

Occurrences: 3

Context: ...nfigTester(self, config_class=BarkSemanticConfig, n_embd=37)      def test_config(self):         self.conf...

[View in documentation](test_modeling_bark.py_docs.md)

### `n_fine_codebooks`

Occurrences: 1

Context: ..._fine_input_length=config.block_size,             n_fine_codebooks=config.n_codes_total,         )         codebook_...

[View in documentation](test_modeling_bark.py_docs.md)

### `next_attention_mask`

Occurrences: 9

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_bark.py_docs.md)

### `next_attn_mask`

Occurrences: 6

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_bark.py_docs.md)

### `next_input_ids`

Occurrences: 12

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_bark.py_docs.md)

### `next_tokens`

Occurrences: 15

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_bark.py_docs.md)

### `no_grad`

Occurrences: 16

Context: ...embeds"] = wte(input_ids)              with torch.no_grad():                 model(**inputs)[0]      # over...

[View in documentation](test_modeling_bark.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=15,         dropout=...

[View in documentation](test_modeling_bark.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_bark.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...   num_layers=self.num_hidden_layers,             num_heads=self.num_attention_heads,             use_cache=T...

[View in documentation](test_modeling_bark.py_docs.md)

### `num_hidden_layers`

Occurrences: 15

Context: ...rent,         batch_size=3,  # need batch_size != num_hidden_layers         seq_length=4,         is_training=False, ...

[View in documentation](test_modeling_bark.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...        hidden_size=self.hidden_size,             num_layers=self.num_hidden_layers,             num_heads=sel...

[View in documentation](test_modeling_bark.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)   @require_torch class BarkCoarseModelTest(Mod...

[View in documentation](test_modeling_bark.py_docs.md)

### `original_config`

Occurrences: 5

Context: ...esizing tokens_embeddings of a ModuleList         original_config, inputs_dict = self.model_tester.prepare_config_a...

[View in documentation](test_modeling_bark.py_docs.md)

### `out_embeds`

Occurrences: 4

Context: ...            with torch.no_grad():                 out_embeds = model(**inputs)[0]              torch.testing.a...

[View in documentation](test_modeling_bark.py_docs.md)

### `out_ids`

Occurrences: 4

Context: ...            with torch.no_grad():                 out_ids = model(**inputs)[0]              input_ids = inp...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_embeds`

Occurrences: 8

Context: ... = model.get_output_embeddings()              for output_embeds in output_embeds_list:                 self.asser...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_embeds_list`

Occurrences: 4

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds_list = model.get_output_embeddings()              for ...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_from_no_past`

Occurrences: 12

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 12

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_from_past`

Occurrences: 18

Context: ...ntion_mask=next_attention_mask)["logits"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_from_past_slice`

Occurrences: 15

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_ids`

Occurrences: 16

Context: ...ecoding         with torch.no_grad():             output_ids = self.model.semantic.generate(                 *...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_ids_kwargs`

Occurrences: 3

Context: ...   )             torch.manual_seed(0)             output_ids_kwargs = self.model.semantic.generate(                 *...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_ids_with_min_eos_p`

Occurrences: 2

Context: ... fine_temperature=0.3,             )              output_ids_with_min_eos_p = self.model.generate(                 **input_id...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_ids_without_min_eos_p`

Occurrences: 6

Context: ...d():             torch.manual_seed(0)             output_ids_without_min_eos_p = self.model.semantic.generate(                 *...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_loading_info`

Occurrences: 3

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_vocab_size`

Occurrences: 30

Context: ...  use_labels=True,         vocab_size=33,         output_vocab_size=33,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_with_no_offload`

Occurrences: 2

Context: ...():             # standard generation             output_with_no_offload = self.model.generate(**input_ids, do_sample=Fals...

[View in documentation](test_modeling_bark.py_docs.md)

### `output_with_offload`

Occurrences: 2

Context: ...            # output with cpu offload             output_with_offload = self.model.generate(**input_ids, do_sample=Fals...

[View in documentation](test_modeling_bark.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...eos_token_id = output_vocab_size - 1         self.pad_token_id = output_vocab_size - 1          self.n_codes_tot...

[View in documentation](test_modeling_bark.py_docs.md)

### `past_key_values`

Occurrences: 18

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_bark.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...ate(**input_ids, do_sample=True, temperature=0.6, penalty_alpha=0.6)             self.model.generate(**input_ids,...

[View in documentation](test_modeling_bark.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 14

Context: ...         self.is_encoder_decoder = False      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bark.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 12

Context: ...t_vocab_size = 300         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_bark.py_docs.md)

### `processor`

Occurrences: 5

Context: ...e).to(torch_device)      @cached_property     def processor(self):         return BarkProcessor.from_pretrain...

[View in documentation](test_modeling_bark.py_docs.md)

### `random_attention_mask`

Occurrences: 4

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ..encodec.test_modeling_encodec import Encod...

[View in documentation](test_modeling_bark.py_docs.md)

### `random_slice_idx`

Occurrences: 18

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_bark.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...mport (     backend_torch_accelerator_module,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_bark.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ..._torch_accelerator_module,     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_bark.py_docs.md)

### `resize_token_embeddings`

Occurrences: 5

Context: ... clone theme             model_embed_list = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings_l...

[View in documentation](test_modeling_bark.py_docs.md)

### `return_output_lengths`

Occurrences: 3

Context: ...engths = self.model.generate(**input_ids, **args, return_output_lengths=True)          # generate one-by-one         s1 =...

[View in documentation](test_modeling_bark.py_docs.md)

### `room_for_difference`

Occurrences: 2

Context: ... 0, leaving room to small differences             room_for_difference = 1.1             self.assertGreater(            ...

[View in documentation](test_modeling_bark.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_bark.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model2, info = model_...

[View in documentation](test_modeling_bark.py_docs.md)

### `semantic_config`

Occurrences: 3

Context: ...onfig` of the sub component models         config.semantic_config.vocab_size = 300         config.coarse_acoustics_...

[View in documentation](test_modeling_bark.py_docs.md)

### `semantic_generation_config`

Occurrences: 27

Context: ....half()          # toy generation_configs         semantic_generation_config = BarkSemanticGenerationConfig(semantic_vocab_siz...

[View in documentation](test_modeling_bark.py_docs.md)

### `semantic_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         semantic_kwargs=None,         coarse_acoustics_kwargs=None,      ...

[View in documentation](test_modeling_bark.py_docs.md)

### `semantic_model_tester`

Occurrences: 2

Context: ...s = {}          self.parent = parent         self.semantic_model_tester = BarkSemanticModelTester(parent, **semantic_kwar...

[View in documentation](test_modeling_bark.py_docs.md)

### `semantic_vocab_size`

Occurrences: 1

Context: ..._generation_config = BarkSemanticGenerationConfig(semantic_vocab_size=0)         coarse_generation_config = BarkCoarseG...

[View in documentation](test_modeling_bark.py_docs.md)

### `seq_length`

Occurrences: 15

Context: ...,  # need batch_size != num_hidden_layers         seq_length=4,         is_training=False,  # for now training...

[View in documentation](test_modeling_bark.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...False      test_resize_embeddings = True      def setUp(self):         self.model_tester = BarkSemanticMo...

[View in documentation](test_modeling_bark.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ngs()[0], (torch.nn.Embedding))             model.set_input_embeddings(                 torch.nn.ModuleList([torch.nn.Em...

[View in documentation](test_modeling_bark.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...Bark model."""  import copy import inspect import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...fig_class=BarkSemanticConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 2

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...  codebook_size=codebook_size,         )      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_batching`

Occurrences: 1

Context: ... temperature=0.6, num_beams=4)      @slow     def test_generate_batching(self):         args = {"do_sample": False, "tempe...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_coarse`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_generate_coarse(self):         input_ids = self.inputs          h...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_end_to_end`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_generate_end_to_end(self):         input_ids = self.inputs          w...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_end_to_end_with_args`

Occurrences: 1

Context: ...) if key != "history_prompt"})      @slow     def test_generate_end_to_end_with_args(self):         input_ids = self.inputs          w...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_end_to_end_with_offload`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_generate_end_to_end_with_offload(self):         input_ids = self.inputs          w...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_end_to_end_with_sub_models_args`

Occurrences: 1

Context: ...puts == output1).all().item())      @slow     def test_generate_end_to_end_with_sub_models_args(self):         input_ids = self.inputs          w...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_fine`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_generate_fine(self):         input_ids = self.inputs          h...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_fp16`

Occurrences: 3

Context: ...embeds, out_ids)      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_semantic`

Occurrences: 1

Context: ...rue(self.model.can_generate())      @slow     def test_generate_semantic(self):         input_ids = self.inputs          #...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_generate_semantic_early_stop`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_generate_semantic_early_stop(self):         input_ids = self.inputs         mi...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...el_past_large_inputs(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 3

Context: ...alled "input_embeds", not "inputs_embeds"     def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_missing_keys`

Occurrences: 3

Context: ...ble() else ()      is_encoder_decoder = False     test_missing_keys = False      test_resize_embeddings = True      d...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_model_can_generate`

Occurrences: 1

Context: ...g)         return fine_generation_config      def test_model_can_generate(self):         # Bark has custom generate without...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...Equal(arg_names[:2], expected_arg_names)      def test_model_get_set_embeddings(self):         # one embedding layer per codebook...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_modeling_encodec`

Occurrences: 1

Context: ... ids_tensor, random_attention_mask from ..encodec.test_modeling_encodec import EncodecModelTester   if is_torch_available...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_resize_embeddings`

Occurrences: 7

Context: ...ecoder = False     test_missing_keys = False      test_resize_embeddings = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...           self.assertTrue(models_equal)      def test_resize_embeddings_untied(self):         # resizing tokens_embeddings of a ...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...ne or isinstance(x[0], torch.nn.Linear))      def test_resize_tokens_embeddings(self):         # resizing tokens_embeddings of a ...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_save_load_strict`

Occurrences: 3

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bark.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bark.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...BarkSemanticGenerationConfig, ) from transformers.testing_utils import (     backend_torch_accelerator_module,   ...

[View in documentation](test_modeling_bark.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...ze_embeddings is False")          original_config.tie_word_embeddings = False          for model_class in self.all_mode...

[View in documentation](test_modeling_bark.py_docs.md)

### `to_tuple`

Occurrences: 6

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_bark.py_docs.md)

### `tokens_embeddings`

Occurrences: 2

Context: ...esize_tokens_embeddings(self):         # resizing tokens_embeddings of a ModuleList         original_config, inputs_d...

[View in documentation](test_modeling_bark.py_docs.md)

### `torch`

Occurrences: 41

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         BarkCoars...

[View in documentation](test_modeling_bark.py_docs.md)

### `torch_accelerator_module`

Occurrences: 4

Context: ...s, do_sample=False, temperature=1.0)              torch_accelerator_module = backend_torch_accelerator_module(torch_device) ...

[View in documentation](test_modeling_bark.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_bark.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import (     BarkCausalModel,     BarkCoarseConfi...

[View in documentation](test_modeling_bark.py_docs.md)

### `transformers.models.bark.generation_configuration_bark`

Occurrences: 1

Context: ...arkSemanticConfig,     is_torch_available, ) from transformers.models.bark.generation_configuration_bark import (     BarkCoarseGenerationConfig,     Bark...

[View in documentation](test_modeling_bark.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nConfig,     BarkSemanticGenerationConfig, ) from transformers.testing_utils import (     backend_torch_accelerator_module,   ...

[View in documentation](test_modeling_bark.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...om_pretrained("suno/bark", revision="refs/pr/25", trust_remote_code=True).to(torch_device)      @cached_property     ...

[View in documentation](test_modeling_bark.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...import copy import inspect import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_bark.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...  num_heads=self.num_attention_heads,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_bark.py_docs.md)

### `use_input_mask`

Occurrences: 12

Context: ...lse,  # for now training is not supported         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_bark.py_docs.md)

### `use_labels`

Occurrences: 9

Context: ...ot supported         use_input_mask=True,         use_labels=True,         vocab_size=33,         output_vocab...

[View in documentation](test_modeling_bark.py_docs.md)

### `vocab_size`

Occurrences: 34

Context: ...input_mask=True,         use_labels=True,         vocab_size=33,         output_vocab_size=33,         hidden_...

[View in documentation](test_modeling_bark.py_docs.md)

### `voice_preset`

Occurrences: 8

Context: ...e light of the moon, a little egg lay on a leaf", voice_preset="en_speaker_6")          for k, v in input_ids.it...

[View in documentation](test_modeling_bark.py_docs.md)

### `window_size`

Occurrences: 15

Context: ...ntermediate_size=15,         dropout=0.1,         window_size=256,         initializer_range=0.02,         n_co...

[View in documentation](test_modeling_bark.py_docs.md)

