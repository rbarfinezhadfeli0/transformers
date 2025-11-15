# Keywords: test_modeling_diffllama.py

**File**: `tests/models/diffllama/test_modeling_diffllama.py`
**Keywords extracted**: 193

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...ackaging import version  from transformers import AutoTokenizer, BitsAndBytesConfig, DiffLlamaConfig, StaticCache...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ... version  from transformers import AutoTokenizer, BitsAndBytesConfig, DiffLlamaConfig, StaticCache, is_torch_available...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlama`

Occurrences: 10

Context: ...der the License. """Testing suite for the PyTorch DiffLlama model."""  import gc import tempfile import unitt...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaConfig`

Occurrences: 4

Context: ...formers import AutoTokenizer, BitsAndBytesConfig, DiffLlamaConfig, StaticCache, is_torch_available from transformer...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaForQuestionAnswering`

Occurrences: 3

Context: ...rs import (         DiffLlamaForCausalLM,         DiffLlamaForQuestionAnswering,         DiffLlamaForSequenceClassification,     ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaForSequenceClassification`

Occurrences: 7

Context: ...M,         DiffLlamaForQuestionAnswering,         DiffLlamaForSequenceClassification,         DiffLlamaForTokenClassification,        ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaForTokenClassification`

Occurrences: 4

Context: ...      DiffLlamaForSequenceClassification,         DiffLlamaForTokenClassification,         DiffLlamaModel,     )   class DiffLlamaM...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaIntegrationTest`

Occurrences: 1

