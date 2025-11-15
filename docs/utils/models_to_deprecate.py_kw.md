# Keywords: models_to_deprecate.py

**File**: `utils/models_to_deprecate.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--save_model_info", ac...

[View in documentation](models_to_deprecate.py_docs.md)

### `DEPRECATED_MODELS`

Occurrences: 3

Context: ...ransformers.models.auto.configuration_auto import DEPRECATED_MODELS, MODEL_NAMES_MAPPING   api = HfApi()  PATH_TO_REP...

[View in documentation](models_to_deprecate.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ... from git import Repo from huggingface_hub import HfApi from tqdm import tqdm  from transformers.models.a...

[View in documentation](models_to_deprecate.py_docs.md)

### `HubModelLister`

Occurrences: 2

Context: ...n-llama", "transfo-xl", "xlm-prophetnet"}   class HubModelLister:     """     Utility for getting models from the ...

[View in documentation](models_to_deprecate.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](models_to_deprecate.py_docs.md)

### `Path`

Occurrences: 2

Context: ...ime import datetime, timezone from pathlib import Path  from git import Repo from huggingface_hub import...

[View in documentation](models_to_deprecate.py_docs.md)

### `Repo`

Occurrences: 2

Context: ...imezone from pathlib import Path  from git import Repo from huggingface_hub import HfApi from tqdm impor...

[View in documentation](models_to_deprecate.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... non_deprecated_model_tags:                 raise ValueError(                     "The tags of the `models_inf...

