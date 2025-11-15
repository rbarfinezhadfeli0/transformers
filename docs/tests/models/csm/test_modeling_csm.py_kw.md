# Keywords: test_modeling_csm.py

**File**: `tests/models/csm/test_modeling_csm.py`
**Keywords extracted**: 147

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...ort parameterized  from transformers import (     AutoProcessor,     CsmConfig,     CsmForConditionalGeneration, ...

[View in documentation](test_modeling_csm.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_csm.py_docs.md)

### `ConversationalSpeechModel`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch ConversationalSpeechModel model."""  import copy import unittest  import py...

[View in documentation](test_modeling_csm.py_docs.md)

### `CsmConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     CsmConfig,     CsmForConditionalGeneration,     is_torch_av...

[View in documentation](test_modeling_csm.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 6

Context: ...rs import (     AutoProcessor,     CsmConfig,     CsmForConditionalGeneration,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_csm.py_docs.md)

### `CsmForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...ion_ids_shared_prefix   @require_read_token class CsmForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_csm.py_docs.md)

### `CsmForConditionalGenerationTest`

Occurrences: 1

Context: ..._mask}         return config, inputs_dict   class CsmForConditionalGenerationTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_csm.py_docs.md)

### `CsmModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class CsmModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_csm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 4

Context: ...s_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_csm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     ids_tensor, )   if is_datasets_available(): ...