Context: ...             )   @require_torch_accelerator class DiffLlamaIntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaModel`

Occurrences: 4

Context: ...         DiffLlamaForTokenClassification,         DiffLlamaModel,     )   class DiffLlamaModelTester:     def __in...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DiffLlamaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `DiffLlamaModelTester`

Occurrences: 2

Context: ...sification,         DiffLlamaModel,     )   class DiffLlamaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `FlashAttention`

Occurrences: 1

Context: ...ew_model.named_modules():                     if "FlashAttention" in submodule.__class__.__name__:                ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...❌ throws exception         with self.assertRaises(KeyError):             config = _reinitialize_config(     ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 2

Context: ....TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDown(). Can be removed once LlamaIntegrationT...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `Mask4DTestHard`

Occurrences: 1

Context: ...ed_text)   @slow @require_torch_accelerator class Mask4DTestHard(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DiffLlama model."""  import gc import tempfile im...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `SdpaAttention`

Occurrences: 2

Context: ...e in model_eager.named_modules():             if "SdpaAttention" in submodule.__class__.__name__:                ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `StaticCache`

Occurrences: 6

Context: ...toTokenizer, BitsAndBytesConfig, DiffLlamaConfig, StaticCache, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...self.all_model_classes:             with tempfile.TemporaryDirectory() as tmp_dir:                 model = model_class...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...      if not has_flash:                     raise ValueError("The flash model should have flash attention laye...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...odel,     )   class DiffLlamaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `_reinitialize_config`

Occurrences: 7

Context: ...model_loading_old_rope_configs(self):         def _reinitialize_config(base_config, new_kwargs):             # Reinitial...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DiffLlamaModel,        ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...f"{padding_side}"):                 torch.testing.assert_close(                     res_eager,                  ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...rue),             device_map={"": 0},             attn_implementation="flash_attention_2",         )          output_fa...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     backend_empty_cache,     cleanup,     require_bitsandbytes,     requi...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `base_config`

Occurrences: 10

Context: ...e_configs(self):         def _reinitialize_config(base_config, new_kwargs):             # Reinitialize the conf...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `base_config_dict`

Occurrences: 2

Context: ...nit__ validation             # steps.             base_config_dict = base_config.to_dict()             new_config = ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ...o_sample=False)         output_native = tokenizer.batch_decode(output_native)          model = DiffLlamaForCausa...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `batch_separate`

Occurrences: 2

Context: ...")  # same number of tokens in each item          batch_separate = [template.format(x) for x in items]  # 3 separa...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `batch_shared_prefix`

Occurrences: 2

Context: ...at(x) for x in items]  # 3 separate lines         batch_shared_prefix = template.format(" ".join(items))  # 1 line with...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...w_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, cache_implementation="static"         )         static_text = tokenize...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...ition_ids=position_ids_shared_prefix,             cache_position=torch.arange(input_ids_shared_prefix.shape[-1], d...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DiffLlamaConfig, hidden_size=37)      def test_co...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `config_dict`

Occurrences: 1

Context: ...           new_config = DiffLlamaConfig.from_dict(config_dict={**base_config_dict, **new_kwargs})             r...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = DiffLlamaModelTester(self)         self.config_tester = ConfigTester(self, config_class=DiffLlamaConfig...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ad_token_id=self.pad_token_id,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `decoded_shared_prefix`

Occurrences: 4

Context: ...x())[1], :         ]  # last three tokens         decoded_shared_prefix = [self.tokenizer.decode(t) for t in logits_share...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...itsAndBytesConfig(load_in_4bit=True),             device_map={"": 0},         )          tokenizer = AutoToken...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `do_sample`

Occurrences: 7

Context: ...ive = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_native = tokenizer.batch_de...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...= "right"         tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer(texts, return_tensors...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...ch_gpu     @require_bitsandbytes     @pytest.mark.flash_attn_test     @require_read_token     @slow     def test_fl...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...o_dict()             new_config = DiffLlamaConfig.from_dict(config_dict={**base_config_dict, **new_kwargs})  ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...         """         model = DiffLlamaForCausalLM.from_pretrained(             "kajuma/DiffLlama-0.3B-handcut",    ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `full_len`

Occurrences: 1

Context: ... the current sequence length (i.e. [..., seq_len, full_len])         input_1b = input_ids_shared_prefix[:, p...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `full_static_cache_len`

Occurrences: 1

Context: ...we pass a 4D attention mask shaped [..., seq_len, full_static_cache_len])         (             input_ids,             po...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...rDown() is removed.         cleanup(torch_device, gc_collect=False)      @slow     @require_torch_accelerator ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...to(model.device)          # Dynamic Cache         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOK...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `get_test_data`

Occurrences: 5

Context: ...dtype=self.model_dtype).to(torch_device)      def get_test_data(self):         template = "my favorite {}"       ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `has_flash`

Occurrences: 3

Context: ...entation == "flash_attention_2")                  has_flash = False                 for name, submodule in ne...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `has_sdpa`

Occurrences: 3

Context: ... should not have SDPA attention layers")          has_sdpa = False         for name, submodule in model_sdpa...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `input_dict`

Occurrences: 8

Context: ...uence_classification_model(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `input_ids`

Occurrences: 39

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 14

Context: ..._tensors="pt").input_ids.to(torch_device)         input_ids_shared_prefix = self.tokenizer(batch_shared_prefix, return_tens...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...BitsAndBytesConfig, DiffLlamaConfig, StaticCache, is_torch_available from transformers.testing_utils import (     back...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `logits_last`

Occurrences: 8

Context: ...ut_ids, position_ids=position_ids).logits         logits_last = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `logits_shared_prefix`

Occurrences: 4

Context: ... # single forward run with 4D custom mask         logits_shared_prefix = self.model.forward(             input_ids_share...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `logits_shared_prefix_last`

Occurrences: 4

Context: ...sition_ids_shared_prefix         ).logits         logits_shared_prefix_last = logits_shared_prefix[             0, torch.wher...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `mask_shared_prefix`

Occurrences: 16

Context: ...tensors="pt").input_ids.to(torch_device)          mask_shared_prefix = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `max_cache_len`

Occurrences: 11

Context: ...     # upgrade the model with StaticCache         max_cache_len = 16  # note that max_cache_len is greater than t...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ...         output_native = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_native = toke...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ....to(device)          # inverting the mask         min_dtype = torch.finfo(self.model_dtype).min         mask_...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             with tempf...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_dtype`

Occurrences: 6

