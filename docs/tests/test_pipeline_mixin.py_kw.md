# Keywords: test_pipeline_mixin.py

**File**: `tests/test_pipeline_mixin.py`
**Keywords extracted**: 296

---

## Keyword Index

### `AudioClassificationInput`

Occurrences: 2

Context: ...mport get_args  from huggingface_hub import (     AudioClassificationInput,     AutomaticSpeechRecognitionInput,     DepthEs...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `AudioClassificationPipeline`

Occurrences: 2

Context: ...NG_NAMES from transformers.pipelines import (     AudioClassificationPipeline,     AutomaticSpeechRecognitionPipeline,     Dept...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `AudioClassificationPipelineTests`

Occurrences: 2

Context: ...elines.test_pipelines_audio_classification import AudioClassificationPipelineTests from .pipelines.test_pipelines_automatic_speech_r...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `AutomaticSpeechRecognitionInput`

Occurrences: 2

Context: ...ce_hub import (     AudioClassificationInput,     AutomaticSpeechRecognitionInput,     DepthEstimationInput,     ImageClassificatio...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `AutomaticSpeechRecognitionPipeline`

Occurrences: 2

Context: ...nes import (     AudioClassificationPipeline,     AutomaticSpeechRecognitionPipeline,     DepthEstimationPipeline,     ImageClassifica...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `AutomaticSpeechRecognitionPipelineTests`

Occurrences: 2

Context: ...est_pipelines_automatic_speech_recognition import AutomaticSpeechRecognitionPipelineTests from .pipelines.test_pipelines_depth_estimation i...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...                A list of names of subclasses of `BaseImageProcessor`.             feature_extractor_names (`list[str]...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `CanineConfig`

Occurrences: 1

Context: ...mbedding layers     CONFIG_WITHOUT_VOCAB_SIZE = ["CanineConfig"]     if tokenizer is not None:         # Removin...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `DepthEstimationInput`

Occurrences: 2

Context: ...onInput,     AutomaticSpeechRecognitionInput,     DepthEstimationInput,     ImageClassificationInput,     ImageSegmentat...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `DepthEstimationPipeline`

Occurrences: 2

Context: ...line,     AutomaticSpeechRecognitionPipeline,     DepthEstimationPipeline,     ImageClassificationPipeline,     ImageSegmen...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `DepthEstimationPipelineTests`

Occurrences: 2

Context: ....pipelines.test_pipelines_depth_estimation import DepthEstimationPipelineTests from .pipelines.test_pipelines_document_question_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `DocumentQuestionAnsweringPipelineTests`

Occurrences: 4

Context: ...test_pipelines_document_question_answering import DocumentQuestionAnsweringPipelineTests from .pipelines.test_pipelines_feature_extraction...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `FastTokenizer`

Occurrences: 1

Context: ... Concerns: Wav2Vec2ForCTC without tokenizer test (FastTokenizer don't exist)             logger.warning(         ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 2

Context: ...                A list of names of subclasses of `FeatureExtractionMixin`.             processor_names (`list[str]`):     ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `FeatureExtractionPipelineTests`

Occurrences: 2

Context: ...ipelines.test_pipelines_feature_extraction import FeatureExtractionPipelineTests from .pipelines.test_pipelines_fill_mask import F...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `FeatureExtractor`

Occurrences: 1

Context: ...ssor_names.append(cls_name)                 elif "FeatureExtractor" in cls_name:                     feature_extract...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `FillMaskPipelineTests`

Occurrences: 2

Context: ...s from .pipelines.test_pipelines_fill_mask import FillMaskPipelineTests from .pipelines.test_pipelines_image_classificati...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageClassificationInput`

Occurrences: 2

Context: ...chRecognitionInput,     DepthEstimationInput,     ImageClassificationInput,     ImageSegmentationInput,     ImageToTextInput...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageClassificationPipeline`

Occurrences: 2

Context: ...gnitionPipeline,     DepthEstimationPipeline,     ImageClassificationPipeline,     ImageSegmentationPipeline,     ImageToTextPi...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageClassificationPipelineTests`

Occurrences: 2

Context: ...elines.test_pipelines_image_classification import ImageClassificationPipelineTests from .pipelines.test_pipelines_image_feature_extr...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageFeatureExtractionPipelineTests`

Occurrences: 2

Context: ...es.test_pipelines_image_feature_extraction import ImageFeatureExtractionPipelineTests from .pipelines.test_pipelines_image_segmentation...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...ls_name in processor_classes:                 if "ImageProcessor" in cls_name:                     image_processor...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageSegmentationInput`

Occurrences: 2

Context: ...stimationInput,     ImageClassificationInput,     ImageSegmentationInput,     ImageToTextInput,     ObjectDetectionInput, ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageSegmentationPipeline`

Occurrences: 2

Context: ...ionPipeline,     ImageClassificationPipeline,     ImageSegmentationPipeline,     ImageToTextPipeline,     ObjectDetectionPipe...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageSegmentationPipelineTests`

Occurrences: 2

Context: ...ipelines.test_pipelines_image_segmentation import ImageSegmentationPipelineTests from .pipelines.test_pipelines_image_text_to_text...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageTextToTextPipelineTests`

Occurrences: 2

Context: ...ipelines.test_pipelines_image_text_to_text import ImageTextToTextPipelineTests from .pipelines.test_pipelines_image_to_image imp...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageToImagePipelineTests`

Occurrences: 2

Context: ...m .pipelines.test_pipelines_image_to_image import ImageToImagePipelineTests from .pipelines.test_pipelines_image_to_text impo...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageToTextInput`

Occurrences: 2

Context: ...ssificationInput,     ImageSegmentationInput,     ImageToTextInput,     ObjectDetectionInput,     QuestionAnsweringI...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageToTextPipeline`

Occurrences: 2

Context: ...ationPipeline,     ImageSegmentationPipeline,     ImageToTextPipeline,     ObjectDetectionPipeline,     QuestionAnsweri...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ImageToTextPipelineTests`

Occurrences: 2

Context: ...om .pipelines.test_pipelines_image_to_text import ImageToTextPipelineTests from .pipelines.test_pipelines_mask_generation im...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...e models with problematic tokenizers     # Avoid `IndexError` in embedding layers     CONFIG_WITHOUT_VOCAB_SIZ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `MaskGenerationPipelineTests`

Occurrences: 2

Context: ... .pipelines.test_pipelines_mask_generation import MaskGenerationPipelineTests from .pipelines.test_pipelines_object_detection i...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `MusicGen`

Occurrences: 1

Context: ...xt_config` can lead to conflicting values e.g. in MusicGen         config_vocab_size = getattr(model.config....

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ObjectDetectionInput`

Occurrences: 2

Context: ...ImageSegmentationInput,     ImageToTextInput,     ObjectDetectionInput,     QuestionAnsweringInput,     VideoClassificat...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ObjectDetectionPipeline`

Occurrences: 2

Context: ...egmentationPipeline,     ImageToTextPipeline,     ObjectDetectionPipeline,     QuestionAnsweringPipeline,     VideoClassifi...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ObjectDetectionPipelineTests`

Occurrences: 2

Context: ....pipelines.test_pipelines_object_detection import ObjectDetectionPipelineTests from .pipelines.test_pipelines_question_answering...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `PROCESSOR_MAPPING_NAMES`

Occurrences: 2

Context: ...m transformers.models.auto.processing_auto import PROCESSOR_MAPPING_NAMES from transformers.pipelines import (     AudioCla...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `Path`

Occurrences: 3

Context: ...s import fields, is_dataclass from pathlib import Path from textwrap import dedent from typing import ge...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 1

Context: ...S)  logger = logging.get_logger(__name__)   class PipelineTesterMixin:     model_tester = None     pipeline_model_mappi...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... of a subclasses of `PreTrainedTokenizerFast` or `PreTrainedTokenizer`.             image_processor_names (`list[str]`)...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...              A list of names of a subclasses of `PreTrainedTokenizerFast` or `PreTrainedTokenizer`.             image_proc...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `PretrainedModel`

Occurrences: 4

Context: ...itecture (`type`):                 A subclass of `PretrainedModel` or `PretrainedModel`.             tokenizer_name...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...                A list of names of subclasses of `ProcessorMixin`.             commit (`str`):                 The...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `QAPipelineTests`

Occurrences: 4

Context: ...ipelines.test_pipelines_question_answering import QAPipelineTests from .pipelines.test_pipelines_summarization impo...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `QuestionAnsweringInput`

Occurrences: 2

Context: ...  ImageToTextInput,     ObjectDetectionInput,     QuestionAnsweringInput,     VideoClassificationInput,     ZeroShotImageC...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `QuestionAnsweringPipeline`

Occurrences: 2

Context: ...eToTextPipeline,     ObjectDetectionPipeline,     QuestionAnsweringPipeline,     VideoClassificationPipeline,     ZeroShotIma...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `SummarizationPipelineTests`

Occurrences: 2

Context: ...om .pipelines.test_pipelines_summarization import SummarizationPipelineTests from .pipelines.test_pipelines_table_question_ans...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `TQAPipelineTests`

Occurrences: 2

Context: ...es.test_pipelines_table_question_answering import TQAPipelineTests from .pipelines.test_pipelines_text2text_generati...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `Text2TextGenerationPipelineTests`

Occurrences: 2

Context: ...elines.test_pipelines_text2text_generation import Text2TextGenerationPipelineTests from .pipelines.test_pipelines_text_classificatio...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `TextClassificationPipelineTests`

Occurrences: 2

Context: ...pelines.test_pipelines_text_classification import TextClassificationPipelineTests from .pipelines.test_pipelines_text_generation im...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `TextGenerationPipelineTests`

Occurrences: 2

Context: ... .pipelines.test_pipelines_text_generation import TextGenerationPipelineTests from .pipelines.test_pipelines_text_to_audio impo...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `TextToAudioPipelineTests`

Occurrences: 2

Context: ...om .pipelines.test_pipelines_text_to_audio import TextToAudioPipelineTests from .pipelines.test_pipelines_token_classificati...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `TokenClassificationPipelineTests`

Occurrences: 2

Context: ...elines.test_pipelines_token_classification import TokenClassificationPipelineTests from .pipelines.test_pipelines_translation import...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `TranslationPipelineTests`

Occurrences: 2

Context: ...from .pipelines.test_pipelines_translation import TranslationPipelineTests from .pipelines.test_pipelines_video_classificati...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...t in CONFIG_WITHOUT_VOCAB_SIZE:             raise ValueError(                 "Could not determine `vocab_size...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `VideoClassificationInput`

Occurrences: 2

Context: ...ctDetectionInput,     QuestionAnsweringInput,     VideoClassificationInput,     ZeroShotImageClassificationInput, )  from tr...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `VideoClassificationPipeline`

Occurrences: 2

Context: ...ctionPipeline,     QuestionAnsweringPipeline,     VideoClassificationPipeline,     ZeroShotImageClassificationPipeline, ) from ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `VideoClassificationPipelineTests`

Occurrences: 2

Context: ...elines.test_pipelines_video_classification import VideoClassificationPipelineTests from .pipelines.test_pipelines_visual_question_an...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `VisualQuestionAnsweringPipelineTests`

Occurrences: 2

Context: ...s.test_pipelines_visual_question_answering import VisualQuestionAnsweringPipelineTests from .pipelines.test_pipelines_zero_shot import Z...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `XxxProcessor`

Occurrences: 1

Context: ...       # processors are mapped to instance, e.g. "XxxProcessor"             processor_names = PROCESSOR_MAPPING_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ZeroShotAudioClassificationPipelineTests`

Occurrences: 2

Context: ...t_pipelines_zero_shot_audio_classification import ZeroShotAudioClassificationPipelineTests from .pipelines.test_pipelines_zero_shot_image_cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ZeroShotClassificationPipelineTests`

Occurrences: 2

Context: ...s from .pipelines.test_pipelines_zero_shot import ZeroShotClassificationPipelineTests from .pipelines.test_pipelines_zero_shot_audio_cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ZeroShotImageClassificationInput`

Occurrences: 2

Context: ...AnsweringInput,     VideoClassificationInput,     ZeroShotImageClassificationInput, )  from transformers.models.auto.processing_auto...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ZeroShotImageClassificationPipeline`

Occurrences: 2

Context: ...ingPipeline,     VideoClassificationPipeline,     ZeroShotImageClassificationPipeline, ) from transformers.testing_utils import (     i...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ZeroShotImageClassificationPipelineTests`

Occurrences: 2

Context: ...t_pipelines_zero_shot_image_classification import ZeroShotImageClassificationPipelineTests from .pipelines.test_pipelines_zero_shot_object_d...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `ZeroShotObjectDetectionPipelineTests`

Occurrences: 2

Context: ....test_pipelines_zero_shot_object_detection import ZeroShotObjectDetectionPipelineTests   pipeline_test_mapping = {     "audio-classifica...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `arg_names`

Occurrences: 7

Context: ...  # match the Hub specification for that task     arg_names = []     for field in fields(hub_spec):         #...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `args_block`

Occurrences: 4

Context: ...ck to parse!")     elif args_end is None:         args_block = lines_by_indent[args_lineno + 1 :]     else:   ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `args_end`

Occurrences: 4

Context: ...    args_lineno = None     args_indent = None     args_end = None     for lineno, (indent, line) in enumerat...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `args_indent`

Occurrences: 3

Context: ... if line.strip()     ]     args_lineno = None     args_indent = None     args_end = None     for lineno, (inden...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `args_lineno`

Occurrences: 6

Context: ...n docstring.split("\n") if line.strip()     ]     args_lineno = None     args_indent = None     args_end = None...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `at_least_one_model_is_tested`

Occurrences: 3

Context: ...one model were tested or all were skipped         at_least_one_model_is_tested = False          for model_architecture in model_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...t = []             for item in pipeline(data(10), batch_size=4):                 out.append(item)             ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `cls_name`

Occurrences: 5

Context: ...l_arch_name]["processor_classes"]             for cls_name in processor_classes:                 if "ImagePr...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `compare_pipeline_args_to_hub_spec`

Occurrences: 2

Context: ...sk_to_pipeline_and_spec_mapping[task]             compare_pipeline_args_to_hub_spec(pipeline, hub_spec)          if not at_least_one_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...ame__             model_type = model_architecture.config_class.model_type              if model_arch_name not in...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `config_vocab_size`

Occurrences: 4

Context: ...ad to conflicting values e.g. in MusicGen         config_vocab_size = getattr(model.config.get_text_config(decoder=Tr...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `create_dummy_models`

Occurrences: 1

Context: ...tput_path` argument of a previous run of # `utils/create_dummy_models.py`. TRANSFORMERS_TINY_MODEL_PATH = os.environ.ge...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `data`

Occurrences: 2

Context: ...ch is important for the unbatcher             def data(n):                 for _ in range(n):           ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...t os import random import re import unittest from dataclasses import fields, is_dataclass from pathlib import P...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `dedent`

Occurrences: 2

Context: ...ass from pathlib import Path from textwrap import dedent from typing import get_args  from huggingface_hub...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import direct_transformers_import, logging  from .pipelines.test_pipelines_audio_cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `do_skip_test_case`

Occurrences: 2

Context: ...r_name = test_case["processor_name"]              do_skip_test_case = self.is_pipeline_test_to_skip(                 ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `docstring_arg`

Occurrences: 4

Context: ...n")     ]     docstring_generate_args = [         docstring_arg         for docstring_arg in docstring_args      ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `docstring_args`

Occurrences: 9

Context: ...spect.getdoc(pipeline_class.__call__).strip()     docstring_args = set(parse_args_from_docstring_by_indentation(do...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `docstring_generate_args`

Occurrences: 4

Context: ...e") or hub_arg.startswith("generation")     ]     docstring_generate_args = [         docstring_arg         for docstring_a...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 1

Context: ... == "BlenderbotForCausalLM":         model.config.encoder_no_repeat_ngram_size = 0      # TODO: Change the tiny model creation s...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...ey, name in zip(             ["image_processor", "feature_extractor", "processor"],             [image_processor_name...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `feature_extractor_name`

Occurrences: 15

Context: ...sor_name": image_processor_name,                 "feature_extractor_name": feature_extractor_name,                 "proces...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `feature_extractor_names`

Occurrences: 9

Context: ...           image_processor_names = []             feature_extractor_names = []              processor_classes = tiny_model_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `fields`

Occurrences: 8

Context: ...import re import unittest from dataclasses import fields, is_dataclass from pathlib import Path from textw...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `first_level`

Occurrences: 1

Context: ...    )   def get_arg_names_from_hub_spec(hub_spec, first_level=True):     # This util is used in pipeline tests,...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `from`

Occurrences: 51

Context: ...import os import random import re import unittest from dataclasses import fields, is_dataclass from path...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...      try:             model = model_architecture.from_pretrained(repo_id, revision=commit)         except Exceptio...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `get_arg_names_from_hub_spec`

Occurrences: 2

Context: ...e `tokenizer` is not `None`."             )   def get_arg_names_from_hub_spec(hub_spec, first_level=True):     # This util is u...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `get_args`

Occurrences: 2

Context: ...th from textwrap import dedent from typing import get_args  from huggingface_hub import (     AudioClassific...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rs_import(PATH_TO_TRANSFORMERS)  logger = logging.get_logger(__name__)   class PipelineTesterMixin:     model_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `get_test_pipeline`

Occurrences: 3

Context: ...ponding class `XXXPipelineTests` in order to use `get_test_pipeline` and         # `run_pipeline_test`.         pipel...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...s not None:         # Removing `decoder=True` in `get_text_config` can lead to conflicting values e.g. in MusicGen ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `hub_arg`

Occurrences: 4

Context: ...s arg to differ     hub_generate_args = [         hub_arg for hub_arg in hub_args if hub_arg.startswith("ge...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `hub_args`

Occurrences: 8

Context: ...rgs_from_docstring_by_indentation(docstring))     hub_args = set(get_arg_names_from_hub_spec(hub_spec))     ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `hub_generate_args`

Occurrences: 4

Context: ...sing: We allow the name of this arg to differ     hub_generate_args = [         hub_arg for hub_arg in hub_args if hu...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `hub_spec`

Occurrences: 7

Context: ..._pipeline_and_spec_mapping:             pipeline, hub_spec = task_to_pipeline_and_spec_mapping[task]        ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...p import dedent from typing import get_args  from huggingface_hub import (     AudioClassificationInput,     Automa...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `huggingface_hub_only`

Occurrences: 3

Context: ...matching_args = hub_args & docstring_args         huggingface_hub_only = hub_args - docstring_args         transformers_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ... = {}         for key, name in zip(             ["image_processor", "feature_extractor", "processor"],             ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `image_processor_name`

Occurrences: 15

Context: ...tokenizer_name": tokenizer_name,                 "image_processor_name": image_processor_name,                 "feature_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `image_processor_names`

Occurrences: 9

Context: ...extractors from tiny-models json file             image_processor_names = []             feature_extractor_names = []    ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...imitations under the License.  import copy import inspect import json import os import random import re imp...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `is_dataclass`

Occurrences: 3

Context: ...e import unittest from dataclasses import fields, is_dataclass from pathlib import Path from textwrap import ded...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `is_pipeline_test`

Occurrences: 57

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     require_av,     require_pytesseract,     req...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 2

Context: ...ssor_name"]              do_skip_test_case = self.is_pipeline_test_to_skip(                 pipeline_test_class_name,       ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `is_pipeline_test_to_skip_more`

Occurrences: 2

Context: ...st_mapping[task]["test"].__name__         if self.is_pipeline_test_to_skip_more(pipeline_test_class_name, model.config, model, to...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `json`

Occurrences: 5

Context: ...r the License.  import copy import inspect import json import os import random import re import unittest...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `lines_by_indent`

Occurrences: 4

Context: ...be correct!     docstring = dedent(docstring)     lines_by_indent = [         (len(line) - len(line.lstrip()), line...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `matching_args`

Occurrences: 3

Context: ...iffers from JS spec {hub_spec.__name__}"]         matching_args = hub_args & docstring_args         huggingface_h...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model`

Occurrences: 42

Context: ...):                 The torch dtype to use for the model. Can be used for FP16/other precision inference. ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model_arch_name`

Occurrences: 9

Context: ..._architecture in model_architectures:             model_arch_name = model_architecture.__name__             model_t...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model_architecture`

Occurrences: 19

Context: ...at_least_one_model_is_tested = False          for model_architecture in model_architectures:             model_arch_na...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model_architectures`

Occurrences: 5

Context: ...elf.__class__.__name__}`."             )          model_architectures = self.pipeline_model_mapping[task]         if no...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ..._info["mapping"] = {         "pt": getattr(test, "model_mapping", None),     }   # The default value `hf-internal...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...logger(__name__)   class PipelineTesterMixin:     model_tester = None     pipeline_model_mapping = None      def...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...ch_name = model_architecture.__name__             model_type = model_architecture.config_class.model_type     ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `name`

Occurrences: 17

Context: ...             task (`str`):                 A task name. This should be a key in the mapping `pipeline_te...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `names`

Occurrences: 8

Context: ...the attribute classes of the processor form their names. transformers_module = direct_transformers_import...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `outer_indent_level`

Occurrences: 2

Context: ...= lines_by_indent[args_lineno + 1 : args_end]     outer_indent_level = min(line[0] for line in args_block)     outer_l...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `outer_lines`

Occurrences: 2

Context: ...t_level = min(line[0] for line in args_block)     outer_lines = [line for line in args_block if line[0] == oute...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `output_path`

Occurrences: 1

Context: ...urpose, we can specify a local path which is the `output_path` argument of a previous run of # `utils/create_du...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...r is not None             and getattr(tokenizer, "pad_token", None) is None             and not tokenizer.__c...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...line.tokenizer is not None and pipeline.tokenizer.pad_token_id is None:                 return  # No batching fo...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `param_type`

Occurrences: 3

Context: ...which is usually caused by Optional[]         for param_type in get_args(field.type):             if is_datacl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `parse_args_from_docstring_by_indentation`

Occurrences: 2

Context: ...mes.append(field.name)     return arg_names   def parse_args_from_docstring_by_indentation(docstring):     # This util is used in pipeline t...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...from dataclasses import fields, is_dataclass from pathlib import Path from textwrap import dedent from typi...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pipeline_class`

Occurrences: 3

Context: ...arg_names   def compare_pipeline_args_to_hub_spec(pipeline_class, hub_spec):     """     Compares the docstring of...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 4

Context: ... PipelineTesterMixin:     model_tester = None     pipeline_model_mapping = None      def run_task_tests(self, task, dtype=...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 4

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pipeline_test_class_name`

Occurrences: 4

Context: ...eline` and         # `run_pipeline_test`.         pipeline_test_class_name = pipeline_test_mapping[task]["test"].__name__   ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `pipeline_test_mapping`

Occurrences: 8

Context: ...ion import ZeroShotObjectDetectionPipelineTests   pipeline_test_mapping = {     "audio-classification": {"test": AudioCla...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...sificationInput, )  from transformers.models.auto.processing_auto import PROCESSOR_MAPPING_NAMES from transformers....

[View in documentation](test_pipeline_mixin.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...ependencies are not installed                     processor_class = getattr(transformers_module, name)             ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `processor_classes`

Occurrences: 3

Context: ...        feature_extractor_names = []              processor_classes = tiny_model_summary[model_arch_name]["processor_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `processor_name`

Occurrences: 12

Context: ...r_name": feature_extractor_name,                 "processor_name": processor_name,             }             for t...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `processor_names`

Occurrences: 11

Context: ...pped to instance, e.g. "XxxProcessor"             processor_names = PROCESSOR_MAPPING_NAMES.get(model_type, None)  ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `random`

Occurrences: 3

Context: ... copy import inspect import json import os import random import re import unittest from dataclasses import...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `repo_id`

Occurrences: 11

Context: ...16/other precision inference.         """         repo_id = f"{TRANSFORMERS_TINY_MODEL_PATH}/{repo_name}"  ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `repo_name`

Occurrences: 10

Context: ...odel_summary[model_arch_name]["sha"]              repo_name = f"tiny-random-{model_arch_name}"             if...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `require_av`

Occurrences: 3

Context: ....testing_utils import (     is_pipeline_test,     require_av,     require_pytesseract,     require_timm,     r...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `require_pytesseract`

Occurrences: 3

Context: ...mport (     is_pipeline_test,     require_av,     require_pytesseract,     require_timm,     require_torch,     require...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `require_timm`

Occurrences: 9

Context: ...est,     require_av,     require_pytesseract,     require_timm,     require_torch,     require_vision, ) from tr...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `require_torch`

Occurrences: 43

Context: ...v,     require_pytesseract,     require_timm,     require_torch,     require_vision, ) from transformers.utils im...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `require_vision`

Occurrences: 27

Context: ...sseract,     require_timm,     require_torch,     require_vision, ) from transformers.utils import direct_transfor...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `run_batch_test`

Occurrences: 2

Context: ...un_pipeline_test(pipeline, examples)          def run_batch_test(pipeline, examples):             # Need to copy b...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `run_model_pipeline_tests`

Occurrences: 2

Context: ...    repo_name = model_arch_name              self.run_model_pipeline_tests(                 task,                 repo_name,...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `run_pipeline_test`

Occurrences: 7

Context: ...n order to use `get_test_pipeline` and         # `run_pipeline_test`.         pipeline_test_class_name = pipeline_tes...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `run_task_tests`

Occurrences: 57

Context: ...= None     pipeline_model_mapping = None      def run_task_tests(self, task, dtype="float32"):         """Run pipe...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `task_info`

Occurrences: 3

Context: ...peline, ZeroShotImageClassificationInput), }  for task_info in pipeline_test_mapping.values():     test = tas...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `task_test`

Occurrences: 3

Context: ...eline` and         # `run_pipeline_test`.         task_test = pipeline_test_mapping[task]["test"]()          ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `task_to_pipeline_and_spec_mapping`

Occurrences: 3

Context: ..."test": ZeroShotObjectDetectionPipelineTests}, }  task_to_pipeline_and_spec_mapping = {     # Adding a task to this list will cause i...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_case`

Occurrences: 5

Context: ...or_name in processor_names         ]          for test_case in test_cases:             tokenizer_name = test_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_cases`

Occurrences: 2

Context: ...cessor_names = processor_names or [None]          test_cases = [             {                 "tokenizer_name...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_`

Occurrences: 8

Context: ...est(                 f"{self.__class__.__name__}::test_pipeline_{task.replace('-', '_')}_{dtype} is skipped: `{tas...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_audio_classification`

Occurrences: 1

Context: ...ipeline, examples)      @is_pipeline_test     def test_pipeline_audio_classification(self):         self.run_task_tests(task="audio-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_audio_classification_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_audio_classification_fp16(self):         self.run_task_tests(task="audio-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_automatic_speech_recognition`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_automatic_speech_recognition(self):         self.run_task_tests(task="automati...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_automatic_speech_recognition_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_automatic_speech_recognition_fp16(self):         self.run_task_tests(task="automati...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_depth_estimation`

Occurrences: 1

Context: ...sion     @require_timm     @require_torch     def test_pipeline_depth_estimation(self):         self.run_task_tests(task="depth-es...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_depth_estimation_fp16`

Occurrences: 1

Context: ...sion     @require_timm     @require_torch     def test_pipeline_depth_estimation_fp16(self):         self.run_task_tests(task="depth-es...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_document_question_answering`

Occurrences: 1

Context: ...ct     @require_torch     @require_vision     def test_pipeline_document_question_answering(self):         self.run_task_tests(task="document...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_document_question_answering_fp16`

Occurrences: 1

Context: ...ct     @require_torch     @require_vision     def test_pipeline_document_question_answering_fp16(self):         self.run_task_tests(task="document...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_feature_extraction`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_feature_extraction(self):         self.run_task_tests(task="feature-...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_feature_extraction_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_feature_extraction_fp16(self):         self.run_task_tests(task="feature-...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_fill_mask`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_fill_mask(self):         self.run_task_tests(task="fill-mas...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_fill_mask_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_fill_mask_fp16(self):         self.run_task_tests(task="fill-mas...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_classification`

Occurrences: 1

Context: ...st     @require_torch     @require_vision     def test_pipeline_image_classification(self):         self.run_task_tests(task="image-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_classification_fp16`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_image_classification_fp16(self):         self.run_task_tests(task="image-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_feature_extraction`

Occurrences: 1

Context: ...mm     @require_vision     @require_torch     def test_pipeline_image_feature_extraction(self):         self.run_task_tests(task="image-fe...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_feature_extraction_fp16`

Occurrences: 1

Context: ...mm     @require_vision     @require_torch     def test_pipeline_image_feature_extraction_fp16(self):         self.run_task_tests(task="image-fe...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_segmentation`

Occurrences: 1

Context: ...sion     @require_timm     @require_torch     def test_pipeline_image_segmentation(self):         self.run_task_tests(task="image-se...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_segmentation_fp16`

Occurrences: 1

Context: ...sion     @require_timm     @require_torch     def test_pipeline_image_segmentation_fp16(self):         self.run_task_tests(task="image-se...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_text_to_text`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_image_text_to_text(self):         self.run_task_tests(task="image-te...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_text_to_text_fp16`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_image_text_to_text_fp16(self):         self.run_task_tests(task="image-te...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_to_text`

Occurrences: 1

Context: ...    @is_pipeline_test     @require_vision     def test_pipeline_image_to_text(self):         self.run_task_tests(task="image-to...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_image_to_text_fp16`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_image_to_text_fp16(self):         self.run_task_tests(task="image-to...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_mask_generation`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_mask_generation(self):         self.run_task_tests(task="mask-gen...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_mask_generation_fp16`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_mask_generation_fp16(self):         self.run_task_tests(task="mask-gen...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_object_detection`

Occurrences: 1

Context: ...sion     @require_timm     @require_torch     def test_pipeline_object_detection(self):         self.run_task_tests(task="object-d...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_object_detection_fp16`

Occurrences: 1

Context: ...sion     @require_timm     @require_torch     def test_pipeline_object_detection_fp16(self):         self.run_task_tests(task="object-d...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_question_answering`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_question_answering(self):         self.run_task_tests(task="question...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_question_answering_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_question_answering_fp16(self):         self.run_task_tests(task="question...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_summarization`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_summarization(self):         self.run_task_tests(task="summariz...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_summarization_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_summarization_fp16(self):         self.run_task_tests(task="summariz...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_table_question_answering`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_table_question_answering(self):         self.run_task_tests(task="table-qu...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_table_question_answering_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_table_question_answering_fp16(self):         self.run_task_tests(task="table-qu...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text2text_generation`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_text2text_generation(self):         self.run_task_tests(task="text2tex...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text2text_generation_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_text2text_generation_fp16(self):         self.run_task_tests(task="text2tex...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text_classification`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_text_classification(self):         self.run_task_tests(task="text-cla...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text_classification_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_text_classification_fp16(self):         self.run_task_tests(task="text-cla...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text_generation`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_text_generation(self):         self.run_task_tests(task="text-gen...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text_generation_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_text_generation_fp16(self):         self.run_task_tests(task="text-gen...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text_to_audio`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_text_to_audio(self):         self.run_task_tests(task="text-to-...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_text_to_audio_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_text_to_audio_fp16(self):         self.run_task_tests(task="text-to-...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_token_classification`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_token_classification(self):         self.run_task_tests(task="token-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_token_classification_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_token_classification_fp16(self):         self.run_task_tests(task="token-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_translation`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_translation(self):         self.run_task_tests(task="translat...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_translation_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_translation_fp16(self):         self.run_task_tests(task="translat...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_video_classification`

Occurrences: 1

Context: ...torch     @require_vision     @require_av     def test_pipeline_video_classification(self):         self.run_task_tests(task="video-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_video_classification_fp16`

Occurrences: 1

Context: ...vision     @require_torch     @require_av     def test_pipeline_video_classification_fp16(self):         self.run_task_tests(task="video-cl...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_visual_question_answering`

Occurrences: 1

Context: ...st     @require_torch     @require_vision     def test_pipeline_visual_question_answering(self):         self.run_task_tests(task="visual-q...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_visual_question_answering_fp16`

Occurrences: 1

Context: ...st     @require_torch     @require_vision     def test_pipeline_visual_question_answering_fp16(self):         self.run_task_tests(task="visual-q...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot`

Occurrences: 1

Context: ..., dtype="float16")      @is_pipeline_test     def test_pipeline_zero_shot(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_audio_classification`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_zero_shot_audio_classification(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_audio_classification_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_zero_shot_audio_classification_fp16(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_fp16`

Occurrences: 1

Context: ...     @is_pipeline_test     @require_torch     def test_pipeline_zero_shot_fp16(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_image_classification`

Occurrences: 1

Context: ...    @is_pipeline_test     @require_vision     def test_pipeline_zero_shot_image_classification(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_image_classification_fp16`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_zero_shot_image_classification_fp16(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_object_detection`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_zero_shot_object_detection(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipeline_zero_shot_object_detection_fp16`

Occurrences: 1

Context: ...st     @require_vision     @require_torch     def test_pipeline_zero_shot_object_detection_fp16(self):         self.run_task_tests(task="zero-sho...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_audio_classification`

Occurrences: 1

Context: ...ect_transformers_import, logging  from .pipelines.test_pipelines_audio_classification import AudioClassificationPipelineTests from .pip...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_automatic_speech_recognition`

Occurrences: 1

Context: ... AudioClassificationPipelineTests from .pipelines.test_pipelines_automatic_speech_recognition import AutomaticSpeechRecognitionPipelineTests fr...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_depth_estimation`

Occurrences: 1

Context: ...ticSpeechRecognitionPipelineTests from .pipelines.test_pipelines_depth_estimation import DepthEstimationPipelineTests from .pipelin...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_document_question_answering`

Occurrences: 1

Context: ...port DepthEstimationPipelineTests from .pipelines.test_pipelines_document_question_answering import DocumentQuestionAnsweringPipelineTests fro...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_feature_extraction`

Occurrences: 1

Context: ...entQuestionAnsweringPipelineTests from .pipelines.test_pipelines_feature_extraction import FeatureExtractionPipelineTests from .pipel...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_fill_mask`

Occurrences: 1

Context: ...rt FeatureExtractionPipelineTests from .pipelines.test_pipelines_fill_mask import FillMaskPipelineTests from .pipelines.test...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_image_classification`

Occurrences: 1

Context: ...mask import FillMaskPipelineTests from .pipelines.test_pipelines_image_classification import ImageClassificationPipelineTests from .pip...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_image_feature_extraction`

Occurrences: 1

Context: ... ImageClassificationPipelineTests from .pipelines.test_pipelines_image_feature_extraction import ImageFeatureExtractionPipelineTests from ....

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_image_segmentation`

Occurrences: 1

Context: ...ageFeatureExtractionPipelineTests from .pipelines.test_pipelines_image_segmentation import ImageSegmentationPipelineTests from .pipel...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_image_text_to_text`

Occurrences: 1

Context: ...rt ImageSegmentationPipelineTests from .pipelines.test_pipelines_image_text_to_text import ImageTextToTextPipelineTests from .pipelin...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_image_to_image`

Occurrences: 1

Context: ...port ImageTextToTextPipelineTests from .pipelines.test_pipelines_image_to_image import ImageToImagePipelineTests from .pipelines....

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_image_to_text`

Occurrences: 1

Context: ... import ImageToImagePipelineTests from .pipelines.test_pipelines_image_to_text import ImageToTextPipelineTests from .pipelines.t...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_mask_generation`

Occurrences: 1

Context: ...t import ImageToTextPipelineTests from .pipelines.test_pipelines_mask_generation import MaskGenerationPipelineTests from .pipeline...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_object_detection`

Occurrences: 1

Context: ...mport MaskGenerationPipelineTests from .pipelines.test_pipelines_object_detection import ObjectDetectionPipelineTests from .pipelin...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_question_answering`

Occurrences: 1

Context: ...port ObjectDetectionPipelineTests from .pipelines.test_pipelines_question_answering import QAPipelineTests from .pipelines.test_pipel...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_summarization`

Occurrences: 1

Context: ..._answering import QAPipelineTests from .pipelines.test_pipelines_summarization import SummarizationPipelineTests from .pipelines...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_table_question_answering`

Occurrences: 1

Context: ...import SummarizationPipelineTests from .pipelines.test_pipelines_table_question_answering import TQAPipelineTests from .pipelines.test_pipe...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_text_classification`

Occurrences: 1

Context: ... Text2TextGenerationPipelineTests from .pipelines.test_pipelines_text_classification import TextClassificationPipelineTests from .pipe...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_text_generation`

Occurrences: 1

Context: ...t TextClassificationPipelineTests from .pipelines.test_pipelines_text_generation import TextGenerationPipelineTests from .pipeline...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_text_to_audio`

Occurrences: 1

Context: ...mport TextGenerationPipelineTests from .pipelines.test_pipelines_text_to_audio import TextToAudioPipelineTests from .pipelines.t...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_token_classification`

Occurrences: 1

Context: ...o import TextToAudioPipelineTests from .pipelines.test_pipelines_token_classification import TokenClassificationPipelineTests from .pip...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_translation`

Occurrences: 1

Context: ... TokenClassificationPipelineTests from .pipelines.test_pipelines_translation import TranslationPipelineTests from .pipelines.t...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_video_classification`

Occurrences: 1

Context: ...n import TranslationPipelineTests from .pipelines.test_pipelines_video_classification import VideoClassificationPipelineTests from .pip...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_visual_question_answering`

Occurrences: 1

Context: ... VideoClassificationPipelineTests from .pipelines.test_pipelines_visual_question_answering import VisualQuestionAnsweringPipelineTests from ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_zero_shot`

Occurrences: 1

Context: ...ualQuestionAnsweringPipelineTests from .pipelines.test_pipelines_zero_shot import ZeroShotClassificationPipelineTests from ....

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_zero_shot_audio_classification`

Occurrences: 1

Context: ...roShotClassificationPipelineTests from .pipelines.test_pipelines_zero_shot_audio_classification import ZeroShotAudioClassificationPipelineTests f...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_zero_shot_image_classification`

Occurrences: 1

Context: ...tAudioClassificationPipelineTests from .pipelines.test_pipelines_zero_shot_image_classification import ZeroShotImageClassificationPipelineTests f...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `test_pipelines_zero_shot_object_detection`

Occurrences: 1

Context: ...tImageClassificationPipelineTests from .pipelines.test_pipelines_zero_shot_object_detection import ZeroShotObjectDetectionPipelineTests   pip...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tImageClassificationPipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_av,   ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...         config_vocab_size = getattr(model.config.text_config, "vocab_size", None)         if config_vocab_size...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...ze is None:             if hasattr(model.config, "text_encoder"):                 config_vocab_size = getattr(mo...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `textwrap`

Occurrences: 1

Context: ...ields, is_dataclass from pathlib import Path from textwrap import dedent from typing import get_args  from h...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `tiny`

Occurrences: 8

Context: ...` is for running the pipeline testing against the tiny models on the Hub. # For debugging purpose, we ca...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `tiny_model_summary`

Occurrences: 9

Context: ...h.join(Path(__file__).parent.parent, "tests/utils/tiny_model_summary.json") else:     TINY_MODEL_SUMMARY_FILE_PATH = o...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...       if tokenizer_name is not None:             tokenizer_class = getattr(transformers_module, tokenizer_name)   ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `tokenizer_classes`

Occurrences: 1

Context: ...izer_names = tiny_model_summary[model_arch_name]["tokenizer_classes"]              # Sort image processors and featur...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `tokenizer_name`

Occurrences: 18

Context: ...    test_cases = [             {                 "tokenizer_name": tokenizer_name,                 "image_processo...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `tokenizer_names`

Occurrences: 8

Context: ...el_summary:                 continue              tokenizer_names = tiny_model_summary[model_arch_name]["tokenizer_...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `transformers.models.auto.processing_auto`

Occurrences: 1

Context: ...ut,     ZeroShotImageClassificationInput, )  from transformers.models.auto.processing_auto import PROCESSOR_MAPPING_NAMES from transformers....

[View in documentation](test_pipeline_mixin.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...ocessing_auto import PROCESSOR_MAPPING_NAMES from transformers.pipelines import (     AudioClassificationPipeline,     Aut...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...,     ZeroShotImageClassificationPipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_av,   ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...mm,     require_torch,     require_vision, ) from transformers.utils import direct_transformers_import, logging  from ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `transformers_module`

Occurrences: 3

Context: ...ribute classes of the processor form their names. transformers_module = direct_transformers_import(PATH_TO_TRANSFORMERS...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `transformers_only`

Occurrences: 3

Context: ...face_hub_only = hub_args - docstring_args         transformers_only = docstring_args - hub_args         if matching_a...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `typing`

Occurrences: 1

Context: ...hlib import Path from textwrap import dedent from typing import get_args  from huggingface_hub import (   ...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ort json import os import random import re import unittest from dataclasses import fields, is_dataclass from...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `validate_test_components`

Occurrences: 2

Context: ...ame}`."             )          # validate         validate_test_components(model, tokenizer)          if hasattr(model, "eva...

[View in documentation](test_pipeline_mixin.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...attr(model.config.get_text_config(decoder=True), "vocab_size", None)         # For CLIP-like models         if...

[View in documentation](test_pipeline_mixin.py_docs.md)

