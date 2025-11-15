# Keywords: convert_marian_tatoeba_to_pytorch.py

**File**: `src/transformers/models/marian/convert_marian_tatoeba_to_pytorch.py`
**Keywords extracted**: 88

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "-m", "--model...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...e(ymls[-1][:-4]))         else:             raise NotImplementedError(f"Don't know argument method='{method}' to parse_...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `Path`

Occurrences: 7

Context: ...port json import os import re from pathlib import Path  import yaml from tqdm import tqdm  from transfor...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...test_set_url in tqdm(model_list):             if "SentencePiece" not in model["pre-processing"]:                 ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `TatoebaConverter`

Occurrences: 2

Context: ...://object.pouta.csc.fi/Tatoeba-MT-models"   class TatoebaConverter:     """     Convert Tatoeba-Challenge models to ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `YAML`

Occurrences: 1

Context: ... """         Construct card from data parsed from YAML and the model's name. upload command: aws s3 sync...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... the most            recent one.     """      def __init__(self, save_dir="marian_converted"):         asser...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "-m", "--models", action="append", help=...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import datetime import json import os import re f...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `backtranslated_data`

Occurrences: 3

Context: ...a["tgt_multilingual"] = tgt_multilingual          backtranslated_data = ""         if model_dict["_has_backtranslated_d...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `convert_marian_to_pytorch`

Occurrences: 2

Context: ...tqdm import tqdm  from transformers.models.marian.convert_marian_to_pytorch import (     FRONT_MATTER_TEMPLATE,     convert, ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `convert_models`

Occurrences: 2

Context: ...           self.tag2name[key] = value[0]      def convert_models(self, tatoeba_ids, dry_run=False):         models...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `convert_opus_name_to_hf_name`

Occurrences: 2

Context: ...ort (     FRONT_MATTER_TEMPLATE,     convert,     convert_opus_name_to_hf_name,     download_and_unzip,     get_system_metadata,...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `data`

Occurrences: 11

Context: ...) -> str:         """         Construct card from data parsed from YAML and the model's name. upload com...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `datetime`

Occurrences: 6

Context: ...ations under the License.  import argparse import datetime import json import os import re from pathlib impo...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `dedup`

Occurrences: 2

Context: ...     a2_tgt_tags.append(tag)          lang_tags = dedup(a2_src_tags + a2_tgt_tags)         src_multilingu...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `dest_dir`

Occurrences: 3

Context: ...s]         save_dir = Path("marian_ckpt")         dest_dir = Path(self.model_card_dir)         dest_dir.mkdi...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `download_and_unzip`

Occurrences: 2

Context: ...   convert,     convert_opus_name_to_hf_name,     download_and_unzip,     get_system_metadata, )   DEFAULT_REPO = "Tat...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `download_lang_info`

Occurrences: 2

Context: ...:Helsinki-NLP/Tatoeba-Challenge.git"         self.download_lang_info()         self.model_results = json.load(open("Ta...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `dry_run`

Occurrences: 5

Context: ...lue[0]      def convert_models(self, tatoeba_ids, dry_run=False):         models_to_convert = [self.parse_m...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ... Path(self.model_card_dir)         dest_dir.mkdir(exist_ok=True)         for model in tqdm(models_to_convert...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `expand_group_to_two_letter_codes`

Occurrences: 2

Context: ...write_model_card(model, dry_run=dry_run)      def expand_group_to_two_letter_codes(self, grp_name):         return [self.alpha3_to_a...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `extra_markdown`

Occurrences: 2

Context: ...ELS_URL}/{model_dict['_name']}/README.md"         extra_markdown = f""" ### {model_dict["_name"]}  * source langua...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `get_system_metadata`

Occurrences: 2

Context: ...opus_name_to_hf_name,     download_and_unzip,     get_system_metadata, )   DEFAULT_REPO = "Tatoeba-Challenge" DEFAULT_M...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `get_tags`

Occurrences: 3

Context: ... or len(GROUP_MEMBERS.get(code, [])) > 1      def get_tags(self, code, name):         if len(code) == 2:    ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `grp_name`

Occurrences: 2

Context: ...)      def expand_group_to_two_letter_codes(self, grp_name):         return [self.alpha3_to_alpha2.get(x, x)...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...  import wget         from huggingface_hub import hf_hub_download          if not os.path.exists(ISO_PATH):        ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `hf_name`

Occurrences: 1

Context: ...n(a2_tgt_tags)          metadata = {             "hf_name": model_dict["_name"],             "source_langua...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...r(exist_ok=True)         import wget         from huggingface_hub import hf_hub_download          if not os.path.ex...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `is_group`

Occurrences: 2

Context: ... x) for x in GROUP_MEMBERS[grp_name][1]]      def is_group(self, code, name):         return "languages" in ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `json`

Occurrences: 5

Context: ... License.  import argparse import datetime import json import os import re from pathlib import Path  imp...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `l2front_matter`

Occurrences: 2

