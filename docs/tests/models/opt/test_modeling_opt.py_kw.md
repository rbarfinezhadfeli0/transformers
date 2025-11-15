# Keywords: test_modeling_opt.py

**File**: `tests/models/opt/test_modeling_opt.py`
**Keywords extracted**: 174

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_opt.py_docs.md)

### `BaseException`

Occurrences: 1

Context: ...M.from_pretrained(self.path_model)         except BaseException:             self.fail("Failed loading model")   ...

[View in documentation](test_modeling_opt.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_opt.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_opt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_opt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_opt.py_docs.md)

### `NaNs`

Occurrences: 1

Context: ...)             )  # the first logits could contain NaNs if it fails      # TODO joao, manuel: remove this...

[View in documentation](test_modeling_opt.py_docs.md)

### `OPTConfig`

Occurrences: 3

Context: ...meout_decorator  # noqa  from transformers import OPTConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_opt.py_docs.md)

### `OPTEmbeddingsTest`

Occurrences: 1

Context: ...ed_slice, atol=5e-5)   @require_torch @slow class OPTEmbeddingsTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_opt.py_docs.md)

### `OPTGenerationTest`

Occurrences: 1

Context: ...ose(logits, logits_meta, atol=1e-4)   @slow class OPTGenerationTest(unittest.TestCase):     @property     def prompts...

[View in documentation](test_modeling_opt.py_docs.md)

### `OPTModelIntegrationTests`

Occurrences: 1

Context: ...long, device=torch_device)   @require_torch class OPTModelIntegrationTests(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_opt.py_docs.md)

### `OPTModelTest`

Occurrences: 1

Context: ...no_past_slice, atol=1e-3))   @require_torch class OPTModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_opt.py_docs.md)

### `OPTModelTester`

Occurrences: 2

