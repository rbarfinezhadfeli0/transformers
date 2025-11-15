# Keywords: test_modeling_nllb_moe.py

**File**: `tests/models/nllb_moe/test_modeling_nllb_moe.py`
**Keywords extracted**: 193

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...:         return {             "input_ids": torch.LongTensor(                 [                     [28768, 24...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoe`

Occurrences: 1

Context: ...ad token in between         # this is because for NllbMoe the position_ids are prepared such that         #...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeConfig`

Occurrences: 6

Context: ... import cached_property  from transformers import NllbMoeConfig, is_torch_available, set_seed from transformers.t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeDecoder`

Occurrences: 2

Context: ...sformers.models.nllb_moe.modeling_nllb_moe import NllbMoeDecoder, NllbMoeEncoder, NllbMoeTop2Router   class NllbMo...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeEncoder`

Occurrences: 2

Context: ...nllb_moe.modeling_nllb_moe import NllbMoeDecoder, NllbMoeEncoder, NllbMoeTop2Router   class NllbMoeModelTester:   ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeForConditionalGeneration`

Occurrences: 10

Context: ...):     import torch      from transformers import NllbMoeForConditionalGeneration, NllbMoeModel, NllbTokenizer     from transformer...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeModel`

Occurrences: 7

Context: ...nsformers import NllbMoeForConditionalGeneration, NllbMoeModel, NllbTokenizer     from transformers.models.nllb_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeModelIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class NllbMoeModelIntegrationTests(unittest.TestCase):     @require_torch     @cache...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class NllbMoeModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeModelTester`

Occurrences: 2

Context: ...ecoder, NllbMoeEncoder, NllbMoeTop2Router   class NllbMoeModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbMoeRouterTest`

Occurrences: 1

Context: ...PECTED_FAIRSEQ_TRANSLATION   @require_torch class NllbMoeRouterTest(unittest.TestCase):     r"""     Switch Transform...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `NllbTokenizer`

Occurrences: 3

Context: ...rt NllbMoeForConditionalGeneration, NllbMoeModel, NllbTokenizer     from transformers.models.nllb_moe.modeling_nl...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch NLLB-MoE model."""  import copy import tempfile i...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (NllbMoeModel, NllbMoeF...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...MoeTop2Router   class NllbMoeModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (NllbMoeModel, NllbMoeForConditionalGeneration)...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `assert_close`

Occurrences: 13

Context: ...35e-02])         # fmt: on          torch.testing.assert_close(             output.encoder_last_hidden_state[1, ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             en...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...    input_ids,         decoder_input_ids,         attention_mask=None,         decoder_attention_mask=None,     ):...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         encoder_layerdrop=0.0,         decod...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...age.",         ]          translation = tokenizer.batch_decode(             batch_translation.tolist(), clean_up...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `batch_prioritized_routing`

Occurrences: 1

Context: ...h_size * self.sequence_length, 4))         config.batch_prioritized_routing = True         router = NllbMoeTop2Router(config)...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `batch_translation`

Occurrences: 2

Context: ...ue, return_tensors="pt").to(torch_device)         batch_translation = model.generate(**inputs, forced_bos_token_id=to...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `big_model`

Occurrences: 3

Context: ...llb-moe-2-experts")      @cached_property     def big_model(self):         return NllbMoeForConditionalGenera...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         num_experts=4,         encoder_sparse_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `cached_property`

Occurrences: 4

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import NllbMoeConfig, is_torch...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = NllbM...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `classic`

Occurrences: 1

Context: ...    Switch Transformers has different blocks from classic transformer based models.     The Swift MLP conta...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...h_decode(             batch_translation.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `combining_weights`

Occurrences: 2

Context: ...  token_indices = router_mask[:, idx]             combining_weights = router_probs[token_indices, idx]             ex...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...t_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = NllbMoeModelTester(self)         self.config_tester = ConfigTester(self, config_class=NllbMoeConfig) ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...n config, inputs_dict      @require_torch     def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = NllbM...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `d_ff`

Occurrences: 3

Context: ...   num_experts=4,         hidden_size=32,         d_ff=16,         expert_capacity=4,     )     batch_si...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...r_input_ids,         attention_mask=None,         decoder_attention_mask=None,     ):         if attention_mask is None:  ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_input_ids`

Occurrences: 14

Context: ... self,         config,         input_ids,         decoder_input_ids,         attention_mask=None,         decoder_att...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_layerdrop`

Occurrences: 5