[View in documentation](models_to_deprecate.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ors without crashing the script.     """      def __init__(self, tags):         self.tags = tags         sel...

[View in documentation](models_to_deprecate.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...odel_list = api.list_models(filter=tags)      def __iter__(self):         try:             yield from self.m...

[View in documentation](models_to_deprecate.py_docs.md)

### `_extract_commit_hash`

Occurrences: 2

Context: ...    print(f"Error: {e}")             return   def _extract_commit_hash(commits):     for commit in commits:         if c...

[View in documentation](models_to_deprecate.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--save_model_info", action="store_true", help="S...

[View in documentation](models_to_deprecate.py_docs.md)

### `all_model_tags`

Occurrences: 5

Context: ...hub)         if max_num_models == -1:             all_model_tags = set()             for model_name in models_info...

[View in documentation](models_to_deprecate.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...oads and the date of the last commit. """  import argparse import glob import json import os from collection...

[View in documentation](models_to_deprecate.py_docs.md)

### `aria_text`

Occurrences: 1

Context: ...   "aimv2": ["aimv2_vision_model"],     "aria": ["aria_text"],     "bart": ["barthez", "bartpho"],     "bert"...

[View in documentation](models_to_deprecate.py_docs.md)

### `audio_spectrogram_transformer`

Occurrences: 1

Context: ...he hub} MODEL_FOLDER_NAME_TO_TAG_MAPPING = {     "audio_spectrogram_transformer": "audio-spectrogram-transformer",     "bert_gene...

[View in documentation](models_to_deprecate.py_docs.md)

### `bert_generation`

Occurrences: 1

Context: ...ansformer": "audio-spectrogram-transformer",     "bert_generation": "bert-generation",     "blenderbot_small": "ble...

[View in documentation](models_to_deprecate.py_docs.md)

### `blenderbot_small`

Occurrences: 1

Context: ...",     "bert_generation": "bert-generation",     "blenderbot_small": "blenderbot-small",     "blip_2": "blip-2",    ...

[View in documentation](models_to_deprecate.py_docs.md)

### `chinese_clip`

Occurrences: 1

Context: ...: ["dit"],     "blip-2": ["blip_2_qformer"],     "chinese_clip": ["chinese_clip_vision_model"],     "clip": ["cl...

[View in documentation](models_to_deprecate.py_docs.md)

### `chinese_clip_vision_model`

Occurrences: 1

Context: ...lip-2": ["blip_2_qformer"],     "chinese_clip": ["chinese_clip_vision_model"],     "clip": ["clip_text_model", "clip_vision_m...

[View in documentation](models_to_deprecate.py_docs.md)

### `clip_text_model`

Occurrences: 1

Context: ...ip": ["chinese_clip_vision_model"],     "clip": ["clip_text_model", "clip_vision_model"],     "data2vec-audio": ["d...

[View in documentation](models_to_deprecate.py_docs.md)

### `clip_vision_model`

Occurrences: 1

Context: ..._vision_model"],     "clip": ["clip_text_model", "clip_vision_model"],     "data2vec-audio": ["data2vec-text", "data2...

[View in documentation](models_to_deprecate.py_docs.md)

### `code_llama`

Occurrences: 1

Context: ...,     "layoutlmv2": ["layoutxlm"],     "llama": ["code_llama", "falcon3", "llama2", "llama3"],     "llama4": [...

[View in documentation](models_to_deprecate.py_docs.md)

### `collections`

Occurrences: 1

Context: ...t argparse import glob import json import os from collections import defaultdict from datetime import datetime,...

[View in documentation](models_to_deprecate.py_docs.md)

### `commit_hash`

Occurrences: 4

Context: ...ter=A", "--", model_path).split("\n")             commit_hash = _extract_commit_hash(commits)             commi...

[View in documentation](models_to_deprecate.py_docs.md)

### `commit_obj`

Occurrences: 2

Context: ..._hash = _extract_commit_hash(commits)             commit_obj = repo.commit(commit_hash)             committed_...

[View in documentation](models_to_deprecate.py_docs.md)

### `committed_datetime`

Occurrences: 3

Context: ...commit_obj = repo.commit(commit_hash)             committed_datetime = commit_obj.committed_datetime             model...

[View in documentation](models_to_deprecate.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...m tqdm import tqdm  from transformers.models.auto.configuration_auto import DEPRECATED_MODELS, MODEL_NAMES_MAPPING   a...

[View in documentation](models_to_deprecate.py_docs.md)

### `dab_detr`

Occurrences: 1

Context: ... "blenderbot-small",     "blip_2": "blip-2",     "dab_detr": "dab-detr",     "data2vec": "data2vec-audio",  ...

[View in documentation](models_to_deprecate.py_docs.md)

### `datetime`

Occurrences: 7

Context: ...mport os from collections import defaultdict from datetime import datetime, timezone from pathlib import Pat...

[View in documentation](models_to_deprecate.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...lob import json import os from collections import defaultdict from datetime import datetime, timezone from path...

[View in documentation](models_to_deprecate.py_docs.md)

### `deprecated_model`

Occurrences: 2

Context: ...of all models as well as the symlink path     for deprecated_model in deprecated_models:         deprecated_model_na...

[View in documentation](models_to_deprecate.py_docs.md)

### `deprecated_model_name`

Occurrences: 2

Context: ...or deprecated_model in deprecated_models:         deprecated_model_name = "/" + deprecated_model.split("/")[-1] + "/"    ...

[View in documentation](models_to_deprecate.py_docs.md)

### `deprecated_models`

Occurrences: 2

Context: ... list of all deprecated models in the library     deprecated_models = glob.glob(os.path.join(models_dir, "deprecated"...

[View in documentation](models_to_deprecate.py_docs.md)

### `depth_anything`

Occurrences: 1

Context: ...udio": ["data2vec-text", "data2vec-vision"],     "depth_anything": ["depth_anything_v2"],     "donut-swin": ["noug...

[View in documentation](models_to_deprecate.py_docs.md)

### `edgetam_vision_model`

Occurrences: 1

Context: ...],     "donut-swin": ["nougat"],     "edgetam": ["edgetam_vision_model"],     "fastspeech2_conformer": ["fastspeech2_con...

[View in documentation](models_to_deprecate.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...2": "deberta-v2",     "donut": "donut-swin",     "encoder_decoder": "encoder-decoder",     "grounding_dino": "groun...

[View in documentation](models_to_deprecate.py_docs.md)

### `expected_tag`

Occurrences: 4

Context: ...append the expected tag.         for folder_name, expected_tag in MODEL_FOLDER_NAME_TO_TAG_MAPPING.items():     ...

[View in documentation](models_to_deprecate.py_docs.md)

### `extra_tags`

Occurrences: 2

Context: ... tag to the list of tags.         for model_name, extra_tags in EXTRA_TAGS_MAPPING.items():             if mod...

[View in documentation](models_to_deprecate.py_docs.md)

### `first_commit_datetime`

Occurrences: 7

Context: ...l, info in models_info.items():             info["first_commit_datetime"] = datetime.fromisoformat(info["first_commit_dat...

[View in documentation](models_to_deprecate.py_docs.md)

### `folder_name`

Occurrences: 4

Context: ... the key and append the expected tag.         for folder_name, expected_tag in MODEL_FOLDER_NAME_TO_TAG_MAPPING...

[View in documentation](models_to_deprecate.py_docs.md)

### `get_list_of_models_to_deprecate`

Occurrences: 2

Context: ...if "/auto/" not in model]     return models   def get_list_of_models_to_deprecate(     thresh_num_downloads=5_000,     thresh_date=...

[View in documentation](models_to_deprecate.py_docs.md)

### `get_list_of_repo_model_paths`

Occurrences: 2

Context: ...  return commit.split(" ")[1]     return ""   def get_list_of_repo_model_paths(models_dir):     # Get list of all models in the ...

[View in documentation](models_to_deprecate.py_docs.md)

### `glob`

Occurrences: 5

Context: ...e of the last commit. """  import argparse import glob import json import os from collections import def...

[View in documentation](models_to_deprecate.py_docs.md)

### `grounding_dino`

Occurrences: 1

Context: ...",     "encoder_decoder": "encoder-decoder",     "grounding_dino": "grounding-dino",     "kosmos2": "kosmos-2",   ...

[View in documentation](models_to_deprecate.py_docs.md)

### `hub_model`

Occurrences: 3

Context: ...ubModelLister(tags=model_tag)                 for hub_model in model_list:                     if hub_model.p...

[View in documentation](models_to_deprecate.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...om pathlib import Path  from git import Repo from huggingface_hub import HfApi from tqdm import tqdm  from transfor...

[View in documentation](models_to_deprecate.py_docs.md)

### `internvl_vision`

Occurrences: 1

Context: ...idefics3": ["idefics3_vision"],     "internvl": ["internvl_vision"],     "layoutlmv2": ["layoutxlm"],     "llama": ...

[View in documentation](models_to_deprecate.py_docs.md)

### `json`

Occurrences: 8

Context: ...t commit. """  import argparse import glob import json import os from collections import defaultdict fro...

[View in documentation](models_to_deprecate.py_docs.md)

### `list_models`

Occurrences: 1

Context: ...   self.tags = tags         self.model_list = api.list_models(filter=tags)      def __iter__(self):         try...

[View in documentation](models_to_deprecate.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...", "llama3"],     "llama4": ["llama4_text"],     "llava_next": ["granitevision"],     "luke": ["mluke"],     "...

[View in documentation](models_to_deprecate.py_docs.md)

### `max_num_models`

Occurrences: 7

Context: ...  use_cache=False,     save_model_info=False,     max_num_models=-1, ):     if thresh_date is None:         thresh...

[View in documentation](models_to_deprecate.py_docs.md)

### `megatron_bert`

Occurrences: 1

Context: ...: "kosmos-2",     "kosmos2_5": "kosmos-2.5",     "megatron_bert": "megatron-bert",     "mgp_str": "mgp-str",     ...

[View in documentation](models_to_deprecate.py_docs.md)

### `mgp_str`

Occurrences: 1

Context: ...-2.5",     "megatron_bert": "megatron-bert",     "mgp_str": "mgp-str",     "mm_grounding_dino": "mm-groundi...

[View in documentation](models_to_deprecate.py_docs.md)

### `mm_grounding_dino`

Occurrences: 1

Context: ...: "megatron-bert",     "mgp_str": "mgp-str",     "mm_grounding_dino": "mm-grounding-dino",     "modernbert_decoder": ...

[View in documentation](models_to_deprecate.py_docs.md)

### `model_info`

Occurrences: 8

Context: ...APPING`!"                     "\nMissing tags in `model_info`: "                     + str(sorted(non_deprecat...

[View in documentation](models_to_deprecate.py_docs.md)

### `model_list`

Occurrences: 4

Context: ...elf, tags):         self.tags = tags         self.model_list = api.list_models(filter=tags)      def __iter__(...

[View in documentation](models_to_deprecate.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...the expected tag to the list of tags.         for model_name, extra_tags in EXTRA_TAGS_MAPPING.items():       ...

[View in documentation](models_to_deprecate.py_docs.md)

### `model_path`

Occurrences: 5

Context: ...   models_info = defaultdict(dict)         for i, model_path in enumerate(tqdm(sorted(model_paths))):         ...

[View in documentation](models_to_deprecate.py_docs.md)

### `model_paths`

Occurrences: 2

Context: ...ir = PATH_TO_REPO / "src/transformers/models"     model_paths = get_list_of_repo_model_paths(models_dir=models_...

[View in documentation](models_to_deprecate.py_docs.md)

### `model_tag`

Occurrences: 2

Context: ...l}' (tags={model_info['tags']})")             for model_tag in model_info["tags"]:                 if model_i...

[View in documentation](models_to_deprecate.py_docs.md)

### `models_dir`

Occurrences: 6

Context: ...     return ""   def get_list_of_repo_model_paths(models_dir):     # Get list of all models in the library    ...

[View in documentation](models_to_deprecate.py_docs.md)

### `models_info`

Occurrences: 30

Context: ...models_dir)      if use_cache and os.path.exists("models_info.json"):         with open("models_info.json", "r"...

[View in documentation](models_to_deprecate.py_docs.md)

### `models_to_deprecate`

Occurrences: 6

Context: ...to deprecate:")     n_models_to_deprecate = 0     models_to_deprecate = {}     for model, info in models_info.items(): ...

[View in documentation](models_to_deprecate.py_docs.md)

### `modernbert_decoder`

Occurrences: 1

Context: ...   "mm_grounding_dino": "mm-grounding-dino",     "modernbert_decoder": "modernbert-decoder",     "nllb_moe": "nllb-moe...

[View in documentation](models_to_deprecate.py_docs.md)

### `n_downloads`

Occurrences: 3

Context: ...  for model, info in models_info.items():         n_downloads = info["downloads"]         if n_downloads < thre...

[View in documentation](models_to_deprecate.py_docs.md)

### `n_models_to_deprecate`

Occurrences: 3

Context: ...      print("\nFinding models to deprecate:")     n_models_to_deprecate = 0     models_to_deprecate = {}     for model, i...

[View in documentation](models_to_deprecate.py_docs.md)

### `nllb_moe`

Occurrences: 1

Context: ... "modernbert_decoder": "modernbert-decoder",     "nllb_moe": "nllb-moe",     "omdet_turbo": "omdet-turbo",  ...

[View in documentation](models_to_deprecate.py_docs.md)

### `non_deprecated_model_tags`

Occurrences: 4

Context: ...ate(models_info[model_name]["tags"])              non_deprecated_model_tags = (                 set(MODEL_NAMES_MAPPING.keys(...

[View in documentation](models_to_deprecate.py_docs.md)

### `num_models`

Occurrences: 2

Context: ...ow the threshold number of downloads...")         num_models = len(models_info)         for i, (model, model_i...

[View in documentation](models_to_deprecate.py_docs.md)

### `omdet_turbo`

Occurrences: 1

Context: ...rnbert-decoder",     "nllb_moe": "nllb-moe",     "omdet_turbo": "omdet-turbo",     "openai": "openai-gpt",     ...

[View in documentation](models_to_deprecate.py_docs.md)

### `parakeet_ctc`

Occurrences: 1

Context: ...in"],     "mbart": ["mbart50"],     "parakeet": ["parakeet_ctc", "parakeet_encoder"],     "perception_lm": ["per...

[View in documentation](models_to_deprecate.py_docs.md)

### `parakeet_encoder`

Occurrences: 1

Context: ...": ["mbart50"],     "parakeet": ["parakeet_ctc", "parakeet_encoder"],     "perception_lm": ["perception_encoder"],  ...

[View in documentation](models_to_deprecate.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ls. Useful for testing.",     )     args = parser.parse_args()      models_to_deprecate = get_list_of_models_t...

[View in documentation](models_to_deprecate.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...dict from datetime import datetime, timezone from pathlib import Path  from git import Repo from huggingfac...

[View in documentation](models_to_deprecate.py_docs.md)

### `perception_encoder`

Occurrences: 1

Context: ...ctc", "parakeet_encoder"],     "perception_lm": ["perception_encoder"],     "pix2struct": ["deplot", "matcha"],     "q...

[View in documentation](models_to_deprecate.py_docs.md)

### `perception_lm`

Occurrences: 1

Context: ...keet": ["parakeet_ctc", "parakeet_encoder"],     "perception_lm": ["perception_encoder"],     "pix2struct": ["dep...

[View in documentation](models_to_deprecate.py_docs.md)

### `roberta_prelayernorm`

Occurrences: 1

Context: ...: "omdet-turbo",     "openai": "openai-gpt",     "roberta_prelayernorm": "roberta-prelayernorm",     "sew_d": "sew-d",  ...

[View in documentation](models_to_deprecate.py_docs.md)

### `rt_detr`

Occurrences: 1

Context: ...e_text"],     "qwen3_vl": ["qwen3_vl_text"],     "rt_detr": ["rt_detr_resnet"],     "sam2": ["sam2_hiera_de...

[View in documentation](models_to_deprecate.py_docs.md)

### `rt_detr_resnet`

Occurrences: 1

Context: ...  "qwen3_vl": ["qwen3_vl_text"],     "rt_detr": ["rt_detr_resnet"],     "sam2": ["sam2_hiera_det_model", "sam2_vis...

[View in documentation](models_to_deprecate.py_docs.md)

### `sam_hq_vision_model`

Occurrences: 1

Context: ...ra_det_model", "sam2_vision_model"],     "sam": ["sam_hq_vision_model", "sam_vision_model"],     "siglip2": ["siglip2_v...

[View in documentation](models_to_deprecate.py_docs.md)

### `sam_vision_model`

Occurrences: 1

Context: ...sion_model"],     "sam": ["sam_hq_vision_model", "sam_vision_model"],     "siglip2": ["siglip2_vision_model"],     "...

[View in documentation](models_to_deprecate.py_docs.md)

### `save_model_info`

Occurrences: 5

Context: ...0,     thresh_date=None,     use_cache=False,     save_model_info=False,     max_num_models=-1, ):     if thresh_da...

[View in documentation](models_to_deprecate.py_docs.md)

### `self.model_list`

Occurrences: 2

Context: ...t__(self, tags):         self.tags = tags         self.model_list = api.list_models(filter=tags)      def __iter__(...

[View in documentation](models_to_deprecate.py_docs.md)

### `sew_d`

Occurrences: 1

Context: ...berta_prelayernorm": "roberta-prelayernorm",     "sew_d": "sew-d",     "speech_encoder_decoder": "speech-...

[View in documentation](models_to_deprecate.py_docs.md)

### `siglip_vision_model`

Occurrences: 1

Context: ...glip2": ["siglip2_vision_model"],     "siglip": ["siglip_vision_model"],     "smolvlm": ["smolvlm_vision"],     "t5": [...

[View in documentation](models_to_deprecate.py_docs.md)

### `smolvlm_vision`

Occurrences: 1

Context: ...iglip": ["siglip_vision_model"],     "smolvlm": ["smolvlm_vision"],     "t5": ["byt5", "flan-t5", "flan-ul2", "mad...

[View in documentation](models_to_deprecate.py_docs.md)

### `speech_encoder_decoder`

Occurrences: 1

Context: ...roberta-prelayernorm",     "sew_d": "sew-d",     "speech_encoder_decoder": "speech-encoder-decoder",     "table_transforme...

[View in documentation](models_to_deprecate.py_docs.md)

### `store_true`

Occurrences: 2

Context: ... parser.add_argument("--save_model_info", action="store_true", help="Save the retrieved model info to a json f...

[View in documentation](models_to_deprecate.py_docs.md)

### `table_transformer`

Occurrences: 1

Context: ..._encoder_decoder": "speech-encoder-decoder",     "table_transformer": "table-transformer",     "unispeech_sat": "unis...

[View in documentation](models_to_deprecate.py_docs.md)

### `thresh_date`

Occurrences: 9

Context: ...to_deprecate(     thresh_num_downloads=5_000,     thresh_date=None,     use_cache=False,     save_model_info=Fa...

[View in documentation](models_to_deprecate.py_docs.md)

### `thresh_num_downloads`

Occurrences: 7

Context: ...models   def get_list_of_models_to_deprecate(     thresh_num_downloads=5_000,     thresh_date=None,     use_cache=False,...

[View in documentation](models_to_deprecate.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...mport Repo from huggingface_hub import HfApi from tqdm import tqdm  from transformers.models.auto.config...

[View in documentation](models_to_deprecate.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...face_hub import HfApi from tqdm import tqdm  from transformers.models.auto.configuration_auto import DEPRECATED_MODELS, MODEL_NAMES_MAPPING   a...

[View in documentation](models_to_deprecate.py_docs.md)

### `unispeech_sat`

Occurrences: 1

Context: ...   "table_transformer": "table-transformer",     "unispeech_sat": "unispeech-sat",     "vision_encoder_decoder": ...

[View in documentation](models_to_deprecate.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...sh_num_downloads=5_000,     thresh_date=None,     use_cache=False,     save_model_info=False,     max_num_mod...

[View in documentation](models_to_deprecate.py_docs.md)

### `vision_encoder_decoder`

Occurrences: 1

Context: ...rmer",     "unispeech_sat": "unispeech-sat",     "vision_encoder_decoder": "vision-encoder-decoder",     "vision_text_dual...

[View in documentation](models_to_deprecate.py_docs.md)

### `vision_text_dual_encoder`

Occurrences: 1

Context: ..._encoder_decoder": "vision-encoder-decoder",     "vision_text_dual_encoder": "vision-text-dual-encoder",     "wav2vec2_bert"...

[View in documentation](models_to_deprecate.py_docs.md)

### `voxtral_encoder`

Occurrences: 1

Context: ...-400", "myt5", "t5v1.1", "ul2"],     "voxtral": ["voxtral_encoder"],     "wav2vec2": ["mms", "wav2vec2_phoneme", "x...

[View in documentation](models_to_deprecate.py_docs.md)

### `x_clip`

Occurrences: 1

Context: ... "wav2vec2_conformer": "wav2vec2-conformer",     "x_clip": "xclip",     "xlm_roberta": "xlm-roberta",     ...

[View in documentation](models_to_deprecate.py_docs.md)

### `xlm_roberta`

Occurrences: 1

Context: ..."wav2vec2-conformer",     "x_clip": "xclip",     "xlm_roberta": "xlm-roberta",     "xlm_roberta_xl": "xlm-rober...

[View in documentation](models_to_deprecate.py_docs.md)

### `xlm_roberta_xl`

Occurrences: 1

Context: ...: "xclip",     "xlm_roberta": "xlm-roberta",     "xlm_roberta_xl": "xlm-roberta-xl", }  # Used on model architectu...

[View in documentation](models_to_deprecate.py_docs.md)

### `xls_r`

Occurrences: 1

Context: ...r"],     "wav2vec2": ["mms", "wav2vec2_phoneme", "xls_r", "xlsr_wav2vec2"],     "xlm-roberta": ["xlm-v"],...

[View in documentation](models_to_deprecate.py_docs.md)

