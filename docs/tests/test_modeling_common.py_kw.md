# Keywords: test_modeling_common.py

**File**: `tests/test_modeling_common.py`
**Keywords extracted**: 678

---

## Keyword Index

### `AssertionError`

Occurrences: 2

Context: ...ect, atol=atol, rtol=rtol)                 except AssertionError as e:                     msg = f"Batched and Sin...

[View in documentation](test_modeling_common.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ... annotation[0].__annotations__             except AttributeError:                 return False         return Fals...

[View in documentation](test_modeling_common.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...ytest import mark  from transformers import (     AutoModel,     AutoModelForSequenceClassification,     Bits...

[View in documentation](test_modeling_common.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 3

Context: ...rk  from transformers import (     AutoModel,     AutoModelForSequenceClassification,     BitsAndBytesConfig,     PreTrainedConfig,   ...

[View in documentation](test_modeling_common.py_docs.md)

### `BarkFine`

Occurrences: 1

Context: ...ent from input_ids, but require input_ids... e.g. BarkFine                 if model.main_input_name != "inpu...

[View in documentation](test_modeling_common.py_docs.md)

### `BeitForSemanticSegmentation`

Occurrences: 1

Context: ...ing_attention`             "BeitModelTest": 4,  # BeitForSemanticSegmentation requires config.out_indices to be a list of 4 int...

[View in documentation](test_modeling_common.py_docs.md)

### `BeitModelTest`

Occurrences: 1

Context: ...l_attention` and `sliding_attention`             "BeitModelTest": 4,  # BeitForSemanticSegmentation requires conf...

[View in documentation](test_modeling_common.py_docs.md)

### `BertForMultipleChoice`

Occurrences: 1

Context: ...dropout_prob seem to influence classifier.bias in BertForMultipleChoice                 # (and other Bert derived models)...

[View in documentation](test_modeling_common.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...odel,     AutoModelForSequenceClassification,     BitsAndBytesConfig,     PreTrainedConfig,     PreTrainedModel,     i...

[View in documentation](test_modeling_common.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...             if isinstance(state_dict[key], torch.BoolTensor)                         else torch.abs(state_dic...

[View in documentation](test_modeling_common.py_docs.md)

### `CaptureLogger`

Occurrences: 4

Context: ...S, ) from transformers.testing_utils import (     CaptureLogger,     get_device_properties,     hub_retry,     is...

[View in documentation](test_modeling_common.py_docs.md)

### `ClassificationHead`

Occurrences: 4

Context: ...del have the Linear classification layer inside a ClassificationHead module or nn.Sequential                     if le...

[View in documentation](test_modeling_common.py_docs.md)

### `CopyClass`

Occurrences: 2

Context: ...1025/how-to-copy-a-python-class             class CopyClass(base_class):                 pass              ba...

[View in documentation](test_modeling_common.py_docs.md)

### `CyrilVallez`

Occurrences: 3

Context: ...ire_torch_accelerator     @unittest.skip("# TODO @CyrilVallez fix this in the other PR")     def test_disk_offl...

[View in documentation](test_modeling_common.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...     model.eval()              # Wrap model in nn.DataParallel             model = nn.DataParallel(model)       ...

[View in documentation](test_modeling_common.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...es:             if model_class.__name__.endswith("ForPreTraining"):                 continue              with sel...

[View in documentation](test_modeling_common.py_docs.md)

### `FunnelBaseModelTest`

Occurrences: 1

Context: ...ix             "FunnelModelTest": 5,             "FunnelBaseModelTest": 4,             "GroupViTVisionModelTest": 12,  ...

[View in documentation](test_modeling_common.py_docs.md)

### `FunnelModelTest`

Occurrences: 1

Context: ...TODO: There might be some way to fix             "FunnelModelTest": 5,             "FunnelBaseModelTest": 4,       ...

[View in documentation](test_modeling_common.py_docs.md)

### `GatheredParameters`

Occurrences: 4

Context: ...o3_enabled():                 with deepspeed.zero.GatheredParameters(model_embed.weight, modifier_rank=None):         ...

[View in documentation](test_modeling_common.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...            "This model can call `generate` from `GenerationMixin`, so one of two things must happen: 1) the "     ...

[View in documentation](test_modeling_common.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 6

Context: ..._on_device, )  from .generation.test_utils import GenerationTesterMixin   if is_accelerate_available():     from accelera...

[View in documentation](test_modeling_common.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 5

Context: ...onfig, ) from transformers.modeling_layers import GradientCheckpointingLayer from transformers.modeling_utils import _get_tied...

[View in documentation](test_modeling_common.py_docs.md)

### `HfDeepSpeedConfig`

Occurrences: 2

Context: ...set_seed, ) from transformers.integrations import HfDeepSpeedConfig from transformers.integrations.deepspeed import (...

[View in documentation](test_modeling_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_modeling_common.py_docs.md)

### `MODEL_MAPPING`

Occurrences: 4

Context: ...rom torch import nn      from transformers import MODEL_MAPPING     from transformers.integrations.tensor_paralle...

[View in documentation](test_modeling_common.py_docs.md)

### `ModelTester`

Occurrences: 2

Context: ...er.is_training:             self.skipTest(reason="ModelTester is not configured to run training tests")        ...

[View in documentation](test_modeling_common.py_docs.md)

### `ModelTesterMixin`

Occurrences: 1

Context: ...tion.sdpa_kernel(backends)   @require_torch class ModelTesterMixin:     model_tester = None     all_model_classes = ...

[View in documentation](test_modeling_common.py_docs.md)

### `MusicgenMelodyForConditionalGeneration`

Occurrences: 1

Context: ...this test         if model.__class__.__name__ == "MusicgenMelodyForConditionalGeneration":             is_encoder_decoder = True         e...

[View in documentation](test_modeling_common.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...radient_checkpointing_enable()             except NotImplementedError:                 continue              self.asser...

[View in documentation](test_modeling_common.py_docs.md)

### `PaliGemma`

Occurrences: 1

Context: ...              self.skipTest(                     "PaliGemma-like models currently (transformers==4.41.0) requ...

[View in documentation](test_modeling_common.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...quenceClassification,     BitsAndBytesConfig,     PreTrainedConfig,     PreTrainedModel,     is_torch_available,    ...

[View in documentation](test_modeling_common.py_docs.md)

### `PreTrainedModel`

Occurrences: 15

Context: ...    BitsAndBytesConfig,     PreTrainedConfig,     PreTrainedModel,     is_torch_available,     logging,     set_see...

[View in documentation](test_modeling_common.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...if torch_device == "xpu":                 # As of PyTorch 2.5 XPU backend supports only torch.nn.attention....

[View in documentation](test_modeling_common.py_docs.md)

### `RuntimeError`

Occurrences: 4

Context: ...s=True                     with self.assertRaises(RuntimeError):                         new_model = AutoModelFo...

[View in documentation](test_modeling_common.py_docs.md)

### `SiglipVision`

Occurrences: 1

Context: ...he magnitude is larger. We have some models like `SiglipVision` with             # this test passing all the tim...

[View in documentation](test_modeling_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 28

Context: ....config.is_encoder_decoder          with tempfile.TemporaryDirectory() as tmpdirname:             model.save_pretraine...

[View in documentation](test_modeling_common.py_docs.md)

### `TimmBackbone`

Occurrences: 2

Context: ..._class in self.all_model_classes:             if "TimmBackbone" in model_class.__name__:                 self.sk...

[View in documentation](test_modeling_common.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...s, attn_implementation="sdpa")             except ValueError:                 model_sdpa = model_class.from_pr...

[View in documentation](test_modeling_common.py_docs.md)

### `WhisperEncoderModel`

Occurrences: 1

Context: ...    )                  # Otherwise fails for e.g. WhisperEncoderModel                 if "attention_mask" in inspect.si...

[View in documentation](test_modeling_common.py_docs.md)

### `ZambaConfig`

Occurrences: 1

Context: ...yond the initial ["mamba", "mamba", "hybrid"] in `ZambaConfig._layers_block_type`         }         target_num_...

[View in documentation](test_modeling_common.py_docs.md)

### `ZambaModelTest`

Occurrences: 1

Context: ...t_indices to be a list of 4 integers             "ZambaModelTest": 5,  # The minimum number to test beyond the ini...

[View in documentation](test_modeling_common.py_docs.md)

### `__init_subclass__`

Occurrences: 2

Context: ...hub_retry` decorator in case of failures.     def __init_subclass__(cls, **kwargs):         super().__init_subclass__...

[View in documentation](test_modeling_common.py_docs.md)

### `_can_output_attn`

Occurrences: 3

Context: ...", True, torch.float16): 5e-3,         }      def _can_output_attn(model):         parameters = inspect.signature(mo...

[View in documentation](test_modeling_common.py_docs.md)

### `_config_zero_init`

Occurrences: 3

Context: ...                f"{rtol}"                 )   def _config_zero_init(config):     configs_no_init = copy.deepcopy(conf...

[View in documentation](test_modeling_common.py_docs.md)

### `_deepspeed_zero3`

Occurrences: 5

Context: ...         self.tie_weights()   @contextmanager def _deepspeed_zero3(ds_config):     dschf = HfDeepSpeedConfig(ds_conf...

[View in documentation](test_modeling_common.py_docs.md)

### `_get_parameter_tp_plan`

Occurrences: 3

Context: ... transformers.integrations.tensor_parallel import _get_parameter_tp_plan     from transformers.modeling_utils import load_...

[View in documentation](test_modeling_common.py_docs.md)

### `_get_tied_weight_keys`

Occurrences: 2

Context: ...tingLayer from transformers.modeling_utils import _get_tied_weight_keys from transformers.models.auto import get_values f...

[View in documentation](test_modeling_common.py_docs.md)

### `_mock_all_init_weights`

Occurrences: 2

Context: ...er()) - 110         param.data.fill_(value)   def _mock_all_init_weights(self):     import transformers.modeling_utils    ...

[View in documentation](test_modeling_common.py_docs.md)

### `_mock_init_weights`

Occurrences: 2

Context: ..._init_subconfig)     return configs_no_init   def _mock_init_weights(self, module):     for name, param in module.name...

[View in documentation](test_modeling_common.py_docs.md)

### `_prepare_config_headdim`

Occurrences: 3

Context: ...upport arbitrary headim             config = self._prepare_config_headdim(config, 16)              # forcing the prefill si...

[View in documentation](test_modeling_common.py_docs.md)

### `_prepare_for_class`

Occurrences: 50

Context: ...    ):                     prepared_inputs = self._prepare_for_class(processed_inputs, model_class)                   ...

[View in documentation](test_modeling_common.py_docs.md)

### `_test_eager_matches_sdpa_inference`

Occurrences: 2

Context: ...tions", "fp32", "left", True, True, False)]   def _test_eager_matches_sdpa_inference(     self,     name,     dtype,     padding_side,...

[View in documentation](test_modeling_common.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...terMixin   if is_accelerate_available():     from accelerate.utils import compute_module_sizes   if is_torch_availab...

[View in documentation](test_modeling_common.py_docs.md)

### `accelerate_tests`

Occurrences: 4

Context: ...ram_device}"))      @require_accelerate     @mark.accelerate_tests     @require_torch_accelerator     @unittest.skip...

[View in documentation](test_modeling_common.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_common.py_docs.md)

### `addition_year`

Occurrences: 3

Context: ...le:             source_code = file.read()         addition_year = 0  # if we cannot find it, set it to 0 (i.e. ol...

[View in documentation](test_modeling_common.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_common.py_docs.md)

### `additional_model_inputs`

Occurrences: 4

Context: ...nput_name]              for key in getattr(self, "additional_model_inputs", []):                 # Some models don't have a...

[View in documentation](test_modeling_common.py_docs.md)

### `all_generative_model_classes`

Occurrences: 6

Context: ...r_name, hub_retry()(attr))      @property     def all_generative_model_classes(self):         return tuple(model_class for model...

[View in documentation](test_modeling_common.py_docs.md)

### `all_model_classes`

Occurrences: 67

Context: ...re does not support attentions")      if not self.all_model_classes[0]._supports_sdpa:         self.skipTest(f"{self....

[View in documentation](test_modeling_common.py_docs.md)

### `assert_close`

Occurrences: 28

Context: ...first, second):                     torch.testing.assert_close(                         tensor1, tensor2, msg="R...

[View in documentation](test_modeling_common.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...annot use dropout             if hasattr(config, "attention_dropout"):                 config.attention_dropout = 0  ...

[View in documentation](test_modeling_common.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ...          dummy_attention_mask = inputs_dict.get("attention_mask", None)                 if dummy_attention_mask i...

[View in documentation](test_modeling_common.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 6

Context: ...dropout                 #                 # Note: attention_probs_dropout_prob seem to influence classifier.bias in BertForMulti...

[View in documentation](test_modeling_common.py_docs.md)

### `attentions_not_sliding`

Occurrences: 2

Context: ...orch_device)             model.eval()             attentions_not_sliding = model(**inputs, output_attentions=True).attenti...

[View in documentation](test_modeling_common.py_docs.md)

### `attn_implementation`

Occurrences: 56

Context: ...s.from_pretrained(**model_from_pretrained_kwargs, attn_implementation="sdpa")             except ValueError:           ...

[View in documentation](test_modeling_common.py_docs.md)

### `attn_implementation_per_subconfig`

Occurrences: 4

Context: ...mplementation' as a dict fails or not             attn_implementation_per_subconfig = {"": "eager"}             for key in config.sub...

[View in documentation](test_modeling_common.py_docs.md)

### `attn_mask`

Occurrences: 3

Context: ...m_attention_mask(shape, rng=None, name=None):     attn_mask = ids_tensor(shape, vocab_size=2, rng=None, name=...

[View in documentation](test_modeling_common.py_docs.md)

### `attr_name`

Occurrences: 4

Context: ...  super().__init_subclass__(**kwargs)         for attr_name in dir(cls):             if attr_name.startswith(...

[View in documentation](test_modeling_common.py_docs.md)

### `attribute_value`

Occurrences: 3

Context: ...mplementation}"                 )             for attribute_value in config.__dict__.values():                 if i...

[View in documentation](test_modeling_common.py_docs.md)

### `audio_spectrogram_transformer`

Occurrences: 1

Context: ...nt -> skip (only xlm, perceiver, levit, flaubert, audio_spectrogram_transformer as of 23/09/2025)                         else:  ...

[View in documentation](test_modeling_common.py_docs.md)

### `audio_values`

Occurrences: 2

Context: ...   key = "vision_hidden_states"             elif "audio_values" in outputs_eager:                 key = "audio_v...

[View in documentation](test_modeling_common.py_docs.md)

### `base_class`

Occurrences: 6

Context: ...class__.__name__} not in MODEL_MAPPING")          base_class = MODEL_MAPPING[config.__class__]          if isi...

[View in documentation](test_modeling_common.py_docs.md)

### `base_class_copy`

Occurrences: 4

Context: ...ss(base_class):                 pass              base_class_copy = CopyClass              # make sure that all key...

[View in documentation](test_modeling_common.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...ory() as temp_dir_name:                     model.base_model.save_pretrained(temp_dir_name)                   ...

[View in documentation](test_modeling_common.py_docs.md)

### `base_model_prefix`

Occurrences: 5

Context: ...          model = model_class(config)             base_model_prefix = model.base_model_prefix              if hasattr...

[View in documentation](test_modeling_common.py_docs.md)

### `base_model_tp_plan`

Occurrences: 2

Context: ... make sure to respect the plan)         if config.base_model_tp_plan is None and all(             getattr(getattr(conf...

[View in documentation](test_modeling_common.py_docs.md)

### `base_output`

Occurrences: 16

Context: ...ice)             torch.manual_seed(0)             base_output = model(**inputs_dict_class)              model_s...

[View in documentation](test_modeling_common.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...ons")          # TODO: if we can also check with `batch_size=1` without being flaky?         for batch_size in...

[View in documentation](test_modeling_common.py_docs.md)

### `batched_input`

Occurrences: 3

Context: ...       raise AssertionError(msg)          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_common.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...d_inputs_for_model_class(model_class)             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_common.py_docs.md)

### `batched_object`

Occurrences: 10

Context: ...5317535)         """          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_common.py_docs.md)

### `batched_object_value`

Occurrences: 4

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_common.py_docs.md)

### `batched_row`

Occurrences: 4

Context: ...index in single_row_object.shape]                 batched_row = batched_object[slice_ids]                 self....

[View in documentation](test_modeling_common.py_docs.md)

### `bool_masked_pos`

Occurrences: 3

Context: ..._attentions"] = output_attentions             if "bool_masked_pos" in inspect.signature(model_eager.forward).parame...

[View in documentation](test_modeling_common.py_docs.md)

### `buffer_names`

Occurrences: 2

Context: ...not initialized on meta device anyway             buffer_names = {name for name, _ in model_from_config.named_bu...

[View in documentation](test_modeling_common.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...                )             if getattr(config, "cache_implementation", None) == "hybrid":                 self.skipTes...

[View in documentation](test_modeling_common.py_docs.md)

### `call_count`

Occurrences: 1

Context: ...                  self.assertGreater(forward_mock.call_count, 1)                  # check that all the paramet...

[View in documentation](test_modeling_common.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...el_class in self.all_model_classes if model_class.can_generate())      def _prepare_for_class(self, inputs_dict,...

[View in documentation](test_modeling_common.py_docs.md)

### `can_output_attn`

Occurrences: 2

Context: ...et_model_for_less_flaky_test(model_sdpa)          can_output_attn = _can_output_attn(model_sdpa)         if not (se...

[View in documentation](test_modeling_common.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...rs/issues/11780                     with warnings.catch_warnings(record=True) as warning_list:                    ...

[View in documentation](test_modeling_common.py_docs.md)

### `check_attn_implementation_setter`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          def check_attn_implementation_setter(config: PreTrainedConfig, attn_implementation: st...

[View in documentation](test_modeling_common.py_docs.md)

### `check_determinism`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def check_determinism(first, second):             # Simply don't compar...

[View in documentation](test_modeling_common.py_docs.md)

### `check_device_map_is_respected`

Occurrences: 5

Context: ...are_for_class(inputs_dict, model_class))      def check_device_map_is_respected(self, model, device_map):         for param_name,...

[View in documentation](test_modeling_common.py_docs.md)

### `check_equal`

Occurrences: 3

Context: ... state_dict = model.state_dict()              def check_equal(loaded):                 for key in state_dict:  ...

[View in documentation](test_modeling_common.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_common.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_common.py_docs.md)

### `check_training_gradient_checkpointing`

Occurrences: 5

Context: ...     test_torch_exportable = False     # Used in `check_training_gradient_checkpointing` to NOT check all params having gradient (e.g. fo...

[View in documentation](test_modeling_common.py_docs.md)

### `checkpointing_layer`

Occurrences: 3

Context: ...s=gradient_checkpointing_kwargs)                  checkpointing_layer = next(m for m in model.modules() if isinstance(m...

[View in documentation](test_modeling_common.py_docs.md)

### `chunk_length`

Occurrences: 10

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_common.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 1

Context: ... torch.manual_seed(0)             original_config.chunk_size_feed_forward = 1             model = model_class(copy.deepcopy...

[View in documentation](test_modeling_common.py_docs.md)

### `class`

Occurrences: 12

Context: ...              # In case of additional token (like class) we define a custom `mask_length`                ...

[View in documentation](test_modeling_common.py_docs.md)

### `class_name`

Occurrences: 10

Context: ...bmodule in model.named_modules():                 class_name = submodule.__class__.__name__                 if...

[View in documentation](test_modeling_common.py_docs.md)

### `cloned_embeddings`

Occurrences: 10

Context: ...= model.get_position_embeddings()                 cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_common.py_docs.md)

### `clvp_decoder`

Occurrences: 1

Context: ...            if config.model_type not in ["clvp", "clvp_decoder"]:                 self.assertTrue([m for m in mo...

[View in documentation](test_modeling_common.py_docs.md)

### `collections`

Occurrences: 4

Context: ...sions and # limitations under the License. import collections import copy import inspect import math import os ...

[View in documentation](test_modeling_common.py_docs.md)

### `compute_module_sizes`

Occurrences: 5

Context: ...ate_available():     from accelerate.utils import compute_module_sizes   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_common.py_docs.md)

### `computed_atol`

Occurrences: 2

Context: ...adjust the `rtol` instead of `atol`).             computed_atol = outputs_magnitude * 3e-2             if dtype =...

[View in documentation](test_modeling_common.py_docs.md)

### `config`

Occurrences: 416

Context: ...or model_class in self.all_model_classes:         config, inputs_dict = self.model_tester.prepare_config_a...

[View in documentation](test_modeling_common.py_docs.md)

### `config_dict`

Occurrences: 13

Context: ...     config.use_sliding_window = True             config_dict = config.to_diff_dict()             config_dict.p...

[View in documentation](test_modeling_common.py_docs.md)

### `config_no_init`

Occurrences: 1

Context: ...          # config, which we set very small with `config_no_init`)                             self.assertLessEqua...

[View in documentation](test_modeling_common.py_docs.md)

### `config_to_set`

Occurrences: 4

Context: ...     # in order to test the whole tp plan         config_to_set = config.get_text_config()         config_to_set....

[View in documentation](test_modeling_common.py_docs.md)

### `configs_no_init`

Occurrences: 10

Context: ...           )   def _config_zero_init(config):     configs_no_init = copy.deepcopy(config)     for key in configs_no...

[View in documentation](test_modeling_common.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...warnings from collections import defaultdict from contextlib import contextmanager from copy import deepcopy  ...

[View in documentation](test_modeling_common.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...ections import defaultdict from contextlib import contextmanager from copy import deepcopy  import numpy as np imp...

[View in documentation](test_modeling_common.py_docs.md)

### `copied_config`

Occurrences: 4

Context: ...odel_class in self.all_model_classes:             copied_config = copy.deepcopy(original_config)             copi...

[View in documentation](test_modeling_common.py_docs.md)

### `copy`

Occurrences: 47

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_common.py_docs.md)

### `correct_outlen`

Occurrences: 5

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 5                  # loss is at first position ...

[View in documentation](test_modeling_common.py_docs.md)

### `cos_similarity`

Occurrences: 1

Context: ...rts from zero-init queries to decoder, leading to cos_similarity = `nan`                 if hasattr(self, "zero_in...

[View in documentation](test_modeling_common.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_common.py_docs.md)

### `cross_head_dim`

Occurrences: 11

Context: ... max(requested_dim, config.head_dim)              cross_head_dim = None             if hasattr(config, "cross_head...

[View in documentation](test_modeling_common.py_docs.md)

### `cross_hidden_size`

Occurrences: 3

Context: ...            if (                 getattr(config, "cross_hidden_size", None) is not None                 and getattr(c...

[View in documentation](test_modeling_common.py_docs.md)

### `cross_num_attention_heads`

Occurrences: 2

Context: ... is not None                 and getattr(config, "cross_num_attention_heads", None) is not None             ):               ...

[View in documentation](test_modeling_common.py_docs.md)

### `data_ptr`

Occurrences: 2

Context: ...te_dict().items():                         ptrs[v.data_ptr()].append(k)                      shared_ptrs = {...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_attention_mask`

Occurrences: 10

Context: ...ids": decoder_input_ids,                         "decoder_attention_mask": dummy_attention_mask,                         "...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_cloned_embeddings`

Occurrences: 4

Context: ...ncoder_model_embed.weight.clone()                 decoder_cloned_embeddings = decoder_model_embed.weight.clone()             ...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_head_dim`

Occurrences: 2

Context: ... None) is not None             ):                 decoder_head_dim = config.decoder_hidden_size // config.decoder_nu...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_hidden_size`

Occurrences: 3

Context: ...            if (                 getattr(config, "decoder_hidden_size", None) is not None                 and getattr(c...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_hidden_states`

Occurrences: 14

Context: ...           key = "audio_values"             elif "decoder_hidden_states" in outputs_eager:                 key = "decoder...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_input_ids`

Occurrences: 45

Context: ...                        seqlen = inputs_dict.get("decoder_input_ids", processed_inputs[model.main_input_name]).shape[...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 4

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_model_embed`

Occurrences: 7

Context: ...der_decoder:                 encoder_model_embed, decoder_model_embed = model.get_position_embeddings()                ...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 2

Context: ... is not None                 and getattr(config, "decoder_num_attention_heads", None) is not None             ):               ...

[View in documentation](test_modeling_common.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...tr(self.model_tester, "seq_length", None)         decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_common.py_docs.md)

### `deepcopy`

Occurrences: 48

Context: ...contextlib import contextmanager from copy import deepcopy  import numpy as np import pytest from packaging ...

[View in documentation](test_modeling_common.py_docs.md)

### `deepspeed`

Occurrences: 14

Context: ... HfDeepSpeedConfig from transformers.integrations.deepspeed import (     is_deepspeed_available,     is_deeps...

[View in documentation](test_modeling_common.py_docs.md)

### `default_config`

Occurrences: 2

Context: ...n is_tested             return is_tested          default_config, default_inputs_dict = self.model_tester.prepare_...

[View in documentation](test_modeling_common.py_docs.md)

### `default_device`

Occurrences: 2

Context: ...ice = torch.device(torch_device, index=0)         default_device = torch.get_default_device()         for model_cl...

[View in documentation](test_modeling_common.py_docs.md)

### `default_inputs_dict`

Occurrences: 2

Context: ...        return is_tested          default_config, default_inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_common.py_docs.md)

### `defaultdict`

Occurrences: 4

Context: ...test.mock import warnings from collections import defaultdict from contextlib import contextmanager from copy i...

[View in documentation](test_modeling_common.py_docs.md)

### `device_map`

Occurrences: 13

Context: ...   def check_device_map_is_respected(self, model, device_map):         for param_name, param in model.named_pa...

[View in documentation](test_modeling_common.py_docs.md)

### `device_type`

Occurrences: 8

Context: ...chitecture does not support attentions")          device_type, major, minor = get_device_properties()         i...

[View in documentation](test_modeling_common.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_common.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_common.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_common.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_common.py_docs.md)

### `different_weights`

Occurrences: 6

Context: ...as we set the same seed for each init             different_weights = []             from_pre_state = dict(model_from...

[View in documentation](test_modeling_common.py_docs.md)

### `dpt_hybrid`

Occurrences: 3

Context: ...tn, which             # is not supported for e.g. dpt_hybrid)             model = model_class(copy.deepcopy(co...

[View in documentation](test_modeling_common.py_docs.md)

### `ds_config`

Occurrences: 10

Context: ..._weights()   @contextmanager def _deepspeed_zero3(ds_config):     dschf = HfDeepSpeedConfig(ds_config)     tr...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_attention_mask`

Occurrences: 40

Context: ...       if not use_attention_mask:                 dummy_attention_mask = None             else:                 dummy_at...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_bool_masked_pos`

Occurrences: 2

Context: ..._mask, torch.zeros(mask_length)])                 dummy_bool_masked_pos = dummy_mask.expand(batch_size, -1).bool()       ...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_decoder_attention_mask`

Occurrences: 4

Context: ...uts_dict["decoder_input_ids"]                     dummy_decoder_attention_mask = inputs_dict["decoder_attention_mask"]          ...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_decoder_input_ids`

Occurrences: 5

Context: ...el.config.is_encoder_decoder:                     dummy_decoder_input_ids = inputs_dict["decoder_input_ids"]               ...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_input`

Occurrences: 14

Context: ...odel.save_pretrained(tmpdirname)                  dummy_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_inputs`

Occurrences: 5

Context: ... some do not specify their main input             dummy_inputs = {model.main_input_name: inputs_dict[model.main_...

[View in documentation](test_modeling_common.py_docs.md)

### `dummy_mask`

Occurrences: 6

Context: ...(model_eager.forward).parameters:                 dummy_mask = torch.ones((self.model_tester.num_masks,))     ...

[View in documentation](test_modeling_common.py_docs.md)

### `eager_output`

Occurrences: 2

Context: ...ager_outputs, (tuple, list)):                 for eager_output, exported_output in zip(eager_outputs, exported_o...

[View in documentation](test_modeling_common.py_docs.md)

### `eager_outputs`

Occurrences: 10

Context: ... for this model.")          def recursively_check(eager_outputs, exported_outputs):             is_tested = False...

[View in documentation](test_modeling_common.py_docs.md)

### `enable_flash`

Occurrences: 6

Context: ...            with sdpa_kernel(                     enable_flash=enable_kernels,                     enable_math=T...

[View in documentation](test_modeling_common.py_docs.md)

### `enable_kernels`

Occurrences: 12

Context: ...e '_no_attn_mask'}"         f"{'_sdpa_kernels' if enable_kernels else ''}",         # parameterization         *(d...

[View in documentation](test_modeling_common.py_docs.md)

### `enable_math`

Occurrences: 6

Context: ... enable_flash=enable_kernels,                     enable_math=True,                     enable_mem_efficient=en...

[View in documentation](test_modeling_common.py_docs.md)

### `enable_mem_efficient`

Occurrences: 6

Context: ...            enable_math=True,                     enable_mem_efficient=enable_kernels,                 ):               ...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_cloned_embeddings`

Occurrences: 4

Context: ...= model.get_position_embeddings()                 encoder_cloned_embeddings = encoder_model_embed.weight.clone()             ...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_hidden_states`

Occurrences: 5

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_input_ids`

Occurrences: 9

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_key_length`

Occurrences: 6

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_model_embed`

Occurrences: 7

Context: ... model.config.is_encoder_decoder:                 encoder_model_embed, decoder_model_embed = model.get_position_embeddi...

[View in documentation](test_modeling_common.py_docs.md)

### `encoder_seq_length`

Occurrences: 11

Context: ...el_tester, "decoder_seq_length", seq_len)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_common.py_docs.md)

### `end_logits`

Occurrences: 2

Context: ...Question Answering model returns start_logits and end_logits                 if model_class.__name__ in [     ...

[View in documentation](test_modeling_common.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...ce                 )                 inputs_dict["end_positions"] = torch.zeros(                     self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `exceptional_num_hidden_layers`

Occurrences: 2

Context: ...er class and approved by the reviewer) ⛔!         exceptional_num_hidden_layers = {             # TODO: There might be some way t...

[View in documentation](test_modeling_common.py_docs.md)

### `expected_missing`

Occurrences: 4

Context: ...nore_on_load_missing is None:                     expected_missing = set()                 else:                    ...

[View in documentation](test_modeling_common.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_common.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_common.py_docs.md)

### `exported_model`

Occurrences: 2

Context: ...)                  # Export model                 exported_model = torch.export.export(                     model,...

[View in documentation](test_modeling_common.py_docs.md)

### `exported_output`

Occurrences: 2

Context: ...(tuple, list)):                 for eager_output, exported_output in zip(eager_outputs, exported_outputs):         ...

[View in documentation](test_modeling_common.py_docs.md)

### `exported_outputs`

Occurrences: 6

Context: ....")          def recursively_check(eager_outputs, exported_outputs):             is_tested = False             if is...

[View in documentation](test_modeling_common.py_docs.md)

### `extra`

Occurrences: 1

Context: ...             # IMPORTANT Remove tied weights from extra missing: they are normally not warned as missing ...

[View in documentation](test_modeling_common.py_docs.md)

### `extra_missing`

Occurrences: 7

Context: ...eys = set(infos["missing_keys"])                  extra_missing = missing_keys - param_names                 # IM...

[View in documentation](test_modeling_common.py_docs.md)

### `extra_params`

Occurrences: 4

Context: ...asattr(model, base_model_prefix):                 extra_params = {k: v for k, v in model.named_parameters() if n...

[View in documentation](test_modeling_common.py_docs.md)

### `fa_model`

Occurrences: 10

Context: ...ture with other relevant auto classes             fa_model = model_class._from_config(                 confi...

[View in documentation](test_modeling_common.py_docs.md)

### `first_inputs`

Occurrences: 12

Context: ...t = main_input.to(torch.bfloat16)                 first_inputs = {model.main_input_name: main_input, "output_hid...

[View in documentation](test_modeling_common.py_docs.md)

### `first_k_dense_replace`

Occurrences: 1

Context: ... = config.get_text_config()         config_to_set.first_k_dense_replace = 1  # means that the first layer (idx 0) will be...

[View in documentation](test_modeling_common.py_docs.md)

### `flash_attention`

Occurrences: 1

Context: ...n_backend and not attn_implementation.startswith("flash_attention"):                 continue              config, ...

[View in documentation](test_modeling_common.py_docs.md)

### `flash_attn_can_dispatch_composite_models`

Occurrences: 3

Context: ...                _ = model(**inputs_dict)      def flash_attn_can_dispatch_composite_models(self, attn_implementation: str):         """     ...

[View in documentation](test_modeling_common.py_docs.md)

### `flash_attn_from_config`

Occurrences: 3

Context: ...)          assert not loss.isnan().any()      def flash_attn_from_config(self, attn_implementation: str, test_fwd_in_train...

[View in documentation](test_modeling_common.py_docs.md)

### `flash_attn_inference_equivalence`

Occurrences: 7

Context: ...)! It should have 1M max."             )      def flash_attn_inference_equivalence(         self, attn_implementation: str, padding_...

[View in documentation](test_modeling_common.py_docs.md)

### `flash_attn_test`

Occurrences: 8

Context: ...@require_kernels     @require_torch_gpu     @mark.flash_attn_test     @slow     @is_flaky()     def test_flash_attn...

[View in documentation](test_modeling_common.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...e)                 model.set_attn_implementation("flex_attention")                 self.assertTrue(model.config._a...

[View in documentation](test_modeling_common.py_docs.md)

### `floats_tensor`

Occurrences: 1

Context: ...   attn_mask[:, 0] = 1     return attn_mask   def floats_tensor(shape, scale=1.0, rng=None, name=None):     """Cr...

[View in documentation](test_modeling_common.py_docs.md)

### `forward_mock`

Occurrences: 2

Context: ...=checkpointing_layer.forward                 ) as forward_mock:                     torch.manual_seed(0)        ...

[View in documentation](test_modeling_common.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...                processed_inputs["noise"] = torch.from_numpy(noise)              # TODO: test gradients as wel...

[View in documentation](test_modeling_common.py_docs.md)

### `from_pre_state`

Occurrences: 2

Context: ...it             different_weights = []             from_pre_state = dict(model_from_pretrained.state_dict())       ...

[View in documentation](test_modeling_common.py_docs.md)

### `from_pretrained`

Occurrences: 48

Context: ...    try:                 model_sdpa = model_class.from_pretrained(**model_from_pretrained_kwargs, attn_implementati...

[View in documentation](test_modeling_common.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...  # need to test KV shared layer for both types: `full_attention` and `sliding_attention`             "BeitModelTe...

[View in documentation](test_modeling_common.py_docs.md)

### `get_config`

Occurrences: 1

Context: ...["hiera"]:             config = self.model_tester.get_config()             mask_spatial_shape = [             ...

[View in documentation](test_modeling_common.py_docs.md)

### `get_default_device`

Occurrences: 1

Context: ...h_device, index=0)         default_device = torch.get_default_device()         for model_class in self.all_model_class...

[View in documentation](test_modeling_common.py_docs.md)

### `get_device_properties`

Occurrences: 3

Context: ...ers.testing_utils import (     CaptureLogger,     get_device_properties,     hub_retry,     is_flaky,     require_acceler...

[View in documentation](test_modeling_common.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...vice)              model_embed_pre_resize = model.get_input_embeddings()             type_model_embed_pre_resize = type(...

[View in documentation](test_modeling_common.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...ab_size=10)                      logger = logging.get_logger("transformers.modeling_utils")                   ...

[View in documentation](test_modeling_common.py_docs.md)

### `get_output_embeddings`

Occurrences: 5

Context: ...embeddings -> leave test                 if model.get_output_embeddings() is None:                     continue          ...

[View in documentation](test_modeling_common.py_docs.md)

### `get_position_embeddings`

Occurrences: 6

Context: ... encoder_model_embed, decoder_model_embed = model.get_position_embeddings()                 encoder_cloned_embeddings = enc...

[View in documentation](test_modeling_common.py_docs.md)

### `get_text_config`

Occurrences: 19

Context: ...del.eval()              model_vocab_size = config.get_text_config().vocab_size             # Retrieve the embedding...

[View in documentation](test_modeling_common.py_docs.md)

### `get_values`

Occurrences: 32

Context: ..._weight_keys from transformers.models.auto import get_values from transformers.models.auto.modeling_auto impor...

[View in documentation](test_modeling_common.py_docs.md)

### `global_rng`

Occurrences: 3

Context: ... are not valid: {unused_entries}"             )   global_rng = random.Random()   def ids_tensor(shape, vocab_s...

[View in documentation](test_modeling_common.py_docs.md)

### `gpt_bigcode`

Occurrences: 1

Context: ...  "dpr",                 "eomt",                 "gpt_bigcode",                 "jamba",                 "kosmo...

[View in documentation](test_modeling_common.py_docs.md)

### `grad_expected_params`

Occurrences: 3

Context: ...s                 loss.backward()                 grad_expected_params = [(n, p) for n, p in model.named_parameters() if...

[View in documentation](test_modeling_common.py_docs.md)

### `gradient_checkpointing`

Occurrences: 17

Context: ...ing:                 continue              config.gradient_checkpointing = True             model = model_class(copy.deepc...

[View in documentation](test_modeling_common.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 2

Context: ...          # check disable works             model.gradient_checkpointing_disable()             self.assertFalse(model.is_gradient_...

[View in documentation](test_modeling_common.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 3

Context: ...           # check enable works             model.gradient_checkpointing_enable()             self.assertTrue(model.is_gradient_c...

[View in documentation](test_modeling_common.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 5

Context: ...  def check_training_gradient_checkpointing(self, gradient_checkpointing_kwargs=None):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_common.py_docs.md)

### `group`

Occurrences: 11

Context: ...SE):             addition_year = int(match_object.group(1))          for model_class in self.all_model_cl...

[View in documentation](test_modeling_common.py_docs.md)

### `has_attentions`

Occurrences: 24

Context: ...ction from the namespace.     """     if not self.has_attentions:         self.skipTest(reason="Model architecture...

[View in documentation](test_modeling_common.py_docs.md)

### `has_fa`

Occurrences: 3

Context: ...tion == attn_implementation)                      has_fa = False                     for name, submodule i...

[View in documentation](test_modeling_common.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...-config, thus we check for `Noneness`             head_dim = None             if hasattr(config, "head_dim")...

[View in documentation](test_modeling_common.py_docs.md)

### `head_module`

Occurrences: 3

Context: ...        ):                             head_name, head_module = next(                                 (name, mo...

[View in documentation](test_modeling_common.py_docs.md)

### `head_name`

Occurrences: 3

Context: ...                   ):                             head_name, head_module = next(                             ...

[View in documentation](test_modeling_common.py_docs.md)

### `hf_device_map`

Occurrences: 6

Context: ...heck_device_map_is_respected(new_model, new_model.hf_device_map)                 torch.manual_seed(0)            ...

[View in documentation](test_modeling_common.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...ug somewhere.                 if hasattr(config, "hidden_dropout_prob"):                     config.hidden_dropout_prob...

[View in documentation](test_modeling_common.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...),                 [seq_length, self.model_tester.hidden_size],             )              if config.is_encoder...

[View in documentation](test_modeling_common.py_docs.md)

### `hidden_states`

Occurrences: 25

Context: ...["language_model_outputs"]                 key = "hidden_states" if "hidden_states" in outputs_eager else "decode...

[View in documentation](test_modeling_common.py_docs.md)

### `hidden_states_no_chunk`

Occurrences: 2

Context: ...rch_device)             model.eval()              hidden_states_no_chunk = model(**self._prepare_for_class(inputs_dict, mo...

[View in documentation](test_modeling_common.py_docs.md)

### `hidden_states_with_chunk`

Occurrences: 2

Context: ...rch_device)             model.eval()              hidden_states_with_chunk = model(**self._prepare_for_class(inputs_dict, mo...

[View in documentation](test_modeling_common.py_docs.md)

### `https`

Occurrences: 7

Context: ...lass to not break future tests             # from https://stackoverflow.com/questions/9541025/how-to-copy...

[View in documentation](test_modeling_common.py_docs.md)

### `hub_retry`

Occurrences: 3

Context: ...    CaptureLogger,     get_device_properties,     hub_retry,     is_flaky,     require_accelerate,     requir...

[View in documentation](test_modeling_common.py_docs.md)

### `id_tensor_storage`

Occurrences: 3

Context: ...e_dict     from transformers.pytorch_utils import id_tensor_storage  if is_deepspeed_available():     import deepspee...

[View in documentation](test_modeling_common.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ismatch", cl.out)                     input_ids = ids_tensor((2, 8), 10)                     new_model_without...

[View in documentation](test_modeling_common.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 5

Context: ...ir)                     # Fails when we don't set ignore_mismatched_sizes=True                     with self.assertRaises(R...

[View in documentation](test_modeling_common.py_docs.md)

### `image_attention_mask`

Occurrences: 1

Context: ...fics currently (transformers==4.39.1) requires an image_attention_mask input")             if config.model_type == "sam"...

[View in documentation](test_modeling_common.py_docs.md)

### `image_grid_thw`

Occurrences: 1

Context: ...est break w/ pixel values                     if "image_grid_thw" in inputs_dict:                         continue...

[View in documentation](test_modeling_common.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...             num_patches = int((self.model_tester.image_size // self.model_tester.patch_size) ** 2)           ...

[View in documentation](test_modeling_common.py_docs.md)

### `image_tower`

Occurrences: 1

Context: ...                 vision_model_names = {"visual", "image_tower", "vision_tower", "vision_model"}                ...

[View in documentation](test_modeling_common.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ... = _mock_init_weights             base_class_copy.init_weights = _mock_all_init_weights              model = mod...

[View in documentation](test_modeling_common.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...:         if "_range" in key or "_std" in key or "initializer_factor" in key or "layer_scale" in key:             seta...

[View in documentation](test_modeling_common.py_docs.md)

### `input_data_batch_size`

Occurrences: 11

Context: ...r, "text_encoder")             ):                 input_data_batch_size = batch_size * self.model_tester.num_codebooks   ...

[View in documentation](test_modeling_common.py_docs.md)

### `input_ids`

Occurrences: 32

Context: ...m size of the vocabulary             inputs_dict["input_ids"].clamp_(max=model_vocab_size - 15 - 1)          ...

[View in documentation](test_modeling_common.py_docs.md)

### `inputs_dict`

Occurrences: 168

Context: ..._class in self.all_model_classes:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_common.py_docs.md)

### `inputs_dict_class`

Occurrences: 12

Context: ...es is None:                 continue              inputs_dict_class = self._prepare_for_class(inputs_dict, model_clas...

[View in documentation](test_modeling_common.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ...gnature(model.forward).parameters             if "inputs_embeds" not in model_forward_args:                 self....

[View in documentation](test_modeling_common.py_docs.md)

### `inspect`

Occurrences: 10

Context: ...he License. import collections import copy import inspect import math import os import os.path import rando...

[View in documentation](test_modeling_common.py_docs.md)

### `instances`

Occurrences: 1

Context: ...e same config                             # class instances, we need to check against a list of matching clas...

[View in documentation](test_modeling_common.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...ENERATION_CONFIG_NAME,     SAFE_WEIGHTS_NAME,     is_accelerate_available,     is_torch_bf16_available_on_device,     is_to...

[View in documentation](test_modeling_common.py_docs.md)

### `is_classication_model`

Occurrences: 2

Context: ...FICATION_MAPPING_NAMES,             ]             is_classication_model = any(model_class.__name__ in get_values(mapping)...

[View in documentation](test_modeling_common.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ... transformers.integrations.deepspeed import (     is_deepspeed_available,     is_deepspeed_zero3_enabled,     unset_hf_dee...

[View in documentation](test_modeling_common.py_docs.md)

### `is_encoder_decoder`

Occurrences: 31

Context: ...icgenMelodyForConditionalGeneration":             is_encoder_decoder = True         else:             is_encoder_decod...

[View in documentation](test_modeling_common.py_docs.md)

### `is_flaky`

Occurrences: 7

Context: ...er,     get_device_properties,     hub_retry,     is_flaky,     require_accelerate,     require_bitsandbytes...

[View in documentation](test_modeling_common.py_docs.md)

### `is_floating_point`

Occurrences: 4

Context: ...rocessed_inputs.items():                 if torch.is_floating_point(value):                     value = value.to(dtyp...

[View in documentation](test_modeling_common.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 7

Context: ...epcopy(config))             self.assertTrue(model.is_gradient_checkpointing)      def test_gradient_checkpointing_enable_disa...

[View in documentation](test_modeling_common.py_docs.md)

### `is_padding_right`

Occurrences: 2

Context: ... = dummy_attention_mask.shape[0]                  is_padding_right = dummy_attention_mask[:, -1].sum().item() != bat...

[View in documentation](test_modeling_common.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...k, v in inputs_dict.items():             if torch.is_tensor(v):                 inputs_dict[k] = v.to(0)     ...

[View in documentation](test_modeling_common.py_docs.md)

### `is_tested`

Occurrences: 12

Context: ...eck(eager_outputs, exported_outputs):             is_tested = False             if isinstance(eager_outputs, ...

[View in documentation](test_modeling_common.py_docs.md)

### `is_tied_key`

Occurrences: 3

Context: ...     for key in tied_weight_keys:                 is_tied_key = any(re.search(key, p) for group in tied_params ...

[View in documentation](test_modeling_common.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...g,     PreTrainedConfig,     PreTrainedModel,     is_torch_available,     logging,     set_seed, ) from transformers.i...

[View in documentation](test_modeling_common.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...ng_kwargs=None):         if not self.model_tester.is_training:             self.skipTest(reason="ModelTester is...

[View in documentation](test_modeling_common.py_docs.md)

### `is_weight`

Occurrences: 2

Context: ...     _get_parameter_tp_plan(param, {pattern: ""}, is_weight=True) is not None for param in param_names       ...

[View in documentation](test_modeling_common.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_common.py_docs.md)

### `keys_to_ignore`

Occurrences: 5

Context: ...t(state_dict_saved, strict=False)                 keys_to_ignore = set(model._keys_to_ignore_on_save)             ...

[View in documentation](test_modeling_common.py_docs.md)

### `kwargs_param`

Occurrences: 3

Context: ..." in parameters:             return True          kwargs_param = parameters.get("kwargs")         if kwargs_para...

[View in documentation](test_modeling_common.py_docs.md)

### `language_model`

Occurrences: 1

Context: ..._model"}                 language_model_names = {"language_model", "model", "text_model"}                 vision_m...

[View in documentation](test_modeling_common.py_docs.md)

### `language_model_name`

Occurrences: 3

Context: ... if hasattr(model_sdpa, name)][0]                 language_model_name = [name for name in language_model_names if hasat...

[View in documentation](test_modeling_common.py_docs.md)

### `language_model_names`

Occurrences: 2

Context: ..., "vision_tower", "vision_model"}                 language_model_names = {"language_model", "model", "text_model"}      ...

[View in documentation](test_modeling_common.py_docs.md)

### `language_model_outputs`

Occurrences: 3

Context: ...                 key = "logits"             elif "language_model_outputs" in outputs_eager and "blip" in model_class.__nam...

[View in documentation](test_modeling_common.py_docs.md)

### `language_model_sdpa`

Occurrences: 3

Context: ...tr(model_sdpa, vision_model_name)                 language_model_sdpa = getattr(model_sdpa, language_model_name)       ...

[View in documentation](test_modeling_common.py_docs.md)

### `layer_attention`

Occurrences: 5

Context: ...utput_attentions=True).attentions             for layer_attention, layer_type in zip(attentions, layer_types):     ...

[View in documentation](test_modeling_common.py_docs.md)

### `layer_scale`

Occurrences: 1

Context: ... "_std" in key or "initializer_factor" in key or "layer_scale" in key:             setattr(configs_no_init, key...

[View in documentation](test_modeling_common.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...True).attentions             for layer_attention, layer_type in zip(attentions, layer_types):                 ...

[View in documentation](test_modeling_common.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...onfig.to_diff_dict()             config_dict.pop("layer_types", None)             config_dict.pop("rope_paramet...

[View in documentation](test_modeling_common.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...mport safe_open     from safetensors.torch import load_file as safe_load_file     from safetensors.torch impo...

[View in documentation](test_modeling_common.py_docs.md)

### `load_result`

Occurrences: 5

Context: ...the checkpointing API in Trainer.                 load_result = model.load_state_dict(state_dict_saved, strict=...

[View in documentation](test_modeling_common.py_docs.md)

### `load_state_dict`

Occurrences: 4

Context: ..._plan     from transformers.modeling_utils import load_state_dict     from transformers.pytorch_utils import id_ten...

[View in documentation](test_modeling_common.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ...trained(temp_dir_name)                     model, loading_info = model_class.from_pretrained(temp_dir_name, outp...

[View in documentation](test_modeling_common.py_docs.md)

### `logits_eager`

Occurrences: 14

Context: ... TODO: rename logits -> hidden_states             logits_eager = outputs_eager[key]             logits_sdpa = ou...

[View in documentation](test_modeling_common.py_docs.md)

### `logits_per_image`

Occurrences: 4

Context: ...ates" in outputs                     else outputs.logits_per_image                     if not model.config.is_encode...

[View in documentation](test_modeling_common.py_docs.md)

### `logits_per_text`

Occurrences: 3

Context: ... = model_sdpa(**prepared_inputs)              if "logits_per_text" in outputs_eager:                 key = "logits_...

[View in documentation](test_modeling_common.py_docs.md)

### `logits_sdpa`

Occurrences: 12

Context: ...    logits_eager = outputs_eager[key]             logits_sdpa = outputs_sdpa[key]              if key in ["visi...

[View in documentation](test_modeling_common.py_docs.md)

### `main_input`

Occurrences: 8

Context: ...rst inputs without attention mask                 main_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_common.py_docs.md)

### `main_input_name`

Occurrences: 14

Context: ...ed_inputs = {}             processed_inputs[model.main_input_name] = inputs_dict[model.main_input_name]            ...

[View in documentation](test_modeling_common.py_docs.md)

### `manual_seed`

Occurrences: 16

Context: ...= math.prod(mask_spatial_shape)             torch.manual_seed(0)             inputs_dict["noise"] = torch.rand(...

[View in documentation](test_modeling_common.py_docs.md)

### `mark`

Occurrences: 21

Context: ...meterized import parameterized from pytest import mark  from transformers import (     AutoModel,     Au...

[View in documentation](test_modeling_common.py_docs.md)

### `mark_dynamic`

Occurrences: 2

Context: ...e setting `dynamic=None` and using `torch._dynamo.mark_dynamic()`                 # on input tensors will be req...

[View in documentation](test_modeling_common.py_docs.md)

### `mark_static_address`

Occurrences: 1

Context: ... an existing cache with Hybrid, as `torch._dynamo.mark_static_address` "                     "is a forbidden call."    ...

[View in documentation](test_modeling_common.py_docs.md)

### `mask_length`

Occurrences: 6

Context: ...additional token (like class) we define a custom `mask_length`                 if hasattr(self.model_tester, "m...

[View in documentation](test_modeling_common.py_docs.md)

### `mask_spatial_shape`

Occurrences: 2

Context: ...nfig = self.model_tester.get_config()             mask_spatial_shape = [                 i // s // ms for i, s, ms in ...

[View in documentation](test_modeling_common.py_docs.md)

### `masked_unit_size`

Occurrences: 1

Context: ...ip(config.image_size, config.patch_stride, config.masked_unit_size)             ]             num_windows = math.pro...

[View in documentation](test_modeling_common.py_docs.md)

### `match_object`

Occurrences: 2

Context: ...not find it, set it to 0 (i.e. oldest)         if match_object := re.search(r"^# Copyright (\d{4})", source_code...

[View in documentation](test_modeling_common.py_docs.md)

### `matching_sub_configs`

Occurrences: 4

Context: ...l_internal = submodule.config                     matching_sub_configs = []                     for subconfig_key in sub...

[View in documentation](test_modeling_common.py_docs.md)

### `math`

Occurrences: 2

Context: ...ort collections import copy import inspect import math import os import os.path import random import re ...

[View in documentation](test_modeling_common.py_docs.md)

### `max_diff`

Occurrences: 4

Context: ...       for key in state_dict:                     max_diff = torch.max(                         state_dict()...

[View in documentation](test_modeling_common.py_docs.md)

### `max_gpu_sizes`

Occurrences: 4

Context: ...plits of sizes to make sure it works.             max_gpu_sizes = [int(p * model_size) for p in self.model_split_...

[View in documentation](test_modeling_common.py_docs.md)

### `max_memory`

Occurrences: 15

Context: ...lit_percents[0] * model_size)                     max_memory = {0: max_size, "cpu": max_size}                 ...

[View in documentation](test_modeling_common.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ... False:                 model.eval()              max_position_embeddings = config.max_position_embeddings              # R...

[View in documentation](test_modeling_common.py_docs.md)

### `max_size`

Occurrences: 13

Context: ...elf.assertRaises(ValueError):                     max_size = int(self.model_split_percents[0] * model_size) ...

[View in documentation](test_modeling_common.py_docs.md)

### `mean_relative_diff`

Occurrences: 2

Context: ...       if np.mean(results) < 0.8:                 mean_relative_diff = ((logits_sdpa - logits_eager).abs() / (logits_e...

[View in documentation](test_modeling_common.py_docs.md)

### `meta`

Occurrences: 9

Context: ...tate dict will force all weights to be moved from meta to cpu, then be initialized             # by _ini...

[View in documentation](test_modeling_common.py_docs.md)

### `mismatched_module`

Occurrences: 2

Context: ...                         if not any(k1.startswith(mismatched_module) for mismatched_module in mismatched_modules):   ...

[View in documentation](test_modeling_common.py_docs.md)

### `mismatched_modules`

Occurrences: 2

Context: ...ear layers using `num_labels`                     mismatched_modules = [name for name, module in top_linear_modules if...

[View in documentation](test_modeling_common.py_docs.md)

### `missed_missing`

Occurrences: 6

Context: ...tied_params}",                 )                  missed_missing = param_names - missing_keys                 # Re...

[View in documentation](test_modeling_common.py_docs.md)

### `missing_keys`

Occurrences: 10

Context: ...sertTrue(                         len(load_result.missing_keys) == 0 or set(load_result.missing_keys) == keys_to...

[View in documentation](test_modeling_common.py_docs.md)

### `mlp_only_layers`

Occurrences: 1

Context: ... above but for Ernie 4.5...         config_to_set.mlp_only_layers = [0]  # same but for qwens          for model_cl...

[View in documentation](test_modeling_common.py_docs.md)

### `model_batched_output`

Occurrences: 8

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_class`

Occurrences: 296

Context: ...       return False         return False      for model_class in self.all_model_classes:         config, inputs...

[View in documentation](test_modeling_common.py_docs.md)

### `model_config`

Occurrences: 6

Context: ...ing the _attn_implementation in-place             model_config = copy.deepcopy(config)             # Set eager e...

[View in documentation](test_modeling_common.py_docs.md)

### `model_dtype`

Occurrences: 2

Context: ...mpdirname, torch_dtype=dtype)                     model_dtype = model_class.from_pretrained(tmpdirname, dtype=d...

[View in documentation](test_modeling_common.py_docs.md)

### `model_eager`

Occurrences: 22

Context: ...o(torch_device)              try:                 model_eager = deepcopy(model_sdpa)                 model_eage...

[View in documentation](test_modeling_common.py_docs.md)

### `model_embed`

Occurrences: 37

Context: ....weight.clone()             else:                 model_embed = model.get_position_embeddings()                ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_embed_pre_resize`

Occurrences: 2

Context: ...              model.to(torch_device)              model_embed_pre_resize = model.get_input_embeddings()             type_m...

[View in documentation](test_modeling_common.py_docs.md)

### `model_fa`

Occurrences: 6

Context: ...assertRaises(ValueError):                         model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_forward_args`

Occurrences: 4

Context: ...rch_device)             model.eval()              model_forward_args = inspect.signature(model.forward).parameters    ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_from_config`

Occurrences: 3

Context: ...ke all weights into account correctly             model_from_config = model_class(copy.deepcopy(config)).eval()      ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_from_pretrained`

Occurrences: 5

Context: ...ized             # by _init_weights()             model_from_pretrained = model_class.from_pretrained(None, config=config...

[View in documentation](test_modeling_common.py_docs.md)

### `model_from_pretrained_kwargs`

Occurrences: 5

Context: ...    model.save_pretrained(tmpdirname)             model_from_pretrained_kwargs = {                 "pretrained_model_name_or_pat...

[View in documentation](test_modeling_common.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...rd pass when deepspeed is enabled                 model_inputs = self._prepare_for_class(inputs_dict, model_clas...

[View in documentation](test_modeling_common.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...ecursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batched_object, ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...Tensor):                 model_batched_output = {"model_output": model_batched_output}                 model_row...

[View in documentation](test_modeling_common.py_docs.md)

### `model_reloaded`

Occurrences: 12

Context: ...th self.subTest(model_class):                     model_reloaded, infos = model_class.from_pretrained(d, output_lo...

[View in documentation](test_modeling_common.py_docs.md)

### `model_row_output`

Occurrences: 6

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              if isins...

[View in documentation](test_modeling_common.py_docs.md)

### `model_sdpa`

Occurrences: 20

Context: ...ave a shared API             try:                 model_sdpa = model_class.from_pretrained(**model_from_pretra...

[View in documentation](test_modeling_common.py_docs.md)

### `model_signature`

Occurrences: 2

Context: ...odel_class in self.all_model_classes:             model_signature = inspect.signature(getattr(model_class, "forward...

[View in documentation](test_modeling_common.py_docs.md)

### `model_size`

Occurrences: 12

Context: ..._output = model(**inputs_dict_class)              model_size = compute_module_sizes(model)[""]             wit...

[View in documentation](test_modeling_common.py_docs.md)

### `model_split_percents`

Occurrences: 6

Context: ...s_attentions = True     _is_composite = False     model_split_percents = [0.5, 0.7, 0.9]      # Note: for all mixins tha...

[View in documentation](test_modeling_common.py_docs.md)

### `model_tester`

Occurrences: 144

Context: ...model_classes:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         se...

[View in documentation](test_modeling_common.py_docs.md)

### `model_tied`

Occurrences: 7

Context: ...repare_config_and_inputs_for_common()             model_tied = model_class(config)             with tempfile.T...

[View in documentation](test_modeling_common.py_docs.md)

### `model_torch_dtype`

Occurrences: 2

Context: ...rch.bfloat16, torch.float32]:                     model_torch_dtype = model_class.from_pretrained(tmpdirname, torch_d...

[View in documentation](test_modeling_common.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...GradientCheckpointingLayer.             if config.model_type not in ["clvp", "clvp_decoder"]:                 ...

[View in documentation](test_modeling_common.py_docs.md)

### `model_vocab_size`

Occurrences: 30

Context: ... False:                 model.eval()              model_vocab_size = config.get_text_config().vocab_size            ...

[View in documentation](test_modeling_common.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...o import get_values from transformers.models.auto.modeling_auto import (     MODEL_FOR_AUDIO_CLASSIFICATION_MAPPI...

[View in documentation](test_modeling_common.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...   unset_hf_deepspeed_config, ) from transformers.modeling_layers import GradientCheckpointingLayer from transforme...

[View in documentation](test_modeling_common.py_docs.md)

### `modeling_utils`

Occurrences: 6

Context: ...port GradientCheckpointingLayer from transformers.modeling_utils import _get_tied_weight_keys from transformers.mo...

[View in documentation](test_modeling_common.py_docs.md)

### `models_equal`

Occurrences: 8

Context: ...e first part of the embedding matrix.             models_equal = True              if model.config.is_encoder_de...

[View in documentation](test_modeling_common.py_docs.md)

### `modifier_rank`

Occurrences: 4

Context: ...speed.zero.GatheredParameters(model_embed.weight, modifier_rank=None):                     old_embeddings_mean = ...

[View in documentation](test_modeling_common.py_docs.md)

### `module_names`

Occurrences: 2

Context: ...for name, _ in model.named_buffers()}             module_names = {name for name, _ in model.named_modules()}    ...

[View in documentation](test_modeling_common.py_docs.md)

### `moe_layer_start_index`

Occurrences: 1

Context: ...dx 0) will be MLP, then MoE         config_to_set.moe_layer_start_index = 1  # same as above but for Ernie 4.5...        ...

[View in documentation](test_modeling_common.py_docs.md)

### `mrope_section`

Occurrences: 4

Context: ...              and len(config.rope_parameters.get("mrope_section", [])) > 0             ):                 scaling...

[View in documentation](test_modeling_common.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...         problem_types = [             {"title": "multi_label_classification", "num_labels": 2, "dtype": torch.float},        ...

[View in documentation](test_modeling_common.py_docs.md)

### `named_buffers`

Occurrences: 5

Context: ...er_names = {name for name, _ in model_from_config.named_buffers()}             different_weights = [k for k in di...

[View in documentation](test_modeling_common.py_docs.md)

### `named_children`

Occurrences: 4

Context: ...     (name, module) for name, module in new_model.named_children() if isinstance(module, nn.Linear)               ...

[View in documentation](test_modeling_common.py_docs.md)

### `named_modules`

Occurrences: 12

Context: ...ointing set to True             for n, m in model.named_modules():                 if hasattr(m, "gradient_checkp...

[View in documentation](test_modeling_common.py_docs.md)

### `named_parameters`

Occurrences: 18

Context: ...ghts(self, module):     for name, param in module.named_parameters(recurse=False):         # Use the first letter of...

[View in documentation](test_modeling_common.py_docs.md)

### `nan_mask`

Occurrences: 3

Context: ...     if key == "logits_per_text":                 nan_mask = torch.isnan(logits_eager)                 logit...

[View in documentation](test_modeling_common.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 1

Context: ...get it work after change `num_hidden_layers` and `neck_hidden_sizes`             # Nothing we can't do             "G...

[View in documentation](test_modeling_common.py_docs.md)

### `new_bias_mean`

Occurrences: 3

Context: ...s.data[:-10], axis=0)                             new_bias_mean = torch.mean(output_embeds.bias.data[-10:], axis=...

[View in documentation](test_modeling_common.py_docs.md)

### `new_config`

Occurrences: 4

Context: ...fig_dict.pop("rope_parameters", None)             new_config = config.__class__(**config_dict)             # W...

[View in documentation](test_modeling_common.py_docs.md)

### `new_embeddings_mean`

Occurrences: 9

Context: ...weight.data[:-10, :], axis=0)                     new_embeddings_mean = torch.mean(model_embed.weight.data[-10:, :], ax...

[View in documentation](test_modeling_common.py_docs.md)

### `new_input_embedding_layer`

Occurrences: 3

Context: ...et_input_embeddings(), nn.Embedding)              new_input_embedding_layer = nn.Embedding(10, 10)             model.set_inpu...

[View in documentation](test_modeling_common.py_docs.md)

### `new_model`

Occurrences: 45

Context: ...     state_dict = model.state_dict()              new_model = model_class.from_pretrained(                 pr...

[View in documentation](test_modeling_common.py_docs.md)

### `new_model_vocab_size`

Occurrences: 15

Context: ...ken_embeddings(model_vocab_size + 10)             new_model_vocab_size = model.config.get_text_config().vocab_size      ...

[View in documentation](test_modeling_common.py_docs.md)

### `new_model_without_prefix`

Occurrences: 5

Context: ...sertRaises(RuntimeError):                         new_model_without_prefix = AutoModel.from_pretrained(tmp_dir, vocab_size=1...

[View in documentation](test_modeling_common.py_docs.md)

### `new_output`

Occurrences: 16

Context: ...             torch.manual_seed(0)                 new_output = new_model(**inputs_dict_class)                 ...

[View in documentation](test_modeling_common.py_docs.md)

### `new_params`

Occurrences: 2

Context: ..._close(p1, p2, msg=f"failed on {k}")              new_params = dict(new_model.named_parameters())             ...

[View in documentation](test_modeling_common.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ..., state_dict=state_dict             )             new_state_dict = new_model.state_dict()             assert state...

[View in documentation](test_modeling_common.py_docs.md)

### `no_grad`

Occurrences: 17

Context: ... well (& for FA2 as well!)             with torch.no_grad():                 with sdpa_kernel(             ...

[View in documentation](test_modeling_common.py_docs.md)

### `no_init_subconfig`

Occurrences: 2

Context: ..._init, key, None), PreTrainedConfig):             no_init_subconfig = _config_zero_init(getattr(configs_no_init, key)...

[View in documentation](test_modeling_common.py_docs.md)

### `non_zero_grads_gradcp`

Occurrences: 2

Context: ...ment that needs special handling.                 non_zero_grads_gradcp = {n for n, p in grad_expected_params if p.grad.a...

[View in documentation](test_modeling_common.py_docs.md)

### `non_zero_grads_normal`

Occurrences: 2

Context: ...rameters() if p.grad is not None]                 non_zero_grads_normal = {n for n, p in grad_expected_params if p.grad.a...

[View in documentation](test_modeling_common.py_docs.md)

### `nonpersistent_buffers`

Occurrences: 2

Context: ...n model_reloaded.named_buffers()]                 nonpersistent_buffers = {n for n in buffers if n not in model_reloaded....

[View in documentation](test_modeling_common.py_docs.md)

### `not_pad_token_id`

Occurrences: 2

Context: ...e sure no padding is in input ids                 not_pad_token_id = pad_token_id + 1 if max(0, pad_token_id - 1) ==...

[View in documentation](test_modeling_common.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...ape[-4:]),                     [self.model_tester.num_attention_heads, encoder_seq_length, chunk_length, encoder_key_le...

[View in documentation](test_modeling_common.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...ATION_MAPPING_NAMES):                 batch_size, num_channels, height, width = inputs_dict["pixel_values"].shap...

[View in documentation](test_modeling_common.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...   k: v.unsqueeze(1).expand(-1, self.model_tester.num_choices, -1).contiguous()                 if isinstance(v...

[View in documentation](test_modeling_common.py_docs.md)

### `num_codebooks`

Occurrences: 4

Context: ...)                 and hasattr(self.model_tester, "num_codebooks")                 and not hasattr(model_eager, "t...

[View in documentation](test_modeling_common.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_common.py_docs.md)

### `num_hidden_layers`

Occurrences: 17

Context: ...hybrid.py`: not able to get it work after change `num_hidden_layers` and `neck_hidden_sizes`             # Nothing we...

[View in documentation](test_modeling_common.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_common.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...         {"title": "multi_label_classification", "num_labels": 2, "dtype": torch.float},             {"title":...

[View in documentation](test_modeling_common.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...       dummy_mask = torch.ones((self.model_tester.num_masks,))                  # In case of additional token...

[View in documentation](test_modeling_common.py_docs.md)

### `num_parameters`

Occurrences: 1

Context: ....deepcopy(config))             num_params = model.num_parameters()             assert num_params < 1000000, (     ...

[View in documentation](test_modeling_common.py_docs.md)

### `num_params`

Occurrences: 3

Context: ... = model_class(copy.deepcopy(config))             num_params = model.num_parameters()             assert num_p...

[View in documentation](test_modeling_common.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...                np.random.seed(2)                 num_patches = int((self.model_tester.image_size // self.model...

[View in documentation](test_modeling_common.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...onfig.masked_unit_size)             ]             num_windows = math.prod(mask_spatial_shape)             torch...

[View in documentation](test_modeling_common.py_docs.md)

### `numpy`

Occurrences: 3

Context: ... contextmanager from copy import deepcopy  import numpy as np import pytest from packaging import version...

[View in documentation](test_modeling_common.py_docs.md)

### `observed_main_input_name`

Occurrences: 2

Context: ...the name of the argument after `self`             observed_main_input_name = list(model_signature.parameters.keys())[1]     ...

[View in documentation](test_modeling_common.py_docs.md)

### `offload_folder`

Occurrences: 1

Context: ...mp_dir, device_map="auto", max_memory=max_memory, offload_folder=tmp_dir                 )                  self.c...

[View in documentation](test_modeling_common.py_docs.md)

### `offload_param`

Occurrences: 2

Context: ...": {                 "stage": 3,                 "offload_param": {"device": "cpu", "pin_memory": True},         ...

[View in documentation](test_modeling_common.py_docs.md)

### `old_bias_mean`

Occurrences: 3

Context: ... modifier_rank=None):                             old_bias_mean = torch.mean(output_embeds.bias.data[:-10], axis=...

[View in documentation](test_modeling_common.py_docs.md)

### `old_embeddings_mean`

Occurrences: 9

Context: ....weight, modifier_rank=None):                     old_embeddings_mean = torch.mean(model_embed.weight.data[:-10, :], ax...

[View in documentation](test_modeling_common.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...on_mask = inputs_dict.get("attention_mask", torch.ones_like(dummy_input))                 batch_size = dummy_...

[View in documentation](test_modeling_common.py_docs.md)

### `original_config`

Occurrences: 18

Context: ...eed_forward_chunking(self):         (             original_config,             inputs_dict,         ) = self.model_...

[View in documentation](test_modeling_common.py_docs.md)

### `original_initialize_weights`

Occurrences: 3

Context: ...he seed for composite models as well)             original_initialize_weights = PreTrainedModel._initialize_weights            ...

[View in documentation](test_modeling_common.py_docs.md)

### `os.path`

Occurrences: 8

Context: ... copy import inspect import math import os import os.path import random import re import tempfile import un...

[View in documentation](test_modeling_common.py_docs.md)

### `others`

Occurrences: 1

Context: ..., True, torch.bfloat16): 3e-2,  # (different from others)             ("cuda", True, torch.float16): 5e-3,...

[View in documentation](test_modeling_common.py_docs.md)

### `out_embeds`

Occurrences: 3

Context: ...t_ids=input_ids, **inputs)[0]                     out_embeds = model(inputs_embeds=inputs_embeds, **inputs)[0]...

[View in documentation](test_modeling_common.py_docs.md)

### `out_features`

Occurrences: 1

Context: ... for name, module in top_linear_modules if module.out_features == 42]                     old = dict(model.named...

[View in documentation](test_modeling_common.py_docs.md)

### `out_ids`

Occurrences: 3

Context: ...        with torch.no_grad():                     out_ids = model(input_ids=input_ids, **inputs)[0]        ...

[View in documentation](test_modeling_common.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...4,  # BeitForSemanticSegmentation requires config.out_indices to be a list of 4 integers             "ZambaMode...

[View in documentation](test_modeling_common.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ncoder_key_length],                 )             out_len = len(outputs)              if self.is_encoder_de...

[View in documentation](test_modeling_common.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ..._kernels in (True, False)     # Extra test case: `output_attentions=True` has special attention mask handling and sdp...

[View in documentation](test_modeling_common.py_docs.md)

### `output_embeds`

Occurrences: 20

Context: ...ocab_size, model_vocab_size + 10)                 output_embeds = model.get_output_embeddings()                 s...

[View in documentation](test_modeling_common.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...": dummy_attention_mask,                         "output_hidden_states": True,                     }                 )  ...

[View in documentation](test_modeling_common.py_docs.md)

### `output_loading_info`

Occurrences: 4

Context: ...info = model_class.from_pretrained(temp_dir_name, output_loading_info=True)                     self.assertGreater(len(...

[View in documentation](test_modeling_common.py_docs.md)

### `output_model_file`

Occurrences: 2

Context: ...model.save_pretrained(tmpdirname)                 output_model_file = os.path.join(tmpdirname, SAFE_WEIGHTS_NAME)    ...

[View in documentation](test_modeling_common.py_docs.md)

### `outputs_eager`

Occurrences: 11

Context: ...items()                     }                     outputs_eager = model_eager(**prepared_inputs)                 ...

[View in documentation](test_modeling_common.py_docs.md)

### `outputs_magnitude`

Occurrences: 3

Context: ...s with maximal values around 3.0/4.0.             outputs_magnitude = float(                 (torch.max(logits_sdpa.a...

[View in documentation](test_modeling_common.py_docs.md)

### `outputs_sdpa`

Occurrences: 4

Context: ...odel_eager(**prepared_inputs)                     outputs_sdpa = model_sdpa(**prepared_inputs)              if "...

[View in documentation](test_modeling_common.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t deepcopy  import numpy as np import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_common.py_docs.md)

### `pad_to_multiple`

Occurrences: 1

Context: ...   # Check that resizing a model to a multiple of pad_to_multiple leads to a model of exactly that size            ...

[View in documentation](test_modeling_common.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ...el.resize_token_embeddings(model_vocab_size + 10, pad_to_multiple_of=1)             new_model_vocab_size = model.confi...

[View in documentation](test_modeling_common.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ntly when input ids                 # by check if pad_token let's make sure no padding is in input ids       ...

[View in documentation](test_modeling_common.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...         config.vocab_size = 4             config.pad_token_id = 3             if is_deepspeed_zero3_enabled(): ...

[View in documentation](test_modeling_common.py_docs.md)

### `padding_side`

Occurrences: 20

Context: ...t name for the test runner         f"{dtype}_pad_{padding_side}{'' if use_attention_mask else '_no_attn_mask'}" ...

[View in documentation](test_modeling_common.py_docs.md)

### `param_device`

Occurrences: 5

Context: ...ntain any device for `param_name`.")              param_device = device_map[param_name]             if param_dev...

[View in documentation](test_modeling_common.py_docs.md)

### `param_name`

Occurrences: 8

Context: ...s_respected(self, model, device_map):         for param_name, param in model.named_parameters():             #...

[View in documentation](test_modeling_common.py_docs.md)

### `param_names`

Occurrences: 6

Context: ...(model_reloaded.named_buffers()))                 param_names = set(params.keys())                  missing_key...

[View in documentation](test_modeling_common.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... import pytest from packaging import version from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_common.py_docs.md)

### `params_on_meta`

Occurrences: 4

Context: ...is usually an issue with tied weights             params_on_meta = []             for k, v in model_from_pretraine...

[View in documentation](test_modeling_common.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...gits instead of only 1 output                 if "past_key_values" in outputs:                     correct_outlen +...

[View in documentation](test_modeling_common.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...self.model_tester.image_size // self.model_tester.patch_size) ** 2)                 noise = np.random.uniform(...

[View in documentation](test_modeling_common.py_docs.md)

### `patch_stride`

Occurrences: 1

Context: ... ms for i, s, ms in zip(config.image_size, config.patch_stride, config.masked_unit_size)             ]          ...

[View in documentation](test_modeling_common.py_docs.md)

### `pattern_usage`

Occurrences: 3

Context: ...ciated config has one",             )             pattern_usage = {}             for pattern in tp_plan:         ...

[View in documentation](test_modeling_common.py_docs.md)

### `pin_memory`

Occurrences: 2

Context: ...              "offload_param": {"device": "cpu", "pin_memory": True},             },         }         with _d...

[View in documentation](test_modeling_common.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ..._size, num_channels, height, width = inputs_dict["pixel_values"].shape                 inputs_dict["labels"] = t...

[View in documentation](test_modeling_common.py_docs.md)

### `placeholder_dict`

Occurrences: 2

Context: ... we yell too much, or too little.                 placeholder_dict = {"tensor": torch.tensor([1, 2])}               ...

[View in documentation](test_modeling_common.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ... device=torch_device,             ),             "position_ids": torch.arange(0, 10, device=torch_device).unsque...

[View in documentation](test_modeling_common.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 63

Context: ...:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         set_config_for_less_flaky_test(config) ...

[View in documentation](test_modeling_common.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 2

Context: ...name__             if hasattr(self.model_tester, "prepare_config_and_inputs_for_model_class"):                 config, batched_input = self.m...

[View in documentation](test_modeling_common.py_docs.md)

### `prepared_inputs`

Occurrences: 5

Context: ...e_kernels,                 ):                     prepared_inputs = self._prepare_for_class(processed_inputs, model...

[View in documentation](test_modeling_common.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...model_from_pretrained_kwargs = {                 "pretrained_model_name_or_path": tmpdirname,                 "dtype": dtype,    ...

[View in documentation](test_modeling_common.py_docs.md)

### `problem_type`

Occurrences: 8

Context: ...     ]:                 continue              for problem_type in problem_types:                 with self.subTe...

[View in documentation](test_modeling_common.py_docs.md)

### `problem_types`

Occurrences: 2

Context: ...r.prepare_config_and_inputs_for_common()          problem_types = [             {"title": "multi_label_classifica...

[View in documentation](test_modeling_common.py_docs.md)

### `processed_inputs`

Occurrences: 15

Context: ...  input_data_batch_size = batch_size              processed_inputs = {}             processed_inputs[model.main_inpu...

[View in documentation](test_modeling_common.py_docs.md)

### `pt_checkpoint_path`

Occurrences: 5

Context: ...mporaryDirectory() as tmpdirname:                 pt_checkpoint_path = os.path.join(tmpdirname, "pytorch_model.bin")  ...

[View in documentation](test_modeling_common.py_docs.md)

### `pytest`

Occurrences: 8

Context: ...m copy import deepcopy  import numpy as np import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_common.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...   pt_checkpoint_path = os.path.join(tmpdirname, "pytorch_model.bin")                 torch.save(state_dict, pt_c...

[View in documentation](test_modeling_common.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...tils import load_state_dict     from transformers.pytorch_utils import id_tensor_storage  if is_deepspeed_availab...

[View in documentation](test_modeling_common.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...entation="flash_attention_2",                     quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_common.py_docs.md)

### `random`

Occurrences: 8

Context: ...spect import math import os import os.path import random import re import tempfile import unittest.mock im...

[View in documentation](test_modeling_common.py_docs.md)

### `random_attention_mask`

Occurrences: 1

Context: ...vice=torch_device).view(shape).contiguous()   def random_attention_mask(shape, rng=None, name=None):     attn_mask = ids_...

[View in documentation](test_modeling_common.py_docs.md)

### `recursive_check`

Occurrences: 8

Context: ...issuecomment-1775317535)         """          def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_common.py_docs.md)

### `recursively_check`

Occurrences: 5

Context: ...h_exportable=False for this model.")          def recursively_check(eager_outputs, exported_outputs):             is_...

[View in documentation](test_modeling_common.py_docs.md)

### `reloaded_ptrs`

Occurrences: 2

Context: ... in shared_ptrs.values():                         reloaded_ptrs = {reloaded_state[k].data_ptr() for k in shared_n...

[View in documentation](test_modeling_common.py_docs.md)

### `reloaded_state`

Occurrences: 6

Context: ...g the state dicts are correct                     reloaded_state = model_reloaded.state_dict()                    ...

[View in documentation](test_modeling_common.py_docs.md)

### `requested_dim`

Occurrences: 10

Context: ...ticmethod     def _prepare_config_headdim(config, requested_dim):         """         This method allows to updat...

[View in documentation](test_modeling_common.py_docs.md)

### `require_accelerate`

Occurrences: 5

Context: ...vice_properties,     hub_retry,     is_flaky,     require_accelerate,     require_bitsandbytes,     require_deepspeed,...

[View in documentation](test_modeling_common.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ..._retry,     is_flaky,     require_accelerate,     require_bitsandbytes,     require_deepspeed,     require_flash_attn,  ...

[View in documentation](test_modeling_common.py_docs.md)

### `require_deepspeed`

Occurrences: 5

Context: ...require_accelerate,     require_bitsandbytes,     require_deepspeed,     require_flash_attn,     require_flash_attn_3...

[View in documentation](test_modeling_common.py_docs.md)

### `require_flash_attn`

Occurrences: 7

Context: ... require_bitsandbytes,     require_deepspeed,     require_flash_attn,     require_flash_attn_3,     require_kernels,  ...

[View in documentation](test_modeling_common.py_docs.md)

### `require_kernels`

Occurrences: 3

Context: ...require_flash_attn,     require_flash_attn_3,     require_kernels,     require_non_hpu,     require_torch,     requ...

[View in documentation](test_modeling_common.py_docs.md)

### `require_non_hpu`

Occurrences: 2

Context: ...   require_flash_attn_3,     require_kernels,     require_non_hpu,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._3,     require_kernels,     require_non_hpu,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch_accelerator`

Occurrences: 12

Context: ...nels,     require_non_hpu,     require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_greater...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch_gpu`

Occurrences: 13

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_greater_or_equal,     require_...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch_greater_or_equal`

Occurrences: 2

Context: ...ire_torch_accelerator,     require_torch_gpu,     require_torch_greater_or_equal,     require_torch_mps,     require_torch_multi_a...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch_mps`

Occurrences: 2

Context: ...orch_gpu,     require_torch_greater_or_equal,     require_torch_mps,     require_torch_multi_accelerator,     require...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 4

Context: ...orch_greater_or_equal,     require_torch_mps,     require_torch_multi_accelerator,     require_torch_multi_gpu,     run_first,     ...

[View in documentation](test_modeling_common.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...rch_mps,     require_torch_multi_accelerator,     require_torch_multi_gpu,     run_first,     run_test_using_subprocess,   ...

[View in documentation](test_modeling_common.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ....named_parameters():                         if v.requires_grad and v.grad is None:                             i...

[View in documentation](test_modeling_common.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...or p in model.parameters():                     p.requires_grad_(True)                  # do a non-checkpointing r...

[View in documentation](test_modeling_common.py_docs.md)

### `resize_position_embeddings`

Occurrences: 2

Context: ...odel's position embeddings size             model.resize_position_embeddings(max_position_embeddings + 10)             self.as...

[View in documentation](test_modeling_common.py_docs.md)

### `resize_token_embeddings`

Occurrences: 13

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_common.py_docs.md)

### `retain_grad`

Occurrences: 7

Context: ...idden_states[0]             encoder_hidden_states.retain_grad()              decoder_hidden_states = outputs.de...

[View in documentation](test_modeling_common.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ..._grad()              output.flatten()[0].backward(retain_graph=True)              self.assertIsNotNone(encoder_h...

[View in documentation](test_modeling_common.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...  config.use_cache = False                 config.return_dict = True                  # make sure that test run...

[View in documentation](test_modeling_common.py_docs.md)

### `return_labels`

Occurrences: 13

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_common.py_docs.md)

### `rope_parameters`

Occurrences: 7

Context: ..."layer_types", None)             config_dict.pop("rope_parameters", None)             new_config = config.__class__...

[View in documentation](test_modeling_common.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...lti_accelerator,     require_torch_multi_gpu,     run_first,     run_test_using_subprocess,     set_config_fo...

[View in documentation](test_modeling_common.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ...,     require_torch_multi_gpu,     run_first,     run_test_using_subprocess,     set_config_for_less_flaky_test,     set_mode...

[View in documentation](test_modeling_common.py_docs.md)

### `safe_load_file`

Occurrences: 2

Context: ...en     from safetensors.torch import load_file as safe_load_file     from safetensors.torch import save_file as sa...

[View in documentation](test_modeling_common.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...e():     import torch     from safetensors import safe_open     from safetensors.torch import load_file as sa...

[View in documentation](test_modeling_common.py_docs.md)

### `safe_save_file`

Occurrences: 2

Context: ...le     from safetensors.torch import save_file as safe_save_file     from torch import nn      from transformers i...

[View in documentation](test_modeling_common.py_docs.md)

### `safe_serialization`

Occurrences: 2

Context: ...                    model_tied.save_pretrained(d, safe_serialization=True)                 except Exception as e:     ...

[View in documentation](test_modeling_common.py_docs.md)

### `safetensors`

Occurrences: 8

Context: ...f is_torch_available():     import torch     from safetensors import safe_open     from safetensors.torch impor...

[View in documentation](test_modeling_common.py_docs.md)

### `safetensors.torch`

Occurrences: 2

Context: ...ch     from safetensors import safe_open     from safetensors.torch import load_file as safe_load_file     from safet...

[View in documentation](test_modeling_common.py_docs.md)

### `sam_hq`

Occurrences: 1

Context: ...pixtral",                 "sam",                 "sam_hq",                 "zamba2",                 "sam_...

[View in documentation](test_modeling_common.py_docs.md)

### `sam_hq_vision_model`

Occurrences: 1

Context: ...            "sam2_vision_model",                 "sam_hq_vision_model",             ]:                 self.skipTest(  ...

[View in documentation](test_modeling_common.py_docs.md)

### `sam_vision_model`

Occurrences: 1

Context: ...m_hq",                 "zamba2",                 "sam_vision_model",                 "sam2_vision_model",           ...

[View in documentation](test_modeling_common.py_docs.md)

### `save_file`

Occurrences: 1

Context: ... safe_load_file     from safetensors.torch import save_file as safe_save_file     from torch import nn      f...

[View in documentation](test_modeling_common.py_docs.md)

### `save_pretrained`

Occurrences: 32

Context: ...oraryDirectory() as tmpdirname:             model.save_pretrained(tmpdirname)             model_from_pretrained_kwa...

[View in documentation](test_modeling_common.py_docs.md)

### `scaling_factor`

Occurrences: 2

Context: ...section", [])) > 0             ):                 scaling_factor = max(requested_dim // (sum(config.rope_parameter...

[View in documentation](test_modeling_common.py_docs.md)

### `sdp_kernel`

Occurrences: 1

Context: ...2.3").release:         return torch.backends.cuda.sdp_kernel(             enable_flash=enable_flash, enable_ma...

[View in documentation](test_modeling_common.py_docs.md)

### `sdpa_kernel`

Occurrences: 4

Context: ...       with torch.no_grad():                 with sdpa_kernel(                     enable_flash=enable_kernels,...

[View in documentation](test_modeling_common.py_docs.md)

### `sdpa_kernels_enabled`

Occurrences: 1

Context: ...olerances for eager <> sdpa tests. Key = (device, sdpa_kernels_enabled, dtype)     if atols is None:         atols = {  ...

[View in documentation](test_modeling_common.py_docs.md)

### `second_inputs`

Occurrences: 9

Context: ...s with attention mask and padding                 second_inputs = copy.deepcopy(first_inputs)                 if ...

[View in documentation](test_modeling_common.py_docs.md)

### `seeded_initialize_weights`

Occurrences: 2

Context: ...TrainedModel._initialize_weights              def seeded_initialize_weights(self, module):                 set_seed(0)       ...

[View in documentation](test_modeling_common.py_docs.md)

### `self_attentions`

Occurrences: 4

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_common.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ...   config._attn_implementation = "eager"          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_common.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...                  mask_length = self.model_tester.seq_length - dummy_mask.size(0)                 dummy_mask =...

[View in documentation](test_modeling_common.py_docs.md)

### `serialiazation`

Occurrences: 1

Context: ...trained` remove the targets and not the keys from serialiazation, or you hardcoded `self.xxx = yyy` thus forcing t...

[View in documentation](test_modeling_common.py_docs.md)

### `serialized_keys`

Occurrences: 2

Context: ...nsors", framework="pt") as f:                     serialized_keys = f.keys()                      model_reloaded, i...

[View in documentation](test_modeling_common.py_docs.md)

### `set_attn_implementation`

Occurrences: 5

Context: ... deepcopy(model_sdpa)                 model_eager.set_attn_implementation("eager")             except Exception as _:      ...

[View in documentation](test_modeling_common.py_docs.md)

### `set_config_for_less_flaky_test`

Occurrences: 3

Context: ...    run_first,     run_test_using_subprocess,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,    ...

[View in documentation](test_modeling_common.py_docs.md)

### `set_default_device`

Occurrences: 2

Context: ...      # set a global gpu device             torch.set_default_device(device)              with tempfile.TemporaryDirec...

[View in documentation](test_modeling_common.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ng_layer = nn.Embedding(10, 10)             model.set_input_embeddings(new_input_embedding_layer)             self.asser...

[View in documentation](test_modeling_common.py_docs.md)

### `set_model_for_less_flaky_test`

Occurrences: 4

Context: ...bprocess,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_common.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_common.py_docs.md)

### `set_seed`

Occurrences: 5

Context: ...edModel,     is_torch_available,     logging,     set_seed, ) from transformers.integrations import HfDeepSp...

[View in documentation](test_modeling_common.py_docs.md)

### `shared_names`

Occurrences: 3

Context: ...s.items() if len(v) > 1}                      for shared_names in shared_ptrs.values():                         ...

[View in documentation](test_modeling_common.py_docs.md)

### `shared_ptrs`

Occurrences: 2

Context: ...ptrs[v.data_ptr()].append(k)                      shared_ptrs = {k: v for k, v in ptrs.items() if len(v) > 1}  ...

[View in documentation](test_modeling_common.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ... value.shape[0] == batch_size                     single_batch_shape = value.shape[0] // batch_size                   ...

[View in documentation](test_modeling_common.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ... 2, "dtype": torch.float},             {"title": "single_label_classification", "num_labels": 1, "dtype": torch.long},         ...

[View in documentation](test_modeling_common.py_docs.md)

### `single_row_input`

Occurrences: 4

Context: ...h_size = self.model_tester.batch_size             single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_common.py_docs.md)

### `single_row_object`

Occurrences: 7

Context: ... """          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_common.py_docs.md)

### `single_row_object_value`

Occurrences: 4

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_common.py_docs.md)

### `slice_ids`

Occurrences: 2

Context: ...(N, M) would need to index [0, 0]                 slice_ids = [slice(0, index) for index in single_row_object...

[View in documentation](test_modeling_common.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...hared layer for both types: `full_attention` and `sliding_attention`             "BeitModelTest": 4,  # BeitForSemant...

[View in documentation](test_modeling_common.py_docs.md)

### `sliding_mask`

Occurrences: 7

Context: ...dow = 3  # set to arbitrary small number          sliding_mask = torch.zeros((seq_len, seq_len), dtype=torch.boo...

[View in documentation](test_modeling_common.py_docs.md)

### `sliding_window`

Occurrences: 10

Context: ...t with sliding window         if hasattr(config, "sliding_window"):             config.sliding_window = 2         ...

[View in documentation](test_modeling_common.py_docs.md)

### `source_code`

Occurrences: 2

Context: ...         with open(filename) as file:             source_code = file.read()         addition_year = 0  # if we ...

[View in documentation](test_modeling_common.py_docs.md)

### `start_logits`

Occurrences: 2

Context: ...               # Question Answering model returns start_logits and end_logits                 if model_class.__n...

[View in documentation](test_modeling_common.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...MES),             ]:                 inputs_dict["start_positions"] = torch.zeros(                     self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `state_dict`

Occurrences: 30

Context: ... = model_class(copy.deepcopy(config))             state_dict = model.state_dict()              new_model = mod...

[View in documentation](test_modeling_common.py_docs.md)

### `state_dict_saved`

Occurrences: 4

Context: ...in(tmpdirname, SAFE_WEIGHTS_NAME)                 state_dict_saved = safe_load_file(output_model_file)              ...

[View in documentation](test_modeling_common.py_docs.md)

### `sub_config`

Occurrences: 6

Context: ...ttr(config, key) is not None:                     sub_config = getattr(model.config, key)                     ...

[View in documentation](test_modeling_common.py_docs.md)

### `sub_configs`

Occurrences: 15

Context: ...put_attentions = True             for k in config.sub_configs:                 if getattr(config, k) is not Non...

[View in documentation](test_modeling_common.py_docs.md)

### `sub_models_supporting_fa`

Occurrences: 3

Context: ...trained(tmpdirname, dtype=dtype)                  sub_models_supporting_fa = [                     module._supports_flash_at...

[View in documentation](test_modeling_common.py_docs.md)

### `sub_models_supporting_sdpa`

Occurrences: 6

Context: ...         model = model_class(config)              sub_models_supporting_sdpa = [                 module._supports_sdpa        ...

[View in documentation](test_modeling_common.py_docs.md)

### `subconfig_from_model_config`

Occurrences: 6

Context: ...fig from the model config                         subconfig_from_model_config = getattr(model.config, subconfig_key)           ...

[View in documentation](test_modeling_common.py_docs.md)

### `subconfig_from_model_internal`

Occurrences: 3

Context: ...__ != model.config.__class__:                     subconfig_from_model_internal = submodule.config                     matching_s...

[View in documentation](test_modeling_common.py_docs.md)

### `subconfig_key`

Occurrences: 17

Context: ...matching_sub_configs = []                     for subconfig_key in subconfig_keys:                         # Get ...

[View in documentation](test_modeling_common.py_docs.md)

### `subconfig_keys`

Occurrences: 2

Context: ...er.prepare_config_and_inputs_for_common()         subconfig_keys = list(config.sub_configs.keys())         for mod...

[View in documentation](test_modeling_common.py_docs.md)

### `supports_fa_all_modules`

Occurrences: 2

Context: ... and name != ""                 ]                 supports_fa_all_modules = (                     all(sub_models_supporting...

[View in documentation](test_modeling_common.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 5

Context: ...all_model_classes:             if not model_class.supports_gradient_checkpointing:                 continue              config.gra...

[View in documentation](test_modeling_common.py_docs.md)

### `supports_sdpa_all_modules`

Occurrences: 4

Context: ...edModel) and name != ""             ]             supports_sdpa_all_modules = (                 all(sub_models_supporting_sdp...

[View in documentation](test_modeling_common.py_docs.md)

### `target_dimension`

Occurrences: 3

Context: ...leads to a model of exactly that size             target_dimension = 128             model_embed = model.resize_toke...

[View in documentation](test_modeling_common.py_docs.md)

### `target_num_hidden_layers`

Occurrences: 6

Context: ...ZambaConfig._layers_block_type`         }         target_num_hidden_layers = exceptional_num_hidden_layers.get(type(self).__...

[View in documentation](test_modeling_common.py_docs.md)

### `temp_dir_name`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as temp_dir_name:                     model.base_model.save_pretra...

[View in documentation](test_modeling_common.py_docs.md)

### `tempfile`

Occurrences: 29

Context: ... os import os.path import random import re import tempfile import unittest.mock import warnings from collect...

[View in documentation](test_modeling_common.py_docs.md)

### `tensor_parallel`

Occurrences: 1

Context: ... MODEL_MAPPING     from transformers.integrations.tensor_parallel import _get_parameter_tp_plan     from transforme...

[View in documentation](test_modeling_common.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 2

Context: ...ms having gradient (e.g. for some MOE models)     test_all_params_have_gradient = True     is_encoder_decoder = False     has_att...

[View in documentation](test_modeling_common.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ointing_kwargs={"use_reentrant": False})      def test_attention_outputs(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_attn_implementation_composite_models`

Occurrences: 1

Context: ...lash_attention_3", padding_side="right")      def test_attn_implementation_composite_models(self):         """         Tests if composite mod...

[View in documentation](test_modeling_common.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...        check_determinism(first, second)      def test_batching_equivalence(self, atol=1e-5, rtol=1e-5):         """         ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_bc_torch_dtype`

Occurrences: 1

Context: ...mentation == "eager")      @require_torch     def test_bc_torch_dtype(self):         """         Test that we can still...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_be_initialized_on_meta`

Occurrences: 1

Context: ...tance)"                 ),             )      def test_can_be_initialized_on_meta(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_init_all_missing_weights`

Occurrences: 1

Context: ...ting set to False"                     )      def test_can_init_all_missing_weights(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_load_ignoring_mismatched_shapes`

Occurrences: 1

Context: ...     new_model_without_prefix(input_ids)      def test_can_load_ignoring_mismatched_shapes(self):         if not self.test_mismatched_shapes...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_load_with_device_context_manager`

Occurrences: 1

Context: ...(config))      @require_torch_accelerator     def test_can_load_with_device_context_manager(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_load_with_global_device_set`

Occurrences: 1

Context: ...subprocess     @require_torch_accelerator     def test_can_load_with_global_device_set(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_set_attention_dynamically`

Occurrences: 1

Context: ...             )                         )      def test_can_set_attention_dynamically(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_set_attention_dynamically_composite_model`

Occurrences: 1

Context: ...fig_key)._attn_implementation == "sdpa")      def test_can_set_attention_dynamically_composite_model(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_can_use_safetensors`

Occurrences: 1

Context: ...ng_keys"]), 0, model.__class__.__name__)      def test_can_use_safetensors(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `test_cannot_load_with_meta_device_context_manager`

Occurrences: 1

Context: ...t found {unique_devices}."             )      def test_cannot_load_with_meta_device_context_manager(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_config_attn_implementation_setter`

Occurrences: 1

Context: ... model_class.from_pretrained(tmpdirname)      def test_config_attn_implementation_setter(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_correct_missing_keys`

Occurrences: 1

Context: ...in_input_name, observed_main_input_name)      def test_correct_missing_keys(self):         if not self.test_missing_keys:    ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...O @CyrilVallez fix this in the other PR")     def test_cpu_offload(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...ual(load_state_dict(pt_checkpoint_path))      def test_determinism(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...O @CyrilVallez fix this in the other PR")     def test_disk_offload_bin(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...O @CyrilVallez fix this in the other PR")     def test_disk_offload_safetensors(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_common.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...   self.assertIsNotNone(attentions.grad)      def test_feed_forward_chunking(self):         (             original_config,    ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_2_can_compile_with_attention_mask_None_without_graph_break`

Occurrences: 1

Context: ...@pytest.mark.torch_compile_test     @slow     def test_flash_attn_2_can_compile_with_attention_mask_None_without_graph_break(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_2_can_dispatch_composite_models`

Occurrences: 1

Context: ...quire_torch_gpu     @mark.flash_attn_test     def test_flash_attn_2_can_dispatch_composite_models(self):         self.flash_attn_can_dispatch_compo...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...bytes     @mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_2_from_config`

Occurrences: 1

Context: ...h_gpu     @mark.flash_attn_test     @slow     def test_flash_attn_2_from_config(self):         self.flash_attn_from_config(attn_i...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_2_inference_equivalence(self):         self.flash_attn_inference_equivale...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_2_inference_equivalence_right_padding(self):         self.flash_attn_inference_equivale...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_3_can_dispatch_composite_models`

Occurrences: 1

Context: ...ire_torch_gpu     @mark.flash_attn_3_test     def test_flash_attn_3_can_dispatch_composite_models(self):         self.flash_attn_can_dispatch_compo...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_3_from_config`

Occurrences: 1

Context: ...gpu     @mark.flash_attn_3_test     @slow     def test_flash_attn_3_from_config(self):         self.flash_attn_from_config(attn_i...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_3_inference_equivalence`

Occurrences: 1

Context: ...ash_attn_3_test     @slow     @is_flaky()     def test_flash_attn_3_inference_equivalence(self):         self.flash_attn_inference_equivale...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_3_inference_equivalence_right_padding`

Occurrences: 1

Context: ...ash_attn_3_test     @slow     @is_flaky()     def test_flash_attn_3_inference_equivalence_right_padding(self):         self.flash_attn_inference_equivale...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_kernels_inference_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_kernels_inference_equivalence(self):         self.flash_attn_inference_equivale...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flash_attn_kernels_mps_inference_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_kernels_mps_inference_equivalence(self):         self.flash_attn_inference_equivale...

[View in documentation](test_modeling_common.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...rn config      @require_torch_accelerator     def test_flex_attention_with_grads(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `test_from_pretrained_no_checkpoint`

Occurrences: 1

Context: ...d and forward yields different results")      def test_from_pretrained_no_checkpoint(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_fwd_in_train`

Occurrences: 2

Context: ..._attn_from_config(self, attn_implementation: str, test_fwd_in_train: bool = True):         r"""         Tests if the ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_generation_tester_mixin_inheritance`

Occurrences: 1

Context: ...5)             _ = model(**dummy_inputs)      def test_generation_tester_mixin_inheritance(self):         """         Ensures that we have t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...e(len(load_result.unexpected_keys) == 0)      def test_gradient_checkpointing_backward_compatibility(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_gradient_checkpointing_enable_disable`

Occurrences: 1

Context: ...ertTrue(model.is_gradient_checkpointing)      def test_gradient_checkpointing_enable_disable(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ..., encoder_key_length],                 )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_common.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...put_attentions": True}                 )      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...ad():                 model(**inputs)[0]      def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_internal_model_config_and_subconfig_are_same`

Occurrences: 1

Context: ...n_implementation_setter(config, "eager")      def test_internal_model_config_and_subconfig_are_same(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_keep_in_fp32_modules`

Occurrences: 1

Context: ...(v, new_params[k], msg=f"failed on {k}")      def test_keep_in_fp32_modules(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_common.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...rom_pretrained`.",                     )      def test_load_save_without_tied_weights(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `test_load_with_mismatched_shapes`

Occurrences: 1

Context: ...  )                      loss.backward()      def test_load_with_mismatched_shapes(self):         if not self.test_mismatched_shapes...

[View in documentation](test_modeling_common.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 5

Context: ...e     test_resize_position_embeddings = False     test_mismatched_shapes = True     test_missing_keys = True     test_torc...

[View in documentation](test_modeling_common.py_docs.md)

### `test_missing_keys`

Occurrences: 3

Context: ...ngs = False     test_mismatched_shapes = True     test_missing_keys = True     test_torch_exportable = False     # Us...

[View in documentation](test_modeling_common.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...    self.test_resize_embeddings_untied()      def test_model_get_set_embeddings(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_model_is_small`

Occurrences: 1

Context: ...mean().item(), 1e-1, f"Issue with {k1}")      def test_model_is_small(self):         # Just a consistency check to make...

[View in documentation](test_modeling_common.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model_main_input_name(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ..." `persistent=False`",                 )      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...ests     @require_torch_multi_accelerator     def test_model_parallelism(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_model_weights_reload_no_missing_tied_weights`

Occurrences: 1

Context: ...tied_params} except one.",             )      def test_model_weights_reload_no_missing_tied_weights(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `test_modeling_dpt_hybrid`

Occurrences: 1

Context: ...ModelTest": 3,             "DPTModelTest": 4,  # `test_modeling_dpt_hybrid.py`: not able to get it work after change `num_hi...

[View in documentation](test_modeling_common.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...re_torch_gpu     @require_torch_multi_gpu     def test_multi_gpu_data_parallel_forward(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_num_layers_is_small`

Occurrences: 1

Context: ...    ).long()          return inputs_dict      def test_num_layers_is_small(self):         # TODO (if possible): Avoid except...

[View in documentation](test_modeling_common.py_docs.md)

### `test_peft_gradient_checkpointing_enable_disable`

Occurrences: 1

Context: ...ting set to False"                     )      def test_peft_gradient_checkpointing_enable_disable(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_problem_types`

Occurrences: 1

Context: ...0], new_output[0], rtol=1e-5, atol=1e-5)      def test_problem_types(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_embeddings`

Occurrences: 5

Context: ...odel_tester = None     all_model_classes = ()     test_resize_embeddings = True     test_resize_position_embeddings = Fals...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 3

Context: ...    self.test_resize_tokens_embeddings()      def test_resize_embeddings_untied(self):         if not self.test_resize_embeddings...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_embeddings_untied_with_deepspeed`

Occurrences: 1

Context: ..._deepspeed     @require_torch_accelerator     def test_resize_embeddings_untied_with_deepspeed(self):         ds_config = {             "zero_op...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_embeddings_untied_with_deepspeed_multi_gpu`

Occurrences: 1

Context: ...peed     @require_torch_multi_accelerator     def test_resize_embeddings_untied_with_deepspeed_multi_gpu(self):         ds_config = {             "zero_op...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 2

Context: ...lasses = ()     test_resize_embeddings = True     test_resize_position_embeddings = False     test_mismatched_shapes = True     tes...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_position_vector_embeddings`

Occurrences: 1

Context: ...states_with_chunk, rtol=1e-3, atol=1e-3)      def test_resize_position_vector_embeddings(self):         if not self.test_resize_position_e...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 3

Context: ...           self.assertTrue(models_equal)      def test_resize_tokens_embeddings(self):         if not self.test_resize_embeddings...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_tokens_embeddings_with_deepspeed`

Occurrences: 1

Context: ..._deepspeed     @require_torch_accelerator     def test_resize_tokens_embeddings_with_deepspeed(self):         ds_config = {             "zero_op...

[View in documentation](test_modeling_common.py_docs.md)

### `test_resize_tokens_embeddings_with_deepspeed_multi_gpu`

Occurrences: 1

Context: ...peed     @require_torch_multi_accelerator     def test_resize_tokens_embeddings_with_deepspeed_multi_gpu(self):         ds_config = {             "zero_op...

[View in documentation](test_modeling_common.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...idden_layers <= target_num_hidden_layers      def test_save_load(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `test_save_load_keys_to_ignore_on_save`

Occurrences: 1

Context: ...True(param.dtype == torch.float16, name)      def test_save_load_keys_to_ignore_on_save(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...@pytest.mark.torch_compile_test     @slow     def test_sdpa_can_compile_dynamic(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...lementation}`"                         )      def test_sdpa_can_dispatch_composite_models(self):         """         Tests if composite mod...

[View in documentation](test_modeling_common.py_docs.md)

### `test_sdpa_can_dispatch_non_composite_models`

Occurrences: 1

Context: ....config._attn_implementation == "eager")      def test_sdpa_can_dispatch_non_composite_models(self):         """         Tests if non-composite...

[View in documentation](test_modeling_common.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_sdpa_can_dispatch_on_flash(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_sliding_window_mask`

Occurrences: 1

Context: ...attn_implementation="flash_attention_3")      def test_sliding_window_mask(self):         """Tests that we can control the s...

[View in documentation](test_modeling_common.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 1

Context: ... from serialization.",                 )      def test_tied_weights_keys(self):         original_config, _ = self.model_te...

[View in documentation](test_modeling_common.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_torch_compile_for_training(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_common.py_docs.md)

### `test_torch_export`

Occurrences: 1

Context: ..."2.5")     @pytest.mark.torch_export_test     def test_torch_export(self, config=None, inputs_dict=None, tolerance=1e...

[View in documentation](test_modeling_common.py_docs.md)

### `test_torch_exportable`

Occurrences: 3

Context: ...ed_shapes = True     test_missing_keys = True     test_torch_exportable = False     # Used in `check_training_gradient_ch...

[View in documentation](test_modeling_common.py_docs.md)

### `test_torch_exportable_strictly`

Occurrences: 1

Context: ...rgs=(), kwargs=inputs_dict, strict=getattr(self, "test_torch_exportable_strictly", True)                 )                  # Run ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_torch_save_load`

Occurrences: 1

Context: ...)`:\n{different_weights}",             )      def test_torch_save_load(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_common.py_docs.md)

### `test_tp_plan_matches_params`

Occurrences: 1

Context: ...} and  {k2} do not match: {v1} != {v2}")      def test_tp_plan_matches_params(self):         """Make sure that each entry of th...

[View in documentation](test_modeling_common.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...!"                                     )      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_common.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         # Scenario - 1 default behaviour  ...

[View in documentation](test_modeling_common.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ....check_training_gradient_checkpointing()      def test_training_gradient_checkpointing_use_reentrant(self):         # Scenario - 2 with `use_reentrant...

[View in documentation](test_modeling_common.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...pointing_kwargs={"use_reentrant": True})      def test_training_gradient_checkpointing_use_reentrant_false(self):         # Scenario - 3 with `use_reentrant...

[View in documentation](test_modeling_common.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...rch_fp16_available_on_device, )  from .generation.test_utils import GenerationTesterMixin   if is_accelerate_a...

[View in documentation](test_modeling_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...MES,     MODEL_MAPPING_NAMES, ) from transformers.testing_utils import (     CaptureLogger,     get_device_proper...

[View in documentation](test_modeling_common.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...(model_sdpa, language_model_name)                 text_attn = "sdpa" if language_model_sdpa._supports_sdpa el...

[View in documentation](test_modeling_common.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...den_layers         if hasattr(self.model_tester, "text_config") and "num_hidden_layers" in self.model_tester.te...

[View in documentation](test_modeling_common.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...s")                 and not hasattr(model_eager, "text_encoder")             ):                 input_data_batch...

[View in documentation](test_modeling_common.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...nguage_model_names = {"language_model", "model", "text_model"}                 vision_model_name = [name for n...

[View in documentation](test_modeling_common.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ... as _:                 pass              # config.tie_encoder_decoder = False             model = model_class(config)  ...

[View in documentation](test_modeling_common.py_docs.md)

### `tie_weights`

Occurrences: 2

Context: ...ained(...) calls tie weights anyways         self.tie_weights()   @contextmanager def _deepspeed_zero3(ds_confi...

[View in documentation](test_modeling_common.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...g_and_inputs_for_common()         original_config.tie_word_embeddings = False         try:             original_config....

[View in documentation](test_modeling_common.py_docs.md)

### `tied`

Occurrences: 12

Context: ...re still on meta -> this is usually an issue with tied weights             params_on_meta = []          ...

[View in documentation](test_modeling_common.py_docs.md)

### `tied_params`

Occurrences: 13

Context: ...e all the pointers of shared tensors.             tied_params = [names for _, names in ptrs.items() if len(name...

[View in documentation](test_modeling_common.py_docs.md)

### `tied_weight_keys`

Occurrences: 4

Context: ...el_tied = model_class(copied_config)              tied_weight_keys = _get_tied_weight_keys(model_tied)             #...

[View in documentation](test_modeling_common.py_docs.md)

### `tmp_dir`

Occurrences: 28

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 model.save_pretrained(tmp_dir)  ...

[View in documentation](test_modeling_common.py_docs.md)

### `to_diff_dict`

Occurrences: 3

Context: ...ng_window = True             config_dict = config.to_diff_dict()             config_dict.pop("layer_types", None...

[View in documentation](test_modeling_common.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_common.py_docs.md)

### `top_linear_modules`

Occurrences: 4

Context: ...dule with the mismatched size                     top_linear_modules = [                         (name, module) for na...

[View in documentation](test_modeling_common.py_docs.md)

### `torch`

Occurrences: 269

Context: ...odule_sizes   if is_torch_available():     import torch     from safetensors import safe_open     from sa...

[View in documentation](test_modeling_common.py_docs.md)

### `torch_compile_test`

Occurrences: 3

Context: ...      @require_torch_accelerator     @pytest.mark.torch_compile_test     @slow     def test_sdpa_can_compile_dynamic(s...

[View in documentation](test_modeling_common.py_docs.md)

### `torch_device`

Occurrences: 99

Context: ...     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers.utils import (     CONFIG_NA...

[View in documentation](test_modeling_common.py_docs.md)

### `torch_dtype`

Occurrences: 2

Context: ...:         """         Test that we can still use `torch_dtype` argument correctly, for BC.         """         ...

[View in documentation](test_modeling_common.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...re_torch_greater_or_equal("2.5")     @pytest.mark.torch_export_test     def test_torch_export(self, config=None, inpu...

[View in documentation](test_modeling_common.py_docs.md)

### `total_dims`

Occurrences: 6

Context: ...    if rng is None:         rng = global_rng      total_dims = 1     for dim in shape:         total_dims *= d...

[View in documentation](test_modeling_common.py_docs.md)

### `tp_plan`

Occurrences: 5

Context: ...    # If none of the config and subconfigs have a tp_plan, then skip (otherwise we should make sure to resp...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers`

Occurrences: 26

Context: ...mport parameterized from pytest import mark  from transformers import (     AutoModel,     AutoModelForSequenceC...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.integrations`

Occurrences: 3

Context: ...orch_available,     logging,     set_seed, ) from transformers.integrations import HfDeepSpeedConfig from transformers.integr...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.integrations.deepspeed`

Occurrences: 1

Context: ...ormers.integrations import HfDeepSpeedConfig from transformers.integrations.deepspeed import (     is_deepspeed_available,     is_deeps...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.integrations.tensor_parallel`

Occurrences: 1

Context: ...  from transformers import MODEL_MAPPING     from transformers.integrations.tensor_parallel import _get_parameter_tp_plan     from transforme...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.modeling_layers`

Occurrences: 1

Context: ...o3_enabled,     unset_hf_deepspeed_config, ) from transformers.modeling_layers import GradientCheckpointingLayer from transforme...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 6

Context: ...ing_layers import GradientCheckpointingLayer from transformers.modeling_utils import _get_tied_weight_keys from transformers.mo...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.models.auto`

Occurrences: 2

Context: ....modeling_utils import _get_tied_weight_keys from transformers.models.auto import get_values from transformers.models.auto.m...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.models.auto.modeling_auto import (     MODEL_FOR_AUDIO_CLASSIFICATION_MAPPI...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...rs.modeling_utils import load_state_dict     from transformers.pytorch_utils import id_tensor_storage  if is_deepspeed_availab...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...EQ_MAPPING_NAMES,     MODEL_MAPPING_NAMES, ) from transformers.testing_utils import (     CaptureLogger,     get_device_proper...

[View in documentation](test_modeling_common.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ss_flaky_test,     slow,     torch_device, ) from transformers.utils import (     CONFIG_NAME,     GENERATION_CONFIG_N...

[View in documentation](test_modeling_common.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_common.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_common.py_docs.md)

### `tuple_object`

Occurrences: 11

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_common.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_common.py_docs.md)

### `type_model_embed_post_resize`

Occurrences: 4

Context: ...ost resizing is same as type of input             type_model_embed_post_resize = type(model_embed)             self.assertEqual(...

[View in documentation](test_modeling_common.py_docs.md)

### `type_model_embed_pre_resize`

Occurrences: 3

Context: ...resize = model.get_input_embeddings()             type_model_embed_pre_resize = type(model_embed_pre_resize)              if se...

[View in documentation](test_modeling_common.py_docs.md)

### `unexpected_keys`

Occurrences: 1

Context: ...                  self.assertTrue(len(load_result.unexpected_keys) == 0)      def test_gradient_checkpointing_backw...

[View in documentation](test_modeling_common.py_docs.md)

### `unique_devices`

Occurrences: 6

Context: ...class.from_pretrained(tmpdirname)                 unique_devices = {param.device for param in new_model.parameters...

[View in documentation](test_modeling_common.py_docs.md)

### `unittest.mock`

Occurrences: 2

Context: ...th import random import re import tempfile import unittest.mock import warnings from collections import defaultdi...

[View in documentation](test_modeling_common.py_docs.md)

### `unset_hf_deepspeed_config`

Occurrences: 2

Context: ...ed_available,     is_deepspeed_zero3_enabled,     unset_hf_deepspeed_config, ) from transformers.modeling_layers import Gradi...

[View in documentation](test_modeling_common.py_docs.md)

### `unused_entries`

Occurrences: 3

Context: ...le in module_names                 )              unused_entries = {k for k, v in pattern_usage.items() if not v} ...

[View in documentation](test_modeling_common.py_docs.md)

### `update_config_headdim`

Occurrences: 3

Context: ...      config = copy.deepcopy(config)          def update_config_headdim(config, requested_dim):             # Flex Attent...

[View in documentation](test_modeling_common.py_docs.md)

### `use_attention_mask`

Occurrences: 8

Context: ...runner         f"{dtype}_pad_{padding_side}{'' if use_attention_mask else '_no_attn_mask'}"         f"{'_sdpa_kernels'...

[View in documentation](test_modeling_common.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...ig_and_inputs_for_common()                 config.use_cache = False                 config.return_dict = True...

[View in documentation](test_modeling_common.py_docs.md)

### `use_mask_token`

Occurrences: 3

Context: ...e,             }              if hasattr(config, "use_mask_token") or "use_mask_token" in inspect.signature(model....

[View in documentation](test_modeling_common.py_docs.md)

### `use_reentrant`

Occurrences: 4

Context: ...use_reentrant(self):         # Scenario - 2 with `use_reentrant=True` - this is the default value that is used in...

[View in documentation](test_modeling_common.py_docs.md)

### `use_sliding_window`

Occurrences: 3

Context: ...tr(config, "sliding_window") and hasattr(config, "use_sliding_window")):             self.skipTest(reason="Model does ...

[View in documentation](test_modeling_common.py_docs.md)

### `version`

Occurrences: 7

Context: ...t numpy as np import pytest from packaging import version from parameterized import parameterized from pyte...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_attn`

Occurrences: 2

Context: ..._sdpa._supports_sdpa else "eager"                 vision_attn = "sdpa" if vision_model_sdpa._supports_sdpa else...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...en_layers          if hasattr(self.model_tester, "vision_config") and "num_hidden_layers" in self.model_tester.vi...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_hidden_states`

Occurrences: 3

Context: ...        key = "logits_per_text"             elif "vision_hidden_states" in outputs_eager:                 key = "vision_...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...ames = {"visual", "image_tower", "vision_tower", "vision_model"}                 language_model_names = {"langua...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_model_name`

Occurrences: 3

Context: ...ge_model", "model", "text_model"}                 vision_model_name = [name for name in vision_model_names if hasattr...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_model_names`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  vision_model_names = {"visual", "image_tower", "vision_tower", "visi...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_model_sdpa`

Occurrences: 3

Context: ...if hasattr(model_sdpa, name)][0]                  vision_model_sdpa = getattr(model_sdpa, vision_model_name)         ...

[View in documentation](test_modeling_common.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...  vision_model_names = {"visual", "image_tower", "vision_tower", "vision_model"}                 language_model_...

[View in documentation](test_modeling_common.py_docs.md)

### `vit_mae`

Occurrences: 1

Context: ...case anything is not deterministic in model (e.g. vit_mae noise)                     torch.manual_seed(1234...

[View in documentation](test_modeling_common.py_docs.md)

### `vocab_size`

Occurrences: 25

Context: ...      model_vocab_size = config.get_text_config().vocab_size             # Retrieve the embeddings and clone t...

[View in documentation](test_modeling_common.py_docs.md)

### `warning_list`

Occurrences: 2

Context: ...     with warnings.catch_warnings(record=True) as warning_list:                         loss = model(**inputs).l...

[View in documentation](test_modeling_common.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...rt re import tempfile import unittest.mock import warnings from collections import defaultdict from contextl...

[View in documentation](test_modeling_common.py_docs.md)

### `zero`

Occurrences: 15

Context: ...atched_output:                 # DETR starts from zero-init queries to decoder, leading to cos_similarit...

[View in documentation](test_modeling_common.py_docs.md)

### `zero_grad`

Occurrences: 2

Context: ...dient checkpointing run                 optimizer.zero_grad()                  # now enable gradient checkpoi...

[View in documentation](test_modeling_common.py_docs.md)

### `zero_init_hidden_state`

Occurrences: 1

Context: ...ilarity = `nan`                 if hasattr(self, "zero_init_hidden_state") and "decoder_hidden_states" in key:            ...

[View in documentation](test_modeling_common.py_docs.md)

### `zero_optimization`

Occurrences: 4

Context: ...epspeed(self):         ds_config = {             "zero_optimization": {                 "stage": 3,                 "...

[View in documentation](test_modeling_common.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...ention_mask:                 _logits_sdpa = torch.zeros_like(input=logits_sdpa)                 _logits_eager ...

[View in documentation](test_modeling_common.py_docs.md)