Context: ...guages": lang_tags,         }         lang_tags = l2front_matter(lang_tags)          metadata["src_constituents"] ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `lang_code_data`

Occurrences: 2

Context: ...face.co/language_codes/iso-639-3.csv" ISO_PATH = "lang_code_data/iso-639-3.csv" LANG_CODE_PATH = "lang_code_data/l...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `lang_tags`

Occurrences: 5

Context: ...                 a2_tgt_tags.append(tag)          lang_tags = dedup(a2_src_tags + a2_tgt_tags)         src_mu...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `language_codes`

Occurrences: 1

Context: ...") ISO_URL = "https://cdn-datasets.huggingface.co/language_codes/iso-639-3.csv" ISO_PATH = "lang_code_data/iso-639...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `long_pair`

Occurrences: 6

Context: ...OEBA_MODELS_URL}/{model_dict['release']}"         long_pair = model_dict["_name"].split("-")         assert l...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `marian_ckpt`

Occurrences: 1

Context: ...x) for x in tatoeba_ids]         save_dir = Path("marian_ckpt")         dest_dir = Path(self.model_card_dir)   ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `marian_converted`

Occurrences: 2

Context: ...nt one.     """      def __init__(self, save_dir="marian_converted"):         assert Path(DEFAULT_REPO).exists(), "n...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_base_filename`

Occurrences: 2

Context: ...del tuned for: {model_dict['_tuned']}\n"          model_base_filename = model_dict["release"].split("/")[-1]         do...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_card_dir`

Occurrences: 4

Context: ...lpha3_to_alpha2[parts[0]] = parts[1]         self.model_card_dir = Path(save_dir)         self.tag2name = {}      ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_dict`

Occurrences: 29

Context: ...      return info      def write_model_card(self, model_dict, dry_run=False) -> str:         """         Const...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_dir_url`

Occurrences: 5

Context: ...o/bert/Helsinki-NLP/ --dryrun         """         model_dir_url = f"{TATOEBA_MODELS_URL}/{model_dict['release']}"...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_list`

Occurrences: 1

Context: ...rt):  # k, prepro, download, test_set_url in tqdm(model_list):             if "SentencePiece" not in model["pr...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...aset"             )      def parse_metadata(self, model_name, repo_path=DEFAULT_MODEL_DIR, method="best"):    ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_results`

Occurrences: 3

Context: ...t"         self.download_lang_info()         self.model_results = json.load(open("Tatoeba-Challenge/models/releas...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `model_type_info_from_model_name`

Occurrences: 3

Context: ...urn src_tags, tgt_tags      @staticmethod     def model_type_info_from_model_name(name):         info = {"_has_backtranslated_data"...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `models_to_convert`

Occurrences: 2

Context: ...models(self, tatoeba_ids, dry_run=False):         models_to_convert = [self.parse_metadata(x) for x in tatoeba_ids]  ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `multilingual_data`

Occurrences: 3

Context: ...anslated_data = " with backtranslations"          multilingual_data = ""         if "_data_per_pair" in model_dict:  ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `new_lst`

Occurrences: 4

Context: ...   def dedup(lst):     """Preservers order"""     new_lst = []     for item in lst:         if not item or ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `opus_language_groups_to_hf`

Occurrences: 2

Context: ...     # from convert_marian_to_pytorch             opus_language_groups_to_hf = convert_opus_name_to_hf_name             pair_n...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `opus_readme_url`

Occurrences: 1

Context: ...,             "target_languages": t,             "opus_readme_url": f"{model_dir_url}/README.md",             "orig...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `opus_src_tags`

Occurrences: 1

Context: ...a3_tgt = model_dict["_name"].split("-")         # opus_src_tags, opus_tgt_tags = a3_src.split("+"), a3_tgt.split(...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `opus_tgt_tags`

Occurrences: 1

Context: ...dict["_name"].split("-")         # opus_src_tags, opus_tgt_tags = a3_src.split("+"), a3_tgt.split("+")          #...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `original_repo`

Occurrences: 1

Context: ..._url": f"{model_dir_url}/README.md",             "original_repo": "Tatoeba-Challenge",             "tags": ["tran...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `pair_name`

Occurrences: 2

Context: ..._to_hf = convert_opus_name_to_hf_name             pair_name = opus_language_groups_to_hf(model["_name"])     ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...here to save converted models")     args = parser.parse_args()     resolver = TatoebaConverter(save_dir=args.s...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `parse_metadata`

Occurrences: 3

Context: ...dry_run=False):         models_to_convert = [self.parse_metadata(x) for x in tatoeba_ids]         save_dir = Path(...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort datetime import json import os import re from pathlib import Path  import yaml from tqdm import tqdm  f...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `readme_url`

Occurrences: 2

Context: ...          # combine with Tatoeba markdown         readme_url = f"{TATOEBA_MODELS_URL}/{model_dict['_name']}/RE...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...LANG_CODE_PATH = hf_hub_download(                 repo_id="huggingface/language_codes_marianMT", filename="...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `repo_path`

Occurrences: 2

Context: ...      )      def parse_metadata(self, model_name, repo_path=DEFAULT_MODEL_DIR, method="best"):         p = Pa...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...des_marianMT", filename="language-codes-3b2.csv", repo_type="dataset"             )      def parse_metadata(s...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `resolve_lang_code`