Context: ..._prob=0.1,         encoder_layerdrop=0.0,         decoder_layerdrop=0.0,         max_position_embeddings=20,         ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_router_logits`

Occurrences: 1

Context: ...        self.assertIsNotNone(model(**input_dict)["decoder_router_logits"])      @unittest.skip(         reason="This arch...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 6

Context: ...experts=4,         encoder_sparse_step=2,         decoder_sparse_step=1,         expert_capacity=100,         router_ji...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_get_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 6

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_layerdrop`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         encoder_layerdrop=0.0,         decoder_layerdrop=0.0,         max_p...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_router_logits`

Occurrences: 1

Context: ...        self.assertIsNotNone(model(**input_dict)["encoder_router_logits"])         self.assertIsNotNone(model(**input_dic...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `encoder_sparse_step`

Occurrences: 5

Context: ...   bos_token_id=0,         num_experts=4,         encoder_sparse_step=2,         decoder_sparse_step=1,         expert_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...=0.0,         max_position_embeddings=20,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `expert_capacity`

Occurrences: 8

Context: ...se_step=2,         decoder_sparse_step=1,         expert_capacity=100,         router_jitter_noise=0.0,     ):     ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `expert_output`

Occurrences: 3

Context: ...ts = router_probs[token_indices, idx]             expert_output = expert(masked_hidden_states[idx, token_indices]...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         # Saving ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...     batch_translation = model.generate(**inputs, forced_bos_token_id=tokenizer.lang_code_to_id["fra_Latn"])          E...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...(tmpdirname)             encoder = NllbMoeEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...amp(self.pad_token_id + 1)          config = self.get_config()         inputs_dict = self.prepare_nllb_moe_inp...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...ict):         model = NllbMoeModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `hf_router`

Occurrences: 2

Context: ...fig.hidden_size, self.config.num_experts)         hf_router = NllbMoeTop2Router(self.config)          _, _, h...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="relu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `hidden_dim`

Occurrences: 12

Context: ...r = NllbMoeTop2Router(self.config)          _, _, hidden_dim = hidden_states.shape         logits = classifier...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...sk = mask.reshape(-1)         set_seed(0)         hidden_states = torch.rand((self.batch_size, self.sequence_leng...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `inference_no_head`

Occurrences: 1

Context: ...from_pretrained("facebook/nllb-moe-54b")      def inference_no_head(self):         model = NllbMoeModel.from_pretrain...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `input_dict`

Occurrences: 9

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...nputs_dict(         self,         config,         input_ids,         decoder_input_ids,         attention_mas...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `inputs_dict`

Occurrences: 19

Context: ... + 1)          config = self.get_config()         inputs_dict = self.prepare_nllb_moe_inputs_dict(config, input...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... self.is_encoder_decoder:                 inputs["inputs_embeds"] = wte(input_ids)             else:             ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="relu",         hidden_drop...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = True      # TODO:...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...property  from transformers import NllbMoeConfig, is_torch_available, set_seed from transformers.testing_utils import ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `lang_code_to_id`

Occurrences: 1

Context: ....generate(**inputs, forced_bos_token_id=tokenizer.lang_code_to_id["fra_Latn"])          EXPECTED_FAIRSEQ_TRANSLATIO...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...book/nllb-moe-54b")          # first 6 samples of load_dataset("facebook/flores", "eng_Latn-fra_Latn"), devtest....

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `masked_hidden_states`

Occurrences: 4

Context: ...size * self.sequence_length), hidden_dim)         masked_hidden_states = torch.einsum("bm,be->ebm", hidden_states, route...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...rdrop=0.0,         decoder_layerdrop=0.0,         max_position_embeddings=20,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...:     @require_torch     @cached_property     def model_inputs(self):         return {             "input_ids": ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...   return True      def setUp(self):         self.model_tester = NllbMoeModelTester(self)         self.config_te...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `modeling_nllb_moe`

Occurrences: 1

Context: ...lbTokenizer     from transformers.models.nllb_moe.modeling_nllb_moe import NllbMoeDecoder, NllbMoeEncoder, NllbMoeTop...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `moe_token_dropout`

Occurrences: 1

Context: ...es])             expert_output *= 1 - self.config.moe_token_dropout             masked_hidden_states[idx, token_indic...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `nllb_moe`

Occurrences: 1

Context: ...Model, NllbTokenizer     from transformers.models.nllb_moe.modeling_nllb_moe import NllbMoeDecoder, NllbMoeE...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ...  pad_token_id=1,         bos_token_id=0,         num_experts=4,         encoder_sparse_step=2,         decoder...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `num_pad_tokens`

Occurrences: 2

Context: ...        # and the seq_length here is seq_length - num_pad_tokens         # but when using past, there is no way of...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_get_loss(self):         config, ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...r.prepare_config_and_inputs()         input_dict["output_router_logits"] = True         input_dict["labels"] = input_dic...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...on_embeddings=20,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         num_experts=4,...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...sk, router_probs = hf_router.route_tokens(logits, padding_mask=mask)         torch.argmax(top_1_mask, dim=-1)   ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": N...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...between         # this is because for NllbMoe the position_ids are prepared such that         # all pad tokens h...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...tention_mask": attention_mask,         }      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ... num_experts=self.num_experts,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `prepare_nllb_moe_inputs_dict`

Occurrences: 2

Context: ...e         self.num_experts = num_experts      def prepare_nllb_moe_inputs_dict(         self,         config,         input_ids,...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         # Saving the slow tokenizer after...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...seed from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...uts = tokenizer(FIRST_6_FLORES_200, padding=True, return_tensors="pt").to(torch_device)         batch_translation ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `route_tokens`

Occurrences: 5

Context: ...im))         top_1_mask, router_probs = hf_router.route_tokens(logits, padding_mask=mask)         torch.argmax(t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `router_jitter_noise`

Occurrences: 5

Context: ...arse_step=1,         expert_capacity=100,         router_jitter_noise=0.0,     ):         self.parent = parent         ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `router_mask`

Occurrences: 3

Context: ...         torch.argmax(top_1_mask, dim=-1)         router_mask = router_probs.bool()         set_seed(0)        ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `router_probs`

Occurrences: 5

Context: ...equence_length), hidden_dim))         top_1_mask, router_probs = hf_router.route_tokens(logits, padding_mask=mas...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `router_probs_all`

Occurrences: 2

Context: ...NllbMoeTop2Router(config)         top_1_mask_all, router_probs_all = router.route_tokens(logits, padding_mask=mask) ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `router_probs_sp`

Occurrences: 2

Context: ... NllbMoeTop2Router(config)         top_1_mask_sp, router_probs_sp = router.route_tokens(logits, padding_mask=mask) ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = NllbMoeEncoder....

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `second_expert_policy`

Occurrences: 4

Context: ...ts=4, hidden_size=32, d_ff=16, expert_capacity=4, second_expert_policy="random"         )         mask = torch.zeros((se...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `seq_lenth`

Occurrences: 1

Context: ... # pad tokens in them, which results in incorrect seq_lenth and which in turn results in         # position_i...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...  expert_capacity=4,     )     batch_size = 2     sequence_length = 20      def test_top_2_routing(self):         #...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ter hanging forever.         return True      def setUp(self):         self.model_tester = NllbMoeModelTe...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `set_seed`

Occurrences: 8

Context: ...formers import NllbMoeConfig, is_torch_available, set_seed from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...tion.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         assert translation == EXPE...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...he PyTorch NLLB-MoE model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_batch_prioritized_routing`

