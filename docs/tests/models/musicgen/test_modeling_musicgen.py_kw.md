# Keywords: test_modeling_musicgen.py

**File**: `tests/models/musicgen/test_modeling_musicgen.py`
**Keywords extracted**: 247

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `EncodecConfig`

Occurrences: 2

Context: ...ytest import mark  from transformers import (     EncodecConfig,     MusicgenConfig,     MusicgenDecoderConfig,  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 5

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `ModelTesterMixin`

Occurrences: 5

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, sdpa_kernel from ...t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicGen`

Occurrences: 9

Context: ...0], torch.nn.Linear))      @unittest.skip(reason="MusicGen does not use inputs_embeds")     def test_inputs_...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenConfig`

Occurrences: 2

Context: ...from transformers import (     EncodecConfig,     MusicgenConfig,     MusicgenDecoderConfig,     MusicgenProcessor...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenDecoderConfig`

Occurrences: 4

Context: ...port (     EncodecConfig,     MusicgenConfig,     MusicgenDecoderConfig,     MusicgenProcessor,     PreTrainedConfig,    ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenDecoderTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MusicgenDecoderTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenDecoderTester`

Occurrences: 2

Context: ...tion_mask": encoder_attention_mask,     }   class MusicgenDecoderTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenForConditionalGeneration`

Occurrences: 6

Context: ...ers import (         MusicgenForCausalLM,         MusicgenForConditionalGeneration,         MusicgenModel,         set_seed,     )  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenIntegrationTests`

Occurrences: 1

Context: ...)     return dict_to_place   @require_torch class MusicgenIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenModel`

Occurrences: 2

Context: ...        MusicgenForConditionalGeneration,         MusicgenModel,         set_seed,     )   def _config_zero_init(...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenProcessor`

Occurrences: 3

Context: ...   MusicgenConfig,     MusicgenDecoderConfig,     MusicgenProcessor,     PreTrainedConfig,     T5Config, ) from trans...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenStereoIntegrationTests`

Occurrences: 1

Context: ...UES, rtol=2e-4, atol=2e-4)   @require_torch class MusicgenStereoIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MusicgenTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `MusicgenTester`

Occurrences: 2

Context: ...ion_mask,         "labels": labels,     }   class MusicgenTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `PaliGemma`

Occurrences: 1

Context: ...              self.skipTest(                     "PaliGemma-like models currently (transformers==4.41.0) requ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...r, sdpa_kernel from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...MusicgenDecoderConfig,     MusicgenProcessor,     PreTrainedConfig,     T5Config, ) from transformers.testing_utils ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Musicgen model."""  import copy import inspect im...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MusicgenModel, Musicge...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ask,     }   class MusicgenDecoderTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `_check_output_with_attentions`

Occurrences: 3

Context: ...model_class.__name__} has no gradient!")      def _check_output_with_attentions(self, outputs, config, input_ids, decoder_input_i...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `_config_zero_init`

Occurrences: 2

Context: ...     MusicgenModel,         set_seed,     )   def _config_zero_init(config):     configs_no_init = copy.deepcopy(conf...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `_get_logits_processor_kwargs`

Occurrences: 2

Context: ...st_tied_weights_keys(self):         pass      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         logi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `_prepare_for_class`

Occurrences: 10

Context: ...on_tests()      # special case for labels     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ... so we have to pass decoder ids as additional     additional_model_inputs = ["decoder_input_ids"]     # training is not sup...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...ests. See `greedy_sample_model_classes` below     all_generative_model_classes = ()     greedy_sample_model_classes = (         ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `all_model_classes`

Occurrences: 17

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MusicgenModel, MusicgenForCausalLM) if is_torc...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `assert_close`

Occurrences: 12

Context: ...decoder.config.vocab_size))         torch.testing.assert_close(logits[0, 0, :16].cpu(), EXPECTED_LOGITS, rtol=1e...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `attention_mask`

Occurrences: 50

Context: ...coder_inputs_dict(     config,     input_ids,     attention_mask=None,     encoder_hidden_states=None,     encoder...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 6

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=100,        ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `attn_implementation`

Occurrences: 4

Context: ...                tmpdirname, dtype=torch.bfloat16, attn_implementation="flash_attention_2"                 )            ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `audio_channels`

Occurrences: 16

Context: ...bos_token_id=99,         num_codebooks=4,         audio_channels=1,     ):         self.parent = parent         se...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `audio_encoder`

