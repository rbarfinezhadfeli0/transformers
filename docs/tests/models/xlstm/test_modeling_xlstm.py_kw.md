# Keywords: test_modeling_xlstm.py

**File**: `tests/models/xlstm/test_modeling_xlstm.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ed import parameterized  from transformers import AutoTokenizer, is_torch_available, xLSTMConfig from transformer...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (xLSTMModel, xLSTMForCa...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ock, xLSTMCache   class xLSTMModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...MForCausalLM) if is_torch_available() else ()     all_generative_model_classes = (xLSTMForCausalLM,) if is_torch_available() els...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (xLSTMModel, xLSTMForCausalLM) if is_torch_avai...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...se_cache=True)         batched_output = tokenizer.batch_decode(batched_gen, skip_special_tokens=True)          #...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         num_heads=2,         seq_length=7,   ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `batched_gen`

Occurrences: 4

Context: ..."pt", padding="longest").to(torch_device)         batched_gen = model.generate(**tokenized_prompts, max_new_tok...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `batched_output`

Occurrences: 4

Context: ...ompts, max_new_tokens=30, use_cache=True)         batched_output = tokenizer.batch_decode(batched_gen, skip_specia...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `chunkwise_kernel`

Occurrences: 5

Context: ...       num_choices=4,         scope=None,         chunkwise_kernel="chunkwise--native_autograd",         sequence_ke...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...       self, config_class=xLSTMConfig, n_embd=37, common_properties=["hidden_size", "num_hidden_layers"]         )   ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=xLSTMConfig, n_embd=37, common_properties=["hidde...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...odel_tester = xLSTMModelTester(self)         self.config_tester = ConfigTester(             self, config_class=xL...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...m_pretrained(self.model_id, dtype=torch.bfloat16, device_map=torch_device)         input_ids = tokenizer("[INS...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...h.manual_seed(42)         with torch.amp.autocast(device_type="cuda", dtype=dtype):             with torch.no_g...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `dict_inputs`

Occurrences: 10

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `dict_object`

Occurrences: 8

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...       )          out = model.generate(input_ids, do_sample=False, use_cache=True, max_new_tokens=30)        ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...ith generic tests         # cfg.hidden_size = cfg.embedding_dim         # cfg.num_hidden_layers = cfg.num_blocks ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: .../xLSTM-7b"         self.tokenizer = AutoTokenizer.from_pretrained(self.model_id, legacy=False)         self.prompt ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `generation`

Occurrences: 14

Context: ...h, require_torch_gpu, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...t...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `ground_truth_sentence`

Occurrences: 2

Context: ...utput_sentence = tokenizer.decode(out[0])         ground_truth_sentence = """<s>[INST]Write a hello world program in C++....

[View in documentation](test_modeling_xlstm.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...ForCausalLM,) if is_torch_available() else ()     has_attentions = False  # xLSTM does not support attentions     ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...loat16         config = xLSTMConfig(num_heads=24, head_dim=64, hidden_size=768, expand=2, n_groups=1)       ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=128,         qk_dim_factor=0.5,         v_dim_fac...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ..._xlstm_block_config()).to("cuda")                 hidden_states = torch.rand(size=(B, T, D), dtype=dtype, device=...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `index_gen`

Occurrences: 4

Context: ...ue)          # individual generation          for index_gen, individual_prompt in enumerate(prompt):         ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `individual_gen`

Occurrences: 4

Context: ..., padding="longest").to(torch_device)             individual_gen = model.generate(**inputs, max_new_tokens=30, use...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `individual_output`

Occurrences: 4

Context: ...s, max_new_tokens=30, use_cache=True)             individual_output = tokenizer.batch_decode(individual_gen, skip_spe...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `individual_prompt`

Occurrences: 4

Context: ...  # individual generation          for index_gen, individual_prompt in enumerate(prompt):             inputs = tokeni...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...dx=False, reorder_and_upcast_attn=False):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...     ) = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids}         return config,...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...eterized  from transformers import AutoTokenizer, is_torch_available, xLSTMConfig from transformers.testing_utils impo...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...       num_heads=2,         seq_length=7,         is_training=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...en_size=768, expand=2, n_groups=1)          torch.manual_seed(42)         with torch.amp.autocast(device_type="...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...erate(input_ids, do_sample=False, use_cache=True, max_new_tokens=30)         output_sentence = tokenizer.decode(ou...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ..._factor=1.0,         num_hidden_layers=2,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...ive_check(tuple_output, dict_output)          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `model_id`

Occurrences: 5

Context: ...test.TestCase):     def setUp(self):         self.model_id = "NX-AI/xLSTM-7b"         self.tokenizer = AutoT...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ... else {}     )      def setUp(self):         self.model_tester = xLSTMModelTester(self)         self.config_test...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `modeling_xlstm`

Occurrences: 1

Context: ...TMModel,     )     from transformers.models.xlstm.modeling_xlstm import xLSTMBlock, xLSTMCache   class xLSTMModelT...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...ster(             self, config_class=xLSTMConfig, n_embd=37, common_properties=["hidden_size", "num_hidden...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `n_groups`

Occurrences: 1

Context: ...heads=24, head_dim=64, hidden_size=768, expand=2, n_groups=1)          torch.manual_seed(42)         with to...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...      v_dim_factor=self.v_dim_factor,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `native_autograd`

Occurrences: 1

Context: ... scope=None,         chunkwise_kernel="chunkwise--native_autograd",         sequence_kernel="native_sequence__nativ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `native_sequence__native`

Occurrences: 1

Context: ...kwise--native_autograd",         sequence_kernel="native_sequence__native",         step_kernel="native",         tie_word_...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ts, additional_kwargs={}):             with torch.no_grad():                 tuple_output = model(**tuple_i...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...    def test_generate_from_inputs_embeds(self, _, num_beams):         pass      @unittest.skip(reason="xLSTM ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ...bedding_dim         # cfg.num_hidden_layers = cfg.num_blocks         return cfg      def prepare_config_and_in...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,         chunkwise_kernel="...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         num_heads=2,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...dim_factor=0.5,         v_dim_factor=1.0,         num_hidden_layers=2,         max_position_embeddings=512,         t...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...e=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `out_eval`

Occurrences: 2

Context: ...es)                  block.eval()                 out_eval = block(hidden_states)                  self.asse...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `out_train`

Occurrences: 2

Context: ...")                  block.train()                 out_train = block(hidden_states)                  block.eva...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_hidden_states": True})              tuple_inputs = self._prepar...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `output_sentence`

Occurrences: 2

Context: ...False, use_cache=True, max_new_tokens=30)         output_sentence = tokenizer.decode(out[0])         ground_truth_s...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1         self.chunkwise_kernel = ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...ations under the License.   import unittest  from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...= False  # xLSTM does not support attentions      pipeline_model_mapping = (         {"feature-extraction": xLSTMModel, "t...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...ie_word_embeddings = tie_word_embeddings      def prepare_config_and_inputs(self, scale_attn_by_inverse_layer_idx=False, reor...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...yers = cfg.num_blocks         return cfg      def prepare_config_and_inputs_for_common(self):         (             config,             ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `qk_dim_factor`

Occurrences: 5

Context: ...  vocab_size=99,         hidden_size=128,         qk_dim_factor=0.5,         v_dim_factor=1.0,         num_hidden...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `recursive_check`

Occurrences: 5

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 1

Context: ...puts(self, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False):         input_ids = ids_tensor([self.batc...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...LSTMConfig from transformers.testing_utils import require_read_token, require_torch, require_torch_gpu, slow, torch_de...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sformers.testing_utils import require_read_token, require_torch, require_torch_gpu, slow, torch_device  from ...g...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...g_utils import require_read_token, require_torch, require_torch_gpu, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...INST]Write a hello world program in C++.[/INST]", return_tensors="pt")["input_ids"].to(             torch_device  ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `rnn_state`

Occurrences: 2

Context: ...                     recursive_check(tuple_object.rnn_state, dict_object.rnn_state)                     elif ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 1

Context: ...beddings      def prepare_config_and_inputs(self, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False):         in...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...      batch_size=13,         num_heads=2,         seq_length=7,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `sequence_kernel`

Occurrences: 5

Context: ...wise_kernel="chunkwise--native_autograd",         sequence_kernel="native_sequence__native",         step_kernel="n...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...size, self.seq_length], self.vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...M} if is_torch_available() else {}     )      def setUp(self):         self.model_tester = xLSTMModelTest...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ched_output = tokenizer.batch_decode(batched_gen, skip_special_tokens=True)          # individual generation          f...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `step_kernel`

Occurrences: 5

Context: ...equence_kernel="native_sequence__native",         step_kernel="native",         tie_word_embeddings=False,     ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_batched_equivalence_with_cache`