Context: ...me = "kajuma/DiffLlama-0.3B-handcut"         self.model_dtype = torch.float32         self.tokenizer = AutoToke...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_eager`

Occurrences: 4

Context: ...a.config._attn_implementation == "sdpa")          model_eager = DiffLlamaForCausalLM.from_pretrained(          ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_inputs`

Occurrences: 7

Context: ...# from untouched config -> ✅         base_config, model_inputs = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...cache(torch_device)      def setUp(self):         model_name = "kajuma/DiffLlama-0.3B-handcut"         self.mo...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...trained("kajuma/DiffLlama-0.3B-handcut")          model_sdpa = DiffLlamaForCausalLM.from_pretrained(          ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `model_tester`

Occurrences: 26

Context: ...le() else None      def setUp(self):         self.model_tester = DiffLlamaModelTester(self)         self.config_...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `modeling_rope_utils`

Occurrences: 2

Context: ...arning         with self.assertLogs("transformers.modeling_rope_utils", level="WARNING") as logs:             config = ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `named_modules`

Occurrences: 3

Context: ...                 for name, submodule in new_model.named_modules():                     if "FlashAttention" in sub...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...e_config_dict = base_config.to_dict()             new_config = DiffLlamaConfig.from_dict(config_dict={**base_c...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `new_kwargs`

Occurrences: 2

Context: ...f):         def _reinitialize_config(base_config, new_kwargs):             # Reinitialize the config with the ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `new_model`

Occurrences: 3

Context: ...  model.save_pretrained(tmp_dir)                  new_model = DiffLlamaForCausalLM.from_pretrained(          ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `original_model`

Occurrences: 12

Context: ...er.prepare_config_and_inputs_for_common()         original_model = DiffLlamaForCausalLM(base_config).to(torch_devi...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `output_native`

Occurrences: 4

Context: ...return_tensors="pt", padding=True).to(0)          output_native = model.generate(**inputs, max_new_tokens=20, do_...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...port tempfile import unittest  import pytest from packaging import version  from transformers import AutoToke...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...okenizer.padding_side = "right"         tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...del.config, max_cache_len=max_cache_len)          padded_attention_mask = torch.nn.functional.pad(             input=mask...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `padding_side`

Occurrences: 6

Context: ...this is a very long sentence"]          tokenizer.padding_side = "right"         tokenizer.pad_token = tokenizer...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `part_a`

Occurrences: 20

Context: ...    # 2 forward runs with custom 4D masks         part_a = 3  # split point          input_1a = input_ids_...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...tion_ids_1a)         past_key_values_a = outs_1a["past_key_values"]          # Case 1: we pass a 4D attention mask ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `past_key_values_a`

Occurrences: 2

Context: ...sk=mask_1a, position_ids=position_ids_1a)         past_key_values_a = outs_1a["past_key_values"]          # Case 1: w...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": D...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `position_ids`

Occurrences: 20

Context: ...          device=torch_device,         )          position_ids = torch.arange(input_ids.shape[1]).tile(input_ids...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `position_ids_shared_prefix`

Occurrences: 21

Context: ...custom positions ids based on custom mask         position_ids_shared_prefix = (mask_shared_prefix.sum(dim=-1) - 1).reshape(1,...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... pad_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.problem_type = "single_label_classification"         input_ids...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...import gc import tempfile import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...     "kajuma/DiffLlama-0.3B-handcut",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mport (     backend_empty_cache,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_read_token, ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...cache,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `require_read_token`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...  require_flash_attn,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...n,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `res_eager`

Occurrences: 3

Context: ..."pt", padding=True).to(torch_device)              res_eager = model_eager.generate(**inputs, max_new_tokens=m...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `res_sdpa`

Occurrences: 3

Context: ...kens=max_new_tokens, do_sample=False)             res_sdpa = model_sdpa.generate(**inputs, max_new_tokens=ma...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...izer.eos_token          inputs = tokenizer(texts, return_tensors="pt", padding=True).to(0)          output_native ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `rope_parameters`

Occurrences: 8

Context: ...     config = _reinitialize_config(base_config, {"rope_parameters": {"rope_type": "linear", "factor": 10.0}})      ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `rope_type`

Occurrences: 8

Context: ...tialize_config(base_config, {"rope_parameters": {"rope_type": "linear", "factor": 10.0}})         original_mo...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...model = model_class(config)                 model.save_pretrained(tmp_dir)                  new_model = DiffLlamaFo...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...regarding the current sequence length (i.e. [..., seq_len, full_len])         input_1b = input_ids_shared_p...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `sequence_labels`

Occurrences: 11

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...usalLM if is_torch_available() else None      def setUp(self):         self.model_tester = DiffLlamaModel...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "single_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...amic_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `static_compiled_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_compiled_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `static_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `tearDown`

Occurrences: 4

Context: ...fLlamaIntegrationTest(unittest.TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDow...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the PyTorch DiffLlama model."""  import gc import tempfile import unittest  import pytest from packaging imp...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...token     @pytest.mark.torch_compile_test     def test_compile_static_cache(self):         # `torch==2.2` will throw an error...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...g_class=DiffLlamaConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_diffllama_sequence_classification_model`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_diffllama_sequence_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_diffllama_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_diffllama_sequence_classification_model_for_multi_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_diffllama_sequence_classification_model_for_single_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_diffllama_sequence_classification_model_for_single_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_diffllama_token_classification_model`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_diffllama_token_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ... have flash attention layers")      @slow     def test_eager_matches_sdpa_generate(self):         """         Overwriting the common...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_flash_attn_2_generate_padding_right`

Occurrences: 1

Context: ...tn_test     @require_read_token     @slow     def test_flash_attn_2_generate_padding_right(self):         """         Overwriting the common...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_model_loading_old_rope_configs`

Occurrences: 1

Context: ...self.model_tester.num_labels),         )      def test_model_loading_old_rope_configs(self):         def _reinitialize_config(base_conf...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_partial_stacked_causal_mask`

Occurrences: 1

Context: ...ertEqual(decoded, decoded_shared_prefix)      def test_partial_stacked_causal_mask(self):         # Same as the test above, but the ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_partial_stacked_causal_mask_static_cache`

Occurrences: 1

Context: ...ertEqual(decoded, decoded_shared_prefix)      def test_partial_stacked_causal_mask_static_cache(self):         # Same as the test above, but the ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_stacked_causal_mask`

Occurrences: 1

Context: ...hared_prefix, position_ids_shared_prefix      def test_stacked_causal_mask(self):         (             input_ids,          ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_stacked_causal_mask_static_cache`

Occurrences: 1

Context: ...   self.assertEqual(decoded, decoded_1b)      def test_stacked_causal_mask_static_cache(self):         """same as above but with StaticCa...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = DiffLlamaForCausa...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_use_flash_attention_2_true`

Occurrences: 1

Context: ...   @slow     @pytest.mark.flash_attn_test     def test_use_flash_attention_2_true(self):         """         NOTE: this is the only...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...StaticCache, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     cleanup,   ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 model = model_class(config)     ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...steps.             base_config_dict = base_config.to_dict()             new_config = DiffLlamaConfig.from_d...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `token_labels`

Occurrences: 7

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `torch`

Occurrences: 32

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         DiffLlama...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...elerator     @require_read_token     @pytest.mark.torch_compile_test     def test_compile_static_cache(self):         ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `torch_device`

Occurrences: 31

Context: ...accelerator,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import pytest from packaging import version  from transformers import AutoTokenizer, BitsAndBytesConfig, DiffLla...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...LlamaConfig, StaticCache, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     cleanup,   ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...Llama model."""  import gc import tempfile import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `untouched`

Occurrences: 1

Context: ...s})             return new_config          # from untouched config -> ✅         base_config, model_inputs = s...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `use_flash_attention`

Occurrences: 1

Context: ...E: this is the only test testing that the legacy `use_flash_attention=2` argument still works as intended.         """ ...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version  from transformers import AutoTokenizer, BitsAndB...

[View in documentation](test_modeling_diffllama.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_diffllama.py_docs.md)

