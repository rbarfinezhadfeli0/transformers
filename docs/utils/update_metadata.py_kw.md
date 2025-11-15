# Keywords: update_metadata.py

**File**: `utils/update_metadata.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--token", type=str, he...

[View in documentation](update_metadata.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 1

Context: ...ACTOR_MAPPING_NAMES:             processors[t] = "AutoFeatureExtractor"         else:             # Default to AutoToken...

[View in documentation](update_metadata.py_docs.md)

### `AutoImageProcessor`

Occurrences: 1

Context: ...ESSOR_MAPPING_NAMES:             processors[t] = "AutoImageProcessor"         elif t in transformers_module.models.aut...

[View in documentation](update_metadata.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...   ("feature-extraction", "MODEL_MAPPING_NAMES", "AutoModel"),     ("image-feature-extraction", "MODEL_FOR_IM...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForAudioClassification`

Occurrences: 1

Context: ... "MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING_NAMES", "AutoModelForAudioClassification"),     ("text-generation", "MODEL_FOR_CAUSAL_LM_M...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForAudioFrameClassification`

Occurrences: 1

Context: ...DIO_FRAME_CLASSIFICATION_MAPPING_NAMES",         "AutoModelForAudioFrameClassification",     ),     ("audio-xvector", "MODEL_FOR_AUDIO_X...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForDepthEstimation`

Occurrences: 1

Context: ...on", "MODEL_FOR_DEPTH_ESTIMATION_MAPPING_NAMES", "AutoModelForDepthEstimation"),     ("video-classification", "MODEL_FOR_VIDEO_...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForDocumentQuestionAnswering`

Occurrences: 1

Context: ...UMENT_QUESTION_ANSWERING_MAPPING_NAMES",         "AutoModelForDocumentQuestionAnswering",     ),     (         "visual-question-answering...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForImageClassification`

Occurrences: 1

Context: ... "MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING_NAMES", "AutoModelForImageClassification"),     ("image-segmentation", "MODEL_FOR_IMAGE_SE...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForImageSegmentation`

Occurrences: 1

Context: ...", "MODEL_FOR_IMAGE_SEGMENTATION_MAPPING_NAMES", "AutoModelForImageSegmentation"),     ("image-text-to-text", "MODEL_FOR_IMAGE_TE...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 1

Context: ...", "MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES", "AutoModelForImageTextToText"),     ("image-to-image", "MODEL_FOR_IMAGE_TO_IMA...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForImageToImage`

Occurrences: 1

Context: ...mage", "MODEL_FOR_IMAGE_TO_IMAGE_MAPPING_NAMES", "AutoModelForImageToImage"),     ("fill-mask", "MODEL_FOR_MASKED_LM_MAPPING...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForKeypointMatching`

Occurrences: 1

Context: ...g", "MODEL_FOR_KEYPOINT_MATCHING_MAPPING_NAMES", "AutoModelForKeypointMatching"), ]   def camel_case_split(identifier: str) -> l...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForMaskGeneration`

Occurrences: 1

Context: ...ion", "MODEL_FOR_MASK_GENERATION_MAPPING_NAMES", "AutoModelForMaskGeneration"),     ("text-to-audio", "MODEL_FOR_TEXT_TO_SPECT...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForMultipleChoice`

Occurrences: 1

Context: ...ice", "MODEL_FOR_MULTIPLE_CHOICE_MAPPING_NAMES", "AutoModelForMultipleChoice"),     (         "next-sentence-prediction",     ...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForNextSentencePrediction`

Occurrences: 1

Context: ...NEXT_SENTENCE_PREDICTION_MAPPING_NAMES",         "AutoModelForNextSentencePrediction",     ),     (         "audio-frame-classificatio...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 1

Context: ...on", "MODEL_FOR_OBJECT_DETECTION_MAPPING_NAMES", "AutoModelForObjectDetection"),     (         "zero-shot-object-detection",   ...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForPreTraining`

Occurrences: 1

Context: ...raining", "MODEL_FOR_PRETRAINING_MAPPING_NAMES", "AutoModelForPreTraining"),     ("feature-extraction", "MODEL_MAPPING_NAME...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForQuestionAnswering`

Occurrences: 1

Context: ...", "MODEL_FOR_QUESTION_ANSWERING_MAPPING_NAMES", "AutoModelForQuestionAnswering"),     ("text2text-generation", "MODEL_FOR_SEQ_TO...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 1

Context: ...ODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING_NAMES", "AutoModelForSequenceClassification"),     ("automatic-speech-recognition", "MODEL_FO...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForTableQuestionAnswering`

Occurrences: 1

Context: ...TABLE_QUESTION_ANSWERING_MAPPING_NAMES",         "AutoModelForTableQuestionAnswering",     ),     ("token-classification", "MODEL_FOR_...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForTextToSpectrogram`

Occurrences: 1

Context: ..., "MODEL_FOR_TEXT_TO_SPECTROGRAM_MAPPING_NAMES", "AutoModelForTextToSpectrogram"),     ("text-to-audio", "MODEL_FOR_TEXT_TO_WAVEF...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForTextToWaveform`

Occurrences: 1

Context: ...io", "MODEL_FOR_TEXT_TO_WAVEFORM_MAPPING_NAMES", "AutoModelForTextToWaveform"),     ("keypoint-matching", "MODEL_FOR_KEYPOINT_...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 1

Context: ... "MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING_NAMES", "AutoModelForTokenClassification"),     ("multiple-choice", "MODEL_FOR_MULTIPLE_CH...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForVideoClassification`

Occurrences: 1

Context: ... "MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING_NAMES", "AutoModelForVideoClassification"),     ("mask-generation", "MODEL_FOR_MASK_GENERA...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForVisualQuestionAnswering`

Occurrences: 1

Context: ...ISUAL_QUESTION_ANSWERING_MAPPING_NAMES",         "AutoModelForVisualQuestionAnswering",     ),     ("image-to-text", "MODEL_FOR_VISION_...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForZeroShotImageClassification`

Occurrences: 1

Context: ...HOT_IMAGE_CLASSIFICATION_MAPPING_NAMES",         "AutoModelForZeroShotImageClassification",     ),     ("depth-estimation", "MODEL_FOR_DEPT...

[View in documentation](update_metadata.py_docs.md)

### `AutoModelForZeroShotObjectDetection`

Occurrences: 1

Context: ...RO_SHOT_OBJECT_DETECTION_MAPPING_NAMES",         "AutoModelForZeroShotObjectDetection",     ),     ("question-answering", "MODEL_FOR_QU...

[View in documentation](update_metadata.py_docs.md)

### `AutoProcessor`

Occurrences: 1

Context: ...ESSOR_MAPPING_NAMES:             processors[t] = "AutoProcessor"         elif t in transformers_module.models.aut...

[View in documentation](update_metadata.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...NIZER_MAPPING_NAMES:             processors[t] = "AutoTokenizer"         elif t in transformers_module.models.aut...

[View in documentation](update_metadata.py_docs.md)

### `CamelCasedClass`

Occurrences: 1

Context: ...    Example:      ```py     >>> camel_case_split("CamelCasedClass")     ["Camel", "Cased", "Class"]     ```     """...

[View in documentation](update_metadata.py_docs.md)

### `DataFrame`

Occurrences: 3

Context: ... m in matches]   def get_frameworks_table() -> pd.DataFrame:     """     Generates a dataframe containing the...

[View in documentation](update_metadata.py_docs.md)

### `Dataset`

Occurrences: 4

Context: ...empfile  import pandas as pd from datasets import Dataset from huggingface_hub import hf_hub_download, uplo...

[View in documentation](update_metadata.py_docs.md)

### `FeatureExtractor`

Occurrences: 1

Context: ...re is a Processor, then a     # Tokenizer, then a FeatureExtractor, then an ImageProcessor     processors = {}     f...

[View in documentation](update_metadata.py_docs.md)

### `ForConditionalGeneration`

Occurrences: 1

Context: ...odels = re.compile(r"(.*)(?:Model|Encoder|Decoder|ForConditionalGeneration|ForRetrieval)")   # Fill this with tuples (pipeli...

[View in documentation](update_metadata.py_docs.md)

### `ForRetrieval`

Occurrences: 1

Context: ...(?:Model|Encoder|Decoder|ForConditionalGeneration|ForRetrieval)")   # Fill this with tuples (pipeline_tag, model...

[View in documentation](update_metadata.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...s-metadata`.  Usage for an update (as used by the GitHub action `update_metadata`):  ```bash python utils/...

[View in documentation](update_metadata.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](update_metadata.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...    # Tokenizer, then a FeatureExtractor, then an ImageProcessor     processors = {}     for t in all_models:     ...

[View in documentation](update_metadata.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._pipeline_tags_json = f.read()      with tempfile.TemporaryDirectory() as tmp_dir:         frameworks_dataset.to_json(...

[View in documentation](update_metadata.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...0:         msg = ", ".join(missing)         raise ValueError(             "The following pipeline tags are not...

[View in documentation](update_metadata.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--token", type=str, help="The token to use to pu...

[View in documentation](update_metadata.py_docs.md)

### `all_models`

Occurrences: 8

Context: ... = "".join(camel_case_split(attr_name)[:-1])      all_models = set(pt_models.keys())     all_models = list(all...

[View in documentation](update_metadata.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...s/update_metadata.py --check-only ``` """  import argparse import collections import os import re import tem...

[View in documentation](update_metadata.py_docs.md)

### `attr_name`

Occurrences: 9

Context: ... models are supported by a given backend.     for attr_name in dir(transformers_module):         lookup_dict ...

[View in documentation](update_metadata.py_docs.md)

### `auto_class`

Occurrences: 2

Context: ...tags_dataset[i]["pipeline_tag"], tags_dataset[i]["auto_class"])         for i in range(len(tags_dataset))     ...

[View in documentation](update_metadata.py_docs.md)

### `auto_model`

Occurrences: 1

Context: ...ll this with tuples (pipeline_tag, model_mapping, auto_model) PIPELINE_TAGS_AND_AUTO_MODELS = [     ("pretrain...

[View in documentation](update_metadata.py_docs.md)

### `camel_case_split`

Occurrences: 3

Context: ..._NAMES", "AutoModelForKeypointMatching"), ]   def camel_case_split(identifier: str) -> list[str]:     """     Split ...

[View in documentation](update_metadata.py_docs.md)

### `check_only`

Occurrences: 1

Context: ...nt.")     args = parser.parse_args()      if args.check_only:         check_pipeline_tags()     else:         ...

[View in documentation](update_metadata.py_docs.md)

### `check_pipeline_tags`

Occurrences: 2

Context: ...   commit_message=commit_message,         )   def check_pipeline_tags():     """     Check all pipeline tags are proper...

[View in documentation](update_metadata.py_docs.md)

### `collections`

Occurrences: 2

Context: ...a.py --check-only ``` """  import argparse import collections import os import re import tempfile  import panda...