Context: ...  "attention_mask": attention_mask,     }   class OPTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_opt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_opt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch OPT model."""  import copy import tempfile import...

[View in documentation](test_modeling_opt.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_opt.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (OPTModel, OP...

[View in documentation](test_modeling_opt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ntion_mask,     }   class OPTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_opt.py_docs.md)

### `_long_tensor`

Occurrences: 2

Context: ...: " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_opt.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...ompt without BOS token is identical to Metaseq -> add_special_tokens=False         inputs = tokenizer(prompts, return_...

[View in documentation](test_modeling_opt.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (OPTModel, OPTForCausalLM, OPTForSequ...

[View in documentation](test_modeling_opt.py_docs.md)

### `assert_tensors_close`

Occurrences: 2

Context: ...):         super().test_model_parallelism()   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_opt.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_opt.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...g,     input_ids,     decoder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_opt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         ...

[View in documentation](test_modeling_opt.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...gth=10)              generated_string = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_opt.py_docs.md)

### `batch_out_sentence`

Occurrences: 3

Context: ...=model.config.max_length - num_paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_opt.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_opt.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         embed_dim=16,         num_labels=3,   ...

[View in documentation](test_modeling_opt.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_opt.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_opt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = OPTModelTester(self)         self.config_tester = ConfigTester(self, config_class=OPTConfig)     ...

[View in documentation](test_modeling_opt.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_opt.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = OPTMo...

[View in documentation](test_modeling_opt.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/contrastive-search",     ...

[View in documentation](test_modeling_opt.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...oder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_opt.py_docs.md)

### `decoder_input_ids`

Occurrences: 7

Context: ...e_opt_inputs_dict(     config,     input_ids,     decoder_input_ids=None,     attention_mask=None,     decoder_attent...

[View in documentation](test_modeling_opt.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_opt.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_opt.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_opt_...

[View in documentation](test_modeling_opt.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...  pad_token_id=1,         bos_token_id=0,         embed_dim=16,         num_labels=3,         word_embed_proj...

[View in documentation](test_modeling_opt.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_opt.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_opt.py_docs.md)

### `expected_output_sentence`

Occurrences: 2

Context: ...put_padded[0], skip_special_tokens=True)          expected_output_sentence = [             "Hello, my dog is a little bit of...

[View in documentation](test_modeling_opt.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...l(input_ids=input_ids).last_hidden_state          expected_shape = torch.Size((1, 11, 512))         self.assertEqu...

[View in documentation](test_modeling_opt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ... CPU, as well as GPU (with TF32 disabled)         expected_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_opt.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if (     ...

[View in documentation](test_modeling_opt.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_opt.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...rname)                 model2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)            ...

[View in documentation](test_modeling_opt.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...ompt, return_tensors="pt").input_ids              generated_ids = model.generate(input_ids, max_length=10)       ...

[View in documentation](test_modeling_opt.py_docs.md)

### `generated_string`

Occurrences: 4

Context: ...l.generate(input_ids, max_length=10)              generated_string = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_opt.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...-community/contrastive-search",         )         generated_text = opt_tokenizer.batch_decode(outputs, skip_specia...

[View in documentation](test_modeling_opt.py_docs.md)

### `get_config`

Occurrences: 3

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_opt_inputs_dict(c...

[View in documentation](test_modeling_opt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._dim=self.word_embed_proj_dim,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_opt.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_opt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_opt.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_opt.py_docs.md)

### `ids_tensor`

Occurrences: 9

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_opt.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_opt.py_docs.md)

### `input_dict`

Occurrences: 6

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_opt.py_docs.md)

### `input_ids`

Occurrences: 55

Context: ... )   def prepare_opt_inputs_dict(     config,     input_ids,     decoder_input_ids=None,     attention_mask=N...

[View in documentation](test_modeling_opt.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...size)          config = self.get_config()         inputs_dict = prepare_opt_inputs_dict(config, input_ids, deco...

[View in documentation](test_modeling_opt.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... self.is_encoder_decoder:                 inputs["inputs_embeds"] = wte(input_ids)             else:             ...

[View in documentation](test_modeling_opt.py_docs.md)

### `inputs_non_padded`

Occurrences: 3

Context: ...ntion_mask"].to(torch_device),         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_opt.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ..."attention_mask"][-1].long().sum().item()         inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_opt.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_opt.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...embed_proj_dim = word_embed_proj_dim         self.is_encoder_decoder = False      def prepare_config_and_inputs(self):...

[View in documentation](test_modeling_opt.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_opt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ator  # noqa  from transformers import OPTConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_opt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_opt.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_opt.py_docs.md)

### `logits_meta`

Occurrences: 2

Context: ...sk=inputs.attention_mask)[0].mean(dim=-1)         logits_meta = torch.Tensor(             [                 [1....

[View in documentation](test_modeling_opt.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...        generated_ids = model.generate(input_ids, max_length=10)              generated_string = tokenizer.bat...

[View in documentation](test_modeling_opt.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_opt.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_opt.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_opt.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_opt.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...est_generation_pre_attn_layer_norm(self):         model_id = "facebook/opt-125m"          EXPECTED_OUTPUTS =...

[View in documentation](test_modeling_opt.py_docs.md)

### `model_name`

Occurrences: 3

Context: .../transformers/pull/17437 for more details         model_name = "facebook/opt-1.3b"         tokenizer = GPT2Tok...

[View in documentation](test_modeling_opt.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...  return False      def setUp(self):         self.model_tester = OPTModelTester(self)         self.config_tester...

[View in documentation](test_modeling_opt.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_opt.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_opt.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_opt.py_docs.md)

### `next_input_ids`

Occurrences: 4

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_opt.py_docs.md)

### `next_tokens`

Occurrences: 5

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_opt.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_opt.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...decode(outputs, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_opt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_opt.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_opt.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_opt.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...    bos_token_id=0,         embed_dim=16,         num_labels=3,         word_embed_proj_dim=16,         type_s...

[View in documentation](test_modeling_opt.py_docs.md)

### `num_paddings`

Occurrences: 2

Context: ...el.generate(input_ids=inputs_non_padded)          num_paddings = inputs_non_padded.shape[-1] - inputs["attention...

[View in documentation](test_modeling_opt.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_opt_sequence_classification_mode...

[View in documentation](test_modeling_opt.py_docs.md)

### `opt_model`

Occurrences: 2

Context: ...izer.from_pretrained("facebook/opt-1.3b")         opt_model = OPTForCausalLM.from_pretrained("facebook/opt-1....

[View in documentation](test_modeling_opt.py_docs.md)

### `opt_tokenizer`

Occurrences: 3

Context: ...u lived "             "there?"         )          opt_tokenizer = GPT2Tokenizer.from_pretrained("facebook/opt-1.3...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_from_no_past`

Occurrences: 4

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 4

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_from_past`

Occurrences: 6

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_from_past_slice`

Occurrences: 5

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded)    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_len...

[View in documentation](test_modeling_opt.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     return {         "input_ids": input_ids,    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_opt.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...        model.to(torch_device)          tokenizer.padding_side = "left"          # use different length sentence...

[View in documentation](test_modeling_opt.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_opt.py_docs.md)

### `path_model`

Occurrences: 4

Context: ...setUp(self):         super().setUp()         self.path_model = "facebook/opt-350m"      def test_load_model(se...

[View in documentation](test_modeling_opt.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_opt.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...odel.generate(             input_ids,             penalty_alpha=0.6,             top_k=5,             max_length=...

[View in documentation](test_modeling_opt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": O...

[View in documentation](test_modeling_opt.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_opt.py_docs.md)

### `predicted_outputs`

Occurrences: 6

Context: ...e phones have taken over the",         ]          predicted_outputs = []         tokenizer = GPT2Tokenizer.from_pretr...

[View in documentation](test_modeling_opt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...         self.is_encoder_decoder = False      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_opt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...n_embeddings = 100         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_opt.py_docs.md)

### `prepare_opt_inputs_dict`

Occurrences: 2

Context: ...enceClassification,         OPTModel,     )   def prepare_opt_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_opt.py_docs.md)

### `problem_type`

Occurrences: 1

Context: ...ts()         config.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids ...

[View in documentation](test_modeling_opt.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if (             pipeline_test_ca...

[View in documentation](test_modeling_opt.py_docs.md)

### `prompts`

Occurrences: 5

Context: ...kenizer.from_pretrained(self.path_model)          prompts = [             "Today is a beautiful day and I w...

[View in documentation](test_modeling_opt.py_docs.md)

### `random_slice_idx`

Occurrences: 6

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_opt.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...able from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_opt.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_opt.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ..._tokens=False         inputs = tokenizer(prompts, return_tensors="pt", padding=True, add_special_tokens=False)    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_opt.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model2, info = model_...

[View in documentation](test_modeling_opt.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_opt.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...n_mask = input_ids.ne(1).to(torch_device)         sequence_labels = ids_tensor([self.model_tester.batch_size], self...

[View in documentation](test_modeling_opt.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...       return True          return False      def setUp(self):         self.model_tester = OPTModelTester...

[View in documentation](test_modeling_opt.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...ed_string = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)             predicted_outputs += generated_...

[View in documentation](test_modeling_opt.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...for the PyTorch OPT model."""  import copy import tempfile import unittest  import timeout_decorator  # noqa...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...ual(predicted_outputs, EXPECTED_OUTPUTS)      def test_batch_generation(self):         model_id = "facebook/opt-350m"    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_batched_nan_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_batched_nan_fp16(self):         # a bug manifested starting at mod...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfigTester(self, config_class=OPTConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_contrastive_search_opt`