[View in documentation](test_modeling_csm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ConversationalSpeechModel model."""  import copy ...

[View in documentation](test_modeling_csm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (CsmForConditionalGener...

[View in documentation](test_modeling_csm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...     import torch   class CsmModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_csm.py_docs.md)

### `_check_similar_generate_outputs`

Occurrences: 2

Context: ...          return logits_processor_kwargs      def _check_similar_generate_outputs(self, output_1, output_2, atol=1e-5, rtol=1e-5): ...

[View in documentation](test_modeling_csm.py_docs.md)

### `_get_custom_4d_mask_test_data`

Occurrences: 2

Context: ...st_tied_weights_keys(self):         pass      def _get_custom_4d_mask_test_data(self):         """         Overrides [ModelTester...

[View in documentation](test_modeling_csm.py_docs.md)

### `_get_logits_processor_kwargs`

Occurrences: 2

Context: ...           )          return inputs_dict      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         """ ...

[View in documentation](test_modeling_csm.py_docs.md)

### `_load_conversation`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def _load_conversation(self):         ds = load_dataset("hf-internal-tes...

[View in documentation](test_modeling_csm.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_csm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (CsmForConditionalGeneration,) if is_torch_avai...

[View in documentation](test_modeling_csm.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...elves."}]},         ]          inputs = processor.apply_chat_template(conversation, tokenize=True, return_dict=True).to...

[View in documentation](test_modeling_csm.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...     ]])         # fmt: on          torch.testing.assert_close(output_tokens.cpu(), EXPECTED_OUTPUT_TOKENS)     ...

[View in documentation](test_modeling_csm.py_docs.md)

### `assistant_type`

Occurrences: 1

Context: ...est_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      @pytest.mark.generate     @un...

[View in documentation](test_modeling_csm.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...um_codebooks], config.vocab_size - 1) + 1         attention_mask = input_ids[..., -1].ne(1).to(torch_device)      ...

[View in documentation](test_modeling_csm.py_docs.md)

### `audio_channels`

Occurrences: 1

Context: ...={             "model_type": "mimi",             "audio_channels": 1,             "chunk_in_sec": None,           ...

[View in documentation](test_modeling_csm.py_docs.md)

### `audio_eos`

Occurrences: 1

Context: ...What are you working on?<|end_of_text|><|AUDIO|><|audio_eos|><|begin_of_text|>[1]I'm figuring out my budget.<...

[View in documentation](test_modeling_csm.py_docs.md)

### `backbone_hidden_size`

Occurrences: 1

Context: ...g={             "num_codebooks": 10,             "backbone_hidden_size": 64,             "vocab_size": 6,             "h...

[View in documentation](test_modeling_csm.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...     if not has_matching_outputs:             for batch_idx in range(output_1.sequences.shape[0]):           ...

[View in documentation](test_modeling_csm.py_docs.md)

### `batch_matches`

Occurrences: 3

Context: ...nge(output_1.sequences.shape[0]):                 batch_matches = output_matches[batch_idx]                 if ba...

[View in documentation](test_modeling_csm.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...       parent,         ignore_index=-100,         batch_size=3,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_csm.py_docs.md)

### `begin_of_text`

Occurrences: 2

Context: ...rained(self.model_checkpoint)         prompt = "<|begin_of_text|>[0]What are you working on?<|end_of_text|><|AUDI...

[View in documentation](test_modeling_csm.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...      "max_position_embeddings": 10,             "bos_token_id": 1,             "pad_token_id": 2,             "...

[View in documentation](test_modeling_csm.py_docs.md)

### `chunk_in_sec`

Occurrences: 1

Context: ...i",             "audio_channels": 1,             "chunk_in_sec": None,             "hidden_size": 32,           ...

[View in documentation](test_modeling_csm.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ... 2,             "sliding_window": 4,             "codebook_dim": 64,             "use_cache": False,         }, ...

[View in documentation](test_modeling_csm.py_docs.md)

### `codebook_eos_token_id`

Occurrences: 1

Context: ...         "codebook_pad_token_id": 2,             "codebook_eos_token_id": 3,         },     ):         self.parent = pare...

[View in documentation](test_modeling_csm.py_docs.md)

### `codebook_pad_token_id`

Occurrences: 1

Context: ...": 2,             "eos_token_id": 3,             "codebook_pad_token_id": 2,             "codebook_eos_token_id": 3,     ...

[View in documentation](test_modeling_csm.py_docs.md)

### `codebook_size`

Occurrences: 1

Context: ...        "upsampling_ratios": [8, 4],             "codebook_size": 64,             "vector_quantization_hidden_dim...

[View in documentation](test_modeling_csm.py_docs.md)

### `codec_config`

Occurrences: 5

Context: ..."max_position_embeddings": 10,         },         codec_config={             "model_type": "mimi",             "...

[View in documentation](test_modeling_csm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=CsmConfig)      def test_config(self):         se...

[View in documentation](test_modeling_csm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = CsmModelTester(self)         self.config_tester = ConfigTester(self, config_class=CsmConfig)     ...

[View in documentation](test_modeling_csm.py_docs.md)

### `conversation_id`

Occurrences: 1

Context: ...plit="train")         ds = ds.filter(lambda x: x["conversation_id"] == 0)         ds = ds.sort("turn_id")         r...

[View in documentation](test_modeling_csm.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_csm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ..._tensor, )   if is_datasets_available():     from datasets import load_dataset  if is_torch_available():    ...

[View in documentation](test_modeling_csm.py_docs.md)

### `decoder_input_length`

Occurrences: 2

Context: ...clude data regarding decoder input tokens         decoder_input_length = output_1.sequences.shape[1] - len(output_1.scor...

[View in documentation](test_modeling_csm.py_docs.md)

### `depth_decoder_config`

Occurrences: 5

Context: ...  seq_length=7,         is_training=True,         depth_decoder_config={             "num_codebooks": 10,             "b...

[View in documentation](test_modeling_csm.py_docs.md)

### `depth_decoder_do_sample`

Occurrences: 4

Context: ...okens = model.generate(**inputs, do_sample=False, depth_decoder_do_sample=False)          # fmt: off         EXPECTED_OUTPU...

[View in documentation](test_modeling_csm.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...Generation.from_pretrained(self.model_checkpoint, device_map=torch_device)         output_tokens = model.gener...

[View in documentation](test_modeling_csm.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ..._dict      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         """         Override...

[View in documentation](test_modeling_csm.py_docs.md)

### `end_of_text`

Occurrences: 2

Context: ... = "<|begin_of_text|>[0]What are you working on?<|end_of_text|><|AUDIO|><|audio_eos|><|begin_of_text|>[1]I'm fi...

[View in documentation](test_modeling_csm.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...": 1,             "pad_token_id": 2,             "eos_token_id": 3,             "codebook_pad_token_id": 2,     ...

[View in documentation](test_modeling_csm.py_docs.md)

### `first_mismatch_idx`

Occurrences: 4

Context: ...l():                     continue                 first_mismatch_idx = batch_matches.int().argmin()  # gets the index ...

[View in documentation](test_modeling_csm.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...el.         """         processor = AutoProcessor.from_pretrained(self.model_checkpoint)         prompt = "<|begin_...

[View in documentation](test_modeling_csm.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def _load_conversation(self):         ...

[View in documentation](test_modeling_csm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...lf.pad_token_id = config["pad_token_id"]      def get_config(self):         return CsmConfig(             dept...

[View in documentation](test_modeling_csm.py_docs.md)

### `has_matching_outputs`

Occurrences: 3

Context: ...ces[..., 0] == output_2.sequences[..., 0]         has_matching_outputs = output_matches.all()         has_matching_score...

[View in documentation](test_modeling_csm.py_docs.md)

### `has_matching_scores`

Occurrences: 4

Context: ...s_matching_outputs = output_matches.all()         has_matching_scores = None         if not has_matching_outputs:      ...

[View in documentation](test_modeling_csm.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...           "num_key_value_heads": 2,             "hidden_act": "silu",             "max_position_embeddings": ...

[View in documentation](test_modeling_csm.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...e": 64,             "vocab_size": 6,             "hidden_size": 64,             "intermediate_size": 128,      ...

[View in documentation](test_modeling_csm.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     ids_tensor, )   if is_datasets_available():     from dataset...

[View in documentation](test_modeling_csm.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...f __init__(         self,         parent,         ignore_index=-100,         batch_size=3,         seq_length=7,...

[View in documentation](test_modeling_csm.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_datasets_available  from ...generation....

[View in documentation](test_modeling_csm.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...self):         config = self.get_config()         input_ids = ids_tensor([self.batch_size, self.seq_length, c...

[View in documentation](test_modeling_csm.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...mon prefix with the unique ending tokens:         input_ids_shared_prefix = torch.cat([input_ids[0][:-1], input_ids[:, -1]]...

[View in documentation](test_modeling_csm.py_docs.md)

### `inputs_dict`

Occurrences: 7

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_csm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...": 6,             "hidden_size": 64,             "intermediate_size": 128,             "num_hidden_layers": 2,       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_datasets_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_csm.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...  CsmConfig,     CsmForConditionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_csm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      batch_size=3,         seq_length=7,         is_training=True,         depth_decoder_config={             ...

[View in documentation](test_modeling_csm.py_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...is_datasets_available():     from datasets import load_dataset  if is_torch_available():     import torch   clas...

[View in documentation](test_modeling_csm.py_docs.md)

### `logits_processor_kwargs`

Occurrences: 3

Context: ..._p, and temperature sampling.         """         logits_processor_kwargs = {}         if do_sample:             logits_pro...

[View in documentation](test_modeling_csm.py_docs.md)

### `mask_dtype`

Occurrences: 3

Context: ... )         # inverting the attention mask         mask_dtype = torch.float32         min_dtype = torch.finfo(m...

[View in documentation](test_modeling_csm.py_docs.md)

### `mask_shared_prefix`

Occurrences: 4

Context: ...ast 3 tokens do not attend to each other.         mask_shared_prefix = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_csm.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...2,             "hidden_act": "silu",             "max_position_embeddings": 10,         },         codec_config={          ...

[View in documentation](test_modeling_csm.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ...n mask         mask_dtype = torch.float32         min_dtype = torch.finfo(mask_dtype).min         mask_shared...

[View in documentation](test_modeling_csm.py_docs.md)

### `model_checkpoint`

Occurrences: 9

Context: ...b, update with correct sesame's repo         self.model_checkpoint = "sesame/csm-1b"      def tearDown(self):       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `model_class`

Occurrences: 1

Context: ...()      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         """         Overri...

[View in documentation](test_modeling_csm.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...untied = False      def setUp(self):         self.model_tester = CsmModelTester(self)         self.config_tester...

[View in documentation](test_modeling_csm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...0,         },         codec_config={             "model_type": "mimi",             "audio_channels": 1,       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...enerate_from_inputs_embeds_1_beam_search(self, _, num_beams):         pass      @pytest.mark.generate     @un...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_codebooks`

Occurrences: 5

Context: ...True,         depth_decoder_config={             "num_codebooks": 10,             "backbone_hidden_size": 64,    ...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_filters`

Occurrences: 1

Context: ...None,             "hidden_size": 32,             "num_filters": 8,             "num_residual_layers": 1,       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...           "intermediate_size": 128,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "hidden_act": "silu",           ...

[View in documentation](test_modeling_csm.py_docs.md)

### `num_residual_layers`

Occurrences: 1

Context: ...": 32,             "num_filters": 8,             "num_residual_layers": 1,             "upsampling_ratios": [8, 4],    ...

[View in documentation](test_modeling_csm.py_docs.md)

### `output_matches`

Occurrences: 3

Context: ...sequences.shape[1] - len(output_1.scores)         output_matches = output_1.sequences[..., 0] == output_2.sequence...

[View in documentation](test_modeling_csm.py_docs.md)

### `output_tokens`

Occurrences: 9

Context: ...odel_checkpoint, device_map=torch_device)         output_tokens = model.generate(**inputs, do_sample=False, depth...

[View in documentation](test_modeling_csm.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...: 10,             "bos_token_id": 1,             "pad_token_id": 2,             "eos_token_id": 3,             "...

[View in documentation](test_modeling_csm.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...  import copy import unittest  import pytest from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_csm.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...elf.model_tester.config["num_codebooks"])         position_ids = torch.tensor([[0, 1, 2, 3]] * 3, device=torch_d...

[View in documentation](test_modeling_csm.py_docs.md)

### `position_ids_shared_prefix`

Occurrences: 2

Context: ...r. note the repeating figures in the end.         position_ids_shared_prefix = torch.tensor([[0, 1, 2, 3, 3, 3]], device=torch...

[View in documentation](test_modeling_csm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...ig,             **self.config,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_csm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...return config, input_ids, attention_mask      def prepare_config_and_inputs_for_common(self):         config, input_ids, attention_mask ...

[View in documentation](test_modeling_csm.py_docs.md)

### `pytest`

Occurrences: 13

Context: ...el model."""  import copy import unittest  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_csm.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_csm.py_docs.md)

### `require_torch_accelerator`

Occurrences: 5

Context: ...import (     cleanup,     require_read_token,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_csm.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ....apply_chat_template(conversation, tokenize=True, return_dict=True).to(torch_device)          model = CsmForCon...

[View in documentation](test_modeling_csm.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         """         Overrides [ModelTeste...

[View in documentation](test_modeling_csm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     inputs = processor(text=prompt, audio=audio, return_tensors="pt").to(torch_device)          model = CsmForCon...

[View in documentation](test_modeling_csm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def _prepare_for_class(self, inputs_dict, ...

[View in documentation](test_modeling_csm.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... ignore_index=-100,         batch_size=3,         seq_length=7,         is_training=True,         depth_decode...

[View in documentation](test_modeling_csm.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...   test_resize_embeddings_untied = False      def setUp(self):         self.model_tester = CsmModelTester...

[View in documentation](test_modeling_csm.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "sliding_window": 4,             "codebook_dim": 64,             ...

[View in documentation](test_modeling_csm.py_docs.md)

### `speaker_id`

Occurrences: 7

Context: ... = []          # context         for text, audio, speaker_id in zip(ds[:4]["text"], ds[:4]["audio"], ds[:4]["s...

[View in documentation](test_modeling_csm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ... self.model_checkpoint = "sesame/csm-1b"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_1b_model_integration_generate`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_1b_model_integration_generate(self):         """         Tests the generated to...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_1b_model_integration_generate_batched`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_1b_model_integration_generate_batched(self):         """         Test the generated tok...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_1b_model_integration_generate_multiple_audio`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_1b_model_integration_generate_multiple_audio(self):         """         Test the generated tok...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_1b_model_integration_generate_no_audio`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_1b_model_integration_generate_no_audio(self):         """         Tests the generated to...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...CSM does not support assisted decoding.")     def test_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      @pytest....

[View in documentation](test_modeling_csm.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...CSM does not support assisted decoding.")     def test_assisted_decoding_sample(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_beam_sample_generate`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_beam_sample_generate(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_beam_sample_generate_dict_output`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_beam_sample_generate_dict_output(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_beam_search_generate`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_beam_search_generate(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_beam_search_generate_dict_output`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_beam_search_generate_dict_output(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_beam_search_generate_dict_outputs_use_cache(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfigTester(self, config_class=CsmConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_generate_from_inputs_embeds_1_beam_search`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_generate_from_inputs_embeds_1_beam_search(self, _, num_beams):         pass      @pytest.ma...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...g approach (text and audio embeddings).")     def test_model_get_set_embeddings(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_model_parallel_beam_search`

Occurrences: 1

Context: ...ason="CSM does not support beam search.")     def test_model_parallel_beam_search(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     ids_tensor, ) ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...oes not support prompt lookup decoding.")     def test_prompt_lookup_decoding_matches_greedy_search(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_prompt_lookup_decoding_stops_at_eos`

Occurrences: 1

Context: ...oes not support prompt lookup decoding.")     def test_prompt_lookup_decoding_stops_at_eos(self):         pass      @pytest.mark.skip(reason...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...Generation,) if is_torch_available() else ()      test_resize_embeddings = False     test_resize_embeddings_untied = False...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_resize_embeddings_untied = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 1

Context: ...ecial embeddings that can never be tied")     def test_tied_weights_keys(self):         pass      def _get_custom_4d_mask_...

[View in documentation](test_modeling_csm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ... import is_datasets_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_csm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tion,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_csm.py_docs.md)

### `text_vocab_size`

Occurrences: 1

Context: ...s": 10,             "vocab_size": 6,             "text_vocab_size": 99,             "hidden_size": 64,             ...

[View in documentation](test_modeling_csm.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...ixin._get_logits_processor_kwargs] to restrict to top_k, top_p, and temperature sampling.         """    ...

[View in documentation](test_modeling_csm.py_docs.md)

### `top_p`

Occurrences: 2

Context: ...et_logits_processor_kwargs] to restrict to top_k, top_p, and temperature sampling.         """         lo...

[View in documentation](test_modeling_csm.py_docs.md)

### `torch`

Occurrences: 22

Context: ...load_dataset  if is_torch_available():     import torch   class CsmModelTester:     def __init__(        ...

[View in documentation](test_modeling_csm.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...ken,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_modeling_csm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...est from parameterized import parameterized  from transformers import (     AutoProcessor,     CsmConfig,     Cs...

[View in documentation](test_modeling_csm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...itionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_csm.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is_datasets_available  from ...generation....

[View in documentation](test_modeling_csm.py_docs.md)

### `turn_id`

Occurrences: 1

Context: ... x["conversation_id"] == 0)         ds = ds.sort("turn_id")         return ds[0]      @slow     @require_to...

[View in documentation](test_modeling_csm.py_docs.md)

### `unittest`

Occurrences: 15

Context: ...sationalSpeechModel model."""  import copy import unittest  import pytest from parameterized import paramete...

[View in documentation](test_modeling_csm.py_docs.md)

### `upsample_groups`

Occurrences: 1

Context: ..._quantization_hidden_dimension": 64,             "upsample_groups": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_csm.py_docs.md)

### `upsampling_ratios`

Occurrences: 1

Context: ...           "num_residual_layers": 1,             "upsampling_ratios": [8, 4],             "codebook_size": 64,       ...

[View in documentation](test_modeling_csm.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...: 4,             "codebook_dim": 64,             "use_cache": False,         },         config={             ...

[View in documentation](test_modeling_csm.py_docs.md)

### `vector_quantization_hidden_dimension`

Occurrences: 1

Context: ...4],             "codebook_size": 64,             "vector_quantization_hidden_dimension": 64,             "upsample_groups": 32,         ...

[View in documentation](test_modeling_csm.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...         "backbone_hidden_size": 64,             "vocab_size": 6,             "hidden_size": 64,             "...

[View in documentation](test_modeling_csm.py_docs.md)

