# Keywords: test_modeling_granite_speech.py

**File**: `tests/models/granite_speech/test_modeling_granite_speech.py`
**Keywords extracted**: 147

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...st  import pytest  from transformers import (     AutoProcessor,     GraniteSpeechConfig,     GraniteSpeechForCon...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...vailable, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `GraniteSpeechConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     GraniteSpeechConfig,     GraniteSpeechForConditionalGeneration, ) fro...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `GraniteSpeechForConditionalGeneration`

Occurrences: 7

Context: ...(     AutoProcessor,     GraniteSpeechConfig,     GraniteSpeechForConditionalGeneration, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `GraniteSpeechForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...matches_sdpa_generate(self):         pass   class GraniteSpeechForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `GraniteSpeechForConditionalGenerationModelTest`

Occurrences: 1

Context: ...snan(logits).any().item())   @require_torch class GraniteSpeechForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `GraniteSpeechForConditionalGenerationModelTester`

Occurrences: 2

Context: ...():     from datasets import load_dataset   class GraniteSpeechForConditionalGenerationModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `GraniteSpeechForC...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion" in class_name:                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...peechForConditionalGenerationModelTester:     def __init__(         self,         parent,         seq_length...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `_get_prompt`

Occurrences: 2

Context: ...ained(self.model_path)         self.prompt = self._get_prompt(self.processor.tokenizer)      def tearDown(self)...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...enize=False, add_generation_prompt=True)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `a_feats`

Occurrences: 2

Context: ...put_features_mask"], dim=-1)         for e_feats, a_feats in zip(num_computed_features, num_actual_features...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...kenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)      def _load_datasamples(self, num_sample...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...niteSpeechForConditionalGeneration`.     """      all_model_classes = (GraniteSpeechForConditionalGeneration,) if is_...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...            },         ]         return tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `audio_processor`

Occurrences: 2

Context: ...)          num_computed_features = self.processor.audio_processor._get_num_audio_features(             [speech_arr....

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `audio_token_index`

Occurrences: 7

Context: ...          "vocab_size": 30522,         },         audio_token_index=0,         tie_word_embeddings=True,         init...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...assertEqual(             self.processor.tokenizer.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...en_size = text_config["hidden_size"]         self.batch_size = 3         self.pad_token_id = text_config["pad_...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=GraniteSpeechConfig,             has_text_modalit...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...nditionalGenerationModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `context_size`

Occurrences: 1

Context: ...del_type": "granite_speech_encoder",             "context_size": 200,             "conv_expansion_factor": 2,   ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `conv_expansion_factor`

Occurrences: 1

Context: ...r",             "context_size": 200,             "conv_expansion_factor": 2,             "conv_kernel_size": 15,         ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `conv_kernel_size`

Occurrences: 1

Context: ...         "conv_expansion_factor": 2,             "conv_kernel_size": 15,             "dim_head": 32,             "dr...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `create_and_check_granite_speech_model_fp16_autocast_forward`

Occurrences: 1

Context: ...tFalse(torch.isnan(logits).any().item())      def create_and_check_granite_speech_model_fp16_autocast_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `create_and_check_granite_speech_model_fp16_forward`

Occurrences: 1

Context: ...    }         return config, inputs_dict      def create_and_check_granite_speech_model_fp16_forward(self, config, input_ids, input_features, attentio...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `cross_attention_frequency`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "cross_attention_frequency": 1,             "encoder_hidden_size": 32,      ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...mport torch  if is_datasets_available():     from datasets import load_dataset   class GraniteSpeechForCondi...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...         model.eval()         with torch.autocast(device_type="cuda", dtype=torch.float16):             logits ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `dim_head`

Occurrences: 1

Context: ...             "conv_kernel_size": 15,             "dim_head": 32,             "dropout": 0.1,             "fe...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `downsample_rate`

Occurrences: 3

Context: ...ange=0.02,         has_lora_adapter=True,         downsample_rate=5,         window_size=15,         is_training=Tr...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `e_feats`

Occurrences: 2

Context: ...nputs["input_features_mask"], dim=-1)         for e_feats, a_feats in zip(num_computed_features, num_actual...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `encoder_config`

Occurrences: 5

Context: ...lf,         parent,         seq_length=7,         encoder_config={             "model_type": "granite_speech_encod...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `encoder_hidden_size`

Occurrences: 1

Context: ...     "cross_attention_frequency": 1,             "encoder_hidden_size": 32,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `feature_dim`

Occurrences: 2

Context: ...ures         self.sequence_dim = 844         self.feature_dim = 160         self.num_attention_heads = text_con...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `feedforward_mult`

Occurrences: 1

Context: ...ad": 32,             "dropout": 0.1,             "feedforward_mult": 4,             "hidden_dim": 32,             "i...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def _get_prompt(self, tokenizer):     ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...gth = seq_length + self.num_audio_tokens      def get_config(self):         return GraniteSpeechConfig(       ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inputs["input_features"]              wte = model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `granite_speech_encoder`

Occurrences: 1

Context: ...      encoder_config={             "model_type": "granite_speech_encoder",             "context_size": 200,             "c...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...+text model (not vision+text)         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `has_lora_adapter`

Occurrences: 5

Context: ...ngs=True,         initializer_range=0.02,         has_lora_adapter=True,         downsample_rate=5,         window_s...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...    config_class=GraniteSpeechConfig,             has_text_modality=False,         )      def test_inputs_embeds(self...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...,             "feedforward_mult": 4,             "hidden_dim": 32,             "input_dim": 160,             "...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch  i...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `input_dim`

Occurrences: 1

Context: ...t": 4,             "hidden_dim": 32,             "input_dim": 160,             "num_heads": 4,             "n...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         input_features = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `input_features_mask`

Occurrences: 2

Context: ...]         num_actual_features = torch.sum(inputs["input_features_mask"]).item()         assert num_actual_features == n...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...onfig, input_features = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...trained(self.model_path).to(torch_device)         input_speech = self._load_datasamples(1)          # Verify fea...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `inputs_dict`

Occurrences: 5

Context: ...audio_tokens] = config.audio_token_index          inputs_dict = {             "input_features": input_features,...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...def test_inputs_embeds(self):         # overwrite inputs_embeds tests because we need to delete "input features" ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...ch_device, ) from transformers.utils import (     is_datasets_available,     is_peft_available,     is_torch_available, )...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ...ers.utils import (     is_datasets_available,     is_peft_available,     is_torch_available, )  from ...generation.te...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...is_datasets_available,     is_peft_available,     is_torch_available, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...            "model_type": "granite",             "is_training": True,             "seq_length": 7,             ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...ice)                  text_attn = "sdpa" if model.language_model._supports_sdpa else "eager"                  # `N...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...           "intermediate_size": 256,             "layer_norm_eps": 1e-12,             "max_position_embeddings": 2...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...is_datasets_available():     from datasets import load_dataset   class GraniteSpeechForConditionalGenerationMode...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...eration         output = model.generate(**inputs, max_new_tokens=32)         EXPECTED_DECODED_TEXT = "systemKnowle...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `model_eager`

Occurrences: 6

Context: ...ttn_implementation == text_attn)                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `model_path`

Occurrences: 4

Context: ...test.TestCase):     def setUp(self):         self.model_path = "ibm-granite/granite-speech-3.3-2b"         sel...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...mposite = True      def setUp(self):         self.model_tester = GraniteSpeechForConditionalGenerationModelTeste...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...q_length=7,         encoder_config={             "model_type": "granite_speech_encoder",             "context_...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...embeds"] = wte(input_ids)              with torch.no_grad():                 model(**inputs)      def test_...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_actual_features`

Occurrences: 4

Context: ...speech_arr in input_speech],         )[0]         num_actual_features = torch.sum(inputs["input_features_mask"]).item()...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_audio_tokens`

Occurrences: 3

Context: ..._token_id"]         self.seq_len = 7         self.num_audio_tokens = 2         self.seq_length = seq_length + self.n...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_computed_features`

Occurrences: 4

Context: ...h, return_tensors="pt").to(torch_device)          num_computed_features = self.processor.audio_processor._get_num_audio_f...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_features`

Occurrences: 1

Context: ... which is why we inspect the mask instead of the `num_features` tensor.         inputs = self.processor(self.pro...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...": 32,             "input_dim": 160,             "num_heads": 4,             "num_layers": 2,             "ou...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...m": 160,             "num_heads": 4,             "num_layers": 2,             "output_dim": 42,         },    ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...ion_prompt=True)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...ds": 4,             "num_layers": 2,             "output_dim": 42,         },         text_config={           ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         projector_config={       ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...adapter=self.has_lora_adapter,         )      def prepare_config_and_inputs(self):         input_features = floats_tensor(   ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...()         return config, input_features      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `projector_config`

Occurrences: 5

Context: ...            "pad_token_id": 1,         },         projector_config={             "attention_probs_dropout_prob": 0.1...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...odel."""  import tempfile import unittest  import pytest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...       input_features=input_features,             return_dict=True,         )["logits"]         self.parent.ass...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nputs = self.processor(self.prompt, input_speech, return_tensors="pt").to(torch_device)          num_computed_feat...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...ken_id = text_config["pad_token_id"]         self.seq_len = 7         self.num_audio_tokens = 2         sel...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...f __init__(         self,         parent,         seq_length=7,         encoder_config={             "model_ty...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `sequence_dim`

Occurrences: 2

Context: ...g          # Dims for audio features         self.sequence_dim = 844         self.feature_dim = 160         self...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...able() else ()      _is_composite = True      def setUp(self):         self.model_tester = GraniteSpeechF...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...       self.processor.tokenizer.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `speech_arr`

Occurrences: 4

Context: ...o_processor._get_num_audio_features(             [speech_arr.shape[-1] for speech_arr in input_speech],       ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...lf._get_prompt(self.processor.tokenizer)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...uite for the IBM Granite Speech model."""  import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ... doesn't support SDPA for all backbones")     def test_eager_matches_sdpa_generate(self):         pass   class GraniteSpeechForCondi...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...      has_text_modality=False,         )      def test_inputs_embeds(self):         # overwrite inputs_embeds tests be...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ..._grad():                 model(**inputs)      def test_sdpa_can_dispatch_composite_models(self):         # overwrite because Granite Speech...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...), reason="Outputs diverge without lora")     def test_small_model_integration_test_batch(self):         model = GraniteSpeechForConditiona...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_small_model_integration_test_single`

Occurrences: 1

Context: ...), reason="Outputs diverge without lora")     def test_small_model_integration_test_single(self):         model = GraniteSpeechForConditiona...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...le,     is_torch_available, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eechForConditionalGeneration, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  text_attn = "sdpa" if model.language_model._supports_sdpa e...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...             "output_dim": 42,         },         text_config={             "model_type": "granite",           ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...,         },         audio_token_index=0,         tie_word_embeddings=True,         initializer_range=0.02,         has...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `torch`

Occurrences: 12

Context: ...s_tensor, )   if is_torch_available():     import torch  if is_datasets_available():     from datasets im...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, ) from transformers.utils import (     is_datase...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort tempfile import unittest  import pytest  from transformers import (     AutoProcessor,     GraniteSpeechConf...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...    GraniteSpeechForConditionalGeneration, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import (     is_datasets_available,     is_peft_a...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 580,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... Granite Speech model."""  import tempfile import unittest  import pytest  from transformers import (     Au...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `use_qformer_text_input`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "use_qformer_text_input": False,             "vocab_size": 30522,        ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...: True,             "seq_length": 7,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_granite_speech.py_docs.md)

### `window_size`

Occurrences: 3

Context: ..._adapter=True,         downsample_rate=5,         window_size=15,         is_training=True,     ):         self...

[View in documentation](test_modeling_granite_speech.py_docs.md)

