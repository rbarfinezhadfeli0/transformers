# Keywords: create_dummy_models.py

**File**: `utils/create_dummy_models.py`
**Keywords extracted**: 312

---

## Keyword Index

### `AlbertModel`

Occurrences: 1

Context: ...it ends up finding the (canonical) checkpoint of `AlbertModel`,     # which has different vocabulary.     # TOD...

[View in documentation](create_dummy_models.py_docs.md)

### `AlbertTokenizer`

Occurrences: 2

Context: ...t as possible.     # For `YosoModel` (which uses `AlbertTokenizer(Fast)`), its real (Hub) checkpoint doesn't contai...

[View in documentation](create_dummy_models.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...  return values.split(",")      parser = argparse.ArgumentParser()     parser.add_argument("--all", action="store_...

[View in documentation](create_dummy_models.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ransformers.models.auto.configuration_auto import AutoConfig, model_type_to_module_name from transformers.mode...

[View in documentation](create_dummy_models.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...    PROCESSOR_MAPPING,     TOKENIZER_MAPPING,     AutoTokenizer,     LayoutLMv3TokenizerFast,     PreTrainedToken...

[View in documentation](create_dummy_models.py_docs.md)

### `BarkConfig`

Occurrences: 1

Context: ...le this for now.     if config_class.__name__ == "BarkConfig":         return {}      config_overrides = {}   ...

[View in documentation](create_dummy_models.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 1

Context: ...e could appear in several mappings. For example, `BartForConditionalGeneration` is in     #   - MODEL_FOR_PRETRAINING_MAPPING_NA...

[View in documentation](create_dummy_models.py_docs.md)

### `BaseImageProcessor`

Occurrences: 4

Context: ...e from transformers.image_processing_utils import BaseImageProcessor from transformers.models.auto.configuration_auto ...

[View in documentation](create_dummy_models.py_docs.md)

### `BertConfig`

Occurrences: 6

Context: ...iguration class `config_class`.      For example, BertConfig -> [BertModel, BertForMaskedLM, ..., BertForQuest...

[View in documentation](create_dummy_models.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 1

Context: ..., BertConfig -> [BertModel, BertForMaskedLM, ..., BertForQuestionAnswering].     """     # A model architecture could appear...

[View in documentation](create_dummy_models.py_docs.md)

### `BertGenerationDecoder`

Occurrences: 1

Context: ...CHITECTURES = {     "BertGenerationEncoder",     "BertGenerationDecoder",     "CamembertForSequenceClassification",     "...

[View in documentation](create_dummy_models.py_docs.md)

### `BertGenerationEncoder`

Occurrences: 1

Context: ...iques. UNCONVERTIBLE_MODEL_ARCHITECTURES = {     "BertGenerationEncoder",     "BertGenerationDecoder",     "CamembertForS...

[View in documentation](create_dummy_models.py_docs.md)

### `BertModel`

Occurrences: 4

Context: ... `config_class`.      For example, BertConfig -> [BertModel, BertForMaskedLM, ..., BertForQuestionAnswering]....

[View in documentation](create_dummy_models.py_docs.md)

### `BertTokenizer`

Occurrences: 5

Context: ...      BertLMHeadModel,         BertModel,         BertTokenizer,         BertTokenizerFast,         EncoderDecode...

[View in documentation](create_dummy_models.py_docs.md)

### `BertTokenizerFast`

Occurrences: 5

Context: ...        BertModel,         BertTokenizer,         BertTokenizerFast,         EncoderDecoderModel,         GPT2Config,...

[View in documentation](create_dummy_models.py_docs.md)

### `CamembertForMultipleChoice`

Occurrences: 1

Context: ...",     "CamembertForSequenceClassification",     "CamembertForMultipleChoice",     "CamembertForMaskedLM",     "CamembertForCa...

[View in documentation](create_dummy_models.py_docs.md)

### `CamembertForQuestionAnswering`

Occurrences: 1

Context: ...lLM",     "CamembertForTokenClassification",     "CamembertForQuestionAnswering",     "CamembertModel",     "DecisionTransformerM...

[View in documentation](create_dummy_models.py_docs.md)

### `CamembertForSequenceClassification`

Occurrences: 1

Context: ...rationEncoder",     "BertGenerationDecoder",     "CamembertForSequenceClassification",     "CamembertForMultipleChoice",     "Camember...

[View in documentation](create_dummy_models.py_docs.md)

### `CamembertForTokenClassification`

Occurrences: 1

Context: ...ertForMaskedLM",     "CamembertForCausalLM",     "CamembertForTokenClassification",     "CamembertForQuestionAnswering",     "Camem...

[View in documentation](create_dummy_models.py_docs.md)

### `CamembertModel`

Occurrences: 1

Context: ...ation",     "CamembertForQuestionAnswering",     "CamembertModel",     "DecisionTransformerModel",     "Graphormer...

[View in documentation](create_dummy_models.py_docs.md)

### `DecisionTransformer`

Occurrences: 1

Context: ... is used for any (compatible) text models. Also, `DecisionTransformer` doesn't     # require any processor.      # We m...

[View in documentation](create_dummy_models.py_docs.md)

### `DecisionTransformerModel`

Occurrences: 1

Context: ...ForQuestionAnswering",     "CamembertModel",     "DecisionTransformerModel",     "GraphormerModel",     "InformerModel",    ...

[View in documentation](create_dummy_models.py_docs.md)

### `DecoderConfig`

Occurrences: 2

Context: ...enizer.tgt_vocab_size         # `FSMTConfig` has `DecoderConfig` as `decoder` attribute.         config_overrides...

[View in documentation](create_dummy_models.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 5

Context: ...e, "testing_ds": None}  COMPOSITE_MODELS = {     "EncoderDecoderModel": "EncoderDecoderModel-bert-bert",     "SpeechEnc...

[View in documentation](create_dummy_models.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 3

Context: ...from transformers.feature_extraction_utils import FeatureExtractionMixin from transformers.file_utils import is_torch_avai...

[View in documentation](create_dummy_models.py_docs.md)

### `FeatureExtractor`

Occurrences: 1

Context: ...["TokenizerFast", "Tokenizer", "ImageProcessor", "FeatureExtractor", "Processor"]:         processor_prefix = proces...

[View in documentation](create_dummy_models.py_docs.md)

### `FuyuConfig`

Occurrences: 2

Context: ...contains text-related attributes only.         # `FuyuConfig` saves data under both FuyuConfig and its `text_c...

[View in documentation](create_dummy_models.py_docs.md)

### `GraphormerModel`

Occurrences: 1

Context: ...mbertModel",     "DecisionTransformerModel",     "GraphormerModel",     "InformerModel",     "JukeboxModel",     "M...

[View in documentation](create_dummy_models.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](create_dummy_models.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...   for postfix in ["TokenizerFast", "Tokenizer", "ImageProcessor", "FeatureExtractor", "Processor"]:         proce...

[View in documentation](create_dummy_models.py_docs.md)

### `InformerModel`

Occurrences: 1

Context: ...ionTransformerModel",     "GraphormerModel",     "InformerModel",     "JukeboxModel",     "MarianForCausalLM",   ...

[View in documentation](create_dummy_models.py_docs.md)

### `JukeboxModel`

Occurrences: 1

Context: ...     "GraphormerModel",     "InformerModel",     "JukeboxModel",     "MarianForCausalLM",     "MaskFormerSwinMod...

[View in documentation](create_dummy_models.py_docs.md)

### `LongformerTokenizer`

Occurrences: 1

Context: ...          "XLMRobertaTokenizer",                 "LongformerTokenizer",                 "MPNetTokenizer",             ]...

[View in documentation](create_dummy_models.py_docs.md)

### `LongformerTokenizerFast`

Occurrences: 1

Context: ...      "XLMRobertaTokenizerFast",                 "LongformerTokenizerFast",                 "MPNetTokenizerFast",          ...

[View in documentation](create_dummy_models.py_docs.md)

### `MaskFormerSwinBackbone`

Occurrences: 1

Context: ...rianForCausalLM",     "MaskFormerSwinModel",     "MaskFormerSwinBackbone",     "MT5Model",     "MT5ForConditionalGeneratio...

[View in documentation](create_dummy_models.py_docs.md)

### `MaskFormerSwinModel`

Occurrences: 1

Context: ...    "JukeboxModel",     "MarianForCausalLM",     "MaskFormerSwinModel",     "MaskFormerSwinBackbone",     "MT5Model",  ...

[View in documentation](create_dummy_models.py_docs.md)

### `ModelTester`

Occurrences: 2

Context: ...iguration from `config_class` using each model's `ModelTester`.      Args:         config_class: Subclass of `P...

[View in documentation](create_dummy_models.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...mbda x: (len(x.__name__), x.__name__))     except ModuleNotFoundError:         error = f"Tiny config not created for {m...

[View in documentation](create_dummy_models.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ort tempfile import traceback from pathlib import Path  from check_config_docstrings import get_checkpoi...

[View in documentation](create_dummy_models.py_docs.md)

### `PoolFormer`

Occurrences: 1

Context: ..._tester, "prepare_config_and_inputs"):         # `PoolFormer` has no `get_config` defined. Furthermore, it's b...

[View in documentation](create_dummy_models.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ...r`.      Args:         config_class: Subclass of `PreTrainedConfig`.      Returns:         An instance of `config_cl...

[View in documentation](create_dummy_models.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...  AutoTokenizer,     LayoutLMv3TokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizerFast,     logging, ) from...

[View in documentation](create_dummy_models.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 3

Context: ... from transformers.tokenization_utils_base import PreTrainedTokenizerBase   # make sure tokenizer plays nice with multiproc...

[View in documentation](create_dummy_models.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 5

Context: ...utLMv3TokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizerFast,     logging, ) from transformers.feature_extract...

[View in documentation](create_dummy_models.py_docs.md)

### `ProcessorMixin`

Occurrences: 6

Context: ...on_fsmt from transformers.processing_utils import ProcessorMixin, transformers_module from transformers.tokenizati...

[View in documentation](create_dummy_models.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...available():     raise ValueError("Please install PyTorch.")   INVALID_ARCH = [] TARGET_VOCAB_SIZE = 1024  ...

[View in documentation](create_dummy_models.py_docs.md)

### `Repository`

Occurrences: 3

Context: ...ter_classes_for_model from huggingface_hub import Repository, create_repo, hf_api, upload_folder  # TODO: remo...

[View in documentation](create_dummy_models.py_docs.md)

### `RetriBertModel`

Occurrences: 1

Context: ...ePrediction",     "ReformerModelWithLMHead",     "RetriBertModel",     "Speech2Text2ForCausalLM",     "TimeSeriesT...

[View in documentation](create_dummy_models.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...okenizer.__class__.__name__ in [                 "RobertaTokenizer",                 "XLMRobertaTokenizer",         ...

[View in documentation](create_dummy_models.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 1

Context: ...okenizer.__class__.__name__ in [                 "RobertaTokenizerFast",                 "XLMRobertaTokenizerFast",     ...

[View in documentation](create_dummy_models.py_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 4

Context: ...oderModel": "EncoderDecoderModel-bert-bert",     "SpeechEncoderDecoderModel": "SpeechEncoderDecoderModel-wav2vec2-bert",     ...

[View in documentation](create_dummy_models.py_docs.md)

### `TemporaryDirectory`

Occurrences: 5

Context: ...e end of this function.             with tempfile.TemporaryDirectory() as tmpdir:                 fast_tokenizer.save_...

[View in documentation](create_dummy_models.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...size}      # `parent` is an instance of `unittest.TestCase`, but we don't need it here.     model_tester = m...

[View in documentation](create_dummy_models.py_docs.md)

### `TimeSeriesTransformerModel`

Occurrences: 1

Context: ...riBertModel",     "Speech2Text2ForCausalLM",     "TimeSeriesTransformerModel",     "TrajectoryTransformerModel",     "TrOCRFor...

[View in documentation](create_dummy_models.py_docs.md)

### `TokenizerFast`

Occurrences: 2

Context: ...x = processor_class.__name__     for postfix in ["TokenizerFast", "Tokenizer", "ImageProcessor", "FeatureExtracto...

[View in documentation](create_dummy_models.py_docs.md)

### `TrajectoryTransformerModel`

Occurrences: 1

Context: ...CausalLM",     "TimeSeriesTransformerModel",     "TrajectoryTransformerModel",     "TrOCRForCausalLM",     "XLMProphetNetForCo...

[View in documentation](create_dummy_models.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ...__name__)  if not is_torch_available():     raise ValueError("Please install PyTorch.")   INVALID_ARCH = [] TA...

[View in documentation](create_dummy_models.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 4

Context: ...: "SpeechEncoderDecoderModel-wav2vec2-bert",     "VisionEncoderDecoderModel": "VisionEncoderDecoderModel-vit-gpt2",     "Visi...

[View in documentation](create_dummy_models.py_docs.md)

### `VisionTextDualEncoderModel`

Occurrences: 4

Context: ...odel": "VisionEncoderDecoderModel-vit-gpt2",     "VisionTextDualEncoderModel": "VisionTextDualEncoderModel-vit-bert", }  # Thi...

[View in documentation](create_dummy_models.py_docs.md)

### `YosoModel`

Occurrences: 1

Context: ...point with as much effort as possible.     # For `YosoModel` (which uses `AlbertTokenizer(Fast)`), its real (...

[View in documentation](create_dummy_models.py_docs.md)

### `_sanity_check`

Occurrences: 3

Context: ...gs"]` with descriptive messages.     """      def _sanity_check(fast_tokenizer, slow_tokenizer, keep_fast_tokeniz...

[View in documentation](create_dummy_models.py_docs.md)

### `_to_tuple`

Occurrences: 4

Context: ... """      # To make a uniform return type     def _to_tuple(x):         if not isinstance(x, collections.abc....

[View in documentation](create_dummy_models.py_docs.md)

### `add_argument`

Occurrences: 9

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--all", action="store_true", help="Will create a...

[View in documentation](create_dummy_models.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ....is_decoder = True                 decoder_config.add_cross_attention = True                 model = model_class.from_e...

[View in documentation](create_dummy_models.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...ntial issues for tokenizers with non-empty     # `added_tokens_encoder`. One example is the `DebertaV2Tokenizer` where t...

[View in documentation](create_dummy_models.py_docs.md)

### `all_build_args`

Occurrences: 4

Context: ...ult             print("=" * 40)     else:         all_build_args = []         for c, models_to_create in list(to_c...

[View in documentation](create_dummy_models.py_docs.md)

### `allow_no_checkpoint`

Occurrences: 3

Context: ...ef build_processor(config_class, processor_class, allow_no_checkpoint=False):     """Create a processor for `processor_...

[View in documentation](create_dummy_models.py_docs.md)

### `allowed_mappings`

Occurrences: 8

Context: ...t_processor_types_from_config_class(config_class, allowed_mappings=None):     """Return a tuple of processors for `c...

[View in documentation](create_dummy_models.py_docs.md)

### `another`

Occurrences: 2

Context: ...`MT5`) because its architecture is # identical to another one (`MT5` is based on `T5`), but trained on diff...

[View in documentation](create_dummy_models.py_docs.md)

### `arch_mappings`

Occurrences: 2

Context: ...get_architectures_from_config_class(config_class, arch_mappings, models_to_skip=None):     """Return a tuple of a...

[View in documentation](create_dummy_models.py_docs.md)

### `arch_name`

Occurrences: 24

Context: ...model_arch):     """Get architecture name."""     arch_name = model_arch.__name__     return os.path.join(out...

[View in documentation](create_dummy_models.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import collections.abc import copy import inspect...

[View in documentation](create_dummy_models.py_docs.md)

### `attr_class`

Occurrences: 2

Context: ...for name in attr_class_names:                     attr_class = getattr(transformers_module, name)             ...

[View in documentation](create_dummy_models.py_docs.md)

### `attr_class_names`

Occurrences: 5

Context: ...PTokenizer", "CLIPTokenizerFast")                 attr_class_names = getattr(processor_class, f"{attr_name}_class") ...

[View in documentation](create_dummy_models.py_docs.md)

### `attr_name`

Occurrences: 4

Context: ...sorMixin):             attrs = {}             for attr_name in processor_class.get_attributes():             ...

[View in documentation](create_dummy_models.py_docs.md)

### `auto_lfs_track`

Occurrences: 1

Context: ...ush to Hub repo directly             repo.git_add(auto_lfs_track=True)             repo.git_commit(f"Upload tiny m...

[View in documentation](create_dummy_models.py_docs.md)

### `base_arch_name`

Occurrences: 11

Context: ...          model_classes = [arch_name]             base_arch_name = arch_name             # tiny model is not creat...

[View in documentation](create_dummy_models.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...id):     """Use `tokenizer` to get the values of `bos_token_id`, `eos_token_ids`, etc.      The argument `token_...

[View in documentation](create_dummy_models.py_docs.md)

### `build`

Occurrences: 17

Context: ...nd a checkpoint containing the necessary files to build a processor.      The processor is not saved here...

[View in documentation](create_dummy_models.py_docs.md)

### `build_args`

Occurrences: 2

Context: ...map(build, all_build_args)             results = {build_args[0].__name__: result for build_args, result in zip...

[View in documentation](create_dummy_models.py_docs.md)

### `build_composite_models`

Occurrences: 2

Context: ...y models {arch_name} pushed to {repo_id}.")   def build_composite_models(config_class, output_dir):     import tempfile   ...

[View in documentation](create_dummy_models.py_docs.md)

### `build_failed_report`

Occurrences: 2

Context: ... commit_hash      return tiny_model_summary   def build_failed_report(results, include_warning=True):     failed_result...

[View in documentation](create_dummy_models.py_docs.md)

### `build_model`

Occurrences: 2

Context: ... return os.path.join(output_dir, arch_name)   def build_model(model_arch, tiny_config, output_dir):     """Crea...

[View in documentation](create_dummy_models.py_docs.md)

### `build_processor`

Occurrences: 8

Context: ...w_config_name)      return new_config_class   def build_processor(config_class, processor_class, allow_no_checkpoin...

[View in documentation](create_dummy_models.py_docs.md)

### `build_simple_report`

Occurrences: 2

Context: ..."error"] = error      return failed_results   def build_simple_report(results):     text = ""     failed_text = ""     ...

[View in documentation](create_dummy_models.py_docs.md)

### `build_tiny_model_summary`

Occurrences: 2

Context: ...  del result["warnings"]      return result   def build_tiny_model_summary(results, organization=None, token=None):     """B...

[View in documentation](create_dummy_models.py_docs.md)

### `check_config_docstrings`

Occurrences: 1

Context: ...e import traceback from pathlib import Path  from check_config_docstrings import get_checkpoint_from_config_class from data...

[View in documentation](create_dummy_models.py_docs.md)

### `checkpoint_dir`

Occurrences: 4

Context: ... the same model type) output folder.     """      checkpoint_dir = get_checkpoint_dir(output_dir, model_arch)     ...

[View in documentation](create_dummy_models.py_docs.md)

### `clone_from`

Occurrences: 1

Context: ...pdir:         repo = Repository(local_dir=tmpdir, clone_from=repo_id, token=token)         repo.git_pull()    ...

[View in documentation](create_dummy_models.py_docs.md)

### `clone_path`

Occurrences: 3

Context: ...rganization,     token,     num_workers=1, ):     clone_path = os.path.abspath(os.path.dirname(os.path.dirname...

[View in documentation](create_dummy_models.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...ations under the License.  import argparse import collections.abc import copy import inspect import json import mul...

[View in documentation](create_dummy_models.py_docs.md)

### `commit_description`

Occurrences: 1

Context: ...ate tiny models for {arch_name}",                 commit_description=f"Upload tiny models for {arch_name}",           ...

[View in documentation](create_dummy_models.py_docs.md)

### `commit_hash`

Occurrences: 2

Context: ...o_name}"                 try:                     commit_hash = hf_api.repo_info(repo_id, token=token).sha     ...

[View in documentation](create_dummy_models.py_docs.md)

### `commit_message`

Occurrences: 1

Context: ...               repo_type="model",                 commit_message=f"Update tiny models for {arch_name}",           ...

[View in documentation](create_dummy_models.py_docs.md)

### `config`

Occurrences: 40

Context: ..._processor_class(processor_class):     """Get the config class from a processor class.      Some config/mo...

[View in documentation](create_dummy_models.py_docs.md)

### `config_class`

Occurrences: 58

Context: ...g", }   def get_processor_types_from_config_class(config_class, allowed_mappings=None):     """Return a tuple of...

[View in documentation](create_dummy_models.py_docs.md)

### `config_class_from_processor_class`

Occurrences: 5

Context: ... find a checkpoint from `VideoMAEConfig`.         config_class_from_processor_class = get_config_class_from_processor_class(processor...

[View in documentation](create_dummy_models.py_docs.md)

### `config_classes`

Occurrences: 4

Context: ..._module, x) for x in _pytorch_arch_mappings]      config_classes = CONFIG_MAPPING.values()     if not all:        ...

[View in documentation](create_dummy_models.py_docs.md)

### `config_name`

Occurrences: 32

Context: ...    }     """     tiny_model_summary = {}     for config_name in results:         processors = [key for key, va...

[View in documentation](create_dummy_models.py_docs.md)

### `config_overrides`

Occurrences: 14

Context: ....__name__ == "BarkConfig":         return {}      config_overrides = {}      # Check if there is any tokenizer (pref...

[View in documentation](create_dummy_models.py_docs.md)

### `config_source_file`

Occurrences: 2

Context: ...to use `inspect.getsourcefile(config_class)`.     config_source_file = inspect.getsourcefile(config_class)     # The m...

[View in documentation](create_dummy_models.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ... BaseImageProcessor from transformers.models.auto.configuration_auto import AutoConfig, model_type_to_module_name from...

[View in documentation](create_dummy_models.py_docs.md)

### `configuration_fsmt`

Occurrences: 2

Context: ..._module_name from transformers.models.fsmt import configuration_fsmt from transformers.processing_utils import Process...

[View in documentation](create_dummy_models.py_docs.md)

### `convert_feature_extractor`

Occurrences: 3

Context: ...ing_ds"]["text"])      return new_tokenizer   def convert_feature_extractor(feature_extractor, tiny_config):     to_convert =...

[View in documentation](create_dummy_models.py_docs.md)

### `convert_processors`

Occurrences: 5

Context: ... is not saved here. Instead, it will be saved in `convert_processors` after further changes in     `convert_processors...

[View in documentation](create_dummy_models.py_docs.md)

### `convert_tokenizer`

Occurrences: 2

Context: ...nfig, key, max_position)      return config   def convert_tokenizer(tokenizer_fast: PreTrainedTokenizerFast):     new...

[View in documentation](create_dummy_models.py_docs.md)

### `copy`

Occurrences: 7

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](create_dummy_models.py_docs.md)

### `could`

Occurrences: 7

Context: ... the model architectures for which a tiny version could not be created. # Avoid to add new architectures ...

[View in documentation](create_dummy_models.py_docs.md)

### `create_pr`

Occurrences: 1

Context: ...oad tiny models for {arch_name}",                 create_pr=True,                 token=token,             ) ...

[View in documentation](create_dummy_models.py_docs.md)

### `create_repo`

Occurrences: 3

Context: ...for_model from huggingface_hub import Repository, create_repo, hf_api, upload_folder  # TODO: remove Repository...

[View in documentation](create_dummy_models.py_docs.md)

### `create_tiny_models`

Occurrences: 2

Context: ...ted_data, fp, indent=4, ensure_ascii=False)   def create_tiny_models(     output_path,     all,     model_types,     m...

[View in documentation](create_dummy_models.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...["size"] = tiny_config.image_size         kwargs["crop_size"] = tiny_config.image_size         to_convert = T...

[View in documentation](create_dummy_models.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...ings import get_checkpoint_from_config_class from datasets import load_dataset from get_test_info import get...

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_class`

Occurrences: 6

Context: ...enizer)         encoder_class = BertModel         decoder_class = BertLMHeadModel         model_class = EncoderDe...

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_config`

Occurrences: 5

Context: ...                # has no decoder.                 decoder_config = decoder_config_class.from_pretrained(decoder_pa...

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_config_class`

Occurrences: 7

Context: ...        encoder_config_class = BertConfig         decoder_config_class = BertConfig         encoder_processor = (BertTok...

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_output_dir`

Occurrences: 4

Context: ...ocessor, "pytorch": (decoder_class,)}             decoder_output_dir = os.path.join(tmpdir, "decoder")             bui...

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_path`

Occurrences: 4

Context: ...r_output_dir, encoder_class.__name__)             decoder_path = os.path.join(decoder_output_dir, decoder_class....

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_processor`

Occurrences: 6

Context: ...ssor = (BertTokenizerFast, BertTokenizer)         decoder_processor = (BertTokenizerFast, BertTokenizer)         enco...

[View in documentation](create_dummy_models.py_docs.md)

### `decoder_processor_path`

Occurrences: 3

Context: ...oin(encoder_output_dir, "processors")             decoder_processor_path = os.path.join(decoder_output_dir, "processors") ...

[View in documentation](create_dummy_models.py_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...ions             models_with_large_image_size = ("deformable_detr", "flava", "grounding_dino", "mgp_str", "swiftfor...

[View in documentation](create_dummy_models.py_docs.md)

### `dirs_exist_ok`

Occurrences: 4

Context: ...il.copytree(processor_output_dir, checkpoint_dir, dirs_exist_ok=True)      tiny_config = copy.deepcopy(tiny_confi...

[View in documentation](create_dummy_models.py_docs.md)

### `disable_progress_bar`

Occurrences: 1

Context: ... = "false"  logging.set_verbosity_error() logging.disable_progress_bar() logger = logging.get_logger(__name__)  if not i...

[View in documentation](create_dummy_models.py_docs.md)

### `encoder_class`

Occurrences: 6

Context: ...ssor = (BertTokenizerFast, BertTokenizer)         encoder_class = BertModel         decoder_class = BertLMHeadMod...

[View in documentation](create_dummy_models.py_docs.md)

### `encoder_config_class`

Occurrences: 6

Context: ...ig_class.model_type == "encoder-decoder":         encoder_config_class = BertConfig         decoder_config_class = BertC...

[View in documentation](create_dummy_models.py_docs.md)

### `encoder_output_dir`

Occurrences: 4

Context: ...ocessor, "pytorch": (encoder_class,)}             encoder_output_dir = os.path.join(tmpdir, "encoder")             bui...

[View in documentation](create_dummy_models.py_docs.md)

### `encoder_path`

Occurrences: 3

Context: ...              # build encoder-decoder             encoder_path = os.path.join(encoder_output_dir, encoder_class....

[View in documentation](create_dummy_models.py_docs.md)

### `encoder_processor`

Occurrences: 6

Context: ...        decoder_config_class = BertConfig         encoder_processor = (BertTokenizerFast, BertTokenizer)         deco...

[View in documentation](create_dummy_models.py_docs.md)

### `encoder_processor_path`

Occurrences: 3

Context: ...h)              # copy the processors             encoder_processor_path = os.path.join(encoder_output_dir, "processors") ...

[View in documentation](create_dummy_models.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...fp:         json.dump(updated_data, fp, indent=4, ensure_ascii=False)   def create_tiny_models(     output_path,...

[View in documentation](create_dummy_models.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...er.tgt_vocab_size, bos_token_id=config_overrides["eos_token_id"]         )      return config_overrides   def bu...

[View in documentation](create_dummy_models.py_docs.md)

### `eos_token_ids`

Occurrences: 1

Context: ...`tokenizer` to get the values of `bos_token_id`, `eos_token_ids`, etc.      The argument `token_id_name` should b...

[View in documentation](create_dummy_models.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...one     try:         create_repo(repo_id=repo_id, exist_ok=False, repo_type="model", token=token)     except...

[View in documentation](create_dummy_models.py_docs.md)

### `failed_report`

Occurrences: 3

Context: ...results)     with open(os.path.join(report_path, "failed_report.json"), "w") as fp:         json.dump(failed_resu...

[View in documentation](create_dummy_models.py_docs.md)

### `failed_results`

Occurrences: 17

Context: ...failed_report(results, include_warning=True):     failed_results = {}     for config_name in results:         if "...

[View in documentation](create_dummy_models.py_docs.md)

### `failed_text`

Occurrences: 3

Context: ...f build_simple_report(results):     text = ""     failed_text = ""     for config_name in results:         if "...

[View in documentation](create_dummy_models.py_docs.md)

### `failed_uploads`

Occurrences: 1

Context: ...ror          with open(os.path.join(report_path, "failed_uploads.json"), "w") as fp:             json.dump(upload_...

[View in documentation](create_dummy_models.py_docs.md)

### `fast_tokenizer`

Occurrences: 42

Context: ...criptive messages.     """      def _sanity_check(fast_tokenizer, slow_tokenizer, keep_fast_tokenizer=False):     ...

[View in documentation](create_dummy_models.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...edTokenizerFast,     logging, ) from transformers.feature_extraction_utils import FeatureExtractionMixin from transformers.f...

[View in documentation](create_dummy_models.py_docs.md)

### `feature_extractor`

Occurrences: 14

Context: ... = ["processor", "tokenizer", "image_processor", "feature_extractor"]      processor_types = ()      # Check first if...

[View in documentation](create_dummy_models.py_docs.md)

### `feature_extractor_class`

Occurrences: 1

Context: ...xample, `CLIPProcessor` has                 #   - feature_extractor_class = "CLIPFeatureExtractor"                 #   - to...

[View in documentation](create_dummy_models.py_docs.md)

### `feature_extractors`

Occurrences: 16

Context: ...ss.      Some config/model classes use tokenizers/feature_extractors from other models. For example, `GPT-J` uses     ...

[View in documentation](create_dummy_models.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...onfig, "input_feat_per_channel"):         kwargs["feature_size"] = tiny_config.input_feat_per_channel         kw...

[View in documentation](create_dummy_models.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...s import FeatureExtractionMixin from transformers.file_utils import is_torch_available from transformers.image...

[View in documentation](create_dummy_models.py_docs.md)

### `fill_result_with_error`

Occurrences: 7

Context: ...retrained(checkpoint_dir)      return model   def fill_result_with_error(result, error, trace, models_to_create):     """F...

[View in documentation](create_dummy_models.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...      hub_pr_url = upload_folder(                 folder_path=model_dir,                 repo_id=repo_id,      ...

[View in documentation](create_dummy_models.py_docs.md)

### `format_exc`

Occurrences: 13

Context: ...lass__.__name__}.",                     traceback.format_exc(),                 )             )      # If `fas...

[View in documentation](create_dummy_models.py_docs.md)

### `from`

Occurrences: 33

Context: ...os import shutil import tempfile import traceback from pathlib import Path  from check_config_docstrings...

[View in documentation](create_dummy_models.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 1

Context: ...ention = True                 model = model_class.from_encoder_decoder_pretrained(                     encoder_path,               ...

[View in documentation](create_dummy_models.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...None     try:         processor = processor_class.from_pretrained(checkpoint)     except Exception as e:         lo...

[View in documentation](create_dummy_models.py_docs.md)

### `from_vision_text_pretrained`

Occurrences: 1

Context: ...ual-encoder":                 model = model_class.from_vision_text_pretrained(encoder_path, decoder_path)              model_pa...

[View in documentation](create_dummy_models.py_docs.md)

### `get_architectures_from_config_class`

Occurrences: 2

Context: ... p is not None)      return processor_types   def get_architectures_from_config_class(config_class, arch_mappings, models_to_skip=None)...

[View in documentation](create_dummy_models.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ...= {}             for attr_name in processor_class.get_attributes():                 attrs[attr_name] = []         ...

[View in documentation](create_dummy_models.py_docs.md)

### `get_checkpoint_dir`

Occurrences: 3

Context: ...ained(output_folder)      return processors   def get_checkpoint_dir(output_dir, model_arch):     """Get architecture ...

[View in documentation](create_dummy_models.py_docs.md)

### `get_checkpoint_from_config_class`

Occurrences: 3

Context: ... import Path  from check_config_docstrings import get_checkpoint_from_config_class from datasets import load_dataset from get_test_i...

[View in documentation](create_dummy_models.py_docs.md)

### `get_config`

Occurrences: 5

Context: ...nfig_and_inputs"):         # `PoolFormer` has no `get_config` defined. Furthermore, it's better to use `prepar...

[View in documentation](create_dummy_models.py_docs.md)

### `get_config_class_from_processor_class`

Occurrences: 3

Context: ...le(architectures)      return architectures   def get_config_class_from_processor_class(processor_class):     """Get the config class fro...

[View in documentation](create_dummy_models.py_docs.md)

### `get_config_overrides`

Occurrences: 3

Context: ...ert_token_to_id(token)      return token_id   def get_config_overrides(config_class, processors):     # `Bark` configura...

[View in documentation](create_dummy_models.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...) logging.disable_progress_bar() logger = logging.get_logger(__name__)  if not is_torch_available():     raise...

[View in documentation](create_dummy_models.py_docs.md)

### `get_model_to_tester_mapping`

Occurrences: 2

Context: ...ets import load_dataset from get_test_info import get_model_to_tester_mapping, get_tester_classes_for_model from huggingface_hu...

[View in documentation](create_dummy_models.py_docs.md)

### `get_pipeline_config`

Occurrences: 2

Context: ...del_tester_kwargs)      if hasattr(model_tester, "get_pipeline_config"):         config = model_tester.get_pipeline_con...

[View in documentation](create_dummy_models.py_docs.md)

### `get_processor_types_from_config_class`

Occurrences: 3

Context: ...n",     "XLMRobertaForQuestionAnswering", }   def get_processor_types_from_config_class(config_class, allowed_mappings=None):     """Retu...

[View in documentation](create_dummy_models.py_docs.md)

### `get_test_info`

Occurrences: 1

Context: ...nfig_class from datasets import load_dataset from get_test_info import get_model_to_tester_mapping, get_tester_cl...

[View in documentation](create_dummy_models.py_docs.md)

### `get_tester_classes_for_model`

Occurrences: 2

Context: ...get_test_info import get_model_to_tester_mapping, get_tester_classes_for_model from huggingface_hub import Repository, create_re...

[View in documentation](create_dummy_models.py_docs.md)

### `get_tiny_config`

Occurrences: 3

Context: ...class!"             )      return processor   def get_tiny_config(config_class, model_class=None, **model_tester_kw...

[View in documentation](create_dummy_models.py_docs.md)

### `get_token_id_from_tokenizer`

Occurrences: 2

Context: ...  del result["warnings"]      return result   def get_token_id_from_tokenizer(token_id_name, tokenizer, original_token_id):    ...

[View in documentation](create_dummy_models.py_docs.md)

### `git_add`

Occurrences: 1

Context: ...     # Push to Hub repo directly             repo.git_add(auto_lfs_track=True)             repo.git_commit(...

[View in documentation](create_dummy_models.py_docs.md)

### `git_commit`

Occurrences: 1

Context: ...epo.git_add(auto_lfs_track=True)             repo.git_commit(f"Upload tiny models for {arch_name}")           ...

[View in documentation](create_dummy_models.py_docs.md)

### `git_pull`

Occurrences: 1

Context: ...ir, clone_from=repo_id, token=token)         repo.git_pull()         shutil.copytree(model_dir, tmpdir, dirs...

[View in documentation](create_dummy_models.py_docs.md)

### `git_push`

Occurrences: 1

Context: ...ad tiny models for {arch_name}")             repo.git_push(blocking=True)  # this prints a progress bar with...

[View in documentation](create_dummy_models.py_docs.md)

### `grounding_dino`

Occurrences: 1

Context: ..._large_image_size = ("deformable_detr", "flava", "grounding_dino", "mgp_str", "swiftformer")             if any(mo...

[View in documentation](create_dummy_models.py_docs.md)

### `hf_api`

Occurrences: 2

Context: ...m huggingface_hub import Repository, create_repo, hf_api, upload_folder  # TODO: remove Repository  from t...

[View in documentation](create_dummy_models.py_docs.md)

### `hub_pr_url`

Occurrences: 2

Context: ...# Open a PR on the existing Hub repo.             hub_pr_url = upload_folder(                 folder_path=mode...

[View in documentation](create_dummy_models.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tester_mapping, get_tester_classes_for_model from huggingface_hub import Repository, create_repo, hf_api, upload_fo...

[View in documentation](create_dummy_models.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...utils import is_torch_available from transformers.image_processing_utils import BaseImageProcessor from transformers.model...

[View in documentation](create_dummy_models.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...   allowed_mappings = ["processor", "tokenizer", "image_processor", "feature_extractor"]      processor_types = () ...

[View in documentation](create_dummy_models.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...alse     kwargs = {}     if hasattr(tiny_config, "image_size"):         kwargs["size"] = tiny_config.image_siz...

[View in documentation](create_dummy_models.py_docs.md)

### `include_warning`

Occurrences: 2

Context: ..._model_summary   def build_failed_report(results, include_warning=True):     failed_results = {}     for config_nam...

[View in documentation](create_dummy_models.py_docs.md)

### `input_feat_per_channel`

Occurrences: 3

Context: ...2TextModel specific.     if hasattr(tiny_config, "input_feat_per_channel"):         kwargs["feature_size"] = tiny_config.i...

[View in documentation](create_dummy_models.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...rgparse import collections.abc import copy import inspect import json import multiprocessing import os impo...

[View in documentation](create_dummy_models.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...ig.is_encoder_decoder = False         tiny_config.is_decoder = True      model = model_arch(config=tiny_config...

[View in documentation](create_dummy_models.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...nstead of `T5ModelTest`, which has             # `is_encoder_decoder=False` and causes some pipeline tests failing (al...

[View in documentation](create_dummy_models.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...tractionMixin from transformers.file_utils import is_torch_available from transformers.image_processing_utils import B...

[View in documentation](create_dummy_models.py_docs.md)

### `json`

Occurrences: 18

Context: ...collections.abc import copy import inspect import json import multiprocessing import os import shutil im...

[View in documentation](create_dummy_models.py_docs.md)

### `keep_fast_tokenizer`

Occurrences: 6

Context: ...def _sanity_check(fast_tokenizer, slow_tokenizer, keep_fast_tokenizer=False):         """Set tokenizer(s) to `None` if ...

[View in documentation](create_dummy_models.py_docs.md)

### `largest_image_size`

Occurrences: 2

Context: ...ance(feature_extractor.size, dict)     ):         largest_image_size = max(feature_extractor.size.values())         if...

[View in documentation](create_dummy_models.py_docs.md)

### `list_str`

Occurrences: 3

Context: ...ultiprocessing.set_start_method("spawn")      def list_str(values):         return values.split(",")      pa...

[View in documentation](create_dummy_models.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...checkpoint_from_config_class from datasets import load_dataset from get_test_info import get_model_to_tester_map...

[View in documentation](create_dummy_models.py_docs.md)

### `local_dir`

Occurrences: 1

Context: ...yDirectory() as tmpdir:         repo = Repository(local_dir=tmpdir, clone_from=repo_id, token=token)         ...

[View in documentation](create_dummy_models.py_docs.md)

### `max_position`

Occurrences: 3

Context: ...fig, key))     if len(max_positions) > 0:         max_position = max(200, min(max_positions))         for key in...

[View in documentation](create_dummy_models.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ...ne tests.     max_positions = []     for key in ["max_position_embeddings", "max_source_positions", "max_target_positions"]...

[View in documentation](create_dummy_models.py_docs.md)

### `max_positions`

Occurrences: 5

Context: ... pass `text-generation`     # pipeline tests.     max_positions = []     for key in ["max_position_embeddings", "...

[View in documentation](create_dummy_models.py_docs.md)

### `max_source_positions`

Occurrences: 2

Context: ... = []     for key in ["max_position_embeddings", "max_source_positions", "max_target_positions"]:         if getattr(con...

[View in documentation](create_dummy_models.py_docs.md)

### `max_target_positions`

Occurrences: 2

Context: ...ax_position_embeddings", "max_source_positions", "max_target_positions"]:         if getattr(config, key, 0) > 0:       ...

[View in documentation](create_dummy_models.py_docs.md)

### `mgp_str`

Occurrences: 1

Context: ...= ("deformable_detr", "flava", "grounding_dino", "mgp_str", "swiftformer")             if any(model_name in...

[View in documentation](create_dummy_models.py_docs.md)

### `model_arch`

Occurrences: 9

Context: ...n processors   def get_checkpoint_dir(output_dir, model_arch):     """Get architecture name."""     arch_name ...

[View in documentation](create_dummy_models.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...urn processor   def get_tiny_config(config_class, model_class=None, **model_tester_kwargs):     """Retrieve a t...

[View in documentation](create_dummy_models.py_docs.md)

### `model_classes`

Occurrences: 7

Context: ...           "processor_classes": [...],           "model_classes": [...],         }       ..     }     """     tin...

[View in documentation](create_dummy_models.py_docs.md)

### `model_dir`

Occurrences: 8

Context: ... result["processor"].values()}   def upload_model(model_dir, organization, token):     """Upload the tiny mod...

[View in documentation](create_dummy_models.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...t",             ]:                 fast_tokenizer.model_max_length = tiny_config.max_position_embeddings - 2        ...

[View in documentation](create_dummy_models.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...no", "mgp_str", "swiftformer")             if any(model_name in tiny_config.model_type for model_name in model...

[View in documentation](create_dummy_models.py_docs.md)

### `model_path`

Occurrences: 5

Context: ...etrained(encoder_path, decoder_path)              model_path = os.path.join(                 output_dir,      ...

[View in documentation](create_dummy_models.py_docs.md)

### `model_tester`

Occurrences: 7

Context: ...nittest.TestCase`, but we don't need it here.     model_tester = model_tester_class(parent=None, **model_tester_...

[View in documentation](create_dummy_models.py_docs.md)

### `model_tester_class`

Occurrences: 6

Context: ...le)         # Find the model tester class         model_tester_class = None         tester_classes = []         if mod...

[View in documentation](create_dummy_models.py_docs.md)

### `model_tester_kwargs`

Occurrences: 10

Context: ...get_tiny_config(config_class, model_class=None, **model_tester_kwargs):     """Retrieve a tiny configuration from `conf...

[View in documentation](create_dummy_models.py_docs.md)

### `model_type`

Occurrences: 27

Context: ...nfig_class` with tiny hyperparameters     """     model_type = config_class.model_type      # For model type l...

[View in documentation](create_dummy_models.py_docs.md)

### `model_type_to_module_name`

Occurrences: 3

Context: ...models.auto.configuration_auto import AutoConfig, model_type_to_module_name from transformers.models.fsmt import configuratio...

[View in documentation](create_dummy_models.py_docs.md)

### `model_types`

Occurrences: 5

Context: ...create_tiny_models(     output_path,     all,     model_types,     models_to_skip,     no_check,     upload,   ...

[View in documentation](create_dummy_models.py_docs.md)

### `modeling_name`

Occurrences: 4

Context: ...hout prefix (`modeling_`) and postfix (`.py`)     modeling_name = config_source_file.split(os.path.sep)[-1].repla...

[View in documentation](create_dummy_models.py_docs.md)

### `models_to_create`

Occurrences: 23

Context: ... def fill_result_with_error(result, error, trace, models_to_create):     """Fill `result` with errors for all target...

[View in documentation](create_dummy_models.py_docs.md)

### `models_to_model_testers`

Occurrences: 2

Context: ...ame, f"test_modeling_{modeling_name}.py")         models_to_model_testers = get_model_to_tester_mapping(test_file)         ...

[View in documentation](create_dummy_models.py_docs.md)

### `models_to_skip`

Occurrences: 10

Context: ...es_from_config_class(config_class, arch_mappings, models_to_skip=None):     """Return a tuple of all possible arch...

[View in documentation](create_dummy_models.py_docs.md)

### `models_with_large_image_size`

Occurrences: 2

Context: ...4:             # hardcoded exceptions             models_with_large_image_size = ("deformable_detr", "flava", "grounding_dino", ...

[View in documentation](create_dummy_models.py_docs.md)

### `module_name`

Occurrences: 4

Context: ...", model_type_to_module_name(model_type))         module_name = model_type_to_module_name(model_type)         i...

[View in documentation](create_dummy_models.py_docs.md)

### `multiprocessing`

Occurrences: 4

Context: ...abc import copy import inspect import json import multiprocessing import os import shutil import tempfile import tr...

[View in documentation](create_dummy_models.py_docs.md)

### `names`

Occurrences: 5

Context: ...pair of fast/slow tokenizer types                 names = [                     x.__name__.replace("Fast"...

[View in documentation](create_dummy_models.py_docs.md)

### `new_config_class`

Occurrences: 2

Context: ...new_config_name = f"{processor_prefix}Config"     new_config_class = getattr(transformers_module, new_config_name)  ...

[View in documentation](create_dummy_models.py_docs.md)

### `new_config_name`

Occurrences: 2

Context: ...Vec2"      # Find the new configuration class     new_config_name = f"{processor_prefix}Config"     new_config_clas...

[View in documentation](create_dummy_models.py_docs.md)

### `new_data`

Occurrences: 2

Context: ..._path, "tiny_model_summary.json")) as fp:         new_data = json.load(fp)     with open("tests/utils/tiny_m...

[View in documentation](create_dummy_models.py_docs.md)

### `new_processor_class`

Occurrences: 8

Context: ...enizer_class = config.tokenizer_class             new_processor_class = None             if tokenizer_class is not None...

[View in documentation](create_dummy_models.py_docs.md)

### `new_processor_classes`

Occurrences: 6

Context: ...            if processor is None:                 new_processor_classes = get_processor_types_from_config_class(         ...

[View in documentation](create_dummy_models.py_docs.md)

### `new_sha`

Occurrences: 3

Context: ...  data[key][attr].extend(value[attr])             new_sha = value.get("sha", None)             if new_sha i...

[View in documentation](create_dummy_models.py_docs.md)

### `new_tokenizer`

Occurrences: 4

Context: ...zer(tokenizer_fast: PreTrainedTokenizerFast):     new_tokenizer = tokenizer_fast.train_new_from_iterator(        ...

[View in documentation](create_dummy_models.py_docs.md)

### `no_check`

Occurrences: 3

Context: ...    all,     model_types,     models_to_skip,     no_check,     upload,     organization,     token,     num...

[View in documentation](create_dummy_models.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...iny_config.input_feat_per_channel         kwargs["num_mel_bins"] = tiny_config.input_feat_per_channel         to...

[View in documentation](create_dummy_models.py_docs.md)

### `num_types`

Occurrences: 6

Context: ...eck the built processors have the unique type     num_types = len({x.__class__.__name__ for x in feature_extr...

[View in documentation](create_dummy_models.py_docs.md)

### `num_workers`

Occurrences: 4

Context: ...eck,     upload,     organization,     token,     num_workers=1, ):     clone_path = os.path.abspath(os.path.di...

[View in documentation](create_dummy_models.py_docs.md)

### `original_fast_tokenizer`

Occurrences: 4

Context: ...er, slow_tokenizer, keep_fast_tokenizer=True)     original_fast_tokenizer, original_slow_tokenizer = fast_tokenizer, slow_t...

[View in documentation](create_dummy_models.py_docs.md)

### `original_slow_tokenizer`

Occurrences: 4

Context: ...fast_tokenizer=True)     original_fast_tokenizer, original_slow_tokenizer = fast_tokenizer, slow_tokenizer      if fast_tok...

[View in documentation](create_dummy_models.py_docs.md)

### `original_token_id`

Occurrences: 4

Context: ...token_id_from_tokenizer(token_id_name, tokenizer, original_token_id):     """Use `tokenizer` to get the values of `bo...

[View in documentation](create_dummy_models.py_docs.md)

### `other`

Occurrences: 2

Context: ...el classes use tokenizers/feature_extractors from other models. For example, `GPT-J` uses     `GPT2Tokeni...

[View in documentation](create_dummy_models.py_docs.md)

### `output_dir`

Occurrences: 15

Context: ...)      return processors   def get_checkpoint_dir(output_dir, model_arch):     """Get architecture name."""   ...

[View in documentation](create_dummy_models.py_docs.md)

### `output_folder`

Occurrences: 5

Context: ...  def convert_processors(processors, tiny_config, output_folder, result):     """Change a processor to work with ...

[View in documentation](create_dummy_models.py_docs.md)

### `output_path`

Occurrences: 10

Context: ...ensure_ascii=False)   def create_tiny_models(     output_path,     all,     model_types,     models_to_skip,   ...

[View in documentation](create_dummy_models.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he number of workers to run.")      args = parser.parse_args()      if not args.all and not args.model_types: ...

[View in documentation](create_dummy_models.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...port shutil import tempfile import traceback from pathlib import Path  from check_config_docstrings import ...

[View in documentation](create_dummy_models.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...pipeline_config()     elif hasattr(model_tester, "prepare_config_and_inputs"):         # `PoolFormer` has no `get_config` def...

[View in documentation](create_dummy_models.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ....fsmt import configuration_fsmt from transformers.processing_utils import ProcessorMixin, transformers_module from t...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_class`

Occurrences: 31

Context: ...tures   def get_config_class_from_processor_class(processor_class):     """Get the config class from a processor cl...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_classes`

Occurrences: 10

Context: ...sult["warnings"] = []      # Build processors     processor_classes = models_to_create["processor"]      if len(proce...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_output_dir`

Occurrences: 3

Context: ...= get_checkpoint_dir(output_dir, model_arch)      processor_output_dir = os.path.join(output_dir, "processors")     # co...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_output_folder`

Occurrences: 2

Context: ...ocessors = list(result["processor"].values())     processor_output_folder = os.path.join(output_dir, "processors")     try:...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_prefix`

Occurrences: 6

Context: ...nt in order to create the processor.     """      processor_prefix = processor_class.__name__     for postfix in ["T...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_type_map`

Occurrences: 2

Context: ...enizer, feature extractor, processor) classes     processor_type_map = {c: get_processor_types_from_config_class(c) fo...

[View in documentation](create_dummy_models.py_docs.md)

### `processor_types`

Occurrences: 8

Context: ...er", "image_processor", "feature_extractor"]      processor_types = ()      # Check first if a model has `Processor...

[View in documentation](create_dummy_models.py_docs.md)

### `pytorch_arch`

Occurrences: 9

Context: ....__class__.__name__ for p in processors}      for pytorch_arch in models_to_create["pytorch"]:         result["p...

[View in documentation](create_dummy_models.py_docs.md)

### `pytorch_arch_mappings`

Occurrences: 2

Context: ...PPING") and x != "MODEL_NAMES_MAPPING"     ]      pytorch_arch_mappings = [getattr(transformers_module, x) for x in _pyto...

[View in documentation](create_dummy_models.py_docs.md)

### `repo_exist`

Occurrences: 3

Context: ...     repo_id = f"{organization}/{repo_name}"      repo_exist = False     error = None     try:         create_...

[View in documentation](create_dummy_models.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ...1]     repo_name = f"tiny-random-{arch_name}"     repo_id = f"{organization}/{repo_name}"      repo_exist =...

[View in documentation](create_dummy_models.py_docs.md)

### `repo_info`

Occurrences: 1

Context: ...    try:                     commit_hash = hf_api.repo_info(repo_id, token=token).sha                 except ...

[View in documentation](create_dummy_models.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ... arch_name = model_dir.split(os.path.sep)[-1]     repo_name = f"tiny-random-{arch_name}"     repo_id = f"{org...

[View in documentation](create_dummy_models.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...     create_repo(repo_id=repo_id, exist_ok=False, repo_type="model", token=token)     except Exception as e: ...

[View in documentation](create_dummy_models.py_docs.md)

### `report_path`

Occurrences: 12

Context: ... failed_text   def update_tiny_model_summary_file(report_path):     with open(os.path.join(report_path, "tiny_m...

[View in documentation](create_dummy_models.py_docs.md)

### `save_pretrained`

Occurrences: 7

Context: ...ctory() as tmpdir:                 fast_tokenizer.save_pretrained(tmpdir)                 try:                     ...

[View in documentation](create_dummy_models.py_docs.md)

### `set_start_method`

Occurrences: 1

Context: ...wn` to avoid hanging forever!     multiprocessing.set_start_method("spawn")      def list_str(values):         retur...

[View in documentation](create_dummy_models.py_docs.md)

### `set_verbosity_error`

Occurrences: 1

Context: ...iron["TOKENIZERS_PARALLELISM"] = "false"  logging.set_verbosity_error() logging.disable_progress_bar() logger = logging...

[View in documentation](create_dummy_models.py_docs.md)

### `show_progress`

Occurrences: 1

Context: ...  data["training_ds"]["text"], TARGET_VOCAB_SIZE, show_progress=False     )      # Make sure it at least runs    ...

[View in documentation](create_dummy_models.py_docs.md)

### `shutil`

Occurrences: 5

Context: ...port json import multiprocessing import os import shutil import tempfile import traceback from pathlib imp...

[View in documentation](create_dummy_models.py_docs.md)

### `simple_failed_report`

Occurrences: 1

Context: ...h errors     with open(os.path.join(report_path, "simple_failed_report.txt"), "w") as fp:         fp.write(failed_report...

[View in documentation](create_dummy_models.py_docs.md)

### `simple_report`

Occurrences: 3

Context: ...     json.dump(failed_results, fp, indent=4)      simple_report, failed_report = build_simple_report(results)    ...

[View in documentation](create_dummy_models.py_docs.md)

### `slow_tokenizer`

Occurrences: 34

Context: ...s.     """      def _sanity_check(fast_tokenizer, slow_tokenizer, keep_fast_tokenizer=False):         """Set token...

[View in documentation](create_dummy_models.py_docs.md)

### `src_vocab_size`

Occurrences: 5

Context: ...ze": vocab_size}     # `FSMTModelTester` accepts `src_vocab_size` and `tgt_vocab_size` but not `vocab_size`.     i...

[View in documentation](create_dummy_models.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...Parser()     parser.add_argument("--all", action="store_true", help="Will create all tiny models.")     parser...

[View in documentation](create_dummy_models.py_docs.md)

### `tempfile`

Occurrences: 7

Context: ...rt multiprocessing import os import shutil import tempfile import traceback from pathlib import Path  from c...

[View in documentation](create_dummy_models.py_docs.md)

### `test_file`

Occurrences: 3

Context: ...name} doesn't start with {module_name}!")         test_file = os.path.join("tests", "models", module_name, f"...

[View in documentation](create_dummy_models.py_docs.md)

### `test_modeling_`

Occurrences: 1

Context: ... = os.path.join("tests", "models", module_name, f"test_modeling_{modeling_name}.py")         models_to_model_teste...

[View in documentation](create_dummy_models.py_docs.md)

### `tester_classes`

Occurrences: 5

Context: ...r class         model_tester_class = None         tester_classes = []         if model_class is not None:         ...

[View in documentation](create_dummy_models.py_docs.md)

### `testing_ds`

Occurrences: 4

Context: ..._VOCAB_SIZE = 1024  data = {"training_ds": None, "testing_ds": None}  COMPOSITE_MODELS = {     "EncoderDecoder...

[View in documentation](create_dummy_models.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...getattr(config, key))         if getattr(config, "text_config", None) is not None:             if getattr(confi...

[View in documentation](create_dummy_models.py_docs.md)

### `text_config_dict`

Occurrences: 3

Context: ...(tiny_config.text_config, k, v)             # If `text_config_dict` exists, we need to update its value here too in ...

[View in documentation](create_dummy_models.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...ss `vocab_size` to     # `text_model_tester` via `text_kwargs`. The same trick is also necessary for `Flava`.  ...

[View in documentation](create_dummy_models.py_docs.md)

### `text_model_tester`

Occurrences: 2

Context: ...e ValueError(error)      # CLIP-like models have `text_model_tester` and `vision_model_tester`, and we need to pass `...

[View in documentation](create_dummy_models.py_docs.md)

### `tgt_vocab_size`

Occurrences: 6

Context: ...# `FSMTModelTester` accepts `src_vocab_size` and `tgt_vocab_size` but not `vocab_size`.     if config_class.__name...

[View in documentation](create_dummy_models.py_docs.md)

### `that`

Occurrences: 10

Context: ...tectures here - unless we have verified carefully that it's (almost) impossible to create them. # One su...

[View in documentation](create_dummy_models.py_docs.md)

### `tiny_config`

Occurrences: 40

Context: ... def convert_feature_extractor(feature_extractor, tiny_config):     to_convert = False     kwargs = {}     if h...

[View in documentation](create_dummy_models.py_docs.md)

### `tiny_model_creation_report`

Occurrences: 1

Context: ...dent=4)      with open(os.path.join(report_path, "tiny_model_creation_report.json"), "w") as fp:         json.dump(results, fp...

[View in documentation](create_dummy_models.py_docs.md)

### `tiny_model_summary`

Occurrences: 16

Context: ...ses": [...],         }       ..     }     """     tiny_model_summary = {}     for config_name in results:         proc...

[View in documentation](create_dummy_models.py_docs.md)

### `to_convert`

Occurrences: 5

Context: ...re_extractor(feature_extractor, tiny_config):     to_convert = False     kwargs = {}     if hasattr(tiny_confi...

[View in documentation](create_dummy_models.py_docs.md)

### `to_create`

Occurrences: 4

Context: ...rom_config_class(c) for c in config_classes}      to_create = {}     for c in config_classes:         process...

[View in documentation](create_dummy_models.py_docs.md)

### `to_upload`

Occurrences: 6

Context: ...ld not be `None`. No model is uploaded")          to_upload = []         for model_type in os.listdir(output_...

[View in documentation](create_dummy_models.py_docs.md)

### `token_id`

Occurrences: 9

Context: ...en corresponding to `token_id_name`.     """      token_id = original_token_id      if not token_id_name.end...

[View in documentation](create_dummy_models.py_docs.md)

### `token_id_name`

Occurrences: 7

Context: ...  return result   def get_token_id_from_tokenizer(token_id_name, tokenizer, original_token_id):     """Use `token...

[View in documentation](create_dummy_models.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...essorMixin, transformers_module from transformers.tokenization_utils_base import PreTrainedTokenizerBase   # make sure toke...

[View in documentation](create_dummy_models.py_docs.md)

### `tokenizer_class`

Occurrences: 8

Context: ...ocessor` in     # `PROCESSOR_MAPPING_NAMES`, its `tokenizer_class` is `AutoTokenizer`, and the checkpoint     # `ht...

[View in documentation](create_dummy_models.py_docs.md)

### `tokenizer_classes`

Occurrences: 8

Context: ...    model architecture name:         {           "tokenizer_classes": [...],           "processor_classes": [...],   ...

[View in documentation](create_dummy_models.py_docs.md)

### `tokenizer_fast`

Occurrences: 2

Context: ...ition)      return config   def convert_tokenizer(tokenizer_fast: PreTrainedTokenizerFast):     new_tokenizer = to...

[View in documentation](create_dummy_models.py_docs.md)

### `traceback`

Occurrences: 14

Context: ...ng import os import shutil import tempfile import traceback from pathlib import Path  from check_config_docst...

[View in documentation](create_dummy_models.py_docs.md)

### `train_new_from_iterator`

Occurrences: 1

Context: ...okenizerFast):     new_tokenizer = tokenizer_fast.train_new_from_iterator(         data["training_ds"]["text"], TARGET_VOCA...

[View in documentation](create_dummy_models.py_docs.md)

### `training_ds`

Occurrences: 4

Context: ...ALID_ARCH = [] TARGET_VOCAB_SIZE = 1024  data = {"training_ds": None, "testing_ds": None}  COMPOSITE_MODELS = {...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...i, upload_folder  # TODO: remove Repository  from transformers import (     CONFIG_MAPPING,     FEATURE_EXTRACTO...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.feature_extraction_utils`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast,     logging, ) from transformers.feature_extraction_utils import FeatureExtractionMixin from transformers.f...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...traction_utils import FeatureExtractionMixin from transformers.file_utils import is_torch_available from transformers.image...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...formers.file_utils import is_torch_available from transformers.image_processing_utils import BaseImageProcessor from transformers.model...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...e_processing_utils import BaseImageProcessor from transformers.models.auto.configuration_auto import AutoConfig, model_type_to_module_name from...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.models.fsmt`

Occurrences: 1

Context: ...import AutoConfig, model_type_to_module_name from transformers.models.fsmt import configuration_fsmt from transformers.proce...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.processing_utils`

Occurrences: 1

Context: ...ormers.models.fsmt import configuration_fsmt from transformers.processing_utils import ProcessorMixin, transformers_module from t...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...s import ProcessorMixin, transformers_module from transformers.tokenization_utils_base import PreTrainedTokenizerBase   # make sure toke...

[View in documentation](create_dummy_models.py_docs.md)

### `transformers_module`

Occurrences: 6

Context: ...nsformers.processing_utils import ProcessorMixin, transformers_module from transformers.tokenization_utils_base import ...

[View in documentation](create_dummy_models.py_docs.md)

### `update_tiny_model_summary_file`

Occurrences: 2

Context: ...result[0]}\n"      return text, failed_text   def update_tiny_model_summary_file(report_path):     with open(os.path.join(report_p...

[View in documentation](create_dummy_models.py_docs.md)

### `updated_data`

Occurrences: 5

Context: ...on here. We will remove them below when creating `updated_data`.                 data[key][attr].extend(value[at...

[View in documentation](create_dummy_models.py_docs.md)

### `updated_tiny_model_summary`

Occurrences: 1

Context: ...e value      with open(os.path.join(report_path, "updated_tiny_model_summary.json"), "w") as fp:         json.dump(updated_dat...

[View in documentation](create_dummy_models.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...gface_hub import Repository, create_repo, hf_api, upload_folder  # TODO: remove Repository  from transformers imp...

[View in documentation](create_dummy_models.py_docs.md)

### `upload_model`

Occurrences: 2

Context: ...me__ for p in result["processor"].values()}   def upload_model(model_dir, organization, token):     """Upload th...

[View in documentation](create_dummy_models.py_docs.md)

### `upload_results`

Occurrences: 3

Context: ...))         to_upload = sorted(to_upload)          upload_results = {}         if len(to_upload) > 0:             f...

[View in documentation](create_dummy_models.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...tokenizer = AutoTokenizer.from_pretrained(tmpdir, use_fast=False)                 except Exception:         ...

[View in documentation](create_dummy_models.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...t = True     elif (         hasattr(tiny_config, "vision_config")         and tiny_config.vision_config is not No...

[View in documentation](create_dummy_models.py_docs.md)

### `vision_model_tester`

Occurrences: 1

Context: ... # CLIP-like models have `text_model_tester` and `vision_model_tester`, and we need to pass `vocab_size` to     # `text...

[View in documentation](create_dummy_models.py_docs.md)

### `vocab_size`

Occurrences: 30

Context: ...` and `vision_model_tester`, and we need to pass `vocab_size` to     # `text_model_tester` via `text_kwargs`. ...

[View in documentation](create_dummy_models.py_docs.md)

### `warning_messagae`

Occurrences: 2

Context: ...ot None and slow_tokenizer is None     ):         warning_messagae = (             "There are some issues when conve...

[View in documentation](create_dummy_models.py_docs.md)

### `warning_message`

Occurrences: 4

Context: ...ize != slow_tokenizer.vocab_size:                 warning_message = (                     "The fast/slow tokenizers...

[View in documentation](create_dummy_models.py_docs.md)

### `which`

Occurrences: 12

Context: ... # This list contains the model architectures for which a tiny version could not be created. # Avoid to a...

[View in documentation](create_dummy_models.py_docs.md)

