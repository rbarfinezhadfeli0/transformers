# Keywords: test_modeling_utils.py

**File**: `tests/utils/test_modeling_utils.py`
**Keywords extracted**: 558

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...elerator_available              parser = argparse.ArgumentParser()             parser.add_argument("model_id", typ...

[View in documentation](test_modeling_utils.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 13

Context: ...formers.modeling_attn_mask_utils import (         AttentionMaskConverter,         _create_4d_causal_attention_mask,       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `AttentionMaskTester`

Occurrences: 1

Context: ..._card.data.tags, new_tags)   @require_torch class AttentionMaskTester(unittest.TestCase):     def check_non_causal(self...

[View in documentation](test_modeling_utils.py_docs.md)

### `AutoConfig`

Occurrences: 13

Context: ...ytest import mark  from transformers import (     AutoConfig,     AutoModel,     AutoModelForImageClassificati...

[View in documentation](test_modeling_utils.py_docs.md)

### `AutoModel`

Occurrences: 31

Context: ...k  from transformers import (     AutoConfig,     AutoModel,     AutoModelForImageClassification,     AutoMod...

[View in documentation](test_modeling_utils.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 29

Context: ...import nn      from transformers import (         AutoModelForCausalLM,         AutoTokenizer,         BertConfig,      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `AutoModelForImageClassification`

Occurrences: 5

Context: ...rmers import (     AutoConfig,     AutoModel,     AutoModelForImageClassification,     AutoModelForSequenceClassification,     Bart...

[View in documentation](test_modeling_utils.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 3

Context: ...toModel,     AutoModelForImageClassification,     AutoModelForSequenceClassification,     BartConfig,     BartForConditionalGeneration...

[View in documentation](test_modeling_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...rs import (         AutoModelForCausalLM,         AutoTokenizer,         BertConfig,         BertModel,         C...

[View in documentation](test_modeling_utils.py_docs.md)

### `BartConfig`

Occurrences: 2

Context: ...tion,     AutoModelForSequenceClassification,     BartConfig,     BartForConditionalGeneration,     CLIPTextMo...

[View in documentation](test_modeling_utils.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 2

Context: ...delForSequenceClassification,     BartConfig,     BartForConditionalGeneration,     CLIPTextModelWithProjection,     DynamicCach...

[View in documentation](test_modeling_utils.py_docs.md)

### `BaseModel`

Occurrences: 7

Context: ...     # Fake pretrained models for tests     class BaseModel(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `BaseModelWithMissingKeys`

Occurrences: 3

Context: ...  return self.linear_2(self.linear(x))      class BaseModelWithMissingKeys(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `BaseModelWithTiedWeights`

Occurrences: 4

Context: ...  return self.linear_2(self.linear(x))      class BaseModelWithTiedWeights(PreTrainedModel):         config_class = PreTrain...

[View in documentation](test_modeling_utils.py_docs.md)

### `BaseModelWithUnexpectedKeys`

Occurrences: 5

Context: ...  return self.linear_2(self.linear(x))      class BaseModelWithUnexpectedKeys(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `BertConfig`

Occurrences: 22

Context: ...oModelForCausalLM,         AutoTokenizer,         BertConfig,         BertModel,         CLIPTextModel,       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `BertModel`

Occurrences: 106

Context: ...       AutoTokenizer,         BertConfig,         BertModel,         CLIPTextModel,         GenerationMixin, ...

[View in documentation](test_modeling_utils.py_docs.md)

### `CalledProcessError`

Occurrences: 1

Context: ...k=True, timeout=60)             except subprocess.CalledProcessError as e:                 raise Exception(f"The follo...

[View in documentation](test_modeling_utils.py_docs.md)

### `CaptureLogger`

Occurrences: 15

Context: ...ransformers.testing_utils import (     TOKEN,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     Test...

[View in documentation](test_modeling_utils.py_docs.md)

### `CompileCounter`

Occurrences: 1

Context: ...mask=None)              compile_counter = testing.CompileCounter()             opt_fn = torch.compile(f, dynamic=T...

[View in documentation](test_modeling_utils.py_docs.md)

### `ConnectError`

Occurrences: 1

Context: ...test_func.attempt = 1                 raise httpx.ConnectError("Connection failed")             # Second attempt...

[View in documentation](test_modeling_utils.py_docs.md)

### `Create4dCausalAttentionMaskModel`

Occurrences: 2

Context: ...   )             return attention_mask      class Create4dCausalAttentionMaskModel(nn.Module):         def forward(self, inputs_embe...

[View in documentation](test_modeling_utils.py_docs.md)

### `CustomConfig`

Occurrences: 6

Context: ..."))  from test_module.custom_configuration import CustomConfig   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_utils.py_docs.md)

### `CustomModel`

Occurrences: 9

Context: ..._file     from test_module.custom_modeling import CustomModel     from torch import nn      from transformers i...

[View in documentation](test_modeling_utils.py_docs.md)

### `CyrilVallez`

Occurrences: 2

Context: ...@unittest.skip("TODO fix offloaded in another PR @CyrilVallez")     def test_device_map_works_with_unexpected_k...

[View in documentation](test_modeling_utils.py_docs.md)

### `DummyBertWithMixin`

Occurrences: 3

Context: ...rit from `GenerationMixin` directly         class DummyBertWithMixin(BertModel, GenerationMixin):             pass    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `DummyBertWithParent`

Occurrences: 2

Context: ...erit from a model that can generate         class DummyBertWithParent(DummyBertWithMixin):             pass          wi...

[View in documentation](test_modeling_utils.py_docs.md)

### `DummyBertWithPrepareInputs`

Occurrences: 2

Context: ...ated in v4.45 and removed in v4.51.         class DummyBertWithPrepareInputs(BertModel):             def prepare_inputs_for_ge...

[View in documentation](test_modeling_utils.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...lGeneration,     CLIPTextModelWithProjection,     DynamicCache,     GPT2Config,     GPT2LMHeadModel,     LlavaCo...

[View in documentation](test_modeling_utils.py_docs.md)

### `EnvironmentError`

Occurrences: 9

Context: ...IGHTS_NAME)))              with self.assertRaises(EnvironmentError):                 _ = BertModel.from_pretrained(t...

[View in documentation](test_modeling_utils.py_docs.md)

### `GenerationMixin`

Occurrences: 5

Context: ...        BertModel,         CLIPTextModel,         GenerationMixin,         PreTrainedModel,         T5Config,      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `HfApi`

Occurrences: 4

Context: ...t httpx import pytest from huggingface_hub import HfApi, split_torch_state_dict_into_shards from paramete...

[View in documentation](test_modeling_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_modeling_utils.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...vailable_flash`")          with self.assertRaises(ImportError) as cm:             _ = AutoModel.from_pretrained...

[View in documentation](test_modeling_utils.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.LayerNorm = TestGammaBetaNorm()         self.post_init()   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `LlavaConfig`

Occurrences: 2

Context: ...icCache,     GPT2Config,     GPT2LMHeadModel,     LlavaConfig,     LlavaForConditionalGeneration,     MistralCo...

[View in documentation](test_modeling_utils.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 13

Context: ...Config,     GPT2LMHeadModel,     LlavaConfig,     LlavaForConditionalGeneration,     MistralConfig,     MistralForCausalLM,     O...

[View in documentation](test_modeling_utils.py_docs.md)

### `LoggingLevel`

Occurrences: 13

Context: ..._utils import (     TOKEN,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     TestCasePlus,     hub_...

[View in documentation](test_modeling_utils.py_docs.md)

### `MistralConfig`

Occurrences: 5

Context: ...avaConfig,     LlavaForConditionalGeneration,     MistralConfig,     MistralForCausalLM,     OPTConfig,     OPTFo...

[View in documentation](test_modeling_utils.py_docs.md)

### `MistralModel`

Occurrences: 2

Context: ...ansformers.models.mistral.modeling_mistral import MistralModel from transformers.testing_utils import (     TOKE...

[View in documentation](test_modeling_utils.py_docs.md)

### `MockInnerModel`

Occurrences: 2

Context: ...bute but no get_decoder method."""          class MockInnerModel:             """Mock model without get_decoder me...

[View in documentation](test_modeling_utils.py_docs.md)

### `MockWrapperModel`

Occurrences: 2

Context: ...coder method."""              pass          class MockWrapperModel:             """Mock wrapper with model attribute...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelCard`

Occurrences: 2

Context: ...tmp_repo:             from huggingface_hub import ModelCard              new_tags = ["tag-1", "tag-2"]       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelOnTheFlyConversionTester`

Occurrences: 1

Context: ..."linear_2": "disk"})   @slow @require_torch class ModelOnTheFlyConversionTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelPushToHubTester`

Occurrences: 1

Context: ...lf.token)   @require_torch @is_staging_test class ModelPushToHubTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelUtilsTest`

Occurrences: 1

Context: ...   return models_are_equal   @require_torch class ModelUtilsTest(TestCasePlus):     def setUp(self):         self....

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelWithDirectParam`

Occurrences: 2

Context: ...elf.linear2(self.linear(self.base(x)))      class ModelWithDirectParam(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelWithDirectParamSubmodule`

Occurrences: 2

Context: ...   return self.base(x @ self.weight.T)      class ModelWithDirectParamSubmodule(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelWithHead`

Occurrences: 15

Context: ...issing_keys.discard("linear_2.weight")      class ModelWithHead(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `ModelWithHeadAndTiedWeights`

Occurrences: 2

Context: ... return self.linear(self.submodule(x))      class ModelWithHeadAndTiedWeights(PreTrainedModel):         base_model_prefix = "ba...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyConfig`

Occurrences: 8

Context: ...odel_with_tensor_extra_state(self):         class MyConfig(PreTrainedConfig):             def __init__(self,...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyConfigA`

Occurrences: 4

Context: ...ute(self):         # custom configs         class MyConfigA(PreTrainedConfig):             pass          clas...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyConfigB`

Occurrences: 3

Context: ...reTrainedConfig):             pass          class MyConfigB(PreTrainedConfig):             pass          clas...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyConfigC`

Occurrences: 3

Context: ...reTrainedConfig):             pass          class MyConfigC(PreTrainedConfig):             pass          # cu...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyModel`

Occurrences: 6

Context: ...  self.some_counter = state.item()          class MyModel(PreTrainedModel):             config_class = MyCo...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyModelA`

Occurrences: 5

Context: ...      pass          # custom models         class MyModelA(PreTrainedModel):             config: dict       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyModelB`

Occurrences: 2

Context: ...          config_class = MyConfigA          class MyModelB(MyModelA):             config: MyConfigB         ...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyModelC`

Occurrences: 2

Context: ...lA):             config: MyConfigB          class MyModelC(MyModelA):             config_class = MyConfigC  ...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyModelD`

Occurrences: 2

Context: ...          config_class = MyConfigC          class MyModelD(MyModelA):             pass          # child conf...

[View in documentation](test_modeling_utils.py_docs.md)

### `MyModule`

Occurrences: 4

Context: ...        super().__init__(**kwargs)          class MyModule(torch.nn.Module):             def __init__(self):...

[View in documentation](test_modeling_utils.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...             """         )          with tempfile.NamedTemporaryFile(mode="w+", suffix=".py") as tmp:             tmp....

[View in documentation](test_modeling_utils.py_docs.md)

### `Path`

Occurrences: 6

Context: ...k import uuid import warnings from pathlib import Path  import httpx import pytest from huggingface_hub ...

[View in documentation](test_modeling_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 33

Context: ...OPTForCausalLM,     OwlViTForObjectDetection,     PreTrainedConfig,     T5Config,     T5ForConditionalGeneration,   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 15

Context: ...  CLIPTextModel,         GenerationMixin,         PreTrainedModel,         T5Config,         T5ForConditionalGenera...

[View in documentation](test_modeling_utils.py_docs.md)

### `Prepare4dAttentionMaskModel`

Occurrences: 2

Context: ...   )             return attention_mask      class Prepare4dAttentionMaskModel(nn.Module):         def forward(self, mask, input...

[View in documentation](test_modeling_utils.py_docs.md)

### `Prepare4dCausalAttentionMaskModel`

Occurrences: 2

Context: ...missing_keys.discard("decoder.weight")      class Prepare4dCausalAttentionMaskModel(nn.Module):         def forward(self, inputs_embe...

[View in documentation](test_modeling_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...works with dtype being strings like "float32" for PyTorch backend         model = AutoModel.from_pretrained...

[View in documentation](test_modeling_utils.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ....from_pretrained("hf-internal-testing/tiny-random-RobertaModel", use_safetensors=True)          # test that erro...

[View in documentation](test_modeling_utils.py_docs.md)

### `RuntimeError`

Occurrences: 6

Context: ...         # call the method as usual, than raise a RuntimeError             original_set_default_dtype(*args, **k...

[View in documentation](test_modeling_utils.py_docs.md)

### `SiglipForImageClassification`

Occurrences: 1

Context: ..._IMAGE_CLASSIF = "hf-internal-testing/tiny-random-SiglipForImageClassification" TINY_LLAVA = "hf-internal-testing/tiny-random-Ll...

[View in documentation](test_modeling_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 48

Context: ...offline_mode = True                 with tempfile.TemporaryDirectory() as tmpdir:                     LOG.info("Tempor...

[View in documentation](test_modeling_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 8

Context: ...  TOKEN,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     TestCasePlus,     hub_retry,     is_staging_...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestAttentionImplementation`

Occurrences: 1

Context: ...al(expanded_mask, result))   @require_torch class TestAttentionImplementation(unittest.TestCase):     @unittest.skip("Just a bi...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestCase`

Occurrences: 6

Context: ...rn attention_mask      class TestOffline(unittest.TestCase):         def test_offline(self):             # U...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestCasePlus`

Occurrences: 4

Context: ...gger,     LoggingLevel,     TemporaryHubRepo,     TestCasePlus,     hub_retry,     is_staging_test,     require_...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestGammaBetaNorm`

Occurrences: 2

Context: ...means they cannot be in a test class method class TestGammaBetaNorm(torch.nn.Module):     def __init__(self):        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestGetDecoder`

Occurrences: 1

Context: ...ertEqual(model.my_layer.some_counter, 42)   class TestGetDecoder(unittest.TestCase):     def test_causal_lm_get_de...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestModelGammaBeta`

Occurrences: 3

Context: ...return self.gamma.sum() + self.beta.sum()   class TestModelGammaBeta(PreTrainedModel):     def __init__(self, config):...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestOffline`

Occurrences: 1

Context: ...ype)             return attention_mask      class TestOffline(unittest.TestCase):         def test_offline(self...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestSaveAndLoadModelWithExtraState`

Occurrences: 1

Context: .../transformers/core_model_loading.py#L512" ) class TestSaveAndLoadModelWithExtraState(TestCasePlus):     """     This test checks that ...

[View in documentation](test_modeling_utils.py_docs.md)

### `TestTensorSharing`

Occurrences: 1

Context: ...on." in str(cm.exception))   @require_torch class TestTensorSharing(TestCasePlus):     def test_disjoint(self):      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...ith non-float type         with self.assertRaises(ValueError):             model = AutoModel.from_config(confi...

[View in documentation](test_modeling_utils.py_docs.md)

### `__init__`

Occurrences: 33

Context: ...     config_class = PreTrainedConfig          def __init__(self, config):             super().__init__(confi...

[View in documentation](test_modeling_utils.py_docs.md)

### `_init_weights`

Occurrences: 4

Context: ...     config_class = PreTrainedConfig          def _init_weights(self, module):             pass          def __in...

[View in documentation](test_modeling_utils.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...aded_model_with_direct_params(self):         from accelerate import dispatch_model          device_map = {"sub...

[View in documentation](test_modeling_utils.py_docs.md)

### `accelerate_tests`

Occurrences: 7

Context: ...require_non_hpu     @require_accelerate     @mark.accelerate_tests     @require_torch_multi_accelerator     @slow   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...er = argparse.ArgumentParser()             parser.add_argument("model_id", type=str)             parser.add_argu...

[View in documentation](test_modeling_utils.py_docs.md)

### `add_model_tags`

Occurrences: 1

Context: ...True(model.model_tags is None)              model.add_model_tags(new_tags)              self.assertTrue(model.mode...

[View in documentation](test_modeling_utils.py_docs.md)

### `added_key`

Occurrences: 3

Context: ...dict = model.state_dict()             state_dict["added_key"] = copy.deepcopy(state_dict["linear.weight"])   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `additional_mask`

Occurrences: 11

Context: ... check_to_4d(self, mask_converter, q_len, kv_len, additional_mask=None, bsz=3):         mask_2d = torch.ones((bsz, ...

[View in documentation](test_modeling_utils.py_docs.md)

### `all_downloaded_files`

Occurrences: 6

Context: ...    cache_dir=tmp_dir,             )              all_downloaded_files = glob.glob(os.path.join(tmp_dir, "*", "snapshots...

[View in documentation](test_modeling_utils.py_docs.md)

### `all_shards`

Occurrences: 2

Context: ...    index = json.loads(f.read())                  all_shards = set(index["weight_map"].values())              ...

[View in documentation](test_modeling_utils.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... torch             import time             import argparse             from transformers import AutoModelFor...

[View in documentation](test_modeling_utils.py_docs.md)

### `assert_called`

Occurrences: 1

Context: ... call the fake head request             mock_head.assert_called()      @require_accelerate     @mark.accelerate_t...

[View in documentation](test_modeling_utils.py_docs.md)

### `assert_close`

Occurrences: 20

Context: ....parameters()):                     torch.testing.assert_close(p1, p2)      def test_checkpoint_sharding_from_hu...

[View in documentation](test_modeling_utils.py_docs.md)

### `attention_mask`

Occurrences: 49

Context: ...           past_key_values_length = 4             attention_mask = _prepare_4d_causal_attention_mask(             ...

[View in documentation](test_modeling_utils.py_docs.md)

### `attn_implementation`

Occurrences: 24

Context: ...   # test that the model can be instantiated with attn_implementation of either         # 1. explicit from_pretrained's...

[View in documentation](test_modeling_utils.py_docs.md)

### `attn_implementation_available`

Occurrences: 8

Context: ...mentation argument with a config argument         attn_implementation_available = ["eager", "sdpa"]          if is_flash_attn_ava...

[View in documentation](test_modeling_utils.py_docs.md)

### `attn_mask_converter`

Occurrences: 6

Context: ...1, 1], [0, 1, 1, 1, 1]]).to(torch.int64)          attn_mask_converter = AttentionMaskConverter(is_causal=True)         ...

[View in documentation](test_modeling_utils.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...     self.assertDictEqual(                 config.auto_map,                 {"AutoConfig": "custom_configura...

[View in documentation](test_modeling_utils.py_docs.md)

### `bad_device_params`

Occurrences: 3

Context: ...ng is correctly loaded on accelerator             bad_device_params = {k for k, v in model.named_parameters() if v.de...

[View in documentation](test_modeling_utils.py_docs.md)

### `base_model`

Occurrences: 9

Context: ...rained(tmp_dir, use_safetensors=True)             base_model = AutoModel.from_pretrained(tmp_dir)             ...

[View in documentation](test_modeling_utils.py_docs.md)

### `base_model_prefix`

Occurrences: 7

Context: ...sts     class BaseModel(PreTrainedModel):         base_model_prefix = "base"         config_class = PreTrainedConfig ...

[View in documentation](test_modeling_utils.py_docs.md)

### `base_model_with_offload`

Occurrences: 2

Context: ...er = os.path.join(tmp_dir, "offload")             base_model_with_offload = AutoModel.from_pretrained(                 tmp_...

[View in documentation](test_modeling_utils.py_docs.md)

### `base_state_dict`

Occurrences: 4

Context: ... head and base without prefix though.             base_state_dict = base_model.state_dict()             head_state_...

[View in documentation](test_modeling_utils.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...    def forward(self, inputs_embeds):             batch_size, seq_length, _ = inputs_embeds.shape             ...

[View in documentation](test_modeling_utils.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ng is shown when the pad_token_id is equal to the bos_token_id."):             logger.warning_once.cache_clear()...

[View in documentation](test_modeling_utils.py_docs.md)

### `bot_opened_pr`

Occurrences: 6

Context: ...get_repo_discussions(self.repo_name)              bot_opened_pr = None             bot_opened_pr_title = None    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `bot_opened_pr_title`

Occurrences: 6

Context: ...me)              bot_opened_pr = None             bot_opened_pr_title = None              for discussion in discussions...

[View in documentation](test_modeling_utils.py_docs.md)

### `broadcast_to`

Occurrences: 1

Context: ...):         mask_indices = (mask_2d != 1)[:, None].broadcast_to((bsz, q_len, kv_len))         mask_4d_values = ma...

[View in documentation](test_modeling_utils.py_docs.md)

### `bsz_idx`

Occurrences: 2

Context: ...  if additional_mask is not None:             for bsz_idx, seq_idx in additional_mask:                 mask...

[View in documentation](test_modeling_utils.py_docs.md)

### `c_mask_len`

Occurrences: 4

Context: ...re added for         # the sliding window         c_mask_len = kv_len - context - 1         num_mask_triangle ...

[View in documentation](test_modeling_utils.py_docs.md)

### `cache_clear`

Occurrences: 9

Context: ...en_id is None."):             logger.warning_once.cache_clear()             with LoggingLevel(logging.WARNING):...

[View in documentation](test_modeling_utils.py_docs.md)

### `cache_dir`

Occurrences: 13

Context: ...r = hub_api.snapshot_download(TINY_IMAGE_CLASSIF, cache_dir=tmpdir)                      LOG.info("Model %s d...

[View in documentation](test_modeling_utils.py_docs.md)

### `can_generate`

Occurrences: 13

Context: ...        """Tests the behavior of `PreTrainedModel.can_generate` method."""         logger = logging.get_logger("...

[View in documentation](test_modeling_utils.py_docs.md)

### `capture_output`

Occurrences: 1

Context: ...to 15-20s                 _ = subprocess.run(cmd, capture_output=True, env=self.get_env(), text=True, check=True, ...

[View in documentation](test_modeling_utils.py_docs.md)

### `catch_warnings`

Occurrences: 2

Context: ...ig.repetition_penalty = 3.0         with warnings.catch_warnings(record=True) as warning_list:             with te...

[View in documentation](test_modeling_utils.py_docs.md)

### `check_models_equal`

Occurrences: 6

Context: ...ration"  LOG = logging.get_logger(__name__)   def check_models_equal(model1, model2):     models_are_equal = True     ...

[View in documentation](test_modeling_utils.py_docs.md)

### `check_non_causal`

Occurrences: 4

Context: ...s AttentionMaskTester(unittest.TestCase):     def check_non_causal(self, bsz, q_len, kv_len, mask_2d, mask_4d):     ...

[View in documentation](test_modeling_utils.py_docs.md)

### `check_to_4d`

Occurrences: 16

Context: ...t torch.logical_or(is_inf, is_min).all()      def check_to_4d(self, mask_converter, q_len, kv_len, additional_m...

[View in documentation](test_modeling_utils.py_docs.md)

### `check_to_causal`

Occurrences: 7

Context: ...al(bsz, q_len, kv_len, mask_2d, mask_4d)      def check_to_causal(self, mask_converter, q_len, kv_len, bsz=3):     ...

[View in documentation](test_modeling_utils.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...ME,     WEIGHTS_INDEX_NAME,     WEIGHTS_NAME,     check_torch_load_is_safe, ) from transformers.utils.import_utils import ( ...

[View in documentation](test_modeling_utils.py_docs.md)

### `commit_description`

Occurrences: 2

Context: ..._repo.repo_id, create_pr=True, token=self._token, commit_description=COMMIT_DESCRIPTION             )             self...

[View in documentation](test_modeling_utils.py_docs.md)

### `commit_details`

Occurrences: 2

Context: ...ogle-bert/bert-base-uncased") ``` """             commit_details = model.push_to_hub(                 tmp_repo.rep...

[View in documentation](test_modeling_utils.py_docs.md)

### `compile_counter`

Occurrences: 3

Context: ...mask(input_ids, attention_mask=None)              compile_counter = testing.CompileCounter()             opt_fn = t...

[View in documentation](test_modeling_utils.py_docs.md)

### `compiled_model`

Occurrences: 6

Context: ... res_non_compiled = model(inputs_embeds)          compiled_model = torch.compile(model, fullgraph=True)          r...

[View in documentation](test_modeling_utils.py_docs.md)

### `compute_num_context_mask`

Occurrences: 3

Context: ...tokens_masked = (q_len * (q_len - 1) // 2) + self.compute_num_context_mask(kv_len, context, q_len)             num_tokens_ma...

[View in documentation](test_modeling_utils.py_docs.md)

### `config`

Occurrences: 250

Context: ...ss = PreTrainedConfig          def __init__(self, config):             super().__init__(config)           ...

[View in documentation](test_modeling_utils.py_docs.md)

### `config.json`

Occurrences: 6

Context: ...pe(model_path):             file = f"{model_path}/config.json"             with open(file, encoding="utf-8") as...

[View in documentation](test_modeling_utils.py_docs.md)

### `config_class`

Occurrences: 18

Context: ...odel):         base_model_prefix = "base"         config_class = PreTrainedConfig          def __init__(self, co...

[View in documentation](test_modeling_utils.py_docs.md)

### `config_dict`

Occurrences: 2

Context: ...en(f"{model_path}/config.json") as f:             config_dict = json.load(f)         self.assertEqual(config_di...

[View in documentation](test_modeling_utils.py_docs.md)

### `config_no_pad_token`

Occurrences: 3

Context: ... CaptureLogger(logger) as cl:                     config_no_pad_token = PreTrainedConfig()                     config_n...

[View in documentation](test_modeling_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...        logger = logging.get_logger("transformers.configuration_utils")         with LoggingLevel(logging.WARNING):    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `constants`

Occurrences: 20

Context: ... imported             from huggingface_hub import constants              from transformers.utils import hub  ...

[View in documentation](test_modeling_utils.py_docs.md)

### `converted_model`

Occurrences: 12

Context: ...ken=self.token, safe_serialization=False)         converted_model = BertModel.from_pretrained(self.repo_name, use_s...

[View in documentation](test_modeling_utils.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_utils.py_docs.md)

### `core_model_loading`

Occurrences: 1

Context: ...eeed5fb9adc2f8c7adb46639c8e41963/src/transformers/core_model_loading.py#L512" ) class TestSaveAndLoadModelWithExtraSta...

[View in documentation](test_modeling_utils.py_docs.md)

### `create_pr`

Occurrences: 1

Context: ...el.push_to_hub(                 tmp_repo.repo_id, create_pr=True, token=self._token, commit_description=COMMI...

[View in documentation](test_modeling_utils.py_docs.md)

### `current_accelerator`

Occurrences: 1

Context: ...gs()              device_type = torch.accelerator.current_accelerator().type if is_torch_accelerator_available() else "...

[View in documentation](test_modeling_utils.py_docs.md)

### `custom_configuration`

Occurrences: 2

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig   if is_torch_available():   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `custom_modeling`

Occurrences: 2

Context: ... save_file as safe_save_file     from test_module.custom_modeling import CustomModel     from torch import nn      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `cut_mask_len`

Occurrences: 3

Context: ...ngle = c_mask_len * (c_mask_len + 1) // 2         cut_mask_len = max(c_mask_len - q_len, 0)         num_cut_mask...

[View in documentation](test_modeling_utils.py_docs.md)

### `d_ff`

Occurrences: 1

Context: ...cab_size=128,             d_model=32,             d_ff=64,             num_layers=2,             num_hea...

[View in documentation](test_modeling_utils.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...rtConfig(             vocab_size=128,             d_model=32,             encoder_layers=2,             dec...

[View in documentation](test_modeling_utils.py_docs.md)

### `debug`

Occurrences: 4

Context: ...istralForCausalLM._set_default_dtype          def debug(*args, **kwargs):             # call the method a...

[View in documentation](test_modeling_utils.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...           encoder_attention_heads=4,             decoder_attention_heads=4,             encoder_ffn_dim=64,             de...

[View in documentation](test_modeling_utils.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...ds=4,             encoder_ffn_dim=64,             decoder_ffn_dim=64,         )         model = BartForConditionalG...

[View in documentation](test_modeling_utils.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...del=32,             encoder_layers=2,             decoder_layers=2,             encoder_attention_heads=4,        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `default_cache`

Occurrences: 4

Context: ...nv1 = constants.HUGGINGFACE_HUB_CACHE             default_cache = constants.default_cache_path             transf...

[View in documentation](test_modeling_utils.py_docs.md)

### `default_cache_path`

Occurrences: 6

Context: ...E_HUB_CACHE             default_cache = constants.default_cache_path             transformers_cache = hub.TRANSFORMERS...

[View in documentation](test_modeling_utils.py_docs.md)

### `delete_repo`

Occurrences: 1

Context: ...     def tearDown(self) -> None:         self.api.delete_repo(self.repo_name)      def test_safetensors_on_the_...

[View in documentation](test_modeling_utils.py_docs.md)

### `derived_model`

Occurrences: 2

Context: ...disk_offload_derived_to_base_model(self):         derived_model = AutoModelForCausalLM.from_pretrained("hf-intern...

[View in documentation](test_modeling_utils.py_docs.md)

### `device_map`

Occurrences: 35

Context: ...none_quantization_config(self):         # Needs a device_map for to enter the low_cpu_mem branch. We also load...

[View in documentation](test_modeling_utils.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...          args = parser.parse_args()              device_type = torch.accelerator.current_accelerator().type if...

[View in documentation](test_modeling_utils.py_docs.md)

### `disjoint_names`

Occurrences: 4

Context: ...te_dict = {"a": a, "b": b}          shared_names, disjoint_names = _find_disjoint([{"a", "b"}], state_dict)       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `dispatch_model`

Occurrences: 4

Context: ...rect_params(self):         from accelerate import dispatch_model          device_map = {"submodule": "cpu", "linea...

[View in documentation](test_modeling_utils.py_docs.md)

### `early_stopping`

Occurrences: 5

Context: ...          # The default for `num_beams` is 1 and `early_stopping` is False         self.assertTrue(model.config.nu...

[View in documentation](test_modeling_utils.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...yers=2,             decoder_layers=2,             encoder_attention_heads=4,             decoder_attention_heads=4,        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...           decoder_attention_heads=4,             encoder_ffn_dim=64,             decoder_ffn_dim=64,         )    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...cab_size=128,             d_model=32,             encoder_layers=2,             decoder_layers=2,             enco...

[View in documentation](test_modeling_utils.py_docs.md)

### `env_error`

Occurrences: 2

Context: ...ilable         with self.assertRaises(OSError) as env_error:             BertModel.from_pretrained("hf-intern...

[View in documentation](test_modeling_utils.py_docs.md)

### `error_msgs`

Occurrences: 1

Context: ...]), 0)         self.assertEqual(len(loading_info["error_msgs"]), 0)          config = BertConfig.from_pretrain...

[View in documentation](test_modeling_utils.py_docs.md)

### `expanded_mask`

Occurrences: 10

Context: ..., [1, 1, 1], [0, 1, 1]]).to(torch.int64)          expanded_mask = torch.Tensor(             [                 [[[...

[View in documentation](test_modeling_utils.py_docs.md)

### `explicit_transformers_weight_in_config`

Occurrences: 2

Context: ... = BertModel.from_pretrained("hf-internal-testing/explicit_transformers_weight_in_config")         self.assertEqual(model.num_parameters()...

[View in documentation](test_modeling_utils.py_docs.md)

### `explicit_transformers_weight_in_config_sharded`

Occurrences: 2

Context: ... = BertModel.from_pretrained("hf-internal-testing/explicit_transformers_weight_in_config_sharded")         self.assertEqual(model.num_parameters()...

[View in documentation](test_modeling_utils.py_docs.md)

### `explicit_transformers_weights`

Occurrences: 4

Context: .../explicit_transformers_weight_in_config")         explicit_transformers_weights = model.config.transformers_weights          with...

[View in documentation](test_modeling_utils.py_docs.md)

### `extra_state`

Occurrences: 1

Context: ...nd from_pretrained currently only supports tensor extra_state")     def test_save_and_load_model_with_dict_extr...

[View in documentation](test_modeling_utils.py_docs.md)

### `extra_states`

Occurrences: 1

Context: ...t_extra_state.      Currently, only tensor-valued extra_states are supported.     """      def test_save_and_loa...

[View in documentation](test_modeling_utils.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...size=128,             hidden_size=32,             ffn_dim=64,             num_hidden_layers=2,             ...

[View in documentation](test_modeling_utils.py_docs.md)

### `filename_to_tensors`

Occurrences: 3

Context: ...write(content)          # Save each shard         filename_to_tensors = shards.filename_to_tensors.items()         for ...

[View in documentation](test_modeling_utils.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...           )         self.assertTrue("the package flash_attn seems to be not installed" in str(cm.exception)) ...

[View in documentation](test_modeling_utils.py_docs.md)

### `forward`

Occurrences: 15

Context: ...r(5, 5)             self.post_init()          def forward(self, x):             return self.linear_2(self.l...

[View in documentation](test_modeling_utils.py_docs.md)

### `frame_count`

Occurrences: 1

Context: ...ids)             self.assertEqual(compile_counter.frame_count, 0)      @require_torch_accelerator     @slow    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `from_config`

Occurrences: 12

Context: ...rom_pretrained(TINY_T5)         model = AutoModel.from_config(config)         # XXX: isn't supported         # ...

[View in documentation](test_modeling_utils.py_docs.md)

### `from_pretrained`

Occurrences: 198

Context: ...                  AutoModelForImageClassification.from_pretrained(TINY_IMAGE_CLASSIF, revision="main")             ...

[View in documentation](test_modeling_utils.py_docs.md)

### `generation_config`

Occurrences: 10

Context: ...al-testing/tiny-random-MistralForCausalLM` has a `generation_config.json`         # containing `bos_token_id: 1`     ...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ...h a different code path         model_path = self.get_auto_remove_tmp_dir()          # baseline - we know TINY_T5 is fp32 m...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_decoder`

Occurrences: 24

Context: ...del = MistralForCausalLM(cfg)         dec = model.get_decoder()          assert dec is model.model, f"Expected ...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_default_dtype`

Occurrences: 5

Context: ...  def setUp(self):         self.old_dtype = torch.get_default_dtype()         super().setUp()      def tearDown(self)...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_disk_only_shard_files`

Occurrences: 2

Context: ...entire shards placed on disk in order to trigger `get_disk_only_shard_files`.         # Unexpected keys (mtp) should be remov...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...subprocess.run(cmd, capture_output=True, env=self.get_env(), text=True, check=True, timeout=60)            ...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_extra_state`

Occurrences: 3

Context: ...le/generated/torch.nn.Module.html#torch.nn.Module.get_extra_state.      Currently, only tensor-valued extra_states ...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_logger`

Occurrences: 6

Context: ...dom-LlavaForConditionalGeneration"  LOG = logging.get_logger(__name__)   def check_models_equal(model1, model2...

[View in documentation](test_modeling_utils.py_docs.md)

### `get_repo_discussions`

Occurrences: 9

Context: ...ors account"):             discussions = self.api.get_repo_discussions(self.repo_name)             discussion = next(dis...

[View in documentation](test_modeling_utils.py_docs.md)

### `glob`

Occurrences: 5

Context: ...limitations under the License. import copy import glob import json import os import os.path import subpr...

[View in documentation](test_modeling_utils.py_docs.md)

### `head_state_dict`

Occurrences: 3

Context: ..._state_dict = base_model.state_dict()             head_state_dict = model.state_dict()             base_state_dict[...

[View in documentation](test_modeling_utils.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...nfig = BertConfig(                 vocab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, i...

[View in documentation](test_modeling_utils.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...layer = MyModule()              def forward(self, hidden_states, attention_mask):                 return self.my_...

[View in documentation](test_modeling_utils.py_docs.md)

### `httpx`

Occurrences: 6

Context: ... import warnings from pathlib import Path  import httpx import pytest from huggingface_hub import HfApi, ...

[View in documentation](test_modeling_utils.py_docs.md)

### `hub_api`

Occurrences: 4

Context: ...e tests", TINY_IMAGE_CLASSIF)                     hub_api = HfApi()                     local_dir = hub_api...

[View in documentation](test_modeling_utils.py_docs.md)

### `hub_cache_env`

Occurrences: 4

Context: ...  offlfine_env = hub._is_offline_mode             hub_cache_env = constants.HF_HUB_CACHE             hub_cache_en...

[View in documentation](test_modeling_utils.py_docs.md)

### `hub_retry`

Occurrences: 2

Context: ...evel,     TemporaryHubRepo,     TestCasePlus,     hub_retry,     is_staging_test,     require_accelerate,    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 4

Context: ...hlib import Path  import httpx import pytest from huggingface_hub import HfApi, split_torch_state_dict_into_shards ...

[View in documentation](test_modeling_utils.py_docs.md)

### `identical_names`

Occurrences: 4

Context: ...te_dict = {"a": a, "b": b}          shared_names, identical_names = _find_identical([{"a", "b"}], state_dict)      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...             config=model_config,                 ignore_mismatched_sizes=True,                 dtype=torch.float16,       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...": 4,             "num_channels": 3,             "image_size": 224,             "patch_size": 16,         }   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...eck_torch_load_is_safe, ) from transformers.utils.import_utils import (     is_flash_attn_2_available,     is_fl...

[View in documentation](test_modeling_utils.py_docs.md)

### `index_file`

Occurrences: 3

Context: ...e] = os.path.getsize(shard_file)                  index_file = os.path.join(tmp_dir, WEIGHTS_INDEX_NAME)      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `initial_model`

Occurrences: 27

Context: ...n_heads=4, intermediate_size=37         )         initial_model = BertModel(config)          initial_model.push_t...

[View in documentation](test_modeling_utils.py_docs.md)

### `inner_dec`

Occurrences: 3

Context: ...out infinite recursion, got {type(dec)}"          inner_dec = model.model.get_decoder()         assert inner_...

[View in documentation](test_modeling_utils.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...ors="pt")         output = model.generate(inputs["input_ids"].to(f"{torch_device}:0"))          text_output =...

[View in documentation](test_modeling_utils.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ...onMaskModel(nn.Module):         def forward(self, inputs_embeds):             batch_size, seq_length, _ = inputs_...

[View in documentation](test_modeling_utils.py_docs.md)

### `intermediate_size`

Occurrences: 21

Context: ...e=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37             )             model = BertModel(co...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_causal`

Occurrences: 14

Context: ...onverter.sliding_window         if mask_converter.is_causal and context is None:             # k * (k+1) / 2 ...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_contiguous`

Occurrences: 2

Context: ....assertTrue(model.owlvit.visual_projection.weight.is_contiguous())          model = OwlViTForObjectDetection.from...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_flash_attn_available`

Occurrences: 3

Context: ...ransformers.modeling_flash_attention_utils import is_flash_attn_available from transformers.models.mistral.modeling_mistral...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_inf`

Occurrences: 2

Context: ...k_4d_values = mask_4d[:, 0][mask_indices]         is_inf = mask_4d_values == -float("inf")         is_min ...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_kernels_available`

Occurrences: 5

Context: ...n_2_available,     is_flash_attn_3_available,     is_kernels_available,     is_torch_npu_available, )   sys.path.append(...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_min`

Occurrences: 2

Context: ... is_inf = mask_4d_values == -float("inf")         is_min = mask_4d_values == torch.finfo(mask_4d.dtype).mi...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...raryHubRepo,     TestCasePlus,     hub_retry,     is_staging_test,     require_accelerate,     require_non_hpu,    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_torch_accelerator_available`

Occurrences: 2

Context: ...usalLM             from transformers.utils import is_torch_accelerator_available              parser = argparse.ArgumentParser()  ...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...    T5Config,     T5ForConditionalGeneration,     is_torch_available,     logging, ) from transformers.modeling_flash_...

[View in documentation](test_modeling_utils.py_docs.md)

### `is_torch_npu_available`

Occurrences: 4

Context: ...h_attn_3_available,     is_kernels_available,     is_torch_npu_available, )   sys.path.append(str(Path(__file__).parent.pa...

[View in documentation](test_modeling_utils.py_docs.md)

### `isin_mps_friendly`

Occurrences: 5

Context: ...     )     from transformers.pytorch_utils import isin_mps_friendly      # Fake pretrained models for tests     class...

[View in documentation](test_modeling_utils.py_docs.md)

### `json`

Occurrences: 22

Context: ...under the License. import copy import glob import json import os import os.path import subprocess import...

[View in documentation](test_modeling_utils.py_docs.md)

### `key_value_length`

Occurrences: 11

Context: ...mask_converter.to_4d(mask_2d, query_length=q_len, key_value_length=kv_len, dtype=torch.float32)          assert mask...

[View in documentation](test_modeling_utils.py_docs.md)

### `kv_len`

Occurrences: 36

Context: ...Case):     def check_non_causal(self, bsz, q_len, kv_len, mask_2d, mask_4d):         mask_indices = (mask_...

[View in documentation](test_modeling_utils.py_docs.md)

### `language_model`

Occurrences: 10

Context: ...rained(TINY_LLAVA)         self.assertEqual(model.language_model.dtype, torch.float32)         self.assertEqual(mo...

[View in documentation](test_modeling_utils.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...p = {"transformer.wte": 0, "transformer.wpe": 0, "lm_head": 0, "transformer.ln_f": 1}         for i in rang...

[View in documentation](test_modeling_utils.py_docs.md)

### `ln_f`

Occurrences: 4

Context: ... "transformer.wpe": 0, "lm_head": 0, "transformer.ln_f": 1}         for i in range(12):             devi...

[View in documentation](test_modeling_utils.py_docs.md)

### `load_info`

Occurrences: 4

Context: ...in(tmp_dir, WEIGHTS_NAME))             new_model, load_info = BaseModelWithTiedWeights.from_pretrained(tmp_di...

[View in documentation](test_modeling_utils.py_docs.md)

### `loaded_model_card`

Occurrences: 2

Context: ...tmp_repo.repo_id, token=self._token)              loaded_model_card = ModelCard.load(tmp_repo.repo_id)             se...

[View in documentation](test_modeling_utils.py_docs.md)

### `loading_info`

Occurrences: 12

Context: ...tModel.from_pretrained(model_name)         model, loading_info = BertModel.from_pretrained(model_name, output_lo...

[View in documentation](test_modeling_utils.py_docs.md)

### `local_dir`

Occurrences: 4

Context: ...            hub_api = HfApi()                     local_dir = hub_api.snapshot_download(TINY_IMAGE_CLASSIF, c...

[View in documentation](test_modeling_utils.py_docs.md)

### `local_files_only`

Occurrences: 2

Context: ...             TINY_IMAGE_CLASSIF, revision="main", local_files_only=True                         )                   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `logical_or`

Occurrences: 1

Context: ...rch.finfo(mask_4d.dtype).min         assert torch.logical_or(is_inf, is_min).all()      def check_to_4d(self, ...

[View in documentation](test_modeling_utils.py_docs.md)

### `low_cpu_mem`

Occurrences: 1

Context: ...f):         # Needs a device_map for to enter the low_cpu_mem branch. We also load AutoModelForSequenceClassifi...

[View in documentation](test_modeling_utils.py_docs.md)

### `mark`

Occurrences: 10

Context: ...meterized import parameterized from pytest import mark  from transformers import (     AutoConfig,     A...

[View in documentation](test_modeling_utils.py_docs.md)

### `mask_converter`

Occurrences: 39

Context: ...(is_inf, is_min).all()      def check_to_4d(self, mask_converter, q_len, kv_len, additional_mask=None, bsz=3):    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `mask_indices`

Occurrences: 2

Context: ...f, bsz, q_len, kv_len, mask_2d, mask_4d):         mask_indices = (mask_2d != 1)[:, None].broadcast_to((bsz, q_le...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_attempts`

Occurrences: 1

Context: ...     def test_hub_retry(self):         @hub_retry(max_attempts=2)         def test_func():             # First a...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_loading_time`

Occurrences: 6

Context: ... test_loading_is_fast_on_gpu(self, model_id: str, max_loading_time: float):         """         This test is used to...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...w:                 new_model.generate(random_ids, max_new_tokens=3)             self.assertTrue(len(w) == 0)      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...2,             num_attention_heads=4,             max_position_embeddings=512,         )         model = OPTForCausalLM(cfg...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_shard_size`

Occurrences: 15

Context: ...save_pretrained(os.path.join(tmp_dir, subfolder), max_shard_size="10KB")              with self.assertRaises(OSErr...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_size`

Occurrences: 4

Context: ...w save erases the old checkpoint.             for max_size in ["50kB", "100kB", "200kB"]:                 mo...

[View in documentation](test_modeling_utils.py_docs.md)

### `max_size_int`

Occurrences: 2

Context: ...ize in shard_to_size.items():                     max_size_int = int(max_size[:-2]) * 10**3                     ...

[View in documentation](test_modeling_utils.py_docs.md)

### `method`

Occurrences: 6

Context: ...zable, which means they cannot be in a test class method class TestGammaBetaNorm(torch.nn.Module):     def...

[View in documentation](test_modeling_utils.py_docs.md)

### `min_inf`

Occurrences: 30

Context: ...d_mask, attention_mask, unmasked_value=0)         min_inf = torch.finfo(torch.float32).min         referenc...

[View in documentation](test_modeling_utils.py_docs.md)

### `mismatched_keys`

Occurrences: 1

Context: ...]), 8)         self.assertEqual(len(loading_info["mismatched_keys"]), 0)         self.assertEqual(len(loading_info[...

[View in documentation](test_modeling_utils.py_docs.md)

### `missing_keys`

Occurrences: 13

Context: ..._2(self.linear(x))          def tie_weights(self, missing_keys=None):             self.linear_2.weight = self.li...

[View in documentation](test_modeling_utils.py_docs.md)

### `missing_model_file_error`

Occurrences: 6

Context: ...lable)         with self.assertRaises(OSError) as missing_model_file_error:             BertModel.from_pretrained("hf-intern...

[View in documentation](test_modeling_utils.py_docs.md)

### `mock_head`

Occurrences: 2

Context: ...x.Client.request", return_value=response_mock) as mock_head:             _ = BertModel.from_pretrained("hf-in...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_config`

Occurrences: 5

Context: ...]          for model_id in model_ids:             model_config = AutoConfig.from_pretrained(pretrained_model_nam...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_id`

Occurrences: 17

Context: ...bfolder(self):         subfolder = "bert"         model_id = "hf-internal-testing/tiny-random-bert-subfolder...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_ids`

Occurrences: 2

Context: ...e one which was described in the issue) .         model_ids = ["openai-community/gpt2"]          for model_id...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_inputs`

Occurrences: 9

Context: ...toTokenizer.from_pretrained(TINY_MISTRAL)         model_inputs = tokenizer("Hello, my dog is cute", return_tenso...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_loaded`

Occurrences: 8

Context: ...= BertModel.from_pretrained(tmp_dir)              model_loaded = BertModel.from_pretrained(tmp_dir, subfolder=su...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_name`

Occurrences: 7

Context: ...    def test_model_from_pretrained(self):         model_name = "google-bert/bert-base-uncased"         config ...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ... while training, then a cache is returned         model_outputs = model(**model_inputs, use_cache=True)         s...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_path`

Occurrences: 16

Context: ...latter goes through a different code path         model_path = self.get_auto_remove_tmp_dir()          # basel...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_ref`

Occurrences: 2

Context: ...   dtype=torch.float16,             )             model_ref = AutoModelForCausalLM.from_pretrained(pretrained...

[View in documentation](test_modeling_utils.py_docs.md)

### `model_tags`

Occurrences: 2

Context: ...mModel(config)              self.assertTrue(model.model_tags is None)              model.add_model_tags(new_ta...

[View in documentation](test_modeling_utils.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...onditionalGeneration,     )     from transformers.modeling_attn_mask_utils import (         AttentionMaskConverter,         ...

[View in documentation](test_modeling_utils.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...torch_available,     logging, ) from transformers.modeling_flash_attention_utils import is_flash_attn_available from transformers....

[View in documentation](test_modeling_utils.py_docs.md)

### `modeling_mistral`

Occurrences: 3

Context: ...h_attn_available from transformers.models.mistral.modeling_mistral import MistralModel from transformers.testing_uti...

[View in documentation](test_modeling_utils.py_docs.md)

### `modeling_utils`

Occurrences: 5

Context: ...ausal_attention_mask,     )     from transformers.modeling_utils import (         _find_disjoint,         _find_id...

[View in documentation](test_modeling_utils.py_docs.md)

### `models_are_equal`

Occurrences: 3

Context: ...__)   def check_models_equal(model1, model2):     models_are_equal = True     for model1_p, model2_p in zip(model1.p...

[View in documentation](test_modeling_utils.py_docs.md)

### `multi_modal_projector`

Occurrences: 5

Context: ...pe, torch.float16)         self.assertEqual(model.multi_modal_projector.linear_1.weight.dtype, torch.bfloat16)         se...

[View in documentation](test_modeling_utils.py_docs.md)

### `my_layer`

Occurrences: 8

Context: ...    super().__init__(config)                 self.my_layer = MyModule()              def forward(self, hidde...

[View in documentation](test_modeling_utils.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...model_config.n_head = 25             model_config.n_embd = 1600             model = AutoModelForCausalLM.f...

[View in documentation](test_modeling_utils.py_docs.md)

### `n_head`

Occurrences: 2

Context: ...odel_config.n_layer = 48             model_config.n_head = 25             model_config.n_embd = 1600      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...l_name_or_path=model_id)             model_config.n_layer = 48             model_config.n_head = 25        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...     n_layer=2,             n_head=4,             n_positions=512,         )         model = GPT2LMHeadModel(cf...

[View in documentation](test_modeling_utils.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...behavior. TODO fix Lysandre & Thom         config.name_or_path = model_name          model = BertModel.from_pret...

[View in documentation](test_modeling_utils.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...         bad_device_params = {k for k, v in model.named_parameters() if v.device != device}             if len(bad_d...

[View in documentation](test_modeling_utils.py_docs.md)

### `new_model`

Occurrences: 54

Context: ..., check the model can be reloaded                 new_model = BertModel.from_pretrained(tmp_dir, use_safetens...

[View in documentation](test_modeling_utils.py_docs.md)

### `new_model_with_offload`

Occurrences: 6

Context: ...er = os.path.join(tmp_dir, "offload")             new_model_with_offload = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_modeling_utils.py_docs.md)

### `new_tags`

Occurrences: 4

Context: ...rom huggingface_hub import ModelCard              new_tags = ["tag-1", "tag-2"]              CustomConfig.re...

[View in documentation](test_modeling_utils.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ch.randint(100, 1000, (1, 10))         with torch.no_grad():             outputs = model(input_ids)        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 22

Context: ...cab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37             )            ...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...m_pretrained(TINY_T5)          # The default for `num_beams` is 1 and `early_stopping` is False         self....

[View in documentation](test_modeling_utils.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_channels": 3,             "image_size": 224,             "...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_cut_mask`

Occurrences: 2

Context: ...cut_mask_len = max(c_mask_len - q_len, 0)         num_cut_mask = cut_mask_len * (cut_mask_len + 1) // 2         ...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...   d_ff=64,             num_layers=2,             num_heads=4,         )         model = T5ForConditionalGene...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 22

Context: ...g(                 vocab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...     d_model=32,             d_ff=64,             num_layers=2,             num_heads=4,         )         mod...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_mask_triangle`

Occurrences: 2

Context: ...        c_mask_len = kv_len - context - 1         num_mask_triangle = c_mask_len * (c_mask_len + 1) // 2         cut_...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_parameters`

Occurrences: 3

Context: ...weight_in_config")         self.assertEqual(model.num_parameters(), 87929)      def test_explicit_transformers_wei...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_tokens_masked`

Occurrences: 14

Context: ...okens are masked in triangualar masks             num_tokens_masked = bsz * (q_len * (q_len - 1) // 2)              i...

[View in documentation](test_modeling_utils.py_docs.md)

### `num_virtual_tokens`

Occurrences: 7

Context: ...ting virtual tokens like in prefix tuning         num_virtual_tokens = 3         past_key_values = [             (torc...

[View in documentation](test_modeling_utils.py_docs.md)

### `offlfine_env`

Occurrences: 2

Context: ...  from transformers.utils import hub              offlfine_env = hub._is_offline_mode             hub_cache_env ...

[View in documentation](test_modeling_utils.py_docs.md)

### `offload_folder`

Occurrences: 13

Context: ...odel.to(f"{torch_device}:0")(inputs)              offload_folder = os.path.join(tmp_dir, "offload")             ne...

[View in documentation](test_modeling_utils.py_docs.md)

### `offload_state_dict`

Occurrences: 2

Context: ...   offload_folder=offload_folder,                 offload_state_dict=True,             )             outputs2 = new_mo...

[View in documentation](test_modeling_utils.py_docs.md)

### `offloaded_model`

Occurrences: 3

Context: ...er = os.path.join(tmp_dir, "offload")             offloaded_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_modeling_utils.py_docs.md)

### `old_dtype`

Occurrences: 6

Context: ...(TestCasePlus):     def setUp(self):         self.old_dtype = torch.get_default_dtype()         super().setUp...

[View in documentation](test_modeling_utils.py_docs.md)

### `onloaded_model`

Occurrences: 2

Context: ... = "hf-internal-testing/tiny-random-gpt2"         onloaded_model = AutoModelForCausalLM.from_pretrained(model_id, ...

[View in documentation](test_modeling_utils.py_docs.md)

### `opt_fn`

Occurrences: 2

Context: ...le_counter = testing.CompileCounter()             opt_fn = torch.compile(f, dynamic=True, backend=compile_...

[View in documentation](test_modeling_utils.py_docs.md)

### `original_set_default_dtype`

Occurrences: 4

Context: ...ht after the call to `_set_default_dtype`         original_set_default_dtype = MistralForCausalLM._set_default_dtype          ...

[View in documentation](test_modeling_utils.py_docs.md)

### `os.path`

Occurrences: 67

Context: ...ort copy import glob import json import os import os.path import subprocess import sys import tempfile impo...

[View in documentation](test_modeling_utils.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...  config = BertConfig.from_pretrained(model_name, output_attentions=True, output_hidden_states=True)          # Not s...

[View in documentation](test_modeling_utils.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...om_pretrained(model_name, output_attentions=True, output_hidden_states=True)          # Not sure this is the intended be...

[View in documentation](test_modeling_utils.py_docs.md)

### `output_loading_info`

Occurrences: 6

Context: ...ding_info = BertModel.from_pretrained(model_name, output_loading_info=True)         self.assertIsNotNone(model)        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `outputs_from_saved`

Occurrences: 2

Context: ...           outputs = model(input_ids)             outputs_from_saved = new_model(input_ids)             torch.testing....

[View in documentation](test_modeling_utils.py_docs.md)

### `pad_token_id`

Occurrences: 14

Context: ...       with self.subTest("Ensure no warnings when pad_token_id is None."):             logger.warning_once.cache...

[View in documentation](test_modeling_utils.py_docs.md)

### `pad_token_ids`

Occurrences: 1

Context: ...elf.subTest("Ensure no warnings when there are no pad_token_ids in the input_ids."):             logger.warning_o...

[View in documentation](test_modeling_utils.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...rt HfApi, split_torch_state_dict_into_shards from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_utils.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ding_time", type=float)             args = parser.parse_args()              device_type = torch.accelerator.cu...

[View in documentation](test_modeling_utils.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...True)         self.assertIsInstance(model_outputs.past_key_values, DynamicCache)         self.assertTrue(model.trai...

[View in documentation](test_modeling_utils.py_docs.md)

### `past_key_values_length`

Occurrences: 11

Context: ..., seq_length, _ = inputs_embeds.shape             past_key_values_length = 4             attention_mask = _prepare_4d_caus...

[View in documentation](test_modeling_utils.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...": 3,             "image_size": 224,             "patch_size": 16,         }          cfg = LlavaConfig(      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...est.mock as mock import uuid import warnings from pathlib import Path  import httpx import pytest from hugg...

[View in documentation](test_modeling_utils.py_docs.md)

### `post_init`

Occurrences: 9

Context: ... self.linear_2 = nn.Linear(5, 5)             self.post_init()          def forward(self, x):             retu...

[View in documentation](test_modeling_utils.py_docs.md)

### `postsaved_output`

Occurrences: 2

Context: ...ained(tmp_dir, device_map=device_map)             postsaved_output = saved_model(inputs)[0]          torch.testing.a...

[View in documentation](test_modeling_utils.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...ate)          # 4 - Legacy: models with a custom `prepare_inputs_for_generation` can generate (it was assumed         # they inhe...

[View in documentation](test_modeling_utils.py_docs.md)

### `presaved_output`

Occurrences: 3

Context: ...d_folder=offload_folder             )             presaved_output = offloaded_model(inputs)[0]             offloade...

[View in documentation](test_modeling_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...        model_config = AutoConfig.from_pretrained(pretrained_model_name_or_path=model_id)             model_config.n_layer = 48  ...

[View in documentation](test_modeling_utils.py_docs.md)

### `push_to_hub`

Occurrences: 18

Context: ..._model = BertModel(config)          initial_model.push_to_hub(self.repo_name, token=self.token, safe_serializat...

[View in documentation](test_modeling_utils.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...ngs from pathlib import Path  import httpx import pytest from huggingface_hub import HfApi, split_torch_st...

[View in documentation](test_modeling_utils.py_docs.md)

### `pytorch_model`

Occurrences: 8

Context: ....assertTrue("does not appear to have a file named pytorch_model.bin" in str(env_error.exception))          # test...

[View in documentation](test_modeling_utils.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...     _find_identical,     )     from transformers.pytorch_utils import isin_mps_friendly      # Fake pretrained m...

[View in documentation](test_modeling_utils.py_docs.md)

### `q_len`

Occurrences: 45

Context: ...st.TestCase):     def check_non_causal(self, bsz, q_len, kv_len, mask_2d, mask_4d):         mask_indices ...

[View in documentation](test_modeling_utils.py_docs.md)

### `quant_method`

Occurrences: 1

Context: ...onfig)             config.quantization_config = {"quant_method": "unknown"}             model.save_pretrained(tm...

[View in documentation](test_modeling_utils.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...ned(             TINY_MISTRAL, device_map="auto", quantization_config=None         )         self.assertIsNotNone(model...

[View in documentation](test_modeling_utils.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...          mask_4d = mask_converter.to_4d(mask_2d, query_length=q_len, key_value_length=kv_len, dtype=torch.float...

[View in documentation](test_modeling_utils.py_docs.md)

### `raise_for_status`

Occurrences: 1

Context: ... response_mock.headers = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             ...

[View in documentation](test_modeling_utils.py_docs.md)

### `random_ids`

Occurrences: 9

Context: ...sin_mps_friendly` matches `torch.isin`"""         random_ids = torch.randint(0, 100, (100,))         # We can ...

[View in documentation](test_modeling_utils.py_docs.md)

### `random_test_integer`

Occurrences: 3

Context: ...        # We can match against an integer         random_test_integer = torch.randint(0, 100, (1,)).item()         self...

[View in documentation](test_modeling_utils.py_docs.md)

### `random_test_tensor`

Occurrences: 6

Context: ...      # We can match against an 0D tensor         random_test_tensor = torch.randint(0, 100, (1,)).squeeze()         s...

[View in documentation](test_modeling_utils.py_docs.md)

### `ref_model`

Occurrences: 2

Context: ... the model below, just a sharded version.         ref_model = BertModel.from_pretrained("hf-internal-testing/...

[View in documentation](test_modeling_utils.py_docs.md)

### `reference_output`

Occurrences: 4

Context: ...             ]         ).to(torch.int64)          reference_output = torch.Tensor(             [                 [[[...

[View in documentation](test_modeling_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 4

Context: ...elf._token) as tmp_repo:             CustomConfig.register_for_auto_class()             CustomModel.register_for_auto_class...

[View in documentation](test_modeling_utils.py_docs.md)

### `register_module`

Occurrences: 4

Context: ...d_weights_keys = ["weight"]          model.linear.register_module("transform_a", transform_a)         model.linear....

[View in documentation](test_modeling_utils.py_docs.md)

### `remove_dtype`

Occurrences: 3

Context: ...ertEqual(model.dtype, torch.float32)          def remove_dtype(model_path):             file = f"{model_path}/co...

[View in documentation](test_modeling_utils.py_docs.md)

### `repetition_penalty`

Occurrences: 6

Context: ...same default         self.assertTrue(model.config.repetition_penalty == 1.0)         self.assertTrue(model.generation_...

[View in documentation](test_modeling_utils.py_docs.md)

### `repo_id`

Occurrences: 16

Context: ...el(config)             model.push_to_hub(tmp_repo.repo_id, token=self._token)              new_model = Bert...

[View in documentation](test_modeling_utils.py_docs.md)

### `repo_name`

Occurrences: 36

Context: ...token)      def setUp(self) -> None:         self.repo_name = f"{self.user}/test-model-on-the-fly-{uuid.uuid4...

[View in documentation](test_modeling_utils.py_docs.md)

### `repos`

Occurrences: 4

Context: ...   """         Transformers supports loading from repos where the weights file is explicitly set in the c...

[View in documentation](test_modeling_utils.py_docs.md)

### `requested_attn_implementation`

Occurrences: 13

Context: ...vailable.append("flash_attention_3")          for requested_attn_implementation in attn_implementation_available:             mod...

[View in documentation](test_modeling_utils.py_docs.md)

### `require_accelerate`

Occurrences: 9

Context: ...CasePlus,     hub_retry,     is_staging_test,     require_accelerate,     require_non_hpu,     require_read_token,    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `require_non_hpu`

Occurrences: 2

Context: ...     is_staging_test,     require_accelerate,     require_non_hpu,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_utils.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...     require_accelerate,     require_non_hpu,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_utils.py_docs.md)

### `require_torch`

Occurrences: 12

Context: ...     require_non_hpu,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_utils.py_docs.md)

### `require_torch_accelerator`

Occurrences: 8

Context: ...u,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_modeling_utils.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_utils.py_docs.md)

### `res_compiled`

Occurrences: 6

Context: ...l = torch.compile(model, fullgraph=True)          res_compiled = compiled_model(inputs_embeds)          self.ass...

[View in documentation](test_modeling_utils.py_docs.md)

### `res_non_compiled`

Occurrences: 6

Context: ...   inputs_embeds = torch.rand([1, 3, 32])         res_non_compiled = model(inputs_embeds)          compiled_model = ...

[View in documentation](test_modeling_utils.py_docs.md)

### `response_mock`

Occurrences: 6

Context: ... HTTP head request to emulate server down         response_mock = mock.Mock()         response_mock.status_code =...

[View in documentation](test_modeling_utils.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...)         inputs = tokenizer("Hello, my name is", return_tensors="pt")         output = model.generate(inputs["inp...

[View in documentation](test_modeling_utils.py_docs.md)

### `return_value`

Occurrences: 2

Context: ...=mock.Mock()         )         response_mock.json.return_value = {}          # Download this model to make sure ...

[View in documentation](test_modeling_utils.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...d_from_mlx(self):         from safetensors import safe_open          model = AutoModelForCausalLM.from_pretra...

[View in documentation](test_modeling_utils.py_docs.md)

### `safe_save_file`

Occurrences: 6

Context: ...ch     from safetensors.torch import save_file as safe_save_file     from test_module.custom_modeling import Custo...

[View in documentation](test_modeling_utils.py_docs.md)

### `safe_serialization`

Occurrences: 27

Context: ...save_pretrained(tmp_dir, max_shard_size=max_size, safe_serialization=False)                  # Get each shard file and...

[View in documentation](test_modeling_utils.py_docs.md)

### `safetensors`

Occurrences: 47

Context: ...f is_torch_available():     import torch     from safetensors.torch import save_file as safe_save_file     from...

[View in documentation](test_modeling_utils.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from safetensors.torch import save_file as safe_save_file     from test_...

[View in documentation](test_modeling_utils.py_docs.md)

### `safetensors_conversion`

Occurrences: 1

Context: ...nt of this model")      @mock.patch("transformers.safetensors_conversion.spawn_conversion")     def test_absence_of_safete...

[View in documentation](test_modeling_utils.py_docs.md)

### `safetensors_model`

Occurrences: 4

Context: ...def test_safetensors_load_from_hub(self):         safetensors_model = BertModel.from_pretrained("hf-internal-testing/...

[View in documentation](test_modeling_utils.py_docs.md)

### `save_file`

Occurrences: 1

Context: ...   import torch     from safetensors.torch import save_file as safe_save_file     from test_module.custom_mod...

[View in documentation](test_modeling_utils.py_docs.md)

### `save_pretrained`

Occurrences: 50

Context: ...emporaryDirectory() as tmp_dir:             model.save_pretrained(os.path.join(tmp_dir, subfolder))              wi...

[View in documentation](test_modeling_utils.py_docs.md)

### `saved_model`

Occurrences: 4

Context: ...d size is allocated to cpu by default             saved_model = AutoModelForCausalLM.from_pretrained(tmp_dir, d...

[View in documentation](test_modeling_utils.py_docs.md)

### `saved_model_output`

Occurrences: 2

Context: ...pretrained(tmp_dir, device_map="cpu")             saved_model_output = saved_model(inputs)[0]          torch.testing.a...

[View in documentation](test_modeling_utils.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...ention implementation through torch.nn.functional.scaled_dot_product_attention"             in str(cm.exception)         )      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `script_to_run`

Occurrences: 2

Context: ...retrained(model_id, dtype=torch.float16)          script_to_run = textwrap.dedent(             """             im...

[View in documentation](test_modeling_utils.py_docs.md)

### `seq_idx`

Occurrences: 2

Context: ...tional_mask is not None:             for bsz_idx, seq_idx in additional_mask:                 mask_2d[bsz_i...

[View in documentation](test_modeling_utils.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...ard(self, inputs_embeds):             batch_size, seq_length, _ = inputs_embeds.shape             past_key_val...

[View in documentation](test_modeling_utils.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...torch class ModelUtilsTest(TestCasePlus):     def setUp(self):         self.old_dtype = torch.get_default...

[View in documentation](test_modeling_utils.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...ster(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.user = "huggingface-hub-ci"    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `set_default_dtype`

Occurrences: 8

Context: ...().setUp()      def tearDown(self):         torch.set_default_dtype(self.old_dtype)         super().tearDown()      d...

[View in documentation](test_modeling_utils.py_docs.md)

### `set_extra_state`

Occurrences: 2

Context: ... torch.tensor(self.some_counter)              def set_extra_state(self, state):                 self.some_counter =...

[View in documentation](test_modeling_utils.py_docs.md)

### `shard_file`

Occurrences: 7

Context: ...f shard.endswith(".bin"):                         shard_file = os.path.join(tmp_dir, shard)                   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `shard_to_size`

Occurrences: 3

Context: ... Get each shard file and its size                 shard_to_size = {}                 for shard in os.listdir(tmp_...

[View in documentation](test_modeling_utils.py_docs.md)

### `shards_found`

Occurrences: 2

Context: ...set(index["weight_map"].values())                 shards_found = {f for f in os.listdir(tmp_dir) if f.endswith("...

[View in documentation](test_modeling_utils.py_docs.md)

### `shared_names`

Occurrences: 8

Context: ...:]         state_dict = {"a": a, "b": b}          shared_names, disjoint_names = _find_disjoint([{"a", "b"}], st...

[View in documentation](test_modeling_utils.py_docs.md)

### `side_effect`

Occurrences: 4

Context: ...aders = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             "failed", re...

[View in documentation](test_modeling_utils.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...= float("-inf")          context = mask_converter.sliding_window         if mask_converter.is_causal and context i...

[View in documentation](test_modeling_utils.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...= HfApi()                     local_dir = hub_api.snapshot_download(TINY_IMAGE_CLASSIF, cache_dir=tmpdir)            ...

[View in documentation](test_modeling_utils.py_docs.md)

### `some_counter`

Occurrences: 12

Context: ...          super().__init__()                 self.some_counter = 0                 self.linear = torch.nn.Linear...

[View in documentation](test_modeling_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...            content = json.dumps(index, indent=2, sort_keys=True) + "\n"             f.write(content)        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `spawn_conversion`

Occurrences: 1

Context: ... @mock.patch("transformers.safetensors_conversion.spawn_conversion")     def test_absence_of_safetensors_triggers_co...

[View in documentation](test_modeling_utils.py_docs.md)

### `spawn_conversion_mock`

Occurrences: 2

Context: ...e_of_safetensors_triggers_conversion_failed(self, spawn_conversion_mock):         spawn_conversion_mock.side_effect = htt...

[View in documentation](test_modeling_utils.py_docs.md)

### `split_torch_state_dict_into_shards`

Occurrences: 2

Context: ... import pytest from huggingface_hub import HfApi, split_torch_state_dict_into_shards from parameterized import parameterized from pyte...

[View in documentation](test_modeling_utils.py_docs.md)

### `state_dict`

Occurrences: 42

Context: ...heck_torch_load_is_safe()                         state_dict = torch.load(shard_file, weights_only=True)      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `status_code`

Occurrences: 1

Context: ...response_mock = mock.Mock()         response_mock.status_code = 500         response_mock.headers = {}         ...

[View in documentation](test_modeling_utils.py_docs.md)

### `subprocess`

Occurrences: 4

Context: ... glob import json import os import os.path import subprocess import sys import tempfile import textwrap import...

[View in documentation](test_modeling_utils.py_docs.md)

### `task`

Occurrences: 1

Context: ...ust works by defaults :) no complicated load from task blah blah")     def test_base_model_to_head_model...

[View in documentation](test_modeling_utils.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ..._default_dtype()         super().setUp()      def tearDown(self):         torch.set_default_dtype(self.old_d...

[View in documentation](test_modeling_utils.py_docs.md)

### `tempfile`

Occurrences: 50

Context: ...mport os.path import subprocess import sys import tempfile import textwrap import threading import unittest ...

[View in documentation](test_modeling_utils.py_docs.md)

### `tensor_to_filename`

Occurrences: 1

Context: ...hards.metadata},             "weight_map": shards.tensor_to_filename,         }         with open(Path(temp.name) / SA...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_2d_to_4d`

Occurrences: 1

Context: ...dditional_mask=[(0, 0), (1, 0), (1, 1)])      def test_2d_to_4d(self):         mask_converter = AttentionMaskConv...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_2d_to_4d_causal`

Occurrences: 1

Context: ... return num_mask_triangle - num_cut_mask      def test_2d_to_4d_causal(self):         mask_converter = AttentionMaskConv...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_2d_to_4d_causal_sliding`

Occurrences: 1

Context: ...dditional_mask=[(0, 2), (1, 3), (2, 0)])      def test_2d_to_4d_causal_sliding(self):         mask_converter = AttentionMaskConv...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_absence_of_safetensors_triggers_conversion`

Occurrences: 1

Context: ...token=self.token, revision="new-branch")      def test_absence_of_safetensors_triggers_conversion(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_absence_of_safetensors_triggers_conversion_failed`

Occurrences: 1

Context: ...safetensors_conversion.spawn_conversion")     def test_absence_of_safetensors_triggers_conversion_failed(self, spawn_conversion_mock):         spawn_conve...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_base_model_returns_self`

Occurrences: 1

Context: ...r() should return the decoder submodule"      def test_base_model_returns_self(self):         """Test that base transformer mode...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_base_model_to_head_model_load`

Occurrences: 1

Context: ...no complicated load from task blah blah")     def test_base_model_to_head_model_load(self):         base_model = BaseModel(PreTrainedC...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_cache_when_needed_at_train_time`

Occurrences: 1

Context: ...    @unittest.skip("Skipping flaky test")     def test_cache_when_needed_at_train_time(self):         """         Some fine-tuning metho...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_cached_files_are_used_when_internet_is_down`

Occurrences: 1

Context: ...rained(tmp_dir, safe_serialization=True)      def test_cached_files_are_used_when_internet_is_down(self):         # A mock response for an HTTP head...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_can_generate`

Occurrences: 1

Context: ...ndom_ids, random_test_tensor))         )      def test_can_generate(self):         """Tests the behavior of `PreTrain...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_causal_lm_get_decoder_returns_underlying_model`

Occurrences: 1

Context: ... class TestGetDecoder(unittest.TestCase):     def test_causal_lm_get_decoder_returns_underlying_model(self):         cfg = MistralConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_causal_mask`

Occurrences: 1

Context: ...dditional_mask=[(0, 2), (1, 3), (2, 0)])      def test_causal_mask(self):         mask_converter = AttentionMaskConv...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_causal_mask_sliding`

Occurrences: 1

Context: ...ausal(mask_converter, q_len=7, kv_len=7)      def test_causal_mask_sliding(self):         mask_converter = AttentionMaskConv...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_loading_only_pytorch_bin_available`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_checkpoint_loading_only_pytorch_bin_available(self):         # Test that the loading behaviour ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_loading_only_safetensors_available`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_checkpoint_loading_only_safetensors_available(self):         # Test that the loading behaviour ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_sharding_from_hub`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_checkpoint_sharding_from_hub(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_sharding_local_bin`

Occurrences: 1

Context: ...entation, requested_attn_implementation)      def test_checkpoint_sharding_local_bin(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_hub`

Occurrences: 1

Context: ...      BertModel.from_pretrained(tmp_dir)      def test_checkpoint_variant_hub(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_hub_safe`

Occurrences: 1

Context: ...   )         self.assertIsNotNone(model)      def test_checkpoint_variant_hub_safe(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_hub_sharded`

Occurrences: 1

Context: ...   )         self.assertIsNotNone(model)      def test_checkpoint_variant_hub_sharded(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_hub_sharded_safe`

Occurrences: 1

Context: ...   )         self.assertIsNotNone(model)      def test_checkpoint_variant_hub_sharded_safe(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_local_bin`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_checkpoint_variant_local_bin(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_local_safe`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_checkpoint_variant_local_safe(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_local_sharded_bin`

Occurrences: 1

Context: ... critial but does not look hard to fix.")     def test_checkpoint_variant_local_sharded_bin(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_local_sharded_safe`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_checkpoint_variant_local_sharded_safe(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_checkpoint_variant_save_load_bin`

Occurrences: 1

Context: ...   )         self.assertIsNotNone(model)      def test_checkpoint_variant_save_load_bin(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_config_class_attribute`

Occurrences: 1

Context: ...s.index.json" in os.listdir(tmpdirname))      def test_config_class_attribute(self):         # custom configs         class MyC...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_device_map_works_with_unexpected_keys`

Occurrences: 1

Context: ...ix offloaded in another PR @CyrilVallez")     def test_device_map_works_with_unexpected_keys(self):         """Test that if a parameter is spe...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_device_map_works_with_unexpected_keys_sharded`

Occurrences: 1

Context: ...ix offloaded in another PR @CyrilVallez")     def test_device_map_works_with_unexpected_keys_sharded(self):         """Test that if a parameter is spe...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_disjoint`

Occurrences: 1

Context: ...ch class TestTensorSharing(TestCasePlus):     def test_disjoint(self):         main = torch.zeros(10)         a =...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_error_no_flash_available`

Occurrences: 1

Context: ...y-model-private/tiny-random-MCTCTModel")      def test_error_no_flash_available(self):         with self.assertRaises(ValueError)...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_error_no_flash_available_with_config`

Occurrences: 1

Context: ...ash Attention 2.0" in str(cm.exception))      def test_error_no_flash_available_with_config(self):         with self.assertRaises(ValueError)...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_error_no_sdpa_available`

Occurrences: 1

Context: ...    @unittest.skip("Just a bit annoying")     def test_error_no_sdpa_available(self):         with self.assertRaises(ValueError)...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_error_wrong_attn_implementation`

Occurrences: 1

Context: ...ash Attention 2.0" in str(cm.exception))      def test_error_wrong_attn_implementation(self):         with self.assertRaises(ValueError)...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_explicit_decoder_attribute_opt`

Occurrences: 1

Context: ...r() should return self, got {type(dec)}"      def test_explicit_decoder_attribute_opt(self):         """Test models with explicit decod...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_explicit_decoder_attribute_t5`

Occurrences: 1

Context: ...d return model.decoder, got {type(dec)}"      def test_explicit_decoder_attribute_t5(self):         """Test encoder-decoder models wit...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_explicit_transformers_weights`

Occurrences: 1

Context: ...llowing error was captured: {e.stderr}")      def test_explicit_transformers_weights(self):         """         Transformers supports ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_explicit_transformers_weights_index`

Occurrences: 1

Context: ...sertEqual(model.num_parameters(), 87929)      def test_explicit_transformers_weights_index(self):         """         Transformers supports ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_explicit_transformers_weights_index_save_and_reload`

Occurrences: 1

Context: ....safetensors" in os.listdir(tmpdirname))      def test_explicit_transformers_weights_index_save_and_reload(self):         """         Transformers supports ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_explicit_transformers_weights_save_and_reload`

Occurrences: 1

Context: ...sertEqual(model.num_parameters(), 87929)      def test_explicit_transformers_weights_save_and_reload(self):         """         Transformers supports ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_from_pretrained_disk_offload_derived_to_base_model`

Occurrences: 1

Context: ...rate_tests     @require_torch_accelerator     def test_from_pretrained_disk_offload_derived_to_base_model(self):         derived_model = AutoModelForCausal...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_from_pretrained_disk_offload_task_model`

Occurrences: 1

Context: ...rate_tests     @require_torch_accelerator     def test_from_pretrained_disk_offload_task_model(self):         model = AutoModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_from_pretrained_non_contiguous_checkpoint`

Occurrences: 1

Context: ...2[0].cpu())      @slow     @require_torch     def test_from_pretrained_non_contiguous_checkpoint(self):         # See: https://github.com/huggingf...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_func`

Occurrences: 4

Context: ...):         @hub_retry(max_attempts=2)         def test_func():             # First attempt will fail with a c...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_generation_config_is_loaded_with_model`

Occurrences: 1

Context: ....__name__, model_ref.__class__.__name__)      def test_generation_config_is_loaded_with_model(self):         # Note: `hf-internal-testing/tiny-...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_hub_retry`

Occurrences: 1

Context: ...lf.old_dtype)         super().tearDown()      def test_hub_retry(self):         @hub_retry(max_attempts=2)        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_identical`

Occurrences: 1

Context: ...    self.assertEqual(disjoint_names, [])      def test_identical(self):         a = torch.zeros(10)         b = a ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_ignore_missing_key_works`

Occurrences: 1

Context: ...sertIs(MyModelD.config_class, MyConfigA)      def test_ignore_missing_key_works(self):         """Test that if a parameter (not b...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_isin_mps_friendly`

Occurrences: 1

Context: ...ertIn("LayerNorm.bias", unexpected_keys)      def test_isin_mps_friendly(self):         """tests that our custom `isin_mps...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_kernels_fallback`

Occurrences: 3

Context: ... be not installed" in str(cm.exception))      def test_kernels_fallback(self):         if not is_kernels_available():    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_load_model_with_state_dict_only`

Occurrences: 1

Context: ...            self.assertTrue(len(w) == 0)      def test_load_model_with_state_dict_only(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_loading_is_fast_on_gpu`

Occurrences: 1

Context: ...read_token     @require_torch_accelerator     def test_loading_is_fast_on_gpu(self, model_id: str, max_loading_time: float):   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_local_files_only`

Occurrences: 1

Context: ...NSFORMERS_CACHE = transformers_cache          def test_local_files_only(self):             # Ugly setup with monkeypatche...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_config_attn_implementation`

Occurrences: 1

Context: ...entation, requested_attn_implementation)      def test_model_from_config_attn_implementation(self):         # test that the model can be insta...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_config_dtype`

Occurrences: 1

Context: ...   )         self.assertIsNotNone(model)      def test_model_from_config_dtype(self):         # test that the model can be insta...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_config_dtype_composite`

Occurrences: 1

Context: ....from_pretrained(TINY_T5, dtype="int64")      def test_model_from_config_dtype_composite(self):         """         Test that from_pretrai...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_config_dtype_str`

Occurrences: 1

Context: ...l.from_config(config, dtype=torch.int64)      def test_model_from_config_dtype_str(self):         # test that from_pretrained works ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...  self.assertTrue(test_func())      @slow     def test_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_attn_implementation`

Occurrences: 1

Context: ...assertEqual(model.dtype, torch.bfloat16)      def test_model_from_pretrained_attn_implementation(self):         # test that the model can be insta...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_dtype`

Occurrences: 1

Context: ...": "int64", "": "float16"}             )      def test_model_from_pretrained_dtype(self):         # test that the model can be insta...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_from_mlx`

Occurrences: 1

Context: ...enalty" in str(warning_list[0].message))      def test_model_from_pretrained_from_mlx(self):         from safetensors import safe_open ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_hub_subfolder`

Occurrences: 1

Context: ...check_models_equal(model, model_loaded))      def test_model_from_pretrained_hub_subfolder(self):         subfolder = "bert"         model_i...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_subfolder`

Occurrences: 1

Context: ...  self.assertEqual(model.config, config)      def test_model_from_pretrained_subfolder(self):         config = BertConfig.from_pretraine...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_subfolder_sharded`

Occurrences: 1

Context: ...check_models_equal(model, model_loaded))      def test_model_from_pretrained_subfolder_sharded(self):         config = BertConfig.from_pretraine...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_with_different_pretrained_model_name`

Occurrences: 1

Context: ...er)          self.assertIsNotNone(model)      def test_model_from_pretrained_with_different_pretrained_model_name(self):         model = T5ForConditionalGeneration...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_from_pretrained_with_none_quantization_config`

Occurrences: 1

Context: ...bert" in cl.out)      @require_accelerate     def test_model_from_pretrained_with_none_quantization_config(self):         # Needs a device_map for to enter ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_manually_shared_disjointed_tensors_optimum`

Occurrences: 1

Context: ...check_models_equal(model, model_loaded))      def test_model_manually_shared_disjointed_tensors_optimum(self):         config = BertConfig.from_pretraine...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_parallelism_gpt2`

Occurrences: 1

Context: ...require_torch_multi_accelerator     @slow     def test_model_parallelism_gpt2(self):         device_map = {"transformer.wte": 0...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_model_without_get_decoder`

Occurrences: 1

Context: ...return self (fallback), got {type(dec)}"      def test_model_without_get_decoder(self):         """Test edge case where model has ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_modifying_model_config_gets_moved_to_generation_config`

Occurrences: 1

Context: ...    self.assertTrue(torch.equal(p1, p2))      def test_modifying_model_config_gets_moved_to_generation_config(self):         """         Calling `model.save_pr...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_module`

Occurrences: 2

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig   if is_...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig   if is_torch_available():   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_module.custom_modeling`

Occurrences: 1

Context: ...torch import save_file as safe_save_file     from test_module.custom_modeling import CustomModel     from torch import nn      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_nested_wrapper_recursion`

Occurrences: 1

Context: ...ld return itself, got {type(inner_dec)}"      def test_nested_wrapper_recursion(self):         """Test models that don't have mod...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_not_available_flash`

Occurrences: 4

Context: ...mentation="eager"' in str(cm.exception))      def test_not_available_flash(self):         if is_flash_attn_2_available():   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_not_available_flash_with_config`

Occurrences: 2

Context: ... be not installed" in str(cm.exception))      def test_not_available_flash_with_config(self):         if is_flash_attn_2_available():   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_not_available_kernels`

Occurrences: 2

Context: ...nstead!"             in cl.out         )      def test_not_available_kernels(self):         if is_kernels_available():        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_offline`

Occurrences: 1

Context: ...class TestOffline(unittest.TestCase):         def test_offline(self):             # Ugly setup with monkeypatche...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_pretrained_low_mem_new_config`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_pretrained_low_mem_new_config(self):         # Checking for 1 model(the same on...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...nittest.skip(reason="This test is flaky")     def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub_dynamic_model`

Occurrences: 1

Context: ...    self.assertTrue(torch.equal(p1, p2))      def test_push_to_hub_dynamic_model(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...nittest.skip(reason="This test is flaky")     def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...nittest.skip(reason="This test is flaky")     def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...nittest.skip(reason="This test is flaky")     def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub_with_description`

Occurrences: 1

Context: ...    self.assertTrue(torch.equal(p1, p2))      def test_push_to_hub_with_description(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_push_to_hub_with_tags`

Occurrences: 1

Context: ...model.__class__.__name__, "CustomModel")      def test_push_to_hub_with_tags(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_restore_default_dtype_from_config`

Occurrences: 1

Context: ...      torch.set_default_dtype(old_dtype)      def test_restore_default_dtype_from_config(self):         """         Tests that the default...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_restore_default_dtype_from_pretrained`

Occurrences: 1

Context: ...         self.assertTrue(model.training)      def test_restore_default_dtype_from_pretrained(self):         """         Tests that the default...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_load_from_hub`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_safetensors_load_from_hub(self):         safetensors_model = BertModel.from...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_load_from_hub_sharded`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_safetensors_load_from_hub_sharded(self):         safetensors_model = BertModel.from...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_conversion`

Occurrences: 1

Context: ...    self.api.delete_repo(self.repo_name)      def test_safetensors_on_the_fly_conversion(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_conversion_gated`

Occurrences: 1

Context: ...ng `safetensors` variant of this model")      def test_safetensors_on_the_fly_conversion_gated(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_conversion_private`

Occurrences: 1

Context: ...ng `safetensors` variant of this model")      def test_safetensors_on_the_fly_conversion_private(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_sharded_conversion`

Occurrences: 1

Context: ...ng `safetensors` variant of this model")      def test_safetensors_on_the_fly_sharded_conversion(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_sharded_conversion_gated`

Occurrences: 1

Context: ...ng `safetensors` variant of this model")      def test_safetensors_on_the_fly_sharded_conversion_gated(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_sharded_conversion_private`

Occurrences: 1

Context: ...ng `safetensors` variant of this model")      def test_safetensors_on_the_fly_sharded_conversion_private(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_specific_revision`

Occurrences: 1

Context: ...ng `safetensors` variant of this model")      def test_safetensors_on_the_fly_specific_revision(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_on_the_fly_wrong_user_opened_pr`

Occurrences: 1

Context: ... should work once the Space is updated`")     def test_safetensors_on_the_fly_wrong_user_opened_pr(self):         config = BertConfig(             v...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_save_and_load`

Occurrences: 1

Context: ...ng_model_file_error.exception,         )      def test_safetensors_save_and_load(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_save_and_load_sharded`

Occurrences: 1

Context: ...      torch.testing.assert_close(p1, p2)      def test_safetensors_save_and_load_sharded(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_torch_from_torch`

Occurrences: 1

Context: ...model.generation_config.bos_token_id, 1)      def test_safetensors_torch_from_torch(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_safetensors_torch_from_torch_sharded`

Occurrences: 1

Context: ...    self.assertTrue(torch.equal(p1, p2))      def test_safetensors_torch_from_torch_sharded(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_same_type_recursion_prevention`

Occurrences: 1

Context: ...turn decoder attribute, got {type(dec)}"      def test_same_type_recursion_prevention(self):         """Test that same-type recursion i...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_and_load_config_with_custom_generation`

Occurrences: 1

Context: ...)         self.assertFalse(can_generate)      def test_save_and_load_config_with_custom_generation(self):         """         Regression test for th...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_and_load_model_with_dict_extra_state`

Occurrences: 1

Context: ...rently only supports tensor extra_state")     def test_save_and_load_model_with_dict_extra_state(self):         class MyConfig(PreTrainedConfig): ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_and_load_model_with_tensor_extra_state`

Occurrences: 1

Context: ...lued extra_states are supported.     """      def test_save_and_load_model_with_tensor_extra_state(self):         class MyConfig(PreTrainedConfig): ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_model_with_device_map_cpu`

Occurrences: 1

Context: ...ire_accelerate     @mark.accelerate_tests     def test_save_model_with_device_map_cpu(self):         model_id = "hf-internal-testing/ti...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_offloaded_model`

Occurrences: 1

Context: ...est.skip("TODO @cyrilvallez when saving")     def test_save_offloaded_model(self):         device_map = {             "transf...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_offloaded_model_dynamic_tied_weights_keys`

Occurrences: 1

Context: ...est.skip("TODO @cyrilvallez when saving")     def test_save_offloaded_model_dynamic_tied_weights_keys(self):         from accelerate import dispatch_mo...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_save_offloaded_model_with_direct_params`

Occurrences: 1

Context: ...est.skip("TODO @cyrilvallez when saving")     def test_save_offloaded_model_with_direct_params(self):         from accelerate import dispatch_mo...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_seq2seq_get_decoder_still_returns_decoder_module`

Occurrences: 1

Context: ... to return model.model, got {type(dec)}"      def test_seq2seq_get_decoder_still_returns_decoder_module(self):         cfg = BartConfig(             voca...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_tied_weights_reload`

Occurrences: 1

Context: ...= ModelWithHead.from_pretrained(tmp_dir)      def test_tied_weights_reload(self):         # Base         model = BaseModelWi...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_torch_compile_fullgraph`

Occurrences: 1

Context: ...n=7)      @pytest.mark.torch_compile_test     def test_torch_compile_fullgraph(self):         model = Prepare4dCausalAttentionMa...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_unexpected_keys_warnings`

Occurrences: 1

Context: ..._info["missing_keys"], {"decoder.bias"})      def test_unexpected_keys_warnings(self):         model = ModelWithHead(PreTrainedCo...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_unknown_quantization_config`

Occurrences: 1

Context: ...      torch.set_default_dtype(old_dtype)      def test_unknown_quantization_config(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_unmask_unattended_left_padding`

Occurrences: 1

Context: ..._compiled))      @require_torch     @slow     def test_unmask_unattended_left_padding(self):         attention_mask = torch.Tensor([[0,...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_unmask_unattended_random_mask`

Occurrences: 1

Context: ...k, result))      @require_torch     @slow     def test_unmask_unattended_random_mask(self):         attention_mask = torch.Tensor([[1,...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_unmask_unattended_right_padding`

Occurrences: 1

Context: ...t, result))      @require_torch     @slow     def test_unmask_unattended_right_padding(self):         attention_mask = torch.Tensor([[1,...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_use_safetensors`

Occurrences: 1

Context: ...          model.save_pretrained(tmp_dir)      def test_use_safetensors(self):         # Should not raise anymore        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_vision_language_model`

Occurrences: 1

Context: ...el when no get_decoder, got {type(dec)}"      def test_vision_language_model(self):         """Test vision-language models lik...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ..._info["unexpected_keys"], {"added_key"})      def test_warn_if_padding_and_no_attention_mask(self):         logger = logging.get_logger("trans...

[View in documentation](test_modeling_utils.py_docs.md)

### `test_warning_for_beta_gamma_parameters`

Occurrences: 1

Context: ...from_saved["logits"], outputs["logits"])      def test_warning_for_beta_gamma_parameters(self):         config = PreTrainedConfig()       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ing_mistral import MistralModel from transformers.testing_utils import (     TOKEN,     CaptureLogger,     Loggin...

[View in documentation](test_modeling_utils.py_docs.md)

### `text_config`

Occurrences: 7

Context: ....from_pretrained(             TINY_LLAVA, dtype={"text_config": "float32", "vision_config": "float16", "": "bfl...

[View in documentation](test_modeling_utils.py_docs.md)

### `text_encoder`

Occurrences: 3

Context: ...table-diffusion-tiny-all",             subfolder="text_encoder",             dtype=torch.bfloat16,         )    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `text_output`

Occurrences: 2

Context: ...ts["input_ids"].to(f"{torch_device}:0"))          text_output = tokenizer.decode(output[0].tolist())         se...

[View in documentation](test_modeling_utils.py_docs.md)

### `textwrap`

Occurrences: 2

Context: ...port subprocess import sys import tempfile import textwrap import threading import unittest import unittest....

[View in documentation](test_modeling_utils.py_docs.md)

### `that`

Occurrences: 53

Context: ...est_model_from_config_dtype(self):         # test that the model can be instantiated with dtype of user'...

[View in documentation](test_modeling_utils.py_docs.md)

### `threading`

Occurrences: 2

Context: ...import sys import tempfile import textwrap import threading import unittest import unittest.mock as mock impo...

[View in documentation](test_modeling_utils.py_docs.md)

### `tie_weights`

Occurrences: 2

Context: ...return self.linear_2(self.linear(x))          def tie_weights(self, missing_keys=None):             self.linear...

[View in documentation](test_modeling_utils.py_docs.md)

### `time`

Occurrences: 7

Context: ...This test checks that a cache         is at train time used if we request it. Related issue: #35648     ...

[View in documentation](test_modeling_utils.py_docs.md)

### `tmp_dir`

Occurrences: 164

Context: ...rt"         with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(os.path.join(t...

[View in documentation](test_modeling_utils.py_docs.md)

### `tmp_repo`

Occurrences: 21

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             config = BertConfig(                ...

[View in documentation](test_modeling_utils.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ... LlavaConfig(             text_config=text_config.to_dict(),             vision_config=vision_config,      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `torch`

Occurrences: 225

Context: ...ustomConfig   if is_torch_available():     import torch     from safetensors.torch import save_file as sa...

[View in documentation](test_modeling_utils.py_docs.md)

### `torch._dynamo`

Occurrences: 1

Context: ...ogger.warning_once.cache_clear()             from torch._dynamo import config, testing              config = PreT...

[View in documentation](test_modeling_utils.py_docs.md)

### `torch_accelerator_module`

Occurrences: 3

Context: ...e = torch.device(f"{device_type}:0")              torch_accelerator_module = getattr(torch, device_type, torch.cuda)        ...

[View in documentation](test_modeling_utils.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...k_converter, q_len=7, kv_len=7)      @pytest.mark.torch_compile_test     def test_torch_compile_fullgraph(self):      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `torch_device`

Occurrences: 24

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, ) from transformers.utils import (     SAFE_WEIG...

[View in documentation](test_modeling_utils.py_docs.md)

### `total_parameters`

Occurrences: 1

Context: ...1kb")         index = {             "metadata": {"total_parameters": model.num_parameters(), **shards.metadata},    ...

[View in documentation](test_modeling_utils.py_docs.md)

### `transform_a`

Occurrences: 6

Context: ...       dispatch_model(model, device_map)          transform_a = torch.nn.Linear(1, 1, bias=False)         trans...

[View in documentation](test_modeling_utils.py_docs.md)

### `transform_b`

Occurrences: 6

Context: ...a._dynamic_tied_weights_keys = ["weight"]         transform_b = torch.nn.Linear(1, 1, bias=False)         trans...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers`

Occurrences: 34

Context: ...mport parameterized from pytest import mark  from transformers import (     AutoConfig,     AutoModel,     AutoM...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.modeling_attn_mask_utils`

Occurrences: 1

Context: ...       T5ForConditionalGeneration,     )     from transformers.modeling_attn_mask_utils import (         AttentionMaskConverter,         ...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.modeling_flash_attention_utils`

Occurrences: 1

Context: ...tion,     is_torch_available,     logging, ) from transformers.modeling_flash_attention_utils import is_flash_attn_available from transformers....

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 5

Context: ..._prepare_4d_causal_attention_mask,     )     from transformers.modeling_utils import (         _find_disjoint,         _find_id...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.models.mistral.modeling_mistral`

Occurrences: 3

Context: ...tention_utils import is_flash_attn_available from transformers.models.mistral.modeling_mistral import MistralModel from transformers.testing_uti...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...disjoint,         _find_identical,     )     from transformers.pytorch_utils import isin_mps_friendly      # Fake pretrained m...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mistral.modeling_mistral import MistralModel from transformers.testing_utils import (     TOKEN,     CaptureLogger,     Loggin...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.utils`

Occurrences: 5

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import (     SAFE_WEIGHTS_INDEX_NAME,     SAFE_WE...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...EIGHTS_NAME,     check_torch_load_is_safe, ) from transformers.utils.import_utils import (     is_flash_attn_2_available,     is_fl...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers_cache`

Occurrences: 4

Context: ..._cache = constants.default_cache_path             transformers_cache = hub.TRANSFORMERS_CACHE              try:       ...

[View in documentation](test_modeling_utils.py_docs.md)

### `transformers_weights`

Occurrences: 14

Context: ...ing a config file, transformers will see whether `transformers_weights` is defined in the config.         If so, it will...

[View in documentation](test_modeling_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...del = AutoModel.from_pretrained(tmp_repo.repo_id, trust_remote_code=True)             # Can't make an isinstance chec...

[View in documentation](test_modeling_utils.py_docs.md)

### `unexpected_keys`

Occurrences: 7

Context: ...]), 0)         self.assertEqual(len(loading_info["unexpected_keys"]), 8)         self.assertEqual(len(loading_info[...

[View in documentation](test_modeling_utils.py_docs.md)

### `unittest`

Occurrences: 23

Context: ... tempfile import textwrap import threading import unittest import unittest.mock as mock import uuid import w...

[View in documentation](test_modeling_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ... textwrap import threading import unittest import unittest.mock as mock import uuid import warnings from pathlib ...

[View in documentation](test_modeling_utils.py_docs.md)

### `unmasked_value`

Occurrences: 4

Context: ..._unmask_unattended(expanded_mask, attention_mask, unmasked_value=1)          self.assertTrue(torch.equal(result, r...

[View in documentation](test_modeling_utils.py_docs.md)

### `update_repo_settings`

Occurrences: 2

Context: ...token, safe_serialization=False)         self.api.update_repo_settings(self.repo_name, gated="auto")         converted_m...

[View in documentation](test_modeling_utils.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ning)         model.train()          # If we set `use_cache=True` while training, then a cache is returned   ...

[View in documentation](test_modeling_utils.py_docs.md)

### `use_safe_tensors`

Occurrences: 1

Context: ... BertModel.from_pretrained(tmp_dir, variant="v2", use_safe_tensors=False)          for p1, p2 in zip(model.parameter...

[View in documentation](test_modeling_utils.py_docs.md)

### `use_safetensors`

Occurrences: 38

Context: ...   new_model = BertModel.from_pretrained(tmp_dir, use_safetensors=False)                 for p1, p2 in zip(model.pa...

[View in documentation](test_modeling_utils.py_docs.md)

### `uuid`

Occurrences: 2

Context: ...port unittest import unittest.mock as mock import uuid import warnings from pathlib import Path  import ...

[View in documentation](test_modeling_utils.py_docs.md)

### `valid_org`

Occurrences: 2

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             con...

[View in documentation](test_modeling_utils.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ...    TINY_LLAVA, dtype={"text_config": "float32", "vision_config": "float16", "": "bfloat16"}         )         se...

[View in documentation](test_modeling_utils.py_docs.md)

### `vision_tower`

Occurrences: 7

Context: ...pe, torch.float32)         self.assertEqual(model.vision_tower.dtype, torch.float32)         self.assertIsInstan...

[View in documentation](test_modeling_utils.py_docs.md)

### `visual_projection`

Occurrences: 2

Context: ...ous-weight")         self.assertTrue(model.owlvit.visual_projection.weight.is_contiguous())          model = OwlViTFo...

[View in documentation](test_modeling_utils.py_docs.md)

### `vocab_size`

Occurrences: 25

Context: ...             config = BertConfig(                 vocab_size=99, hidden_size=32, num_hidden_layers=5, num_atte...

[View in documentation](test_modeling_utils.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 9

Context: ...1695, 69, 6078, 0, 0]])                     model.warn_if_padding_and_no_attention_mask(input_ids, attention_mask=None)             self....

[View in documentation](test_modeling_utils.py_docs.md)

### `warning_list`

Occurrences: 4

Context: ...     with warnings.catch_warnings(record=True) as warning_list:             with tempfile.TemporaryDirectory() a...

[View in documentation](test_modeling_utils.py_docs.md)

### `warning_once`

Occurrences: 9

Context: ... when pad_token_id is None."):             logger.warning_once.cache_clear()             with LoggingLevel(loggi...

[View in documentation](test_modeling_utils.py_docs.md)

### `warnings`

Occurrences: 7

Context: ...t import unittest.mock as mock import uuid import warnings from pathlib import Path  import httpx import pyt...

[View in documentation](test_modeling_utils.py_docs.md)

### `weight_map`

Occurrences: 2

Context: ....read())                  all_shards = set(index["weight_map"].values())                 shards_found = {f for...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights`

Occurrences: 17

Context: ...       # 2. via autodiscovery by looking at model weights (dtype="auto")         # so if a model.half() was...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights_file`

Occurrences: 4

Context: ....split(".")[:-1] + ["v2"] + ["bin"])              weights_file = os.path.join(tmp_dir, weights_name)            ...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights_index_file`

Occurrences: 8

Context: ....split(".")[:-1] + ["v2"] + ["json"])             weights_index_file = os.path.join(tmp_dir, weights_index_name)      ...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights_index_name`

Occurrences: 8

Context: ...ze="50kB", safe_serialization=False)              weights_index_name = ".".join(WEIGHTS_INDEX_NAME.split(".")[:-1] + [...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights_name`

Occurrences: 16

Context: ...iant="v2", safe_serialization=False)              weights_name = ".".join(WEIGHTS_NAME.split(".")[:-1] + ["v2"] ...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights_name_file`

Occurrences: 8

Context: ..."v2-0000{i}-of-00005"] + ["bin"])                 weights_name_file = os.path.join(tmp_dir, weights_name)            ...

[View in documentation](test_modeling_utils.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...              state_dict = torch.load(shard_file, weights_only=True)                         self.assertEqual(le...

[View in documentation](test_modeling_utils.py_docs.md)

