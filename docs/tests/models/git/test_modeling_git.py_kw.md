# Keywords: test_modeling_git.py

**File**: `tests/models/git/test_modeling_git.py`
**Keywords extracted**: 162

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_git.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_git.py_docs.md)

### `GitConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import GitConfig, GitProcessor, GitVisionConfig, is_torch_availabl...

[View in documentation](test_modeling_git.py_docs.md)

### `GitModel`

Occurrences: 6

Context: ...port MODEL_FOR_CAUSAL_LM_MAPPING, GitForCausalLM, GitModel, GitVisionModel   if is_vision_available():     f...

[View in documentation](test_modeling_git.py_docs.md)

### `GitModelIntegrationTest`

Occurrences: 1

Context: ...pass   @require_torch @require_vision @slow class GitModelIntegrationTest(unittest.TestCase):     def test_forward_pass(sel...

[View in documentation](test_modeling_git.py_docs.md)

### `GitModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GitModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_git.py_docs.md)

### `GitModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class GitModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_git.py_docs.md)

### `GitProcessor`

Occurrences: 6

Context: ...hub_download  from transformers import GitConfig, GitProcessor, GitVisionConfig, is_torch_available, is_vision_a...

[View in documentation](test_modeling_git.py_docs.md)

### `GitVisionConfig`

Occurrences: 3

Context: ...from transformers import GitConfig, GitProcessor, GitVisionConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_git.py_docs.md)

### `GitVisionModel`

Occurrences: 4

Context: ..._FOR_CAUSAL_LM_MAPPING, GitForCausalLM, GitModel, GitVisionModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_git.py_docs.md)

### `GitVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GitVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_git.py_docs.md)

### `GitVisionModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class GitVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_git.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_git.py_docs.md)

### `Image`

Occurrences: 6

