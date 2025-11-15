# Keywords: test_modeling_reformer.py

**File**: `tests/models/reformer/test_modeling_reformer.py`
**Keywords extracted**: 266

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_reformer.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_reformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_reformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... work with data parallel (DP) because of a bug in PyTorch:"             " https://github.com/pytorch/pytorc...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerConfig`

Occurrences: 13

Context: ...ense.   import unittest  from transformers import ReformerConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerDynamicCache`

Occurrences: 3

Context: ...sformers.models.reformer.modeling_reformer import ReformerDynamicCache, ReformerLayer   class ReformerModelTester:     d...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerForQuestionAnswering`

Occurrences: 5

Context: ...ers import (         ReformerForMaskedLM,         ReformerForQuestionAnswering,         ReformerForSequenceClassification,      ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerForSequenceClassification`

Occurrences: 6

Context: ...LM,         ReformerForQuestionAnswering,         ReformerForSequenceClassification,         ReformerModel,         ReformerModelWith...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class ReformerIntegrationTests(unittest.TestCase):     """     These integration...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerLSHAttnModelTest`

Occurrences: 1

Context: ...        return test_inputs   @require_torch class ReformerLSHAttnModelTest(     ReformerTesterMixin, ModelTesterMixin, Gener...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerLayer`

Occurrences: 7

Context: ...er.modeling_reformer import ReformerDynamicCache, ReformerLayer   class ReformerModelTester:     def __init__(   ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerLocalAttnModelTest`

Occurrences: 1

Context: ...tied(self):         return   @require_torch class ReformerLocalAttnModelTest(ReformerTesterMixin, GenerationTesterMixin, Model...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerModel`

Occurrences: 9

Context: ...       ReformerForSequenceClassification,         ReformerModel,         ReformerModelWithLMHead,         Reforme...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerModelTester`

Occurrences: 3

Context: ...mport ReformerDynamicCache, ReformerLayer   class ReformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerTesterMixin`

Occurrences: 3

Context: ...hape, (self.batch_size, self.num_labels))   class ReformerTesterMixin:     """     Reformer Local and Reformer LSH run ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ReformerTokenizer`

Occurrences: 3

Context: ...erModel,         ReformerModelWithLMHead,         ReformerTokenizer,     )     from transformers.models.reformer.mode...

[View in documentation](test_modeling_reformer.py_docs.md)

### `SeqLen`

Occurrences: 2

Context: ...         config.hidden_size,         )  # Batch x SeqLen x hiddenSize          # get random tensors       ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...GenerationTesterMixin, ModelTesterMixin, unittest.TestCase):     all_model_classes = (         (ReformerMode...

[View in documentation](test_modeling_reformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eformerLayer   class ReformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 2

Context: ...ame)         self.assertIsNotNone(model)      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 2

Context: ...pe] * len(iter_attentions)             )      def _check_hidden_states_for_generate(         self, batch_size, hidden_states, prompt_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 2

Context: ...* len(iter_hidden_states),             )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_get_attn_mask`

Occurrences: 3

Context: ...          device=torch_device,         )      def _get_attn_mask(self):         return torch.tensor([[0, 1, 0, 0]]...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_get_basic_config_and_input`

Occurrences: 10

