# Keywords: fetch_hub_objects_for_ci.py

**File**: `utils/fetch_hub_objects_for_ci.py`
**Keywords extracted**: 57

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...alTokenizer              from transformers import AutoTokenizer             from transformers.tokenization_mistra...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `MistralCommonTokenizer`

Occurrences: 2

Context: ...m transformers.tokenization_mistral_common import MistralCommonTokenizer              repo_id = "hf-internal-testing/names...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `MistralTokenizer`

Occurrences: 3

Context: ...m mistral_common.tokens.tokenizers.mistral import MistralTokenizer              from transformers import AutoTokeniz...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `RequestException`

Occurrences: 1

Context: ...: {filename}")         except requests.exceptions.RequestException as e:             print(f"Error downloading {file...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `TestMistralCommonTokenizer`

Occurrences: 1

Context: ... # For `tests/test_tokenization_mistral_common.py:TestMistralCommonTokenizer`, which eventually calls         # `mistral_commo...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `URLs`

Occurrences: 1

Context: ...r.from_hf_hub(repo_id)      # Download files from URLs to local directory     for url in URLS_FOR_TESTIN...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `_run_pipeline_tests`

Occurrences: 2

Context: ..._download  from transformers.testing_utils import _run_pipeline_tests, _run_staging from transformers.utils.import_util...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `asr_dummy`

Occurrences: 1

Context: ..._type="dataset")          hf_hub_download("Narsil/asr_dummy", filename="hindi.ogg", repo_type="dataset")     ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `bcn_weather`

Occurrences: 1

Context: ...internal-testing/dummy-audio-samples/resolve/main/bcn_weather.mp3",     "https://huggingface.co/datasets/hf-int...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `bool_masked_pos`

Occurrences: 1

