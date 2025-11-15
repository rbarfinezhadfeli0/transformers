# Keywords: test_peft_integration.py

**File**: `tests/peft_integration/test_peft_integration.py`
**Keywords extracted**: 177

---

## Keyword Index

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoModelForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     O...

[View in documentation](test_peft_integration.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...alLM,     AutoModelForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     OPTForCausalLM,     ...

[View in documentation](test_peft_integration.py_docs.md)

### `BaseTunerLayer`

Occurrences: 4

Context: ... """         from peft.tuners.tuners_utils import BaseTunerLayer          is_peft_loaded = False          for _, m...

[View in documentation](test_peft_integration.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...ForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     OPTForCausalLM,     Trainer,     TrainingArg...

[View in documentation](test_peft_integration.py_docs.md)

### `CaptureLogger`

Occurrences: 6

Context: ...g, ) from transformers.testing_utils import (     CaptureLogger,     require_bitsandbytes,     require_peft,     ...

[View in documentation](test_peft_integration.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...rt tempfile import unittest  from datasets import Dataset, DatasetDict from huggingface_hub import hf_hub_d...

[View in documentation](test_peft_integration.py_docs.md)

### `DatasetDict`

Occurrences: 2

Context: ...le import unittest  from datasets import Dataset, DatasetDict from huggingface_hub import hf_hub_download from ...

[View in documentation](test_peft_integration.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_peft_integration.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...          _ = peft_model.generate(input_ids=torch.LongTensor([[0, 1, 2, 3, 4, 5, 6, 7]]).to(torch_device))    ...

[View in documentation](test_peft_integration.py_docs.md)

### `LoraConfig`

Occurrences: 30

Context: ...as expected.         """         from peft import LoraConfig          dummy_input = torch.LongTensor([[0, 1, 2...

[View in documentation](test_peft_integration.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...alse(model.lm_head.modules_to_save)  # i.e. empty ModuleDict      def test_delete_adapter_with_modules_to_save...

[View in documentation](test_peft_integration.py_docs.md)

### `ModulesToSaveWrapper`

Occurrences: 3

Context: ... import LoraConfig         from peft.utils import ModulesToSaveWrapper          for model_id in self.transformers_test_m...

[View in documentation](test_peft_integration.py_docs.md)

### `PeftIntegrationTester`

Occurrences: 1

Context: ...O: run it with CI after PEFT release. @slow class PeftIntegrationTester(unittest.TestCase, PeftTesterMixin):     """     ...

[View in documentation](test_peft_integration.py_docs.md)

### `PeftModel`

Occurrences: 6

Context: ... """     A testing suite that makes sure that the PeftModel class is correctly integrated into the transforme...

[View in documentation](test_peft_integration.py_docs.md)

### `PeftTesterMixin`

Occurrences: 2

Context: ...import torch   @require_peft @require_torch class PeftTesterMixin:     peft_test_model_ids = ("peft-internal-testin...

[View in documentation](test_peft_integration.py_docs.md)

### `PrefixTuningConfig`

Occurrences: 2

Context: ... using LoRA.         from peft import LoraConfig, PrefixTuningConfig, TaskType, get_peft_model          # create a sma...

[View in documentation](test_peft_integration.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ..."                     with self.assertRaisesRegex(RuntimeError, msg):                         trainer.train()   ...

[View in documentation](test_peft_integration.py_docs.md)

### `TaskType`

Occurrences: 3

Context: ... from peft import LoraConfig, PrefixTuningConfig, TaskType, get_peft_model          # create a small sequenc...

[View in documentation](test_peft_integration.py_docs.md)

### `TemporaryDirectory`

Occurrences: 10

Context: ...).to(torch_device)                  with tempfile.TemporaryDirectory() as tmpdirname:                     peft_model.s...

[View in documentation](test_peft_integration.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lease. @slow class PeftIntegrationTester(unittest.TestCase, PeftTesterMixin):     """     A testing suite th...

[View in documentation](test_peft_integration.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...BytesConfig,     OPTForCausalLM,     Trainer,     TrainingArguments,     logging, ) from transformers.testing_utils i...

[View in documentation](test_peft_integration.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... supported                 with self.assertRaises(ValueError), tempfile.TemporaryDirectory() as tmpdirname:   ...

[View in documentation](test_peft_integration.py_docs.md)

### `_check_lora_correctly_converted`

Occurrences: 14

Context: ...d into the transformers library.     """      def _check_lora_correctly_converted(self, model):         """         Utility method ...

[View in documentation](test_peft_integration.py_docs.md)

### `_get_bnb_4bit_config`

Occurrences: 3

Context: ...    break          return is_peft_loaded      def _get_bnb_4bit_config(self):         return BitsAndBytesConfig(load_in_...

[View in documentation](test_peft_integration.py_docs.md)

### `_get_bnb_8bit_config`

Occurrences: 4

Context: ...in_4bit=True, bnb_4bit_quant_type="nf4")      def _get_bnb_8bit_config(self):         return BitsAndBytesConfig(load_in_...

[View in documentation](test_peft_integration.py_docs.md)

### `active_adapters`

Occurrences: 3

Context: ...("default")                 self.assertTrue(model.active_adapters() == ["default"])                  model.set_adap...

[View in documentation](test_peft_integration.py_docs.md)

### `adapter_config`

Occurrences: 6

Context: ...tmpdirname))                     self.assertTrue("adapter_config.json" in os.listdir(tmpdirname))                 ...

[View in documentation](test_peft_integration.py_docs.md)

### `adapter_id`

Occurrences: 2

Context: ...   from transformers import pipeline          for adapter_id, base_model_id in zip(self.peft_test_model_ids, s...

[View in documentation](test_peft_integration.py_docs.md)

### `adapter_kwargs`

Occurrences: 10

Context: ...rCausalLM.from_pretrained(peft_model_id)          adapter_kwargs = {"revision": "test"}          # This should wor...

[View in documentation](test_peft_integration.py_docs.md)

### `adapter_model`

Occurrences: 10

Context: ...tmpdirname)                      self.assertTrue("adapter_model.safetensors" in os.listdir(tmpdirname))          ...

[View in documentation](test_peft_integration.py_docs.md)

### `adapter_name`

Occurrences: 13

Context: ...)                  model.add_adapter(peft_config, adapter_name="adapter-2")                  logits_adapter_2 = ...

[View in documentation](test_peft_integration.py_docs.md)

### `adapter_state_dict`

Occurrences: 7

Context: ...ts_only=True)                  model.load_adapter(adapter_state_dict=dummy_state_dict, peft_config=peft_config)       ...

[View in documentation](test_peft_integration.py_docs.md)

### `add_adapter`

Occurrences: 22

Context: ...t_lora_weights=False)                  peft_model.add_adapter(peft_config)                  peft_logits = peft_...

[View in documentation](test_peft_integration.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ummy_input).logits                  torch.testing.assert_close(peft_logits, peft_logits_enabled, rtol=1e-12, ato...

[View in documentation](test_peft_integration.py_docs.md)

### `base_model`

Occurrences: 4

Context: ...FT-specific prefix                 peft_prefix = "base_model.model."                 key = key.removeprefix(pe...

[View in documentation](test_peft_integration.py_docs.md)

### `base_model_id`

Occurrences: 2

Context: ...sformers import pipeline          for adapter_id, base_model_id in zip(self.peft_test_model_ids, self.transformer...

[View in documentation](test_peft_integration.py_docs.md)

### `base_params`

Occurrences: 2

Context: ... = list(peft_pipe.model.parameters())             base_params = list(base_pipe.model.parameters())             ...

[View in documentation](test_peft_integration.py_docs.md)

### `base_pipe`

Occurrences: 2

Context: ...peline("text-generation", adapter_id)             base_pipe = pipeline("text-generation", base_model_id)     ...

[View in documentation](test_peft_integration.py_docs.md)

### `bnb_config`

Occurrences: 10

Context: ....transformers_test_model_classes:                 bnb_config = self._get_bnb_8bit_config()                 pef...

[View in documentation](test_peft_integration.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 5

Context: ...   torch_device, ) from transformers.utils import check_torch_load_is_safe, is_torch_available   if is_torch_available():   ...

[View in documentation](test_peft_integration.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...s import re import tempfile import unittest  from datasets import Dataset, DatasetDict from huggingface_hub ...

[View in documentation](test_peft_integration.py_docs.md)

### `delete_adapter`

Occurrences: 12

Context: ...ter(self):         """         Enhanced test for `delete_adapter` to handle multiple adapters,         edge cases,...

[View in documentation](test_peft_integration.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...ss.from_pretrained(                     model_id, device_map="auto", quantization_config=bnb_config           ...

[View in documentation](test_peft_integration.py_docs.md)

### `disable_adapters`

Occurrences: 2

Context: ...     A test that checks if `enable_adapters` and `disable_adapters` methods work as expected.         """         fr...

[View in documentation](test_peft_integration.py_docs.md)

### `ds_train`

Occurrences: 3

Context: ...set.append({"text": row, "label": i % 2})         ds_train = Dataset.from_list(dataset)         ds_valid = d...

[View in documentation](test_peft_integration.py_docs.md)

### `ds_valid`

Occurrences: 2

Context: ...    ds_train = Dataset.from_list(dataset)         ds_valid = ds_train         datasets = DatasetDict(       ...

[View in documentation](test_peft_integration.py_docs.md)

### `dummy_input`

Occurrences: 19

Context: ... """         from peft import LoraConfig          dummy_input = torch.LongTensor([[0, 1, 2, 3, 4, 5, 6, 7]]).to...

[View in documentation](test_peft_integration.py_docs.md)

### `dummy_state_dict`

Occurrences: 15

Context: ...       check_torch_load_is_safe()                 dummy_state_dict = torch.load(state_dict_path, weights_only=True) ...

[View in documentation](test_peft_integration.py_docs.md)

### `enable_adapters`

Occurrences: 2

Context: ...self):         """         A test that checks if `enable_adapters` and `disable_adapters` methods work as expected....

[View in documentation](test_peft_integration.py_docs.md)

### `err_msg`

Occurrences: 2

Context: ...ers()))                 else:                     err_msg = r"The version of PEFT you are using does not su...

[View in documentation](test_peft_integration.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...=tokenized_datasets["train"],                     eval_dataset=tokenized_datasets["val"],                 )     ...

[View in documentation](test_peft_integration.py_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...          num_train_epochs=3,                     eval_strategy="epoch",                     save_strategy="epoch...

[View in documentation](test_peft_integration.py_docs.md)

### `from_list`

Occurrences: 1

Context: ... row, "label": i % 2})         ds_train = Dataset.from_list(dataset)         ds_valid = ds_train         data...

[View in documentation](test_peft_integration.py_docs.md)

### `from_pretrained`

Occurrences: 45

Context: ...that tests the basic usage of PEFT model through `from_pretrained`.         This checks if we pass a remote folder ...

[View in documentation](test_peft_integration.py_docs.md)

### `frozen_output`

Occurrences: 2

Context: ...3, 4, 5, 6, 7]]).to(torch_device)                 frozen_output = model.get_input_embeddings()(dummy_input)      ...

[View in documentation](test_peft_integration.py_docs.md)

### `get_adapter_state_dict`

Occurrences: 3

Context: ...e test that checks if the returned state dict of `get_adapter_state_dict()` method contains         the expected keys.    ...

[View in documentation](test_peft_integration.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...rch_device)                 frozen_output = model.get_input_embeddings()(dummy_input)                 self.assertTrue(fr...

[View in documentation](test_peft_integration.py_docs.md)

### `get_logger`

Occurrences: 5

Context: ...ected on it.         """         logger = logging.get_logger("transformers.integrations.peft")          for mo...

[View in documentation](test_peft_integration.py_docs.md)

### `get_peft_model`

Occurrences: 2

Context: ... import LoraConfig, PrefixTuningConfig, TaskType, get_peft_model          # create a small sequence classification...

[View in documentation](test_peft_integration.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...ut.requires_grad is False)                  model.gradient_checkpointing_enable()                  # Since here we attached the h...

[View in documentation](test_peft_integration.py_docs.md)

### `hf_device_map`

Occurrences: 5

Context: ...itLt")                 self.assertTrue(peft_model.hf_device_map is not None)                  # dummy generation ...

[View in documentation](test_peft_integration.py_docs.md)

### `hf_hub_download`

Occurrences: 5

Context: ... Dataset, DatasetDict from huggingface_hub import hf_hub_download from packaging import version from torch import n...

[View in documentation](test_peft_integration.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t  from datasets import Dataset, DatasetDict from huggingface_hub import hf_hub_download from packaging import vers...

[View in documentation](test_peft_integration.py_docs.md)

### `importlib`

Occurrences: 4

Context: ...sions and # limitations under the License. import importlib import os import re import tempfile import unitte...

[View in documentation](test_peft_integration.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...      task_type=TaskType.SEQ_CLS,                 inference_mode=False,                 prefix_projection=True,   ...

[View in documentation](test_peft_integration.py_docs.md)

### `init_lora_weights`

Occurrences: 12

Context: ...device)                  peft_config = LoraConfig(init_lora_weights=False)                  peft_model.add_adapter(pe...

[View in documentation](test_peft_integration.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...eneration                 _ = peft_model.generate(input_ids=torch.LongTensor([[0, 1, 2, 3, 4, 5, 6, 7]]).to(t...

[View in documentation](test_peft_integration.py_docs.md)

### `is_lcmu_supported`

Occurrences: 2

Context: ...nfig          min_version_lcmu = "0.13.0"         is_lcmu_supported = version.parse(importlib.metadata.version("peft"...

[View in documentation](test_peft_integration.py_docs.md)

### `is_peft_loaded`

Occurrences: 6

Context: ...uners.tuners_utils import BaseTunerLayer          is_peft_loaded = False          for _, m in model.named_modules(...

[View in documentation](test_peft_integration.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ansformers.utils import check_torch_load_is_safe, is_torch_available   if is_torch_available():     import torch   @re...

[View in documentation](test_peft_integration.py_docs.md)

### `is_trainable`

Occurrences: 2

Context: ...ode_false(self):         """         When passing is_trainable=True, the LoRA modules should be in training mode...

[View in documentation](test_peft_integration.py_docs.md)

### `lm_head`

Occurrences: 12

Context: ...Config(init_lora_weights=False, modules_to_save=["lm_head"])                 model.add_adapter(peft_config)...

[View in documentation](test_peft_integration.py_docs.md)

### `load_adapter`

Occurrences: 13

Context: ...sertRaises(ValueError):                     model.load_adapter(peft_model_id=None)                  state_dict_p...

[View in documentation](test_peft_integration.py_docs.md)

### `load_best_model_at_end`

Occurrences: 4

Context: ...6         # There is a potential error when using load_best_model_at_end=True with a prompt learning PEFT method. This is ...

[View in documentation](test_peft_integration.py_docs.md)

### `logits_adapter_mixed`

Occurrences: 3

Context: ...s() == ["adapter-2", "default"])                  logits_adapter_mixed = model(dummy_input)                 self.assertF...

[View in documentation](test_peft_integration.py_docs.md)

### `logits_original_model`

Occurrences: 2

Context: ...ained(model_id).to(torch_device)                  logits_original_model = model(dummy_input).logits                  peft...

[View in documentation](test_peft_integration.py_docs.md)

### `lora_generator`

Occurrences: 2

Context: ...Logs(pipeline_logger, logging.ERROR):             lora_generator = pipeline(                 task="text-generation...

[View in documentation](test_peft_integration.py_docs.md)

### `lora_model`

Occurrences: 2

Context: ...AutoTokenizer.from_pretrained(BASE_PATH)          lora_model = PeftModel.from_pretrained(             model,  ...

[View in documentation](test_peft_integration.py_docs.md)

### `low_cpu_mem_usage`

Occurrences: 7

Context: ...age(self):         """         Check the usage of low_cpu_mem_usage, which is supported in PEFT >= 0.13.0         """...

[View in documentation](test_peft_integration.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...):             return tokenizer(examples["text"], max_length=128, truncation=True, padding="max_length")      ...

[View in documentation](test_peft_integration.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...he adapter too             _ = peft_pipe("Hello", max_new_tokens=20)      def test_peft_add_adapter_with_state_dic...

[View in documentation](test_peft_integration.py_docs.md)

### `min_version_delete_adapter`

Occurrences: 2

Context: ...for when deleting an adapter.         """         min_version_delete_adapter = "0.18.0"         if version.parse(importlib.met...

[View in documentation](test_peft_integration.py_docs.md)

### `min_version_lcmu`

Occurrences: 2

Context: ... """         from peft import LoraConfig          min_version_lcmu = "0.13.0"         is_lcmu_supported = version.pa...

[View in documentation](test_peft_integration.py_docs.md)

### `model_from_pretrained`

Occurrences: 2

Context: ...l.save_pretrained(tmpdirname)                     model_from_pretrained = transformers_class.from_pretrained(tmpdirname)....

[View in documentation](test_peft_integration.py_docs.md)

### `model_id`

Occurrences: 50

Context: ...er("transformers.integrations.peft")          for model_id in self.peft_test_model_ids:             for tran...

[View in documentation](test_peft_integration.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...er.from_pretrained(model_id, padding_side="left", model_type="opt")          def tokenize_function(examples): ...

[View in documentation](test_peft_integration.py_docs.md)

### `modules_to_save`

Occurrences: 16

Context: ...peft_config = LoraConfig(init_lora_weights=False, modules_to_save=["lm_head"])                 model.add_adapter(pe...

[View in documentation](test_peft_integration.py_docs.md)

### `named_modules`

Occurrences: 4

Context: ...is_peft_loaded = False          for _, m in model.named_modules():             if isinstance(m, BaseTunerLayer): ...

[View in documentation](test_peft_integration.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...backward()                  for _, param in model.named_parameters():                     if param.requires_grad:   ...

[View in documentation](test_peft_integration.py_docs.md)

### `non_frozen_output`

Occurrences: 2

Context: ...to set                 # properly                 non_frozen_output = model.get_input_embeddings()(dummy_input)      ...

[View in documentation](test_peft_integration.py_docs.md)

### `nonexistent_adapter`

Occurrences: 3

Context: ..., msg):                     model.delete_adapter("nonexistent_adapter")                  model.add_adapter(peft_config_...

[View in documentation](test_peft_integration.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...rSequenceClassification.from_pretrained(model_id, num_labels=2)             base_model.config.pad_token_id = t...

[View in documentation](test_peft_integration.py_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...       output_dir=tmpdirname,                     num_train_epochs=3,                     eval_strategy="epoch",    ...

[View in documentation](test_peft_integration.py_docs.md)

### `num_virtual_tokens`

Occurrences: 1

Context: ...          prefix_projection=True,                 num_virtual_tokens=10,             ),         }          for peft_ty...

[View in documentation](test_peft_integration.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...ing_args = TrainingArguments(                     output_dir=tmpdirname,                     num_train_epochs=...

[View in documentation](test_peft_integration.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... from huggingface_hub import hf_hub_download from packaging import version from torch import nn  from transfo...

[View in documentation](test_peft_integration.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...l_id, num_labels=2)             base_model.config.pad_token_id = tokenizer.pad_token_id             peft_model =...

[View in documentation](test_peft_integration.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, padding_side="left", model_type="opt")          def tokenize_f...

[View in documentation](test_peft_integration.py_docs.md)

### `peft`

Occurrences: 30

Context: ...lass PeftTesterMixin:     peft_test_model_ids = ("peft-internal-testing/tiny-OPTForCausalLM-lora",)     ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft.tuners.tuners_utils`

Occurrences: 2

Context: ...adapters injected on it.         """         from peft.tuners.tuners_utils import BaseTunerLayer          is_peft_loaded = F...

[View in documentation](test_peft_integration.py_docs.md)

### `peft.utils`

Occurrences: 1

Context: ...         from peft import LoraConfig         from peft.utils import ModulesToSaveWrapper          for model_id...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_config`

Occurrences: 46

Context: ...ained(model_id).to(torch_device)                  peft_config = LoraConfig(init_lora_weights=False)            ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_configs`

Occurrences: 2

Context: ...efix-tuning is expected to raise an error         peft_configs = {             "lora": LoraConfig(task_type=Task...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_logits`

Occurrences: 2

Context: ...t_model.add_adapter(peft_config)                  peft_logits = peft_model(dummy_input).logits                 ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_logits_disabled`

Occurrences: 2

Context: ...   peft_model.disable_adapters()                  peft_logits_disabled = peft_model(dummy_input).logits                 ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_logits_enabled`

Occurrences: 3

Context: ...    peft_model.enable_adapters()                  peft_logits_enabled = peft_model(dummy_input).logits                 ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_model`

Occurrences: 48

Context: ... CaptureLogger(logger) as cl:                     peft_model = transformers_class.from_pretrained(model_id).to...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_model_id`

Occurrences: 15

Context: ..., 6, 7]]).to(torch_device)          for model_id, peft_model_id in zip(self.transformers_test_model_ids, self.pef...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_params`

Occurrences: 2

Context: ...ine("text-generation", base_model_id)             peft_params = list(peft_pipe.model.parameters())             ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_pipe`

Occurrences: 3

Context: ...s, self.transformers_test_model_ids):             peft_pipe = pipeline("text-generation", adapter_id)        ...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_prefix`

Occurrences: 2

Context: ... # 1. Remove PEFT-specific prefix                 peft_prefix = "base_model.model."                 key = key.r...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_test_model_ids`

Occurrences: 16

Context: ...re_peft @require_torch class PeftTesterMixin:     peft_test_model_ids = ("peft-internal-testing/tiny-OPTForCausalLM-lor...

[View in documentation](test_peft_integration.py_docs.md)

### `peft_type`

Occurrences: 2

Context: ..._tokens=10,             ),         }          for peft_type, peft_config in peft_configs.items():            ...

[View in documentation](test_peft_integration.py_docs.md)

### `pipeline`

Occurrences: 9

Context: ...e test that tests the basic usage of PEFT model + pipeline         """         from transformers import pipe...

[View in documentation](test_peft_integration.py_docs.md)

### `pipeline_logger`

Occurrences: 2

Context: ...arning message is not present in the logs         pipeline_logger = logging.get_logger("transformers.pipelines.base...

[View in documentation](test_peft_integration.py_docs.md)

### `prefix_projection`

Occurrences: 1

Context: ...            inference_mode=False,                 prefix_projection=True,                 num_virtual_tokens=10,     ...

[View in documentation](test_peft_integration.py_docs.md)

### `pytorch_model`

Occurrences: 5

Context: ...tmpdirname))                     self.assertTrue("pytorch_model.bin" not in os.listdir(tmpdirname))              ...

[View in documentation](test_peft_integration.py_docs.md)

### `quantization_config`

Occurrences: 5

Context: ...                     model_id, device_map="auto", quantization_config=bnb_config                 )                  mod...

[View in documentation](test_peft_integration.py_docs.md)

### `require_bitsandbytes`

Occurrences: 4

Context: ...ers.testing_utils import (     CaptureLogger,     require_bitsandbytes,     require_peft,     require_torch,     require...

[View in documentation](test_peft_integration.py_docs.md)

### `require_peft`

Occurrences: 2

Context: ...     CaptureLogger,     require_bitsandbytes,     require_peft,     require_torch,     require_torch_accelerator...

[View in documentation](test_peft_integration.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...,     require_bitsandbytes,     require_peft,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_peft_integration.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...ndbytes,     require_peft,     require_torch,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_peft_integration.py_docs.md)

### `requires_grad`

Occurrences: 14

Context: ....assertTrue(module.modules_to_save.default.weight.requires_grad)                         self.assertTrue("lm_head...

[View in documentation](test_peft_integration.py_docs.md)

### `safe_serialization`

Occurrences: 3

Context: ...           peft_model.save_pretrained(tmpdirname, safe_serialization=False)                     self.assertTrue("adapt...

[View in documentation](test_peft_integration.py_docs.md)

### `save_pretrained`

Occurrences: 13

Context: ...        Test that checks various combinations of `save_pretrained` with a model that has adapters loaded         on...

[View in documentation](test_peft_integration.py_docs.md)

### `save_strategy`

Occurrences: 1

Context: ...       eval_strategy="epoch",                     save_strategy="epoch",                     load_best_model_at_e...

[View in documentation](test_peft_integration.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...      module = peft_model.model.decoder.layers[0].self_attn.v_proj                 self.assertTrue(module.__c...

[View in documentation](test_peft_integration.py_docs.md)

### `set_adapter`

Occurrences: 3

Context: ...ate(input_ids=dummy_input)                  model.set_adapter("default")                 self.assertTrue(model....

[View in documentation](test_peft_integration.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...ained(model_id).to(torch_device)                  state_dict = peft_model.get_adapter_state_dict()            ...

[View in documentation](test_peft_integration.py_docs.md)

### `state_dict_path`

Occurrences: 8

Context: ...load_adapter(peft_model_id=None)                  state_dict_path = hf_hub_download(peft_model_id, "adapter_model.b...

[View in documentation](test_peft_integration.py_docs.md)

### `task_type`

Occurrences: 2

Context: ...  peft_configs = {             "lora": LoraConfig(task_type=TaskType.SEQ_CLS),             "prefix-tuning": P...

[View in documentation](test_peft_integration.py_docs.md)

### `tempfile`

Occurrences: 11

Context: ...ense. import importlib import os import re import tempfile import unittest  from datasets import Dataset, Da...

[View in documentation](test_peft_integration.py_docs.md)

### `test_delete_adapter`

Occurrences: 1

Context: ...       model.save_pretrained(tmpdirname)      def test_delete_adapter(self):         """         Enhanced test for `del...

[View in documentation](test_peft_integration.py_docs.md)

### `test_delete_adapter_with_modules_to_save`

Occurrences: 1

Context: ...assertIn("adapter_2", model.peft_config)      def test_delete_adapter_with_modules_to_save(self):         """         Ensure that modules_to...

[View in documentation](test_peft_integration.py_docs.md)

### `test_delete_adapter_with_modules_to_save_old_peft_warns`

Occurrences: 1

Context: ...odules_to_save)  # i.e. empty ModuleDict      def test_delete_adapter_with_modules_to_save_old_peft_warns(self):         """         When PEFT < 0.18.0 is ...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_adapter`

Occurrences: 1

Context: ...ogits_disabled, atol=1e-12, rtol=1e-12))      def test_peft_add_adapter(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_adapter_from_pretrained`

Occurrences: 1

Context: ...1, 2, 3, 4, 5, 6, 7]]).to(torch_device))      def test_peft_add_adapter_from_pretrained(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_adapter_modules_to_save`

Occurrences: 1

Context: ...rectly_converted(model_from_pretrained))      def test_peft_add_adapter_modules_to_save(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_adapter_training_gradient_checkpointing`

Occurrences: 1

Context: ... self.assertTrue(param.grad is not None)      def test_peft_add_adapter_training_gradient_checkpointing(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_adapter_with_state_dict`

Occurrences: 1

Context: ... = peft_pipe("Hello", max_new_tokens=20)      def test_peft_add_adapter_with_state_dict(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_adapter_with_state_dict_low_cpu_mem_usage`

Occurrences: 1

Context: ... = model.generate(input_ids=dummy_input)      def test_peft_add_adapter_with_state_dict_low_cpu_mem_usage(self):         """         Check the usage of low...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_add_multi_adapter`

Occurrences: 1

Context: ... self.assertTrue(param.grad is not None)      def test_peft_add_multi_adapter(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_enable_disable_adapters`

Occurrences: 1

Context: ...ck_lora_correctly_converted(peft_model))      def test_peft_enable_disable_adapters(self):         """         A test that checks if ...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_from_pretrained`

Occurrences: 1

Context: ...rn BitsAndBytesConfig(load_in_8bit=True)      def test_peft_from_pretrained(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_from_pretrained_hub_kwargs`

Occurrences: 1

Context: ...em_usage=True,                         )      def test_peft_from_pretrained_hub_kwargs(self):         """         Tests different combin...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_from_pretrained_kwargs`

Occurrences: 1

Context: ...rch_accelerator     @require_bitsandbytes     def test_peft_from_pretrained_kwargs(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_from_pretrained_missing_keys_warning`

Occurrences: 1

Context: ...              self.assertIn(msg, cl.out)      def test_peft_from_pretrained_missing_keys_warning(self):         """         Test for warning when ...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_from_pretrained_unexpected_keys_warning`

Occurrences: 1

Context: ...._check_lora_correctly_converted(model))      def test_peft_from_pretrained_unexpected_keys_warning(self):         """         Test for warning when ...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_load_adapter_training_inference_mode_false`

Occurrences: 1

Context: ...modules())                     del model      def test_peft_load_adapter_training_inference_mode_false(self):         """         When passing is_traina...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_load_adapter_training_inference_mode_true`

Occurrences: 1

Context: ...              self.assertIn(msg, cl.out)      def test_peft_load_adapter_training_inference_mode_true(self):         """         By default, when loadi...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_pipeline`

Occurrences: 1

Context: ...etensors" not in os.listdir(tmpdirname))      def test_peft_pipeline(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_pipeline_no_warning`

Occurrences: 1

Context: ...                         trainer.train()      def test_peft_pipeline_no_warning(self):         """         Test to verify that th...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_save_pretrained`

Occurrences: 1

Context: ...          self.assertTrue("lora" in key)      def test_peft_save_pretrained(self):         """         Test that checks vario...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_save_quantized`

Occurrences: 1

Context: ...rch_accelerator     @require_bitsandbytes     def test_peft_save_quantized(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_save_quantized_regression`

Occurrences: 1

Context: ...rch_accelerator     @require_bitsandbytes     def test_peft_save_quantized_regression(self):         """         Simple test that tests...

[View in documentation](test_peft_integration.py_docs.md)

### `test_peft_state_dict`

Occurrences: 1

Context: ...1, 2, 3, 4, 5, 6, 7]]).to(torch_device))      def test_peft_state_dict(self):         """         Simple test that check...

[View in documentation](test_peft_integration.py_docs.md)

### `test_prefix_tuning_trainer_load_best_model_at_end_error`

Occurrences: 1

Context: ...uires_grad for p in module.parameters())      def test_prefix_tuning_trainer_load_best_model_at_end_error(self):         # Original issue: https://github.c...

[View in documentation](test_peft_integration.py_docs.md)

### `test_subfolder`

Occurrences: 1

Context: ...apter_kwargs = {"revision": "main", "subfolder": "test_subfolder"}          model = AutoModelForCausalLM.from_pret...

[View in documentation](test_peft_integration.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ainingArguments,     logging, ) from transformers.testing_utils import (     CaptureLogger,     require_bitsandby...

[View in documentation](test_peft_integration.py_docs.md)

### `tokenize_function`

Occurrences: 2

Context: ...dding_side="left", model_type="opt")          def tokenize_function(examples):             return tokenizer(examples[...

[View in documentation](test_peft_integration.py_docs.md)

### `tokenized_datasets`

Occurrences: 3

Context: ..., truncation=True, padding="max_length")          tokenized_datasets = datasets.map(tokenize_function, batched=True)  ...

[View in documentation](test_peft_integration.py_docs.md)

### `torch`

Occurrences: 20

Context: ...f_hub_download from packaging import version from torch import nn  from transformers import (     AutoMod...

[View in documentation](test_peft_integration.py_docs.md)

### `torch_device`

Occurrences: 31

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils import check_torch_loa...

[View in documentation](test_peft_integration.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ...          args=training_args,                     train_dataset=tokenized_datasets["train"],                     ...

[View in documentation](test_peft_integration.py_docs.md)

### `training_args`

Occurrences: 2

Context: ...mporaryDirectory() as tmpdirname:                 training_args = TrainingArguments(                     output_d...

[View in documentation](test_peft_integration.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...ckaging import version from torch import nn  from transformers import (     AutoModelForCausalLM,     AutoModelF...

[View in documentation](test_peft_integration.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ainer,     TrainingArguments,     logging, ) from transformers.testing_utils import (     CaptureLogger,     require_bitsandby...

[View in documentation](test_peft_integration.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils import check_torch_load_is_safe, is_torch_availab...

[View in documentation](test_peft_integration.py_docs.md)

### `transformers_class`

Occurrences: 47

Context: ...l_id in self.peft_test_model_ids:             for transformers_class in self.transformers_test_model_classes:         ...

[View in documentation](test_peft_integration.py_docs.md)

### `transformers_test_model_classes`

Occurrences: 22

Context: ...nternal-testing/tiny-random-OPTForCausalLM",)     transformers_test_model_classes = (AutoModelForCausalLM, OPTForCausalLM)   # TODO...

[View in documentation](test_peft_integration.py_docs.md)

### `transformers_test_model_ids`

Occurrences: 13

Context: ...-internal-testing/tiny-OPTForCausalLM-lora",)     transformers_test_model_ids = ("hf-internal-testing/tiny-random-OPTForCausalL...

[View in documentation](test_peft_integration.py_docs.md)

### `tuners_utils`

Occurrences: 2

Context: ...ected on it.         """         from peft.tuners.tuners_utils import BaseTunerLayer          is_peft_loaded = F...

[View in documentation](test_peft_integration.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ortlib import os import re import tempfile import unittest  from datasets import Dataset, DatasetDict from h...

[View in documentation](test_peft_integration.py_docs.md)

### `v_proj`

Occurrences: 5

Context: ...le = peft_model.model.decoder.layers[0].self_attn.v_proj                 self.assertTrue(module.__class__....

[View in documentation](test_peft_integration.py_docs.md)

### `version`

Occurrences: 11

Context: ..._hub import hf_hub_download from packaging import version from torch import nn  from transformers import ( ...

[View in documentation](test_peft_integration.py_docs.md)

### `warn_msg`

Occurrences: 4

Context: ..._logger("transformers.integrations.peft")         warn_msg = "The deleted adapter contains modules_to_save" ...

[View in documentation](test_peft_integration.py_docs.md)

### `weights_only`

Occurrences: 4

Context: ...   dummy_state_dict = torch.load(state_dict_path, weights_only=True)                  model.load_adapter(adapter...

[View in documentation](test_peft_integration.py_docs.md)