Context: ...he branch `reformer_trax_tests`.     """      def _get_basic_config_and_input(self):         config = {             "vocab_size...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_get_hidden_states`

Occurrences: 5

Context: ...": True,         }         return config      def _get_hidden_states(self):         return torch.tensor(             [...

[View in documentation](test_modeling_reformer.py_docs.md)

### `_get_input_ids_and_mask`

Occurrences: 6

Context: ..., dtype=torch.long, device=torch_device)      def _get_input_ids_and_mask(self):         mask = torch.tensor(             [...

[View in documentation](test_modeling_reformer.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...rMixin, ModelTesterMixin, unittest.TestCase):     all_model_classes = (         (ReformerModel, ReformerModelWithLMHe...

[View in documentation](test_modeling_reformer.py_docs.md)

### `assert_close`

Occurrences: 15

Context: ...ice=torch_device,         )         torch.testing.assert_close(output_slice, expected_output_slice, rtol=1e-3, a...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=32,         attention_head_size=16,         hidden_size=32,         num_attention...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attention_seed`

Occurrences: 3

Context: ...ts.hidden_states          torch.manual_seed(layer.attention_seed)         attn_outputs = layer.attention(hidden_st...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attn_chunk_length`

Occurrences: 5

Context: ...q_length = text_seq_length or seq_length          attn_chunk_length = local_attn_chunk_length if local_attn_chunk_len...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attn_layers`

Occurrences: 18

Context: ...8],         axial_pos_embds_dim=[16, 16],         attn_layers=["local", "local"],         pad_token_id=0,      ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attn_mask`

Occurrences: 13

Context: ..., :half_seq_len]          # normal padded         attn_mask = torch.cat(             [torch.ones_like(half_in...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attn_mask_roll`

Occurrences: 2

Context: ...torch.roll(input_ids_roll, roll, dims=-1)         attn_mask_roll = torch.roll(attn_mask, roll, dims=-1)          o...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...t_mask)          next_attn_output = layer_outputs.attn_output         next_hidden_states = layer_outputs.hidden...

[View in documentation](test_modeling_reformer.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ...  torch.manual_seed(layer.attention_seed)         attn_outputs = layer.attention(hidden_states, attention_mask=i...

[View in documentation](test_modeling_reformer.py_docs.md)

### `axial_norm_std`

Occurrences: 5

Context: ...ings=512,         initializer_range=0.02,         axial_norm_std=1.0,         layer_norm_eps=1e-12,         axial_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `axial_pos_embds`

Occurrences: 8

Context: ...rm_std=1.0,         layer_norm_eps=1e-12,         axial_pos_embds=True,         axial_pos_shape=[4, 8],         axi...

[View in documentation](test_modeling_reformer.py_docs.md)

### `axial_pos_embds_dim`

Occurrences: 7

Context: ...bds=True,         axial_pos_shape=[4, 8],         axial_pos_embds_dim=[16, 16],         attn_layers=["local", "local"],...

[View in documentation](test_modeling_reformer.py_docs.md)

### `axial_pos_shape`

Occurrences: 8

Context: ..._eps=1e-12,         axial_pos_embds=True,         axial_pos_shape=[4, 8],         axial_pos_embds_dim=[16, 16],    ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=32,         text_seq_lengt...

[View in documentation](test_modeling_reformer.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...   config.lsh_num_chunks_after = 0         config.bos_token_id = 0         config.eos_token_id = None         co...

[View in documentation](test_modeling_reformer.py_docs.md)

### `buckets_cache`

Occurrences: 1

Context: ...ape)             self.assertEqual(past_key_values.buckets_cache[idx].shape, (0,))      @unittest.skip(reason="The...

[View in documentation](test_modeling_reformer.py_docs.md)

### `choice_labels`

Occurrences: 21

Context: ...mask([self.batch_size, self.seq_length])          choice_labels = None         if self.use_labels:             ch...

[View in documentation](test_modeling_reformer.py_docs.md)

### `chunk_length`

Occurrences: 2

Context: ...hunks_after + 1) * attn_chunk_length         self.chunk_length = attn_chunk_length         self.num_labels = num...

[View in documentation](test_modeling_reformer.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 6

Context: ...after=None,         chunk_size_lm_head=0,         chunk_size_feed_forward=0,         feed_forward_size=32,         hidden_a...

[View in documentation](test_modeling_reformer.py_docs.md)

### `chunk_size_lm_head`

Occurrences: 6

Context: ...=None,         lsh_num_chunks_after=None,         chunk_size_lm_head=0,         chunk_size_feed_forward=0,         fee...

[View in documentation](test_modeling_reformer.py_docs.md)

### `config_and_inputs`

Occurrences: 34

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (confi...

[View in documentation](test_modeling_reformer.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)         self.config_tester = ConfigTester(self, config_class=ReformerConfig, hidden_size=37)      @slow     de...

[View in documentation](test_modeling_reformer.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...     """      def test_config(self):         self.config_tester.run_common_tests()      def test_reformer_model(s...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_past_buckets_states`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_past_buckets_states(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_feed_backward_chunking`

Occurrences: 2

Context: ...      atol=1e-3,             )         )      def create_and_check_reformer_feed_backward_chunking(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_for_question_answering`

Occurrences: 2

Context: ..._logits.shape[1] == input_ids.shape[-1])      def create_and_check_reformer_for_question_answering(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_for_sequence_classification`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def create_and_check_reformer_for_sequence_classification(         self, config, input_ids, input_mask, cho...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_layer_dropout_seed`

Occurrences: 3

Context: ...added, output_padded_rolled, atol=1e-3))      def create_and_check_reformer_layer_dropout_seed(         self, config, input_ids, input_mask, cho...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_model`

Occurrences: 2

Context: ...is_decoder = False         return config      def create_and_check_reformer_model(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_model_fp16_forward`

Occurrences: 2

Context: ...arent.assertGreater(len(set(seeds)), 70)      def create_and_check_reformer_model_fp16_forward(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_model_fp16_generate`

Occurrences: 2

Context: ...     self.parent.assertIsNotNone(output)      def create_and_check_reformer_model_fp16_generate(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_model_generate`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_reformer_model_generate(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_model_with_attn_mask`

Occurrences: 3

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_reformer_model_with_attn_mask(         self, config, input_ids, input_mask, cho...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_model_with_lm_backward`

Occurrences: 2

Context: ..._length, 2 * self.hidden_size)         )      def create_and_check_reformer_model_with_lm_backward(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_no_chunking`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_reformer_no_chunking(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_random_seed`

Occurrences: 2

Context: ..._factor_2_no_chunk, atol=1e-3)         )      def create_and_check_reformer_random_seed(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_with_lm`

Occurrences: 2

Context: ...put_ids)["loss"]         loss.backward()      def create_and_check_reformer_with_lm(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `create_and_check_reformer_with_mlm`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_reformer_with_mlm(self, config, input_ids, input_mask, choice_label...

[View in documentation](test_modeling_reformer.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...ion_heads)         hidden_size = getattr(config, "d_model", config.hidden_size)         head_dim = getattr(...

[View in documentation](test_modeling_reformer.py_docs.md)

### `decoder_past_key_values`

Occurrences: 4

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         # NOTE (joao): this function is su...

[View in documentation](test_modeling_reformer.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...te(input_ids[:, -10:], attention_mask=input_mask, do_sample=False)         self.parent.assertFalse(torch.isna...

[View in documentation](test_modeling_reformer.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...           input_ids, max_length=50, num_beams=4, early_stopping=True, do_sample=False, num_hashes=8         )    ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...not None else lsh_num_chunks_before          self.encoder_seq_length = seq_length // attn_chunk_length + (self.seq_len...

[View in documentation](test_modeling_reformer.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_reformer.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...       start_positions=choice_labels,             end_positions=choice_labels,         )         self.parent.asse...

[View in documentation](test_modeling_reformer.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...local", "local"],         pad_token_id=0,         eos_token_id=2,         scope=None,         hash_seed=0,      ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `expected_grad_slice_word`

Occurrences: 4

Context: ...ddings.word_embeddings.weight.grad[0, :5]         expected_grad_slice_word = torch.tensor(             [-0.0005, -0.0001, -0...

[View in documentation](test_modeling_reformer.py_docs.md)

### `expected_output_slice`

Occurrences: 14

Context: ...= reformer_output.hidden_states[0, 0, :5]         expected_output_slice = torch.tensor(             [1.6879, -1.3083, -0....

[View in documentation](test_modeling_reformer.py_docs.md)

### `expected_shape`

Occurrences: 14

Context: ...     )              if use_cache:                 expected_shape = (                     batch_size,              ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if (     ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ..._seed)         feed_forward_hidden_states = layer.feed_forward(next_attn_output)         self.parent.assertTrue(...

[View in documentation](test_modeling_reformer.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ...orch.manual_seed(layer.feed_forward_seed)         feed_forward_hidden_states = layer.feed_forward(next_attn_output)         se...

[View in documentation](test_modeling_reformer.py_docs.md)

### `feed_forward_seed`

Occurrences: 3

Context: ...     )         )          torch.manual_seed(layer.feed_forward_seed)         feed_forward_hidden_states = layer.feed_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `feed_forward_size`

Occurrences: 7

Context: ...ead=0,         chunk_size_feed_forward=0,         feed_forward_size=32,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_reformer.py_docs.md)

### `floats_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_reformer.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...nishment"         model = ReformerModelWithLMHead.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `generated_length`

Occurrences: 7

Context: ...s), (output_length - prompt_length))          for generated_length, iter_attentions in enumerate(attentions):       ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `generation_length`

Occurrences: 6

Context: ...s), (output_length - prompt_length))          for generation_length, iter_hidden_states in enumerate(hidden_states): ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...nsor([self.batch_size], 2)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...     hash_seed=self.hash_seed,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `grad_slice_word`

Occurrences: 4

Context: ...k last grads to cover all probable errors         grad_slice_word = model.reformer.embeddings.word_embeddings.weigh...

[View in documentation](test_modeling_reformer.py_docs.md)

### `grad_slice_word_chunk`

Occurrences: 2

Context: ...t_mask)[:2]         loss_chunk.backward()         grad_slice_word_chunk = model.reformer.embeddings.word_embeddings.weigh...

[View in documentation](test_modeling_reformer.py_docs.md)

### `grad_slice_word_no_chunk`

Occurrences: 2

Context: ...ask)[:2]         loss_no_chunk.backward()         grad_slice_word_no_chunk = model.reformer.embeddings.word_embeddings.weigh...

[View in documentation](test_modeling_reformer.py_docs.md)

### `half_input_ids`

Occurrences: 5

Context: ...th // 2         roll = self.chunk_length          half_input_ids = input_ids[:, :half_seq_len]          # normal p...

[View in documentation](test_modeling_reformer.py_docs.md)

### `half_seq_len`

Occurrences: 6

Context: ...  embedding.weight.requires_grad = False          half_seq_len = self.seq_length // 2         roll = self.chunk_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `hash_seed`

Occurrences: 7

Context: ...      eos_token_id=2,         scope=None,         hash_seed=0,         num_labels=2,     ):         self.pare...

[View in documentation](test_modeling_reformer.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_reformer.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ..._forward=0,         feed_forward_size=32,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 10

Context: ...rward_size=32,         hidden_act="gelu",         hidden_dropout_prob=0.1,         local_attention_probs_dropout_prob=0...

[View in documentation](test_modeling_reformer.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ..._size=32,         attention_head_size=16,         hidden_size=32,         num_attention_heads=2,         local_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `hidden_states`

Occurrences: 51

Context: ... hiddenSize          # get random tensors         hidden_states = floats_tensor(shape)         prev_attn_output =...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_reformer.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_reformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...one,         max_position_embeddings=512,         initializer_range=0.02,         axial_norm_std=1.0,         layer_n...

[View in documentation](test_modeling_reformer.py_docs.md)

### `input_ids`

Occurrences: 69

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `input_ids_first`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         input_ids_first = input_ids[:, :-1]         input_ids_second = in...

[View in documentation](test_modeling_reformer.py_docs.md)

### `input_ids_padded`

Occurrences: 2

Context: ...nput_ids)],             dim=-1,         )         input_ids_padded = torch.cat(             [half_input_ids, ids_ten...

[View in documentation](test_modeling_reformer.py_docs.md)

### `input_ids_roll`

Occurrences: 4

Context: ...m=-1,         )          # shifted padded         input_ids_roll = torch.cat(             [half_input_ids, ids_ten...

[View in documentation](test_modeling_reformer.py_docs.md)

### `input_ids_second`

Occurrences: 2

Context: ...      input_ids_first = input_ids[:, :-1]         input_ids_second = input_ids[:, -1:]          # return saved cache...

[View in documentation](test_modeling_reformer.py_docs.md)

### `input_mask`

Occurrences: 35

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..._mask, choice_labels) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_reformer.py_docs.md)

### `is_decoder`

Occurrences: 33

Context: ...eq_length=None,         is_training=True,         is_decoder=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_reformer.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...nittest  from transformers import ReformerConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `is_training`

Occurrences: 8

Context: ..._length=32,         text_seq_length=None,         is_training=True,         is_decoder=True,         use_input_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `iter_attentions`

Occurrences: 10

Context: ...    self.assertListEqual(             [isinstance(iter_attentions, list) for iter_attentions in attentions], [True]...

[View in documentation](test_modeling_reformer.py_docs.md)

### `iter_hidden_states`

Occurrences: 10

Context: ...    self.assertListEqual(             [isinstance(iter_hidden_states, list) for iter_hidden_states in hidden_states], ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `key_length`

Occurrences: 1

Context: ...seq_length % attn_chunk_length != 0)         self.key_length = (num_chunks_before + num_chunks_after + 1) * at...

[View in documentation](test_modeling_reformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.seq_length, 2 * sel...

[View in documentation](test_modeling_reformer.py_docs.md)

### `layer_attention`

Occurrences: 4

Context: ...           self.assertListEqual(                 [layer_attention.shape for layer_attention in iter_attentions], [e...

[View in documentation](test_modeling_reformer.py_docs.md)

### `layer_hidden_states`

Occurrences: 4

Context: ...           self.assertListEqual(                 [layer_hidden_states.shape for layer_hidden_states in iter_hidden_stat...

[View in documentation](test_modeling_reformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...r_range=0.02,         axial_norm_std=1.0,         layer_norm_eps=1e-12,         axial_pos_embds=True,         axia...

[View in documentation](test_modeling_reformer.py_docs.md)

### `layer_outputs`

Occurrences: 9

Context: ...ed         # forward tensors with dropout         layer_outputs = layer(prev_attn_output, hidden_states, attentio...

[View in documentation](test_modeling_reformer.py_docs.md)

### `local_attention_probs_dropout_prob`

Occurrences: 8

Context: ...="gelu",         hidden_dropout_prob=0.1,         local_attention_probs_dropout_prob=0.1,         lsh_attention_probs_dropout_prob=Non...

[View in documentation](test_modeling_reformer.py_docs.md)

### `local_attn_chunk_length`

Occurrences: 20

Context: ...n_size=32,         num_attention_heads=2,         local_attn_chunk_length=4,         local_num_chunks_before=1,         loc...

[View in documentation](test_modeling_reformer.py_docs.md)

### `local_num_chunks_after`

Occurrences: 9

Context: ...gth=4,         local_num_chunks_before=1,         local_num_chunks_after=0,         num_buckets=None,         num_hashes=1...

[View in documentation](test_modeling_reformer.py_docs.md)

### `local_num_chunks_before`

Occurrences: 11

Context: ...ads=2,         local_attn_chunk_length=4,         local_num_chunks_before=1,         local_num_chunks_after=0,         num_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `loss_chunk`

Occurrences: 3

Context: ...  model.train()         model.zero_grad()         loss_chunk, output_chunk = model(input_ids, labels=input_ids...

[View in documentation](test_modeling_reformer.py_docs.md)

### `loss_no_chunk`

Occurrences: 3

Context: ...  model.train()         model.zero_grad()         loss_no_chunk, output_no_chunk = model(input_ids, labels=input_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `lsh_attention_probs_dropout_prob`

Occurrences: 9

Context: ...  local_attention_probs_dropout_prob=0.1,         lsh_attention_probs_dropout_prob=None,         max_position_embeddings=512,       ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `lsh_attn_chunk_length`

Occurrences: 15

Context: ...  num_buckets=None,         num_hashes=1,         lsh_attn_chunk_length=None,         lsh_num_chunks_before=None,        ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `lsh_num_chunks_after`

Occurrences: 17

Context: ...None,         lsh_num_chunks_before=None,         lsh_num_chunks_after=None,         chunk_size_lm_head=0,         chunk...

[View in documentation](test_modeling_reformer.py_docs.md)

### `lsh_num_chunks_before`

Occurrences: 13

Context: ...es=1,         lsh_attn_chunk_length=None,         lsh_num_chunks_before=None,         lsh_num_chunks_after=None,         ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `manual_seed`

Occurrences: 15

Context: ...ates = layer_outputs.hidden_states          torch.manual_seed(layer.attention_seed)         attn_outputs = laye...

[View in documentation](test_modeling_reformer.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...        config.eos_token_id = None         config.max_length = 20          model = ReformerModelWithLMHead(con...

[View in documentation](test_modeling_reformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ...   lsh_attention_probs_dropout_prob=None,         max_position_embeddings=512,         initializer_range=0.02,         axia...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_input_chunk_len`

Occurrences: 4

Context: ..._attn_chunk_length != 0             )             model_input_chunk_len = config.local_attn_chunk_length             quer...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_input_len`

Occurrences: 4

Context: ... is not None and generated_length > 0             model_input_len = prompt_length + generated_length if not use_cac...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_input_length`

Occurrences: 10

Context: ...is not None and generated_length > 0              model_input_length = prompt_length + generated_length if not use_cac...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/reformer-crime-and-punishment"         ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_output_length`

Occurrences: 6

Context: ...h = prompt_length + generation_length             model_output_length = config.local_attn_chunk_length * (             ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `model_tester`

Occurrences: 42

Context: ...mer_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()         self.model_te...

[View in documentation](test_modeling_reformer.py_docs.md)

### `modeling_reformer`

Occurrences: 1

Context: ...izer,     )     from transformers.models.reformer.modeling_reformer import ReformerDynamicCache, ReformerLayer   clas...

[View in documentation](test_modeling_reformer.py_docs.md)

### `next_attn_output`

Occurrences: 3

Context: ...idden_states, attention_mask=input_mask)          next_attn_output = layer_outputs.attn_output         next_hidden_s...

[View in documentation](test_modeling_reformer.py_docs.md)

### `next_hidden_states`

Occurrences: 2

Context: ...t_attn_output = layer_outputs.attn_output         next_hidden_states = layer_outputs.hidden_states          torch.manu...

[View in documentation](test_modeling_reformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...so that positions don't matter         with torch.no_grad():             embedding = model.embeddings.posit...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...ion_head_size=16,         hidden_size=32,         num_attention_heads=2,         local_attn_chunk_length=4,         loc...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...l.generate(             input_ids, max_length=50, num_beams=4, early_stopping=True, do_sample=False, num_hash...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_buckets`

Occurrences: 13

Context: ...fore=1,         local_num_chunks_after=0,         num_buckets=None,         num_hashes=1,         lsh_attn_chun...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_chunks`

Occurrences: 4

Context: ...erated_length if not use_cache else 1             num_chunks = model_input_length // config.local_attn_chunk_l...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_chunks_after`

Occurrences: 2

Context: ...th is not None else lsh_attn_chunk_length         num_chunks_after = local_num_chunks_after if local_num_chunks_afte...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_chunks_before`

Occurrences: 2

Context: ...ter is not None else lsh_num_chunks_after         num_chunks_before = local_num_chunks_before if local_num_chunks_bef...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_hashes`

Occurrences: 14

Context: ...chunks_after=0,         num_buckets=None,         num_hashes=1,         lsh_attn_chunk_length=None,         ls...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ttention_heads = num_attention_heads         self.num_hidden_layers = len(attn_layers) if attn_layers is not None els...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...h, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         hidden_size...

[View in documentation](test_modeling_reformer.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...         scope=None,         hash_seed=0,         num_labels=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_reformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...        attn_mask = torch.cat(             [torch.ones_like(half_input_ids), torch.zeros_like(half_input_ids)...

[View in documentation](test_modeling_reformer.py_docs.md)

### `original_sequence_length`

Occurrences: 2

Context: ... of 4, otherwise it fails for other tests         original_sequence_length = self.model_tester.seq_length         self.model...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_chunk`

Occurrences: 1

Context: ...n()         model.zero_grad()         loss_chunk, output_chunk = model(input_ids, labels=input_ids, attention_ma...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...r", return_tensors="pt").to(torch_device)         output_ids = model.generate(             input_ids, max_leng...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_ids_with_cache`

Occurrences: 2

Context: ...r", return_tensors="pt").to(torch_device)         output_ids_with_cache = model.generate(input_ids, max_length=130, num_h...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_ids_without_cache`

Occurrences: 2

Context: ...ength=130, num_hashes=8, use_cache=False)         output_ids_without_cache = model.generate(input_ids, max_length=130, num_h...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_length`

Occurrences: 8

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         #...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_logits`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         output_logits = model(input_ids, attention_mask=input_mask)["lo...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_no_chunk`

Occurrences: 1

Context: ...         model.zero_grad()         loss_no_chunk, output_no_chunk = model(input_ids, labels=input_ids, attention_ma...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ...l = torch.roll(attn_mask, roll, dims=-1)          output_padded = model(input_ids_padded, attention_mask=attn_mas...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_padded_rolled`

Occurrences: 2

Context: ...tion_mask=attn_mask)[0][:, :half_seq_len]         output_padded_rolled = model(input_ids_roll, attention_mask=attn_mask_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_slice`

Occurrences: 14

Context: ...tes.clone(), hidden_states=hidden_states)         output_slice = reformer_output.hidden_states[0, 0, :5]        ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_with_cache`

Occurrences: 2

Context: ...ength=130, num_hashes=8, use_cache=True)          output_with_cache = tokenizer.decode(output_ids_with_cache[0])     ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `output_without_cache`

Occurrences: 2

Context: ...okenizer.decode(output_ids_with_cache[0])         output_without_cache = tokenizer.decode(output_ids_without_cache[0])  ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `outputs_with_cache`

Occurrences: 2

Context: ...culate last output with and without cache         outputs_with_cache = model(input_ids_second, past_buckets_states=pas...

[View in documentation](test_modeling_reformer.py_docs.md)

### `outputs_without_cache`

Occurrences: 3

Context: ...buckets_states, use_cache=True)["logits"]         outputs_without_cache = model(input_ids)["logits"][:, -1]          # se...

[View in documentation](test_modeling_reformer.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...,         attn_layers=["local", "local"],         pad_token_id=0,         eos_token_id=2,         scope=None,   ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `past_buckets_states`

Occurrences: 4

Context: ...ids[:, -1:]          # return saved cache         past_buckets_states = model(input_ids_first, use_cache=True)["past_bu...

[View in documentation](test_modeling_reformer.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_reformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": R...

[View in documentation](test_modeling_reformer.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_reformer.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ..._grad():             embedding = model.embeddings.position_embeddings.embedding             embedding.weight = nn.Param...

[View in documentation](test_modeling_reformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 17

Context: ...gth         self.num_labels = num_labels      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_reformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ..._idx], atol=1e-2             )         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_reformer.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...adding_compatibility(self):         pass      def prepare_config_and_inputs_for_generate(self, *args, **kwargs):         # override becaus...

[View in documentation](test_modeling_reformer.py_docs.md)

### `prev_attn_output`

Occurrences: 7

Context: ...     hidden_states = floats_tensor(shape)         prev_attn_output = floats_tensor(shape)          # now the random ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if (             pipeline_test_ca...

[View in documentation](test_modeling_reformer.py_docs.md)

### `prompt_length`

Occurrences: 13

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `query_chunk_len`

Occurrences: 4

Context: ..._len = config.local_attn_chunk_length             query_chunk_len = config.local_attn_chunk_length * (             ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_reformer.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...:, -1]          # select random slice idx         random_slice_idx = torch.randint(outputs_without_cache.shape[-1], ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `reformer_output`

Occurrences: 8

Context: ...g)).to(torch_device)         layer.eval()         reformer_output = layer(prev_attn_output=hidden_states.clone(), h...

[View in documentation](test_modeling_reformer.py_docs.md)

### `reformer_trax_tests`

Occurrences: 1

Context: ...rk of trax and the code that lives on the branch `reformer_trax_tests`.     """      def _get_basic_config_and_input(se...

[View in documentation](test_modeling_reformer.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_reformer.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     r...

[View in documentation](test_modeling_reformer.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_reformer.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...s,     require_torch,     require_torch_fp16,     require_torch_multi_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_reformer.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...e).to(torch_device))             embedding.weight.requires_grad = False          half_seq_len = self.seq_length /...

[View in documentation](test_modeling_reformer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nput_ids = tokenizer.encode("A few months later", return_tensors="pt").to(torch_device)         output_ids = model...

[View in documentation](test_modeling_reformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_reformer_model(self):         con...

[View in documentation](test_modeling_reformer.py_docs.md)

### `seq_length`

Occurrences: 31

Context: ...f,         parent,         batch_size=13,         seq_length=32,         text_seq_length=None,         is_trai...

[View in documentation](test_modeling_reformer.py_docs.md)

### `sequence_labels`

Occurrences: 2

Context: ...):         config.is_decoder = is_decoder         sequence_labels = ids_tensor([self.batch_size], config.num_labels...

[View in documentation](test_modeling_reformer.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ence_classification_problem_types = True      def setUp(self):         self.model_tester = ReformerModelT...

[View in documentation](test_modeling_reformer.py_docs.md)

### `sinusoidal_pos_embds`

Occurrences: 1

Context: ...            "layer_norm_eps": 1e-12,             "sinusoidal_pos_embds": False,             "axial_pos_embds": True,    ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...           attention_mask=input_mask,             start_positions=choice_labels,             end_positions=choice_l...

[View in documentation](test_modeling_reformer.py_docs.md)

### `states_cache`

Occurrences: 2

Context: ...s)):             self.assertEqual(past_key_values.states_cache[idx].shape, expected_shape)             self.asse...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...H run essentially the same tests     """      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_dropout_random_seed_is_changing`

Occurrences: 1

Context: ...l_generate(*config_and_inputs)      @slow     def test_dropout_random_seed_is_changing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_inputs`

Occurrences: 2

Context: ...ength = self.model_tester.text_seq_length         test_inputs = super().prepare_config_and_inputs_for_generate(...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...t's not used enough to be worth fixing :)     def test_left_padding_compatibility(self):         pass      def prepare_config_and_i...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_lm_model_forward`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_lm_model_forward(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_local_layer_forward`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_local_layer_forward(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_local_layer_forward_complex`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_local_layer_forward_complex(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_local_lm_model_grad`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_local_lm_model_grad(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_local_model_forward`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_local_model_forward(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_lsh_layer_forward`

Occurrences: 1

Context: ...       )          return input_ids, mask      def test_lsh_layer_forward(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_lsh_layer_forward_complex`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_lsh_layer_forward_complex(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_lsh_lm_model_grad`

Occurrences: 1

Context: ...d_slice_pos_fac_2, rtol=1e-3, atol=1e-3)      def test_lsh_lm_model_grad(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_lsh_model_forward`

Occurrences: 1

Context: ...cted_output_slice, rtol=1e-3, atol=1e-3)      def test_lsh_model_forward(self):         config = self._get_basic_config_an...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...eformerConfig, hidden_size=37)      @slow     def test_model_from_pretrained(self):         model_name = "google/reformer-crim...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...rch/pytorch/issues/36035"         )     )     def test_multi_gpu_data_parallel_forward(self):         pass      def test_for_sequence_cl...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_past_key_values_format`

Occurrences: 1

Context: ... sequence length is not a multiple of 4")     def test_past_key_values_format(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_pretrained_generate_crime_and_punish`

Occurrences: 1

Context: ...s_fac_2, rtol=1e-3, atol=1e-3)      @slow     def test_pretrained_generate_crime_and_punish(self):         model = ReformerModelWithLMHead.fr...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_pretrained_generate_use_cache_equality`

Occurrences: 1

Context: ...tively for an inst",         )      @slow     def test_pretrained_generate_use_cache_equality(self):         model = ReformerModelWithLMHead.fr...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_problem_types`

Occurrences: 1

Context: ... sequence length is not a multiple of 4")     def test_problem_types(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_cached_generate`

Occurrences: 1

Context: ..._past_buckets_states(*config_and_inputs)      def test_reformer_cached_generate(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_cached_inference`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_reformer_cached_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_chunking_backward_equality`

Occurrences: 1

Context: ...ed(*config_and_inputs, is_decoder=False)      def test_reformer_chunking_backward_equality(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_layer_training_dropout`

Occurrences: 1

Context: ...ck_reformer_with_mlm(*config_and_inputs)      def test_reformer_layer_training_dropout(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_lm_model_backward`

Occurrences: 1

Context: ...check_reformer_model(*config_and_inputs)      def test_reformer_lm_model_backward(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_reformer_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_model_attn_masking`

Occurrences: 1

Context: ...del_with_lm_backward(*config_and_inputs)      def test_reformer_model_attn_masking(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_model_fp16_forward`

Occurrences: 1

Context: ...nfig_and_inputs)      @require_torch_fp16     def test_reformer_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_model_fp16_generate`

Occurrences: 1

Context: ...nfig_and_inputs)      @require_torch_fp16     def test_reformer_model_fp16_generate(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_no_chunking`

Occurrences: 1

Context: ...ed_backward_chunking(*config_and_inputs)      def test_reformer_no_chunking(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_qa_answering`

Occurrences: 1

Context: ...reformer_no_chunking(*config_and_inputs)      def test_reformer_qa_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_with_lm`

Occurrences: 1

Context: ...sk(*config_and_inputs, is_decoder=False)      def test_reformer_with_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_reformer_with_mlm`

Occurrences: 1

Context: ...eck_reformer_with_lm(*config_and_inputs)      def test_reformer_with_mlm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...er cannot resize embeddings that easily")     def test_resize_embeddings_untied(self):         return   @require_torch class Refo...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...radients in attentions or hidden states")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_sequence_classification_problem_types`

Occurrences: 1

Context: ...f is_torch_available()         else ()     )      test_sequence_classification_problem_types = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_reformer.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_reformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormerConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_reformer.py_docs.md)

### `text_seq_length`

Occurrences: 5

Context: ...    batch_size=13,         seq_length=32,         text_seq_length=None,         is_training=True,         is_decode...

[View in documentation](test_modeling_reformer.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_reformer.py_docs.md)

### `torch`

Occurrences: 90

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_reformer.py_docs.md)

### `torch_device`

Occurrences: 51

Context: ..._fp16,     require_torch_multi_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_reformer.py_docs.md)

### `training_tests`

Occurrences: 1

Context: ...asing the seq_length in tester causes errors for "training_tests", those need exactly max seq length         # NOT...

[View in documentation](test_modeling_reformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers import ReformerConfig, is_torch_available from tr...

[View in documentation](test_modeling_reformer.py_docs.md)

### `transformers.models.reformer.modeling_reformer`

Occurrences: 1

Context: ...LMHead,         ReformerTokenizer,     )     from transformers.models.reformer.modeling_reformer import ReformerDynamicCache, ReformerLayer   clas...

[View in documentation](test_modeling_reformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import ReformerConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_reformer.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...ons and # limitations under the License.   import unittest  from transformers import ReformerConfig, is_torc...

[View in documentation](test_modeling_reformer.py_docs.md)

### `use_cache`

Occurrences: 14

Context: ...     past_buckets_states = model(input_ids_first, use_cache=True)["past_buckets_states"]          # calculate...

[View in documentation](test_modeling_reformer.py_docs.md)

### `use_cache_this_iter`

Occurrences: 4

Context: ...n_states in enumerate(hidden_states):             use_cache_this_iter = use_cache and generation_length > 0            ...

[View in documentation](test_modeling_reformer.py_docs.md)

### `use_input_mask`

Occurrences: 5

Context: ...s_training=True,         is_decoder=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_reformer.py_docs.md)

### `use_labels`

Occurrences: 5

Context: ...ecoder=True,         use_input_mask=True,         use_labels=True,         vocab_size=32,         attention_he...

[View in documentation](test_modeling_reformer.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...input_mask=True,         use_labels=True,         vocab_size=32,         attention_head_size=16,         hidde...

[View in documentation](test_modeling_reformer.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...d_slice_word_no_chunk = model.reformer.embeddings.word_embeddings.weight.grad[0, :5]         grad_slice_position_fa...

[View in documentation](test_modeling_reformer.py_docs.md)

### `zero_grad`

Occurrences: 4

Context: ...torch_device)         model.train()         model.zero_grad()         loss_no_chunk, output_no_chunk = model(...

[View in documentation](test_modeling_reformer.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...          [torch.ones_like(half_input_ids), torch.zeros_like(half_input_ids)],             dim=-1,         )  ...

[View in documentation](test_modeling_reformer.py_docs.md)