Occurrences: 1

Context: ... manuel: remove this in v4.62.0     @slow     def test_contrastive_search_opt(self):         article = (             "A chat be...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_generation_post_attn_layer_norm`

Occurrences: 1

Context: ... [non_padded_sentence, padded_sentence])      def test_generation_post_attn_layer_norm(self):         model_id = "facebook/opt-350m"    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_generation_pre_attn_layer_norm`

Occurrences: 1

Context: ...and mobile phones have taken",         ]      def test_generation_pre_attn_layer_norm(self):         model_id = "facebook/opt-125m"    ...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...rationTests(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = OPTModel.from_pretrained("...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_load_model`

Occurrences: 1

Context: ...   self.path_model = "facebook/opt-350m"      def test_load_model(self):         try:             _ = OPTForCausalL...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_logits`

Occurrences: 1

Context: ...       self.fail("Failed loading model")      def test_logits(self):         model = OPTForCausalLM.from_pretra...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...else {}     )     is_encoder_decoder = False      test_missing_keys = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_model_parallelism`

Occurrences: 2

Context: ...ny model as we keep hitting edge cases.")     def test_model_parallelism(self):         super().test_model_parallelism()  ...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_opt_sequence_classification_model`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_opt_sequence_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_opt_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_opt_sequence_classification_model_for_multi_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_opt.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_opt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t OPTConfig, is_torch_available from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_opt.py_docs.md)

### `timeout_decorator`

Occurrences: 1

Context: ...port copy import tempfile import unittest  import timeout_decorator  # noqa  from transformers import OPTConfig, is_t...

[View in documentation](test_modeling_opt.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_opt.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_opt.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_opt.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...t_ids,             penalty_alpha=0.6,             top_k=5,             max_length=256,             trust_...

[View in documentation](test_modeling_opt.py_docs.md)

### `torch`

Occurrences: 19

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         GPT2Token...

[View in documentation](test_modeling_opt.py_docs.md)

### `torch_device`

Occurrences: 22

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_opt.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... unittest  import timeout_decorator  # noqa  from transformers import OPTConfig, is_torch_available from transfo...

[View in documentation](test_modeling_opt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import OPTConfig, is_torch_available from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_opt.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ... top_k=5,             max_length=256,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_opt.py_docs.md)

### `type_sequence_label_size`

Occurrences: 5

Context: ...labels=3,         word_embed_proj_dim=16,         type_sequence_label_size=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_opt.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...OPT model."""  import copy import tempfile import unittest  import timeout_decorator  # noqa  from transform...

[View in documentation](test_modeling_opt.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_opt.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...nizer = GPT2Tokenizer.from_pretrained(model_name, use_fast=False, padding_side="left")          model = OPTF...

[View in documentation](test_modeling_opt.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_opt.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_opt.py_docs.md)

### `what`

Occurrences: 2

Context: ...nStatue: A hundred years.\nHuman: And you’re from what country?\nStatue: The United "                 "S...

[View in documentation](test_modeling_opt.py_docs.md)

### `word_embed_proj_dim`

Occurrences: 5

Context: ...      embed_dim=16,         num_labels=3,         word_embed_proj_dim=16,         type_sequence_label_size=2,     ):   ...

[View in documentation](test_modeling_opt.py_docs.md)