Occurrences: 1

Context: ...SEQ_HIDDEN_STATES, atol=1e-4, rtol=1e-4)      def test_batch_prioritized_routing(self):         set_seed(0)         config = NllbM...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...Tester(self, config_class=NllbMoeConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...l_past_large_inputs(config, inputs_dict)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ...reason="This is broken now, no idea why")     def test_generate_continue_from_past_key_values(self):         pass   @require_torch @require_sen...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_get_loss`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_get_loss(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_inference_logits`

Occurrences: 1

Context: ...TED_DECODER_STATE, rtol=6e-3, atol=9e-3)      def test_inference_logits(self):         r"""         Logits testing to che...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...der_model_standalone(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_large_logits`

Occurrences: 1

Context: ...skip(reason="This requires 300GB of RAM")     def test_large_logits(self):         model = self.big_model         wit...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = True      # TODO: Fix the failed tests when thi...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_second_expert_policy`

Occurrences: 1

Context: ...ed         assert top_1_mask[-1, 0] == 1      def test_second_expert_policy(self):         config = NllbMoeConfig(           ...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_seq_to_seq_generation`

Occurrences: 1

Context: ...skip(reason="This requires 300GB of RAM")     def test_seq_to_seq_generation(self):         model = self.big_model         tok...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_top_2_routing`

Occurrences: 1

Context: ... batch_size = 2     sequence_length = 20      def test_top_2_routing(self):         # test routing with minimal reprod...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...g, is_torch_available, set_seed from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `token_indices`

Occurrences: 4

Context: ...or idx, expert in enumerate(experts):             token_indices = router_mask[:, idx]             combining_weigh...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `tokenizer`

Occurrences: 7

Context: ... processor_name,     ):         # Saving the slow tokenizer after saving the fast tokenizer causes the loadin...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `torch`

Occurrences: 53

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import NllbMoeForCondition...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ttest from functools import cached_property  from transformers import NllbMoeConfig, is_torch_available, set_see...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `transformers.models.nllb_moe.modeling_nllb_moe`

Occurrences: 1

Context: ...lGeneration, NllbMoeModel, NllbTokenizer     from transformers.models.nllb_moe.modeling_nllb_moe import NllbMoeDecoder, NllbMoeEncoder, NllbMoeTop...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... NllbMoeConfig, is_torch_available, set_seed from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...MoE model."""  import copy import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_nllb_moe.py_docs.md)