Occurrences: 2

Context: ...code: {code}")             return [code]      def resolve_lang_code(self, src, tgt) -> tuple[str, str]:         src_t...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `resolved_src_tags`

Occurrences: 2

Context: ...      # not all having three-letter codes         resolved_src_tags, resolved_tgt_tags = self.resolve_lang_code(a3_sr...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `resolved_tgt_tags`

Occurrences: 2

Context: ...ing three-letter codes         resolved_src_tags, resolved_tgt_tags = self.resolve_lang_code(a3_src, a3_tgt)         ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `safe_load`

Occurrences: 2

Context: ...esults.index(x[:-4]))             metadata = yaml.safe_load(open(p / ymls[0]))             metadata.update(se...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `save_dir`

Occurrences: 10

Context: ...      recent one.     """      def __init__(self, save_dir="marian_converted"):         assert Path(DEFAULT_...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `short_src`

Occurrences: 2

Context: ...name']} that doesn't appear to be a pair"         short_src = self.alpha3_to_alpha2.get(long_pair[0], long_pa...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `short_tgt`

Occurrences: 2

Context: ...to_alpha2.get(long_pair[0], long_pair[0])         short_tgt = self.alpha3_to_alpha2.get(long_pair[1], long_pa...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `source_languages`

Occurrences: 1

Context: ...     "hf_name": model_dict["_name"],             "source_languages": s,             "target_languages": t,          ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `src_constituents`

Occurrences: 1

Context: ...gs = l2front_matter(lang_tags)          metadata["src_constituents"] = list(GROUP_MEMBERS[a3_src][1])         metada...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `src_multilingual`

Occurrences: 4

Context: ...g_tags = dedup(a2_src_tags + a2_tgt_tags)         src_multilingual, tgt_multilingual = (len(a2_src_tags) > 1), (len(...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `src_tags`

Occurrences: 2

Context: ..._code(self, src, tgt) -> tuple[str, str]:         src_tags = self.get_tags(src, self.tag2name[src])         ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `sub_dir`

Occurrences: 4

Context: ...       print(metadata)             return         sub_dir = self.model_card_dir / model_dict["_hf_model_id"...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `target_languages`

Occurrences: 1

Context: ...,             "source_languages": s,             "target_languages": t,             "opus_readme_url": f"{model_dir_...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `tatoeba_ids`

Occurrences: 2

Context: ...ame[key] = value[0]      def convert_models(self, tatoeba_ids, dry_run=False):         models_to_convert = [sel...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `test_set_url`

Occurrences: 1

Context: ... tqdm(models_to_convert):  # k, prepro, download, test_set_url in tqdm(model_list):             if "SentencePiec...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `tgt_constituents`

Occurrences: 1

Context: ... list(GROUP_MEMBERS[a3_src][1])         metadata["tgt_constituents"] = list(GROUP_MEMBERS[a3_tgt][1])         metada...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `tgt_multilingual`

Occurrences: 5

Context: ...src_tags + a2_tgt_tags)         src_multilingual, tgt_multilingual = (len(a2_src_tags) > 1), (len(a2_tgt_tags) > 1) ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `tgt_tags`

Occurrences: 2

Context: ... = self.get_tags(src, self.tag2name[src])         tgt_tags = self.get_tags(tgt, self.tag2name[tgt])         ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `this_score_table`

Occurrences: 3

Context: ...():             if "scores" in k:                 this_score_table = f"* {k}\n|Test set|score|\n|---|---|\n"        ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...ort re from pathlib import Path  import yaml from tqdm import tqdm  from transformers.models.marian.conv...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `transformers.models.marian.convert_marian_to_pytorch`

Occurrences: 1

Context: ...ort Path  import yaml from tqdm import tqdm  from transformers.models.marian.convert_marian_to_pytorch import (     FRONT_MATTER_TEMPLATE,     convert, ...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `url_to_name`

Occurrences: 2

Context: ...    p = Path(repo_path) / model_name          def url_to_name(url):             return url.split("/")[-1].split...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `wget`

Occurrences: 2

Context: ..._PATH).parent.mkdir(exist_ok=True)         import wget         from huggingface_hub import hf_hub_downlo...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `write_model_card`

Occurrences: 2

Context: ...st_dir / f"opus-mt-{pair_name}")             self.write_model_card(model, dry_run=dry_run)      def expand_group_to_...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

### `yaml`

Occurrences: 3

Context: ...ort os import re from pathlib import Path  import yaml from tqdm import tqdm  from transformers.models.m...

[View in documentation](convert_marian_tatoeba_to_pytorch.py_docs.md)