Occurrences: 10

Context: ... # inner model config -> will work         config.audio_encoder.output_attentions = True         config.decoder.o...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `audio_encoder_attn`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  audio_encoder_attn = "sdpa" if model.audio_encoder._supports_sdpa el...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `audio_encoder_config`

Occurrences: 2

Context: ...heads=self.num_attention_heads,         )         audio_encoder_config = EncodecConfig(             hidden_size=self.voc...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `audio_encoder_grads`

Occurrences: 4

Context: ...        model.freeze_audio_encoder()              audio_encoder_grads = [param.requires_grad for param in model.audio_e...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=4,  # need batch_size != num_hidden_layers       ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `bip_duration`

Occurrences: 3

Context: ...ile_dynamic(self):         pass   def get_bip_bip(bip_duration=0.125, duration=0.5, sample_rate=32000):     """P...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ..._embeddings=100,         pad_token_id=99,         bos_token_id=99,         num_codebooks=4,         audio_channe...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `cached_property`

Occurrences: 5

Context: ...rt tempfile import unittest from functools import cached_property  import numpy as np import pytest from pytest imp...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `check_musicgen_model_output_attentions`

Occurrences: 3

Context: ...seq_len, input_ids.shape[-1]),         )      def check_musicgen_model_output_attentions(         self,         model_class,         confi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `check_musicgen_model_output_attentions_from_config`

Occurrences: 2

Context: ...s, config, input_ids, decoder_input_ids)      def check_musicgen_model_output_attentions_from_config(         self,         model_class,         confi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `check_training_gradient_checkpointing`

Occurrences: 2

Context: ...            )         return inputs_dict      def check_training_gradient_checkpointing(self, gradient_checkpointing_kwargs=None):       ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ...    codebook_size=self.codebook_size,             codebook_dim=self.vocab_size,         )         decoder_config...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `codebook_size`

Occurrences: 5

Context: ...  num_codebooks=4,         num_filters=4,         codebook_size=128,         audio_channels=1,     ):         sel...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=MusicgenDecoderConfig, hidden_size=16)      def t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = MusicgenDecoderTester(self)         self.config_tester = ConfigTester(self, config_class=MusicgenDecoder...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `configs_no_init`

Occurrences: 7

Context: ..._seed,     )   def _config_zero_init(config):     configs_no_init = copy.deepcopy(config)     for key in configs_no...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `copy`

Occurrences: 12

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `cross_attention_input_seq_len`

Occurrences: 2

Context: ...n(cross_attentions), num_decoder_layers)          cross_attention_input_seq_len = decoder_input_ids.shape[-1]         self.assert...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ... decoder_input_ids.shape[-1]),         )          cross_attentions = outputs["cross_attentions"]         self.assert...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `d_ff`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             d_ff=self.intermediate_size,             pad_token_id=...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             d_ff=self.intermedi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_attention_mask`

Occurrences: 17

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None,     labels=None, ):     if decoder_attentio...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...ape[-1], input_ids.shape[-1]),         )          decoder_attentions = outputs["decoder_attentions"]         num_decod...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_attn`

Occurrences: 2

Context: ...coder._supports_sdpa else "eager"                 decoder_attn = "sdpa" if model.decoder._supports_sdpa else "ea...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_config`

Occurrences: 6

Context: ...  codebook_dim=self.vocab_size,         )         decoder_config = MusicgenDecoderConfig(             vocab_size=s...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_hidden_states`

Occurrences: 13

Context: ..._encoder_decoder                     else outputs.decoder_hidden_states[-1]                 )                 logits_fa =...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_input_ids`

Occurrences: 34

Context: ...el.config.is_encoder_decoder:                     decoder_input_ids = inputs_dict.get("decoder_input_ids", dummy_inpu...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `decoder_start_token_id`

Occurrences: 2

Context: ...      pad_token_id=self.pad_token_id,             decoder_start_token_id=self.bos_token_id,             bos_token_id=self....

[View in documentation](test_modeling_musicgen.py_docs.md)

### `device_type`

Occurrences: 4

Context: ...chitecture does not support attentions")          device_type, major, _ = get_device_properties()         if de...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `dict_to_place`

Occurrences: 7

Context: ... return wav * envelope   def place_dict_on_device(dict_to_place, device):     for key in dict_to_place:         i...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `do_sample`

Occurrences: 11

Context: ... pass      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         logits_processor_kwa...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `dummy_attention_mask`

Occurrences: 12

Context: ...= dummy_input.to(torch.bfloat16)                  dummy_attention_mask = inputs_dict.get("attention_mask", None)        ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `dummy_input`

Occurrences: 20

Context: ...e)                  # Ignore copy                 dummy_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...             del inputs["input_ids"]              embed_tokens = model.get_input_embeddings()              input...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `enable_flash`

Occurrences: 1

Context: ...(torch.float16)                  with sdpa_kernel(enable_flash=True, enable_math=False, enable_mem_efficient=Fal...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `enable_math`

Occurrences: 1

Context: ...              with sdpa_kernel(enable_flash=True, enable_math=False, enable_mem_efficient=False):              ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `enable_mem_efficient`

Occurrences: 1

Context: ...sdpa_kernel(enable_flash=True, enable_math=False, enable_mem_efficient=False):                     _ = model(**inputs_di...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `encoder_attention_mask`

Occurrences: 5

Context: ...on_mask=None,     encoder_hidden_states=None,     encoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `encoder_attentions`

Occurrences: 9

Context: ...         decoder_config = config.decoder          encoder_attentions = outputs["encoder_attentions"]         self.asse...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...nfig,     input_ids,     attention_mask=None,     encoder_hidden_states=None,     encoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...        ]             expected_arg_names.extend(["encoder_outputs"])             self.assertListEqual(arg_names[: l...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `expected_arg_names`

Occurrences: 4

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "input_ids",                 ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...ates = outputs.encoder_hidden_states              expected_num_layers = self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             pad_token_id=...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `first_embed`

Occurrences: 2

Context: ...          model = model_class(config)             first_embed = model.get_input_embeddings()[0]             sel...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `flash_attn_test`

Occurrences: 3

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     # Copied from tests.test_modeling_c...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, sdpa_kernel from ...test_pipeline_mi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `freeze_audio_encoder`

Occurrences: 2

Context: ... freeze it to be able to train.             model.freeze_audio_encoder()              optimizer = torch.optim.SGD(model....

[View in documentation](test_modeling_musicgen.py_docs.md)

### `freeze_text_encoder`

Occurrences: 1

Context: ...    model = model_class(config)             model.freeze_text_encoder()              audio_encoder_grads = [param.requi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...mpdirname)                 model_fa = model_class.from_pretrained(                     tmpdirname, dtype=torch.bflo...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import math import tempfile import unittest from functools import cached_property  import numpy as np import...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...e the decoder inputs         pad_token_id = model.generation_config.pad_token_id         decoder_input_ids = (       ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_bip_bip`

Occurrences: 7

Context: ...dpa_can_compile_dynamic(self):         pass   def get_bip_bip(bip_duration=0.125, duration=0.5, sample_rate=320...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_config`

Occurrences: 5

Context: ...length, self.hidden_size])          config = self.get_config()         inputs_dict = prepare_musicgen_decoder_...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     get_device_properties,     is_torch_available,     require_flash_attn, ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...      EXPECTED_VALUES = torch.tensor(expectations.get_expectation()).to(torch_device)         # fmt: on          se...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...ts["input_ids"]              embed_tokens = model.get_input_embeddings()              input_ids = input_ids.reshape(-1, ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ... torch.nn.Embedding)             lm_heads = model.get_output_embeddings()             self.assertTrue(lm_heads is None or...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `get_unconditional_inputs`

Occurrences: 3

Context: ... be the same         unconditional_inputs = model.get_unconditional_inputs(num_samples=1)         unconditional_inputs = pla...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...pected_arg_names)      # override since changing `gradient_checkpointing` from the top-level model config won't work     d...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...ig)          model.to(torch_device)         model.gradient_checkpointing_enable(gradient_checkpointing_kwargs=gradient_checkpoint...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 6

Context: ...  def check_training_gradient_checkpointing(self, gradient_checkpointing_kwargs=None):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `greedy_sample_model_classes`

Occurrences: 7

Context: ... else ()     # Doesn't run generation tests. See `greedy_sample_model_classes` below     all_generative_model_classes = ()     ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `guidance_scale`

Occurrences: 5

Context: ..., attention_mask=attention_mask, do_sample=False, guidance_scale=None, max_new_tokens=10         )          # fmt:...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `has_attentions`

Occurrences: 4

Context: ...oder_hidden_states.retain_grad()          if self.has_attentions:             encoder_attentions = outputs.encoder...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ... is_training=True,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...           logits = (                     outputs.hidden_states[-1]                     if not model.config.is_en...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `ids_tensor`

Occurrences: 4

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, sdpa_kernel from ...test_pipeline_mixin import P...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `image_attention_mask`

Occurrences: 1

Context: ...fics currently (transformers==4.39.1) requires an image_attention_mask input")             model = model_class(config)  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...:         if "_range" in key or "_std" in key or "initializer_factor" in key or "layer_scale" in key:             seta...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `input_dict`

Occurrences: 5

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `input_ids`

Occurrences: 52

Context: ...are_musicgen_decoder_inputs_dict(     config,     input_ids,     attention_mask=None,     encoder_hidden_stat...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `input_values`

Occurrences: 5

Context: ...               "attention_mask",                 "input_values",                 "padding_mask",                ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `inputs_dict`

Occurrences: 55

Context: ...ize])          config = self.get_config()         inputs_dict = prepare_musicgen_decoder_inputs_dict(          ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ebooks, input_ids.shape[-1])              inputs["inputs_embeds"] = sum(                 embed_tokens[codebook](i...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...he PyTorch Musicgen model."""  import copy import inspect import math import tempfile import unittest from ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ...tates[-1]                     if not model.config.is_encoder_decoder                     else outputs.decoder_hidden_s...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ...l_class(config)             self.assertTrue(model.is_gradient_checkpointing)      @unittest.skip(reason="MusicGen has multipl...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `is_torch_available`

Occurrences: 7

Context: ...     Expectations,     get_device_properties,     is_torch_available,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `is_training`

Occurrences: 10

Context: ...= num_hidden_layers         seq_length=7,         is_training=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `layer_scale`

Occurrences: 1

Context: ... "_std" in key or "initializer_factor" in key or "layer_scale" in key:             setattr(configs_no_init, key...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...s)             if config.model_type in ["llava", "llava_next", "vipllava", "video_llava"]:                 sel...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `lm_heads`

Occurrences: 6

Context: ...ance(first_embed, torch.nn.Embedding)             lm_heads = model.get_output_embeddings()             self....

[View in documentation](test_modeling_musicgen.py_docs.md)

### `logits_fa`

Occurrences: 8

Context: ...dden_states[-1]                 )                 logits_fa = (                     outputs_fa.hidden_states[...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `logits_processor_kwargs`

Occurrences: 4

Context: ...args(self, do_sample=False, config=None):         logits_processor_kwargs = {}         return logits_processor_kwargs      ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...y                 dummy_input = inputs_dict[model.main_input_name]                 if dummy_input.dtype in [torch.f...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `mark`

Occurrences: 5

Context: ...port numpy as np import pytest from pytest import mark  from transformers import (     EncodecConfig,   ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `math`

Occurrences: 2

Context: ...cgen model."""  import copy import inspect import math import tempfile import unittest from functools im...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ...s"], attention_mask=input_dict["attention_mask"], max_new_tokens=10)             # sampling             model.gene...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=100,         pad_token_id=99,         bos_token_i...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `method`

Occurrences: 2

Context: ...odel.train()          # Contrarily to the initial method, we don't unfreeze freezed parameters.         # ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model`

Occurrences: 143

Context: ...icense. """Testing suite for the PyTorch Musicgen model."""  import copy import inspect import math impor...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model_class`

Occurrences: 64

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...g._attn_implementation == "sdpa")                 model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model_fa`

Occurrences: 10

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model_sdpa`

Occurrences: 7

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model_tester`

Occurrences: 38

Context: ...ddings = False      def setUp(self):         self.model_tester = MusicgenDecoderTester(self)         self.config...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...s(inputs_dict, model_class)             if config.model_type in ["llava", "llava_next", "vipllava", "video_lla...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...      optimizer.step()          for k, v in model.named_parameters():             if v.requires_grad:               ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ..._codebooks)             )              with torch.no_grad():                 model(**inputs)[0]      # over...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `no_init_subconfig`

Occurrences: 2

Context: ..._init, key, None), PreTrainedConfig):             no_init_subconfig = _config_zero_init(getattr(configs_no_init, key)...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_attention_heads`

Occurrences: 14

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_codebooks`

Occurrences: 19

Context: ...    attention_mask = input_ids.reshape(-1, config.num_codebooks, input_ids.shape[-1])[:, 0, :]         attention_...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_decoder_layers`

Occurrences: 3

Context: ...ttentions = outputs["decoder_attentions"]         num_decoder_layers = decoder_config.num_hidden_layers         self.a...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_filters`

Occurrences: 5

Context: ...bos_token_id=99,         num_codebooks=4,         num_filters=4,         codebook_size=128,         audio_chann...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...   num_layers=self.num_hidden_layers,             num_heads=self.num_attention_heads,         )         audio...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_hidden_layers`

Occurrences: 16

Context: ...rent,         batch_size=4,  # need batch_size != num_hidden_layers         seq_length=7,         is_training=True,  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...         d_ff=self.intermediate_size,             num_layers=self.num_hidden_layers,             num_heads=sel...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...nditional_inputs = model.get_unconditional_inputs(num_samples=1)         unconditional_inputs = place_dict_on_d...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np import pytest from pytest import mark  from...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `original_audio_channels`

Occurrences: 4

Context: ...est_greedy_generate_stereo_outputs(self):         original_audio_channels = self.model_tester.audio_channels         self.m...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `other_inputs`

Occurrences: 9

Context: ...2)                  # Ignore copy                 other_inputs = {                     "output_hidden_states": T...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ...tion_mask=decoder_attention_mask,                 output_attentions=True,                 **kwargs,             )    ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ...copy                 outputs = model(dummy_input, output_hidden_states=True)                 # Ignore copy              ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `output_values`

Occurrences: 26

Context: ...conditional_inputs, device=torch_device)          output_values = model.generate(**unconditional_inputs, do_sampl...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `outputs_fa`

Occurrences: 13

Context: ...ue)                 # Ignore copy                 outputs_fa = model_fa(dummy_input, output_hidden_states=True...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `pad_token_id`

Occurrences: 15

Context: ...        attention_mask = attention_mask.ne(config.pad_token_id)     if encoder_attention_mask is None and encode...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...                 "input_values",                 "padding_mask",                 "decoder_input_ids",           ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ... the generation tests, only a specific subset     pipeline_model_mapping = {}      test_resize_embeddings = False      def...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `place_dict_on_device`

Occurrences: 6

Context: ...ime_period >= 0.5     return wav * envelope   def place_dict_on_device(dict_to_place, device):     for key in dict_to_pl...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...    self.audio_channels = audio_channels      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 16

Context: ...hannels,         )         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `prepare_musicgen_decoder_inputs_dict`

Occurrences: 2

Context: ..._init_subconfig)     return configs_no_init   def prepare_musicgen_decoder_inputs_dict(     config,     input_ids,     attention_mask=No...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `prepare_musicgen_inputs_dict`

Occurrences: 2

Context: ...ester_mixin_inheritance(self):         pass   def prepare_musicgen_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `processor`

Occurrences: 23

Context: ...").to(torch_device)      @cached_property     def processor(self):         return MusicgenProcessor.from_pret...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...import cached_property  import numpy as np import pytest from pytest import mark  from transformers import...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `require_flash_attn`

Occurrences: 4

Context: ...et_device_properties,     is_torch_available,     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...  is_torch_available,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...e,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_torch_gpu,  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `require_torch_gpu`

Occurrences: 4

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `requires_grad`

Occurrences: 6

Context: ..., v in model.named_parameters():             if v.requires_grad:                 self.assertTrue(v.grad is not No...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `retain_grad`

Occurrences: 5

Context: ...er_hidden_states[0]         encoder_hidden_states.retain_grad()          decoder_hidden_states = outputs.decode...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...)         config.use_cache = False         config.return_dict = True         model = MusicgenForCausalLM(config...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `return_labels`

Occurrences: 10

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...(text=["80s music", "Club techno"], padding=True, return_tensors="pt")          # prepare the encoder inputs      ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # special case for labels     def _prepare...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `sample_rate`

Occurrences: 3

Context: ...def get_bip_bip(bip_duration=0.125, duration=0.5, sample_rate=32000):     """Produces a series of 'bip bip' sou...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `sdpa_kernel`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, sdpa_kernel from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...   )         # fmt: on          # (bsz, channels, seq_len)         self.assertTrue(output_values.shape == (...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...,  # need batch_size != num_hidden_layers         seq_length=7,         is_training=True,         vocab_size=9...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= {}      test_resize_embeddings = False      def setUp(self):         self.model_tester = MusicgenDecode...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...itionalGeneration,         MusicgenModel,         set_seed,     )   def _config_zero_init(config):     confi...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...all_model_classes:             if not model_class.supports_gradient_checkpointing:                 continue              config.tex...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...""  import copy import inspect import math import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...rom the top-level model config won't work     def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...s=MusicgenDecoderConfig, hidden_size=16)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_flash_attn_2_conversion`

Occurrences: 1

Context: ...h_gpu     @mark.flash_attn_test     @slow     def test_flash_attn_2_conversion(self):         self.skipTest(reason="Musicgen doe...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 2

Context: ... from tests.test_modeling_common.ModelTesterMixin.test_flash_attn_2_inference_equivalence     def test_flash_attn_2_inference_equivalence(s...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 2

Context: ... from tests.test_modeling_common.ModelTesterMixin.test_flash_attn_2_inference_equivalence_right_padding     def test_flash_attn_2_inference_equivalence_r...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...a specific forward signature for musicgen     def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...l operations are supported in fp16 on CPU     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_text_audio_prompt`

Occurrences: 2

Context: ..._VALUES, rtol=2e-4, atol=2e-4)      @slow     def test_generate_text_audio_prompt(self):         model = self.model         process...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_text_prompt_greedy`

Occurrences: 1

Context: ..._VALUES, rtol=2e-4, atol=2e-4)      @slow     def test_generate_text_prompt_greedy(self):         model = self.model         process...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_text_prompt_greedy_with_classifier_free_guidance`

Occurrences: 1

Context: ..._VALUES, rtol=1e-4, atol=1e-4)      @slow     def test_generate_text_prompt_greedy_with_classifier_free_guidance(self):         model = self.model         process...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_text_prompt_sampling`

Occurrences: 1

Context: ..._VALUES, rtol=1e-4, atol=1e-4)      @slow     def test_generate_text_prompt_sampling(self):         model = self.model         process...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_unconditional_greedy`

Occurrences: 2

Context: ..._LOGITS, rtol=1e-4, atol=1e-4)      @slow     def test_generate_unconditional_greedy(self):         model = self.model          # only...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generate_unconditional_sampling`

Occurrences: 1

Context: ..._VALUES, rtol=1e-4, atol=1e-4)      @slow     def test_generate_unconditional_sampling(self):         model = self.model          # for ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_generation_tester_mixin_inheritance`

Occurrences: 2

Context: ...dy_sample_model_classes`"         )     )     def test_generation_tester_mixin_inheritance(self):         pass   def prepare_musicgen_inputs...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...rom the top-level model config won't work     def test_gradient_checkpointing_backward_compatibility(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_greedy_generate_dict_outputs`

Occurrences: 2

Context: ...f.model_tester.audio_channels = 2         super().test_greedy_generate_dict_outputs()         self.model_tester.audio_channels = orig...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_greedy_generate_stereo_outputs`

Occurrences: 2

Context: ...}         return logits_processor_kwargs      def test_greedy_generate_stereo_outputs(self):         original_audio_channels = self.mod...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...rom the top-level model config won't work     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...mpute the input embeddings over codebooks     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...on="MusicGen does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_logits_text_audio_prompt`

Occurrences: 1

Context: ..._LOGITS, rtol=1e-4, atol=1e-4)      @slow     def test_logits_text_audio_prompt(self):         model = self.model         process...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_logits_text_prompt`

Occurrences: 1

Context: ...ned("facebook/musicgen-small")      @slow     def test_logits_text_prompt(self):         model = self.model         process...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...ddings / LM heads over multiple codebooks     def test_model_get_set_embeddings(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...n does not support all arguments tested")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...n, floats_tensor, ids_tensor, sdpa_kernel from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_requires_grad_with_frozen_encoders`

Occurrences: 1

Context: ....config._attn_implementation == "eager")      def test_requires_grad_with_frozen_encoders(self):         config = self.model_tester.get_con...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...cific subset     pipeline_model_mapping = {}      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rom the top-level model config won't work     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...5."))     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass   def get_bip_bip(bip_duratio...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...                _ = model(**inputs_dict)      def test_sdpa_can_dispatch_composite_models(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_sdpa_can_dispatch_on_flash(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 2

Context: ...ds and lm heads that should not be tied")     def test_tied_weights_keys(self):         pass      def _get_logits_processo...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eTrainedConfig,     T5Config, ) from transformers.testing_utils import (     Expectations,     get_device_propert...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `tests.test_modeling_common.ModelTesterMixin.test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...@mark.flash_attn_test     @slow     # Copied from tests.test_modeling_common.ModelTesterMixin.test_flash_attn_2_inference_equivalence     def test_flash_attn_2_inference_equivalence(s...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `tests.test_modeling_common.ModelTesterMixin.test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...@mark.flash_attn_test     @slow     # Copied from tests.test_modeling_common.ModelTesterMixin.test_flash_attn_2_inference_equivalence_right_padding     def test_flash_attn_2_inference_equivalence_r...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `text_encoder`

Occurrences: 12

Context: ..._input_ids):         text_encoder_config = config.text_encoder         decoder_config = config.decoder          ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `text_encoder_attn`

Occurrences: 2

Context: ...coder._supports_sdpa else "eager"                 text_encoder_attn = "sdpa" if model.text_encoder._supports_sdpa els...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `text_encoder_config`

Occurrences: 5

Context: ...g, inputs_dict      def get_config(self):         text_encoder_config = T5Config(             vocab_size=self.vocab_siz...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `text_encoder_grads`

Occurrences: 4

Context: ... in model.audio_encoder.parameters()]             text_encoder_grads = [param.requires_grad for param in model.text_en...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `there`

Occurrences: 2

Context: ...nput values take shape 32000 and we generate from there         torch.testing.assert_close(output_values[...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...    num_codebooks=self.num_codebooks,             tie_word_embeddings=False,             audio_channels=self.audio_chan...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `time_period`

Occurrences: 2

Context: ...  wav = np.cos(2 * math.pi * 440 * timesteps)     time_period = (timesteps % (2 * bip_duration)) / (2 * bip_dur...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `torch`

Occurrences: 66

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MusicgenF...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ave SDPA themselves, e.g. T5."))     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `torch_device`

Occurrences: 42

Context: ..._torch_fp16,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...as np import pytest from pytest import mark  from transformers import (     EncodecConfig,     MusicgenConfig,  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...essor,     PreTrainedConfig,     T5Config, ) from transformers.testing_utils import (     Expectations,     get_device_propert...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `unconditional_inputs`

Occurrences: 12

Context: ...ll elements of the batch will be the same         unconditional_inputs = model.get_unconditional_inputs(num_samples=1)  ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...import inspect import math import tempfile import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.use_cache = False         config.return_dict = True        ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `video_llava`

Occurrences: 1

Context: ...odel_type in ["llava", "llava_next", "vipllava", "video_llava"]:                 self.skipTest(                ...

[View in documentation](test_modeling_musicgen.py_docs.md)

### `vocab_size`

Occurrences: 18

Context: ...  seq_length=7,         is_training=True,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_musicgen.py_docs.md)