Context: ...l   if is_vision_available():     from PIL import Image   class GitVisionModelTester:     def __init__(  ...

[View in documentation](test_modeling_git.py_docs.md)

### `MODEL_FOR_CAUSAL_LM_MAPPING`

Occurrences: 2

Context: ...rom torch import nn      from transformers import MODEL_FOR_CAUSAL_LM_MAPPING, GitForCausalLM, GitModel, GitVisionModel   if is...

[View in documentation](test_modeling_git.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_git.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_git.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_git.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ass GitVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_git.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_git.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mport Image   class GitVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_git.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 2

Context: ..._generate_captioning(*config_and_inputs)      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_git.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 2

Context: ...onfig, decoder_past_key_values         )      def _check_hidden_states_for_generate(         self, batch_size, hidden_states, prompt_...

[View in documentation](test_modeling_git.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for GitForCausalLM model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_git.py_docs.md)

### `_test_batched_generate_captioning`

Occurrences: 2

Context: ...arent.assertTrue(result.loss.item() > 0)      def _test_batched_generate_captioning(self, config, input_ids, input_mask, pixel_values...

[View in documentation](test_modeling_git.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...op?"         input_ids = processor(text=question, add_special_tokens=False).input_ids         input_ids = [processor.t...

[View in documentation](test_modeling_git.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (GitVisionModel,) if is_torch_available() else ...

[View in documentation](test_modeling_git.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_git.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...ice=torch_device,         )         torch.testing.assert_close(outputs.logits[0, :3, :3], expected_slice, rtol=1...

[View in documentation](test_modeling_git.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_git.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...as GIT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_git.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_git.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...e         )         generated_caption = processor.batch_decode(outputs.sequences, skip_special_tokens=True)[0]  ...

[View in documentation](test_modeling_git.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=32,         patch_size=16,...

[View in documentation](test_modeling_git.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ... and PAD tokens are within the vocab         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_git.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...nput_ids         input_ids = [processor.tokenizer.cls_token_id] + input_ids         input_ids = torch.tensor(inp...

[View in documentation](test_modeling_git.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_git.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=GitVisionConfig, has_text_modality=False, hidden_...

[View in documentation](test_modeling_git.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ..._tester = GitVisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=GitVisionConfig...

[View in documentation](test_modeling_git.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_for_causal_lm(self, config, input_ids, input_mask, pixel_values...

[View in documentation](test_modeling_git.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = GitV...

[View in documentation](test_modeling_git.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ft/git-base", size={"height": 180, "width": 180}, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_git.py_docs.md)

### `decoder_past_key_values`

Occurrences: 2

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         # GIT attention shape depends on i...

[View in documentation](test_modeling_git.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...           pixel_values=pixel_values,             do_sample=False,             min_length=20,             max...

[View in documentation](test_modeling_git.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_git.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_git.py_docs.md)

### `expected_shape`

Occurrences: 9

Context: ...):             outputs = model(**inputs)          expected_shape = torch.Size((1, 201, 30522))         self.assert...

[View in documentation](test_modeling_git.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...ual(outputs.logits.shape, expected_shape)         expected_slice = torch.tensor(             [[-0.9514, -0.9512, -...

[View in documentation](test_modeling_git.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...to(torch_device)          # prepare image         file_path = hf_hub_download(repo_id="nielsr/textvqa-sample"...

[View in documentation](test_modeling_git.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_git.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...icrosoft/git-base"         model = GitVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_git.py_docs.md)

### `generated_caption`

Occurrences: 4

Context: ...e, return_dict_in_generate=True         )         generated_caption = processor.batch_decode(outputs.sequences, skip_...

[View in documentation](test_modeling_git.py_docs.md)

### `generated_captions`

Occurrences: 2

Context: ...lues, input_ids=input_ids, max_length=50)         generated_captions = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_git.py_docs.md)

### `generated_ids`

Occurrences: 7

Context: ...         model.eval()          # generate         generated_ids = model.generate(             input_ids=None,  # ...

[View in documentation](test_modeling_git.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_git.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_git.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_git.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...on_available from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_git.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=GitVisionConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_git.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...pect import unittest  from huggingface_hub import hf_hub_download  from transformers import GitConfig, GitProcessor...

[View in documentation](test_modeling_git.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_git.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_git.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_git.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...en_states_for_generate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=...

[View in documentation](test_modeling_git.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...he License.  import inspect import unittest  from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_git.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_git.py_docs.md)

### `image_length`

Occurrences: 6

Context: ... shape depends on image inputs, overwrite         image_length = int((config.vision_config.image_size / config.v...

[View in documentation](test_modeling_git.py_docs.md)

### `image_size`

Occurrences: 23

Context: ...f,         parent,         batch_size=12,         image_size=32,         patch_size=16,         num_channels=3...

[View in documentation](test_modeling_git.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_git.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...s of test_modeling_common.py, as GIT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_git.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ... self.text_seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_git.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_git.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...odeling_common.py, as GIT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_git.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import unittest  from huggingface_hub import hf_h...

[View in documentation](test_modeling_git.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_git.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...ding(self):         # CLIP family models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_git.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_git.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ... import GitConfig, GitProcessor, GitVisionConfig, is_torch_available, is_vision_available from transformers.models.aut...

[View in documentation](test_modeling_git.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...   patch_size=16,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_git.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...itProcessor, GitVisionConfig, is_torch_available, is_vision_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_git.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_git.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...ple=False,             min_length=20,             max_length=20,             num_beams=2,             num_retu...

[View in documentation](test_modeling_git.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         initiali...

[View in documentation](test_modeling_git.py_docs.md)

### `min_length`

Occurrences: 1

Context: ..._values,             do_sample=False,             min_length=20,             max_length=20,             num_be...

[View in documentation](test_modeling_git.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_git.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/git-base"         model = GitVisionM...

[View in documentation](test_modeling_git.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...ddings = False      def setUp(self):         self.model_tester = GitVisionModelTester(self)         self.config_...

[View in documentation](test_modeling_git.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_git.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_git.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...length=20,             max_length=20,             num_beams=2,             num_return_sequences=2,         ) ...

[View in documentation](test_modeling_git.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...    image_size=32,         patch_size=16,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_git.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_git.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ..._size=16,         initializer_range=0.02,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_git.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_git.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...x_length=20,             num_beams=2,             num_return_sequences=2,         )          self.parent.assertEqual(gen...

[View in documentation](test_modeling_git.py_docs.md)

### `output_length`

Occurrences: 6

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         #...

[View in documentation](test_modeling_git.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ...        pixel_values=pixel_values, max_length=20, output_scores=True, return_dict_in_generate=True         )     ...

[View in documentation](test_modeling_git.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1          # for GIT, the sequence...

[View in documentation](test_modeling_git.py_docs.md)

### `patch_size`

Occurrences: 19

Context: ...    batch_size=12,         image_size=32,         patch_size=16,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_git.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...tForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_git.py_docs.md)

### `pixel_values`

Occurrences: 37

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_git.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_git.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ize, num_patches + 1, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_git.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_git.py_docs.md)

### `prompt_length`

Occurrences: 6

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_git.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_git.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...prepare image         file_path = hf_hub_download(repo_id="nielsr/textvqa-sample", filename="bus.png", repo...

[View in documentation](test_modeling_git.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...o_id="nielsr/textvqa-sample", filename="bus.png", repo_type="dataset")         image = Image.open(file_path)....

[View in documentation](test_modeling_git.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...get_values from transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...gene...

[View in documentation](test_modeling_git.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_git.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...=pixel_values, max_length=20, output_scores=True, return_dict_in_generate=True         )         generated_caption = proces...

[View in documentation](test_modeling_git.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_git.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...uts = processor(images=image, text="hello world", return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_git.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="GIT does not use in...

[View in documentation](test_modeling_git.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_git.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = GitVisionModel...

[View in documentation](test_modeling_git.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...ption = processor.batch_decode(outputs.sequences, skip_special_tokens=True)[0]          expected_shape = torch.Size((1,...

[View in documentation](test_modeling_git.py_docs.md)

### `start_token_id`

Occurrences: 3

Context: ...ith the same batch size as `pixel_values`         start_token_id = model.config.bos_token_id         input_ids = t...

[View in documentation](test_modeling_git.py_docs.md)

### `test_batched_generate_captioning`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_batched_generate_captioning(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_git.py_docs.md)

### `test_batched_generation`

Occurrences: 1

Context: ...ont of the bus say at the top? special")      def test_batched_generation(self):         processor = GitProcessor.from_pret...

[View in documentation](test_modeling_git.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...IT has pixel values as additional input")     def test_beam_search_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="G...

[View in documentation](test_modeling_git.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_git.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_git.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_git.py_docs.md)

### `test_forward_pass`

Occurrences: 1

Context: ...tModelIntegrationTest(unittest.TestCase):     def test_forward_pass(self):         processor = GitProcessor.from_pret...

[View in documentation](test_modeling_git.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_git.py_docs.md)

### `test_forward_with_logits_to_keep`

Occurrences: 1

Context: ...al due to pixel values additional input")     def test_forward_with_logits_to_keep(self):         pass   @require_torch @require_vis...

[View in documentation](test_modeling_git.py_docs.md)

### `test_greedy_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...IT has pixel values as additional input")     def test_greedy_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="G...

[View in documentation](test_modeling_git.py_docs.md)

### `test_inference_image_captioning`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_image_captioning(self):         processor = GitProcessor.from_pret...

[View in documentation](test_modeling_git.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...lanket next to remotes."] * 2)      @slow     def test_inference_interpolate_pos_encoding(self):         # CLIP family models have an `inte...

[View in documentation](test_modeling_git.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="GIT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_git.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_git.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/git-base" ...

[View in documentation](test_modeling_git.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_git.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_git.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_git.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_git.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_git.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_git.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_git.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_git.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...re_vision, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_git.py_docs.md)

### `test_visual_question_answering`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_visual_question_answering(self):         processor = GitProcessor.from_pret...

[View in documentation](test_modeling_git.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_git.py_docs.md)

### `tests_samples`

Occurrences: 4

Context: ...ce)          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = processo...

[View in documentation](test_modeling_git.py_docs.md)

### `text_seq_length`

Occurrences: 9

Context: ...    patch_size=16,         batch_size=13,         text_seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_git.py_docs.md)

### `torch`

Occurrences: 20

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_git.py_docs.md)

### `torch_device`

Occurrences: 21

Context: ...utils import require_torch, require_vision, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_git.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...from huggingface_hub import hf_hub_download  from transformers import GitConfig, GitProcessor, GitVisionConfig, ...

[View in documentation](test_modeling_git.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_git.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_git.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_git.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...tations under the License.  import inspect import unittest  from huggingface_hub import hf_hub_download  fro...

[View in documentation](test_modeling_git.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...den_states, prompt_length, output_length, config, use_cache=False     ):         # GIT attention shape depend...

[View in documentation](test_modeling_git.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...t_seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_git.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_git.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...        """         return GitConfig(             vision_config={                 "num_channels": self.num_channe...

[View in documentation](test_modeling_git.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_git.py_docs.md)