Context: ...="hf-internal-testing/bool-masked-pos", filename="bool_masked_pos.pt")         hf_hub_download(             repo_id...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...               f.writelines(response.iter_content(chunk_size=8192))             print(f"Successfully downloade...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `coco_sample`

Occurrences: 1

Context: ...ets/huggingface/documentation-images/resolve/main/coco_sample.png",     "https://huggingface.co/datasets/huggin...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `datasets`

Occurrences: 16

Context: ...nd-New-York-Bay.jpg",     "https://huggingface.co/datasets/hf-internal-testing/dummy-audio-samples/resolve/m...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `download_tokenizer_from_hf_hub`

Occurrences: 1

Context: ...        # `mistral_common.tokens.tokenizers.utils.download_tokenizer_from_hf_hub` which (probably) doesn't have the cache.        ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...="hf-internal-testing/spaghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"         )         hf_hu...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `example_pdf`

Occurrences: 1

Context: ...elsr/example-pdf", repo_type="dataset", filename="example_pdf.png")         hf_hub_download(             repo_i...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...ownload(             repo_id="hf-internal-testing/fixtures_docvqa",             filename="nougat_pdf.png",         ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `fixtures_image_utils`

Occurrences: 1

Context: ...   _ = datasets.load_dataset("hf-internal-testing/fixtures_image_utils", split="test", revision="refs/pr/1")         _ =...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `fixtures_videos`

Occurrences: 2

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_videos/resolve/main/tennis.mp4",     "https://huggingfac...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `from_hf_hub`

Occurrences: 2

Context: ..._pretrained(repo_id)             MistralTokenizer.from_hf_hub(repo_id)              repo_id = "mistralai/Voxtra...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...-3.1-24B-Instruct-2503"             AutoTokenizer.from_pretrained(repo_id, tokenizer_type="mistral")             Mi...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `hf_hub_download`

Occurrences: 34

Context: ...t os  import requests from huggingface_hub import hf_hub_download, snapshot_download  from transformers.testing_uti...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...import os  import requests from huggingface_hub import hf_hub_download, snapshot_download  from t...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `images_test`

Occurrences: 3

Context: ...ttps://huggingface.co/datasets/raushan-testing-hf/images_test/resolve/main/picsum_237_200x300.jpg",     "https:...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...eline_tests, _run_staging from transformers.utils.import_utils import is_mistral_common_available   URLS_FOR_TES...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `is_mistral_common_available`

Occurrences: 2

Context: ...aging from transformers.utils.import_utils import is_mistral_common_available   URLS_FOR_TESTING_DATA = [     "http://images.co...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `is_staging_test`

Occurrences: 1

Context: ... this repo. is never used in a test decorated by `is_staging_test`.     if not _run_staging:         if not os.path...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `iter_content`

Occurrences: 1

Context: ..."wb") as f:                 f.writelines(response.iter_content(chunk_size=8192))             print(f"Successfull...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...   _ = datasets.load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         _ = datase...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ts:         import datasets          _ = datasets.load_dataset("hf-internal-testing/librispeech_asr_dummy", "cle...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `local_dir`

Occurrences: 1

Context: ...tiny-random-custom-architecture",                 local_dir="tiny-random-custom-architecture",             ) ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `mistral_common`

Occurrences: 2

Context: ...mmonTokenizer`, which eventually calls         # `mistral_common.tokens.tokenizers.utils.download_tokenizer_from_h...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `mistral_common.tokens.tokenizers.mistral`

Occurrences: 1

Context: ...f is_mistral_common_available():             from mistral_common.tokens.tokenizers.mistral import MistralTokenizer              from transfo...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `nougat_pdf`

Occurrences: 1

Context: ...l-testing/fixtures_docvqa",             filename="nougat_pdf.png",             repo_type="dataset",           ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `oneformer_demo`

Occurrences: 1

Context: ...set",         )         hf_hub_download("shi-labs/oneformer_demo", "ade20k_panoptic.json", repo_type="dataset")   ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `perception_lm_test_images`

Occurrences: 1

Context: ...   hf_hub_download(             repo_id="shumingh/perception_lm_test_images",             filename="14496_0.PNG",            ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `perception_lm_test_videos`

Occurrences: 1

Context: ...   hf_hub_download(             repo_id="shumingh/perception_lm_test_videos",             filename="GUWR5TyiY-M_000012_000022...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `raise_for_status`

Occurrences: 1

Context: ...quests.get(url, stream=True)             response.raise_for_status()              with open(filename, "wb") as f:   ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `repo_id`

Occurrences: 39

Context: ...revision="refs/pr/1")         _ = hf_hub_download(repo_id="nateraw/video-demo", filename="archery.mp4", rep...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `repo_name`

Occurrences: 1

Context: ...epo_id = "hf-internal-testing/namespace-mistralai-repo_name-Mistral-Small-3.1-24B-Instruct-2503"             ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `repo_type`

Occurrences: 31

Context: ..._id="nateraw/video-demo", filename="archery.mp4", repo_type="dataset")          hf_hub_download("Narsil/asr_d...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `requests`

Occurrences: 3

Context: ...import os  import requests from huggingface_hub import hf_hub_download, snap...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `return_url_if_not_found`

Occurrences: 3

Context: ...n/tiny_video.mp4", ]   def url_to_local_path(url, return_url_if_not_found=True):     filename = url.split("/")[-1]      if ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `sample_audio`

Occurrences: 2

Context: ...dio-spectogram-transformer-checkpoint", filename="sample_audio.flac", repo_type="dataset"         )         hf_h...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ests from huggingface_hub import hf_hub_download, snapshot_download  from transformers.testing_utils import _run_pipe...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `test_tokenization_mistral_common`

Occurrences: 1

Context: ...rchitecture",             )          # For `tests/test_tokenization_mistral_common.py:TestMistralCommonTokenizer`, which eventually ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ub_download, snapshot_download  from transformers.testing_utils import _run_pipeline_tests, _run_staging from tra...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `tiny_video`

Occurrences: 2

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4",     "https://thumbs.dreamstime.com/b/golden...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `tokenization_mistral_common`

Occurrences: 1

Context: ...mport AutoTokenizer             from transformers.tokenization_mistral_common import MistralCommonTokenizer              repo_i...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `tokenizer_type`

Occurrences: 1

Context: ...           AutoTokenizer.from_pretrained(repo_id, tokenizer_type="mistral")             MistralCommonTokenizer.fro...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...b import hf_hub_download, snapshot_download  from transformers.testing_utils import _run_pipeline_tests, _run_st...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...b import hf_hub_download, snapshot_download  from transformers.testing_utils import _run_pipeline_tests, _run_staging from tra...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `transformers.tokenization_mistral_common`

Occurrences: 1

Context: ...ransformers import AutoTokenizer             from transformers.tokenization_mistral_common import MistralCommonTokenizer              repo_i...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...ils import _run_pipeline_tests, _run_staging from transformers.utils.import_utils import is_mistral_common_available   URLS_FOR_TES...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `two_dogs`

Occurrences: 1

Context: ...ce.co/microsoft/kosmos-2-patch14-224/resolve/main/two_dogs.jpg",     "https://llava-vl.github.io/static/imag...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...videos-test/resolve/main/tiny_video.mp4", ]   def url_to_local_path(url, return_url_if_not_found=True):     filename ...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

### `video_demo`

Occurrences: 1

Context: ...po_id="raushan-testing-hf/videos-test", filename="video_demo.npy", repo_type="dataset")         hf_hub_downloa...

[View in documentation](fetch_hub_objects_for_ci.py_docs.md)

