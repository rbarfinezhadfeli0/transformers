# Keywords: update_tiny_models.py

**File**: `utils/update_tiny_models.py`
**Keywords extracted**: 54

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--num_workers", defaul...

[View in documentation](update_tiny_models.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...Api  import transformers from transformers import AutoFeatureExtractor, AutoImageProcessor, AutoTokenizer from transform...

[View in documentation](update_tiny_models.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...rs from transformers import AutoFeatureExtractor, AutoImageProcessor, AutoTokenizer from transformers.image_processing...

[View in documentation](update_tiny_models.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ... import AutoFeatureExtractor, AutoImageProcessor, AutoTokenizer from transformers.image_processing_utils import B...

[View in documentation](update_tiny_models.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...r from transformers.image_processing_utils import BaseImageProcessor   def get_all_model_names():     model_names = se...

[View in documentation](update_tiny_models.py_docs.md)

### `COMPOSITE_MODELS`

Occurrences: 2

Context: ...t os import time  from create_dummy_models import COMPOSITE_MODELS, create_tiny_models from huggingface_hub import H...

[View in documentation](update_tiny_models.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...S, create_tiny_models from huggingface_hub import HfApi  import transformers from transformers import Aut...

[View in documentation](update_tiny_models.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](update_tiny_models.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--num_workers", default=1, type=int, help="The n...

[View in documentation](update_tiny_models.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e latest created/updated tiny models. """  import argparse import json import multiprocessing import os impo...

[View in documentation](update_tiny_models.py_docs.md)

### `create_dummy_models`

Occurrences: 2

Context: ...mitations under the License. """A script running `create_dummy_models.py` with a pre-defined set of arguments.  This fi...

[View in documentation](update_tiny_models.py_docs.md)

### `create_tiny_models`

Occurrences: 2

Context: ...from create_dummy_models import COMPOSITE_MODELS, create_tiny_models from huggingface_hub import HfApi  import transfo...

[View in documentation](update_tiny_models.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...), "w") as fp:             json.dump(summary, fp, ensure_ascii=False, indent=4)   if __name__ == "__main__":    ...

[View in documentation](update_tiny_models.py_docs.md)

### `feat_p`

Occurrences: 3

Context: ...       try:             time.sleep(1)             feat_p = AutoFeatureExtractor.from_pretrained(repo_id)  ...

[View in documentation](update_tiny_models.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...eep(1)             tokenizer_fast = AutoTokenizer.from_pretrained(repo_id)             content["tokenizer_classes"]...

[View in documentation](update_tiny_models.py_docs.md)

### `get_all_model_names`

Occurrences: 2

Context: ..._processing_utils import BaseImageProcessor   def get_all_model_names():     model_names = set()      module_name = "mo...

[View in documentation](update_tiny_models.py_docs.md)

### `get_tiny_model_names_from_repo`

Occurrences: 2

Context: ...ames.add(v)      return sorted(model_names)   def get_tiny_model_names_from_repo():     with open("tests/utils/tiny_model_summary....

[View in documentation](update_tiny_models.py_docs.md)

### `get_tiny_model_summary_from_hub`

Occurrences: 1

Context: ...es"])      return sorted(tiny_models_names)   def get_tiny_model_summary_from_hub(output_path):     api = HfApi()     special_model...

[View in documentation](update_tiny_models.py_docs.md)

### `hub_tiny_model_summary`

Occurrences: 1

Context: ...tent         with open(os.path.join(output_path, "hub_tiny_model_summary.json"), "w") as fp:             json.dump(summary...

[View in documentation](update_tiny_models.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... import COMPOSITE_MODELS, create_tiny_models from huggingface_hub import HfApi  import transformers from transforme...

[View in documentation](update_tiny_models.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...toImageProcessor, AutoTokenizer from transformers.image_processing_utils import BaseImageProcessor   def get_all_model_nam...

[View in documentation](update_tiny_models.py_docs.md)

### `img_p`

Occurrences: 2

Context: ...       try:             time.sleep(1)             img_p = AutoImageProcessor.from_pretrained(repo_id)    ...

[View in documentation](update_tiny_models.py_docs.md)

### `json`

Occurrences: 6

Context: ...pdated version of `tests/utils/tiny_model_summary.json`. That updated file should be merged into the `ma...

[View in documentation](update_tiny_models.py_docs.md)

### `list_models`

Occurrences: 1

Context: ...el_names = get_all_model_names()     models = api.list_models(author="hf-internal-testing")     _models = set()...

[View in documentation](update_tiny_models.py_docs.md)

### `mapping_names`

Occurrences: 2

Context: ...l mappings in a single auto modeling file         mapping_names = [x for x in dir(module) if x.endswith("_MAPPING...

[View in documentation](update_tiny_models.py_docs.md)

### `model_base_name`

Occurrences: 2

Context: ...on.load(fp)     tiny_models_names = set()     for model_base_name in tiny_model_info:         tiny_models_names.upd...

[View in documentation](update_tiny_models.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...       try:             time.sleep(1)             model_class = getattr(transformers, model)             m = mo...

[View in documentation](update_tiny_models.py_docs.md)

### `model_classes`

Occurrences: 5

Context: ...ls_names.update(tiny_model_info[model_base_name]["model_classes"])      return sorted(tiny_models_names)   def ge...

[View in documentation](update_tiny_models.py_docs.md)

### `model_names`

Occurrences: 6

Context: ...seImageProcessor   def get_all_model_names():     model_names = set()      module_name = "modeling_auto"     mo...

[View in documentation](update_tiny_models.py_docs.md)

### `model_types`

Occurrences: 2

Context: ...   output_path = "tiny_models"     all = True     model_types = None     models_to_skip = get_tiny_model_names_...

[View in documentation](update_tiny_models.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...es():     model_names = set()      module_name = "modeling_auto"     module = getattr(transformers.models.auto, m...

[View in documentation](update_tiny_models.py_docs.md)

### `models_to_skip`

Occurrences: 2

Context: ...models"     all = True     model_types = None     models_to_skip = get_tiny_model_names_from_repo()     no_check =...

[View in documentation](update_tiny_models.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...t_all_model_names():     model_names = set()      module_name = "modeling_auto"     module = getattr(transforme...

[View in documentation](update_tiny_models.py_docs.md)

### `multiprocessing`

Occurrences: 2

Context: ...y models. """  import argparse import json import multiprocessing import os import time  from create_dummy_models i...

[View in documentation](update_tiny_models.py_docs.md)

### `no_check`

Occurrences: 2

Context: ...ls_to_skip = get_tiny_model_names_from_repo()     no_check = True     upload = True     organization = "hf-i...

[View in documentation](update_tiny_models.py_docs.md)

### `num_workers`

Occurrences: 3

Context: ...parse.ArgumentParser()     parser.add_argument("--num_workers", default=1, type=int, help="The number of worker...

[View in documentation](update_tiny_models.py_docs.md)

### `output_path`

Occurrences: 4

Context: ...dels_names)   def get_tiny_model_summary_from_hub(output_path):     api = HfApi()     special_models = COMPOSIT...

[View in documentation](update_tiny_models.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...The number of workers to run.")     args = parser.parse_args()      # This has to be `spawn` to avoid hanging ...

[View in documentation](update_tiny_models.py_docs.md)

### `processor_classes`

Occurrences: 5

Context: ...     "tokenizer_classes": set(),                 "processor_classes": set(),                 "model_classes": set(), ...

[View in documentation](update_tiny_models.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...    summary = {}     for model in models:         repo_id = f"hf-internal-testing/tiny-random-{model}"     ...

[View in documentation](update_tiny_models.py_docs.md)

### `repo_info`

Occurrences: 3

Context: ...el = model.split("-")[0]         try:             repo_info = api.repo_info(repo_id)             content = { ...

[View in documentation](update_tiny_models.py_docs.md)

### `set_start_method`

Occurrences: 1

Context: ...wn` to avoid hanging forever!     multiprocessing.set_start_method("spawn")      output_path = "tiny_models"     all...

[View in documentation](update_tiny_models.py_docs.md)

### `special_models`

Occurrences: 2

Context: ...mary_from_hub(output_path):     api = HfApi()     special_models = COMPOSITE_MODELS.values()      # All tiny model...

[View in documentation](update_tiny_models.py_docs.md)

### `time`

Occurrences: 6

Context: ...port json import multiprocessing import os import time  from create_dummy_models import COMPOSITE_MODELS...

[View in documentation](update_tiny_models.py_docs.md)

### `tiny_model_info`

Occurrences: 3

Context: ...ts/utils/tiny_model_summary.json") as fp:         tiny_model_info = json.load(fp)     tiny_models_names = set()    ...

[View in documentation](update_tiny_models.py_docs.md)

### `tiny_model_summary`

Occurrences: 2

Context: ...ll as produces an updated version of `tests/utils/tiny_model_summary.json`. That updated file should be merged into th...

[View in documentation](update_tiny_models.py_docs.md)

### `tiny_models`

Occurrences: 1

Context: ...ing.set_start_method("spawn")      output_path = "tiny_models"     all = True     model_types = None     models...

[View in documentation](update_tiny_models.py_docs.md)

### `tiny_models_names`

Occurrences: 3

Context: ...s fp:         tiny_model_info = json.load(fp)     tiny_models_names = set()     for model_base_name in tiny_model_inf...

[View in documentation](update_tiny_models.py_docs.md)

### `tokenizer_classes`

Occurrences: 5

Context: ...repo_id)             content = {                 "tokenizer_classes": set(),                 "processor_classes": set...

[View in documentation](update_tiny_models.py_docs.md)

### `tokenizer_fast`

Occurrences: 2

Context: ...       try:             time.sleep(1)             tokenizer_fast = AutoTokenizer.from_pretrained(repo_id)         ...

[View in documentation](update_tiny_models.py_docs.md)

### `tokenizer_slow`

Occurrences: 2

Context: ...       try:             time.sleep(1)             tokenizer_slow = AutoTokenizer.from_pretrained(repo_id, use_fast...

[View in documentation](update_tiny_models.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... file should be merged into the `main` branch of `transformers` so the pipeline testing will use the latest crea...

[View in documentation](update_tiny_models.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...Extractor, AutoImageProcessor, AutoTokenizer from transformers.image_processing_utils import BaseImageProcessor   def get_all_model_nam...

[View in documentation](update_tiny_models.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...zer_slow = AutoTokenizer.from_pretrained(repo_id, use_fast=False)             content["tokenizer_classes"].a...

[View in documentation](update_tiny_models.py_docs.md)