[View in documentation](update_metadata.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...n          if commit_sha is not None:             commit_message = (                 f"Update with commit {commit_...

[View in documentation](update_metadata.py_docs.md)

### `commit_sha`

Occurrences: 9

Context: ...python utils/update_metadata.py --token <token> --commit_sha <commit_sha> ```  Usage to check all pipelines ar...

[View in documentation](update_metadata.py_docs.md)

### `config_mapping_names`

Occurrences: 2

Context: ...  """     # Dictionary model names to config.     config_mapping_names = transformers_module.models.auto.configuration_a...

[View in documentation](update_metadata.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...g_mapping_names = transformers_module.models.auto.configuration_auto.CONFIG_MAPPING_NAMES     model_prefix_to_model_ty...

[View in documentation](update_metadata.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...port re import tempfile  import pandas as pd from datasets import Dataset from huggingface_hub import hf_hub...

[View in documentation](update_metadata.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...ad, upload_folder  from transformers.utils import direct_transformers_import   # All paths are set with the intent you should ...

[View in documentation](update_metadata.py_docs.md)

### `feature_extraction_auto`

Occurrences: 1

Context: ...        elif t in transformers_module.models.auto.feature_extraction_auto.FEATURE_EXTRACTOR_MAPPING_NAMES:             proc...

[View in documentation](update_metadata.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...="huggingface/transformers-metadata",             folder_path=tmp_dir,             repo_type="dataset",        ...

[View in documentation](update_metadata.py_docs.md)

### `frameworks_dataset`

Occurrences: 2

Context: ...    frameworks_table = get_frameworks_table()     frameworks_dataset = Dataset.from_pandas(frameworks_table)      reso...

[View in documentation](update_metadata.py_docs.md)

### `frameworks_equal`

Occurrences: 2

Context: ...           pipeline_tags_json = f.read()          frameworks_equal = hub_frameworks_json == frameworks_json         ...

[View in documentation](update_metadata.py_docs.md)

### `frameworks_json`

Occurrences: 2

Context: ...in(tmp_dir, "frameworks.json")) as f:             frameworks_json = f.read()         with open(os.path.join(tmp_dir...

[View in documentation](update_metadata.py_docs.md)

### `frameworks_table`

Occurrences: 2

Context: ...formers corresponding to this update.     """     frameworks_table = get_frameworks_table()     frameworks_dataset =...

[View in documentation](update_metadata.py_docs.md)

### `from_json`

Occurrences: 1

Context: ...et", token=token     )     tags_dataset = Dataset.from_json(resolved_tags_file)     table = {         tags_da...

[View in documentation](update_metadata.py_docs.md)

### `from_pandas`

Occurrences: 2

Context: ...ameworks_table()     frameworks_dataset = Dataset.from_pandas(frameworks_table)      resolved_tags_file = hf_hu...

[View in documentation](update_metadata.py_docs.md)

### `get_frameworks_table`

Occurrences: 2

Context: ...r)     return [m.group(0) for m in matches]   def get_frameworks_table() -> pd.DataFrame:     """     Generates a datafr...

[View in documentation](update_metadata.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...tasets import Dataset from huggingface_hub import hf_hub_download, upload_folder  from transformers.utils import di...

[View in documentation](update_metadata.py_docs.md)

### `hub_frameworks_json`

Occurrences: 4

Context: ...gs_dataset = Dataset.from_pandas(tags_table)      hub_frameworks_json = hf_hub_download(         repo_id="huggingface/t...

[View in documentation](update_metadata.py_docs.md)

### `hub_pipeline_tags_equal`

Occurrences: 2

Context: ... = hub_frameworks_json == frameworks_json         hub_pipeline_tags_equal = hub_pipeline_tags_json == pipeline_tags_json   ...

[View in documentation](update_metadata.py_docs.md)

### `hub_pipeline_tags_json`

Occurrences: 4

Context: ...as f:         hub_frameworks_json = f.read()      hub_pipeline_tags_json = hf_hub_download(         repo_id="huggingface/t...

[View in documentation](update_metadata.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rt pandas as pd from datasets import Dataset from huggingface_hub import hf_hub_download, upload_folder  from trans...

[View in documentation](update_metadata.py_docs.md)

### `image_processing_auto`

Occurrences: 1

Context: ...        elif t in transformers_module.models.auto.image_processing_auto.IMAGE_PROCESSOR_MAPPING_NAMES:             proces...

[View in documentation](update_metadata.py_docs.md)

### `in_table`

Occurrences: 3

Context: ...AUTO_MODELS` constant of this script.     """     in_table = {tag: cls for tag, _, cls in PIPELINE_TAGS_AND_...

[View in documentation](update_metadata.py_docs.md)

### `lookup_dict`

Occurrences: 4

Context: ...or attr_name in dir(transformers_module):         lookup_dict = None         if _re_pt_models.match(attr_name) ...

[View in documentation](update_metadata.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...tags_file)     table = {         tags_dataset[i]["model_class"]: (tags_dataset[i]["pipeline_tag"], tags_dataset...

[View in documentation](update_metadata.py_docs.md)

### `model_classes`

Occurrences: 4

Context: ...istic updates to create false update commits.     model_classes = sorted(table.keys())     tags_table = pd.DataFr...

[View in documentation](update_metadata.py_docs.md)

### `model_mapping`

Occurrences: 4

Context: ...ieval)")   # Fill this with tuples (pipeline_tag, model_mapping, auto_model) PIPELINE_TAGS_AND_AUTO_MODELS = [   ...

[View in documentation](update_metadata.py_docs.md)

### `model_names`

Occurrences: 5

Context: ...             continue         # First extract all model_names         model_names = []         for name in geta...

[View in documentation](update_metadata.py_docs.md)

### `model_prefix_to_model_type`

Occurrences: 3

Context: ....auto.configuration_auto.CONFIG_MAPPING_NAMES     model_prefix_to_model_type = {         config.replace("Config", ""): model_t...

[View in documentation](update_metadata.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...el_type = {         config.replace("Config", ""): model_type for model_type, config in config_mapping_names.it...

[View in documentation](update_metadata.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ... """     module = transformers_module.models.auto.modeling_auto     for pipeline_tag, model_mapping, cls in PIPEL...

[View in documentation](update_metadata.py_docs.md)

### `name`

Occurrences: 8

Context: ...tr) -> list[str]:     """     Split a camel-cased name into words.      Args:         identifier (`str`)...

[View in documentation](update_metadata.py_docs.md)

### `pandas`

Occurrences: 1

Context: ...tions import os import re import tempfile  import pandas as pd from datasets import Dataset from huggingfa...

[View in documentation](update_metadata.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ck all pipelines are present.")     args = parser.parse_args()      if args.check_only:         check_pipeline...

[View in documentation](update_metadata.py_docs.md)

### `pipeline_tag`

Occurrences: 5

Context: ...ration|ForRetrieval)")   # Fill this with tuples (pipeline_tag, model_mapping, auto_model) PIPELINE_TAGS_AND_AUT...

[View in documentation](update_metadata.py_docs.md)

### `pipeline_tags`

Occurrences: 4

Context: ...ad(         "huggingface/transformers-metadata", "pipeline_tags.json", repo_type="dataset", token=token     )    ...

[View in documentation](update_metadata.py_docs.md)

### `pipeline_tags_json`

Occurrences: 2

Context: ...tmp_dir, "pipeline_tags.json")) as f:             pipeline_tags_json = f.read()          frameworks_equal = hub_framew...

[View in documentation](update_metadata.py_docs.md)

### `pipeline_tasks`

Occurrences: 3

Context: ...tag, _, cls in PIPELINE_TAGS_AND_AUTO_MODELS}     pipeline_tasks = transformers_module.pipelines.SUPPORTED_TASKS  ...

[View in documentation](update_metadata.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...:         if t in transformers_module.models.auto.processing_auto.PROCESSOR_MAPPING_NAMES:             processors[t...

[View in documentation](update_metadata.py_docs.md)

### `pt_models`

Occurrences: 4

Context: ...config in config_mapping_names.items()     }      pt_models = collections.defaultdict(bool)      # Let's look...

[View in documentation](update_metadata.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...   hub_frameworks_json = hf_hub_download(         repo_id="huggingface/transformers-metadata",         file...

[View in documentation](update_metadata.py_docs.md)

### `repo_type`

Occurrences: 4

Context: ...ace/transformers-metadata", "pipeline_tags.json", repo_type="dataset", token=token     )     tags_dataset = D...

[View in documentation](update_metadata.py_docs.md)

### `resolved_tags_file`

Occurrences: 2

Context: ...aset = Dataset.from_pandas(frameworks_table)      resolved_tags_file = hf_hub_download(         "huggingface/transform...

[View in documentation](update_metadata.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...)     parser.add_argument("--check-only", action="store_true", help="Activate to just check all pipelines are ...

[View in documentation](update_metadata.py_docs.md)

### `tags_dataset`

Occurrences: 7

Context: ...json", repo_type="dataset", token=token     )     tags_dataset = Dataset.from_json(resolved_tags_file)     table...

[View in documentation](update_metadata.py_docs.md)

### `tags_table`

Occurrences: 2

Context: ...its.     model_classes = sorted(table.keys())     tags_table = pd.DataFrame(         {             "model_clas...

[View in documentation](update_metadata.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...rse import collections import os import re import tempfile  import pandas as pd from datasets import Dataset...

[View in documentation](update_metadata.py_docs.md)

### `tmp_dir`

Occurrences: 6

Context: ...read()      with tempfile.TemporaryDirectory() as tmp_dir:         frameworks_dataset.to_json(os.path.join(...

[View in documentation](update_metadata.py_docs.md)

### `to_json`

Occurrences: 2

Context: ...irectory() as tmp_dir:         frameworks_dataset.to_json(os.path.join(tmp_dir, "frameworks.json"))        ...

[View in documentation](update_metadata.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...        elif t in transformers_module.models.auto.tokenization_auto.TOKENIZER_MAPPING_NAMES:             processors[t...

[View in documentation](update_metadata.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_hub import hf_hub_download, upload_folder  from transformers.utils import direct_transformers_import   # All paths a...

[View in documentation](update_metadata.py_docs.md)

### `transformers_module`

Occurrences: 9

Context: ...nsformers module imported is the one in the repo. transformers_module = direct_transformers_import(TRANSFORMERS_PATH)  ...

[View in documentation](update_metadata.py_docs.md)

### `update_metadata`

Occurrences: 7

Context: ...sage for an update (as used by the GitHub action `update_metadata`):  ```bash python utils/update_metadata.py --tok...

[View in documentation](update_metadata.py_docs.md)

### `update_pipeline_and_auto_class_table`

Occurrences: 2

Context: ... all_models]      return pd.DataFrame(data)   def update_pipeline_and_auto_class_table(table: dict[str, tuple[str, str]]) -> dict[str, t...

[View in documentation](update_metadata.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...aset from huggingface_hub import hf_hub_download, upload_folder  from transformers.utils import direct_transforme...

[View in documentation](update_metadata.py_docs.md)