Occurrences: 1

Context: ...(output_sentence, ground_truth_sentence)      def test_batched_equivalence_with_cache(self):         """         Verifies that batched ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_batched_equivalence_without_cache`

Occurrences: 1

Context: ...[:100], batched_output[index_gen][:100])      def test_batched_equivalence_without_cache(self):         """         Verifies that batched ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...slicing is interacting with beam search")     def test_beam_search_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="x...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_generate_from_inputs_embeds`

Occurrences: 1

Context: ...pand([("greedy", 1), ("beam search", 2)])     def test_generate_from_inputs_embeds(self, _, num_beams):         pass      @unittest....

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...cache slicing test case is an edge case")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="x...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_greedy_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...cache slicing test case is an edge case")     def test_greedy_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="x...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...kip(reason="xLSTM cache is not iterable")     def test_multi_gpu_data_parallel_forward(self):         pass      def test_model_outputs_e...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...T]Write a hello world program in C++.",)      def test_simple_generate(self):         """         Simple generate test t...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...torch_gpu, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `test_xlstm_block_train_vs_eval_equivalence`

Occurrences: 1

Context: ...index_gen][:100])      @require_torch_gpu     def test_xlstm_block_train_vs_eval_equivalence(self):         # Based on https://github.com/sust...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...is_torch_available, xLSTMConfig from transformers.testing_utils import require_read_token, require_torch, require...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...e__native",         step_kernel="native",         tie_word_embeddings=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `to_xlstm_block_config`

Occurrences: 1

Context: ...grad():                 block = xLSTMBlock(config.to_xlstm_block_config()).to("cuda")                 hidden_states = tor...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `tokenized_prompts`

Occurrences: 4

Context: ...eos_token_id         # batched generation         tokenized_prompts = tokenizer(prompt, return_tensors="pt", padding=...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `torch`

Occurrences: 19

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         xLSTMForC...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...ad_token, require_torch, require_torch_gpu, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...st  from parameterized import parameterized  from transformers import AutoTokenizer, is_torch_available, xLSTMCo...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `transformers.models.xlstm.modeling_xlstm`

Occurrences: 1

Context: ...TMForCausalLM,         xLSTMModel,     )     from transformers.models.xlstm.modeling_xlstm import xLSTMBlock, xLSTMCache   class xLSTMModelT...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available, xLSTMConfig from transformers.testing_utils import require_read_token, require_torch, require...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `tuple_inputs`

Occurrences: 10

Context: ...or_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `tuple_object`

Occurrences: 12

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...s=2,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         n...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...ons and # limitations under the License.   import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...type_vocab_size=self.type_vocab_size,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `v_dim_factor`

Occurrences: 5

Context: ...dden_size=128,         qk_dim_factor=0.5,         v_dim_factor=1.0,         num_hidden_layers=2,         max_pos...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         vocab_size=99,         hidden_size=128,         qk_dim_facto...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `xLSTMBlock`

Occurrences: 2

Context: ...m transformers.models.xlstm.modeling_xlstm import xLSTMBlock, xLSTMCache   class xLSTMModelTester:     def __i...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `xLSTMIntegrationTest`

Occurrences: 1

Context: ...est.skip("Model is fully broken currently") class xLSTMIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `xLSTMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class xLSTMModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_xlstm.py_docs.md)

### `xLSTMModelTester`

Occurrences: 2

Context: ...eling_xlstm import xLSTMBlock, xLSTMCache   class xLSTMModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_xlstm.py_docs.md)

