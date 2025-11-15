# Keywords: hub.py

**File**: `src/transformers/utils/hub.py`
**Keywords extracted**: 187

---

## Keyword Index

### `CommitOperationAdd`

Occurrences: 3

Context: ...uggingface_hub import (     _CACHED_NO_EXIST,     CommitOperationAdd,     ModelCard,     ModelCardData,     constants,...

[View in documentation](hub.py_docs.md)

### `ConnectError`

Occurrences: 1

Context: ...f ConnectionError         raise     except (httpx.ConnectError, httpx.TimeoutException, OfflineModeIsEnabled):  ...

[View in documentation](hub.py_docs.md)

### `ConnectionError`

Occurrences: 1

Context: ...         # Actually raise for those subclasses of ConnectionError         raise     except (httpx.ConnectError, htt...

[View in documentation](hub.py_docs.md)

### `DownloadKwargs`

Occurrences: 1

Context: ...__name__)  # pylint: disable=invalid-name   class DownloadKwargs(TypedDict, total=False):     cache_dir: str | os....

[View in documentation](hub.py_docs.md)

### `EntryNotFoundError`

Occurrences: 7

Context: ... http_get from huggingface_hub.utils import (     EntryNotFoundError,     GatedRepoError,     HfHubHTTPError,     Loca...

[View in documentation](hub.py_docs.md)

### `FeatureExtractor`

Occurrences: 1

Context: ...it_message = "Upload tokenizer"             elif "FeatureExtractor" in self.__class__.__name__:                 comm...

[View in documentation](hub.py_docs.md)

### `FutureWarning`

Occurrences: 4

Context: ...ransformers. Use `HF_HOME` instead.",             FutureWarning,         )   S3_BUCKET_PREFIX = "https://s3.amazo...

[View in documentation](hub.py_docs.md)

### `GatedRepoError`

Occurrences: 5

Context: ...ce_hub.utils import (     EntryNotFoundError,     GatedRepoError,     HfHubHTTPError,     LocalEntryNotFoundError,...

[View in documentation](hub.py_docs.md)

### `HfApi`

Occurrences: 1

Context: ...hentication token, obtained with `huggingface_hub.HfApi.login` method. Will default to the stored token. ...

[View in documentation](hub.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](hub.py_docs.md)

### `LocalEntryNotFoundError`

Occurrences: 3

Context: ...rror,     GatedRepoError,     HfHubHTTPError,     LocalEntryNotFoundError,     OfflineModeIsEnabled,     RepositoryNotFound...

[View in documentation](hub.py_docs.md)

### `ModelCard`

Occurrences: 3

Context: ...    _CACHED_NO_EXIST,     CommitOperationAdd,     ModelCard,     ModelCardData,     constants,     create_bra...

[View in documentation](hub.py_docs.md)

### `ModelCardData`

Occurrences: 2

Context: ...EXIST,     CommitOperationAdd,     ModelCard,     ModelCardData,     constants,     create_branch,     create_com...

[View in documentation](hub.py_docs.md)

### `NetworkError`

Occurrences: 1

Context: ...cept (HfHubHTTPError, OfflineModeIsEnabled, httpx.NetworkError):             pass  # offline mode, internet down...

[View in documentation](hub.py_docs.md)

### `OfflineModeIsEnabled`

Occurrences: 3

Context: ... HfHubHTTPError,     LocalEntryNotFoundError,     OfflineModeIsEnabled,     RepositoryNotFoundError,     RevisionNotFoun...

[View in documentation](hub.py_docs.md)

### `Path`

Occurrences: 8

Context: ...rom concurrent import futures from pathlib import Path from typing import TypedDict from urllib.parse im...

[View in documentation](hub.py_docs.md)

### `PathLike`

Occurrences: 11

Context: ...(TypedDict, total=False):     cache_dir: str | os.PathLike | None     force_download: bool     proxies: dict...

[View in documentation](hub.py_docs.md)

### `PermissionError`

Occurrences: 2

Context: ..."             ) from e         elif isinstance(e, PermissionError):             raise OSError(                 f"Pe...

[View in documentation](hub.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ...data.      For the description of each arg, see [`PreTrainedModel.from_pretrained`]. `index_filename` is the full p...

[View in documentation](hub.py_docs.md)

### `ProxyError`

Occurrences: 1

Context: ...           timeout=10,         )     except httpx.ProxyError:         # Actually raise for those subclasses of...

[View in documentation](hub.py_docs.md)

### `PushInProgress`

Occurrences: 1

Context: ....append(model_tag)      return model_card   class PushInProgress:     """     Internal class to keep track of a pu...

[View in documentation](hub.py_docs.md)

### `PushToHubMixin`

Occurrences: 1

Context: ...to cache         return has_file_in_cache   class PushToHubMixin:     """     A Mixin containing the functionality...

[View in documentation](hub.py_docs.md)

### `REGEX_COMMIT_HASH`

Occurrences: 2

Context: ...ache, ) from huggingface_hub.file_download import REGEX_COMMIT_HASH, http_get from huggingface_hub.utils import (    ...

[View in documentation](hub.py_docs.md)

### `RepositoryNotFoundError`

Occurrences: 4

Context: ...EntryNotFoundError,     OfflineModeIsEnabled,     RepositoryNotFoundError,     RevisionNotFoundError,     build_hf_headers,...

[View in documentation](hub.py_docs.md)

### `RevisionNotFoundError`

Occurrences: 4

Context: ...neModeIsEnabled,     RepositoryNotFoundError,     RevisionNotFoundError,     build_hf_headers,     get_session,     hf_ra...

[View in documentation](hub.py_docs.md)

### `TimeoutException`

Occurrences: 1

Context: ...      raise     except (httpx.ConnectError, httpx.TimeoutException, OfflineModeIsEnabled):         return has_file_i...

[View in documentation](hub.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ...tures from pathlib import Path from typing import TypedDict from urllib.parse import urlparse from uuid impor...

[View in documentation](hub.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ..."             ) from e         elif isinstance(e, ValueError):             raise OSError(f"{e}") from e       ...

[View in documentation](hub.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...contain multiple `Future` jobs).     """      def __init__(self, jobs: futures.Future | None = None) -> None...

[View in documentation](hub.py_docs.md)

### `__version__`

Occurrences: 2

Context: ...ession,     hf_raise_for_status, )  from . import __version__, logging from .generic import working_or_temp_dir...

[View in documentation](hub.py_docs.md)

### `_create_repo`

Occurrences: 2

Context: ...a model or tokenizer to the hub.     """      def _create_repo(         self,         repo_id: str,         priv...

[View in documentation](hub.py_docs.md)

### `_get_cache_file_to_return`

Occurrences: 3

Context: ...ESOLVE_ENDPOINT + "/api/telemetry/examples"   def _get_cache_file_to_return(     path_or_repo_id: str,     full_filename: str...

[View in documentation](hub.py_docs.md)

### `_get_files_timestamps`

Occurrences: 2

Context: ...xist_ok=True)         return url.repo_id      def _get_files_timestamps(self, working_dir: str | os.PathLike):         ""...

[View in documentation](hub.py_docs.md)

### `_upload_modified_files`

Occurrences: 2

Context: ...r, f)) for f in os.listdir(working_dir)}      def _upload_modified_files(         self,         working_dir: str | os.Path...

[View in documentation](hub.py_docs.md)

### `account_id`

Occurrences: 2

Context: ...ted_dataparallel_enabled" in sagemaker_params     account_id = os.getenv("TRAINING_JOB_ARN").split(":")[4] if ...

[View in documentation](hub.py_docs.md)

### `additional_chat_templates`

Occurrences: 2

Context: ...FILE = "chat_template.jinja" CHAT_TEMPLATE_DIR = "additional_chat_templates"   logger = logging.get_logger(__name__)  # pylin...

[View in documentation](hub.py_docs.md)

### `all_checkpoint_keys`

Occurrences: 1

Context: ...etadata = index["metadata"]     sharded_metadata["all_checkpoint_keys"] = list(index["weight_map"].keys())     sharded_...

[View in documentation](hub.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...                 path_or_repo_id,                 allow_patterns=full_filenames,                 repo_type=repo_ty...

[View in documentation](hub.py_docs.md)

### `as_posix`

Occurrences: 1

Context: ..._hash     resolved_file = str(Path(resolved_file).as_posix())     search = re.search(r"snapshots/([^/]+)/", ...

[View in documentation](hub.py_docs.md)

### `build_hf_headers`

Occurrences: 2

Context: ...toryNotFoundError,     RevisionNotFoundError,     build_hf_headers,     get_session,     hf_raise_for_status, )  fro...

[View in documentation](hub.py_docs.md)

### `cache`

Occurrences: 24

Context: ... Hub utilities: utilities related to download and cache models """  import json import os import re impor...

[View in documentation](hub.py_docs.md)

### `cache_dir`

Occurrences: 29

Context: ...class DownloadKwargs(TypedDict, total=False):     cache_dir: str | os.PathLike | None     force_download: boo...

[View in documentation](hub.py_docs.md)

### `cached_file`

Occurrences: 3

Context: ...EX_COMMIT_HASH.match(commit_hash) else None   def cached_file(     path_or_repo_id: str | os.PathLike,     file...

[View in documentation](hub.py_docs.md)

### `cached_filenames`

Occurrences: 2

Context: ...thing from cache,     # or download the files     cached_filenames = cached_files(         pretrained_model_name_or_...

[View in documentation](hub.py_docs.md)

### `cached_files`

Occurrences: 3

Context: ..., "pytorch_model.bin")     ```     """     file = cached_files(path_or_repo_id=path_or_repo_id, filenames=[filen...

[View in documentation](hub.py_docs.md)

### `cached_path`

Occurrences: 2

Context: ...s best to also make a HEAD call (if allowed).     cached_path = try_to_load_from_cache(         repo_id=path_or...

[View in documentation](hub.py_docs.md)

### `cancel`

Occurrences: 2

Context: ...e(self):         futures.wait(self.jobs)      def cancel(self) -> None:         self.jobs = [             ...

[View in documentation](hub.py_docs.md)

### `card_data`

Occurrences: 2

Context: ...l card has been automatically generated."         card_data = ModelCardData(tags=[] if tags is None else tags...

[View in documentation](hub.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...maker, )   LEGACY_PROCESSOR_CHAT_TEMPLATE_FILE = "chat_template.json" CHAT_TEMPLATE_FILE = "chat_template.jinja" ...

[View in documentation](hub.py_docs.md)

### `commit_description`

Occurrences: 7

Context: ...lse,         revision: str | None = None,         commit_description: str | None = None,     ):         """         Up...

[View in documentation](hub.py_docs.md)

### `commit_hash`

Occurrences: 7

Context: ...e     revision: str | None     subfolder: str     commit_hash: str | None   _is_offline_mode = huggingface_hub....

[View in documentation](hub.py_docs.md)

### `commit_message`

Occurrences: 14

Context: ...      files_timestamps: dict[str, float],         commit_message: str | None = None,         token: bool | str | N...

[View in documentation](hub.py_docs.md)

### `concurrent`

Occurrences: 1

Context: ...e import sys import tempfile import warnings from concurrent import futures from pathlib import Path from typi...

[View in documentation](hub.py_docs.md)

### `convert_file_size_to_int`

Occurrences: 2

Context: ...scription=commit_description,             )   def convert_file_size_to_int(size: int | str):     """     Converts a size exp...

[View in documentation](hub.py_docs.md)

### `create_and_tag_model_card`

Occurrences: 2

Context: ...l card and eventually tag it         model_card = create_and_tag_model_card(             repo_id, tags, token=token, ignore_m...

[View in documentation](hub.py_docs.md)

### `create_branch`

Occurrences: 2

Context: ... ModelCard,     ModelCardData,     constants,     create_branch,     create_commit,     create_repo,     hf_hub_d...

[View in documentation](hub.py_docs.md)

### `create_commit`

Occurrences: 3

Context: ...elCardData,     constants,     create_branch,     create_commit,     create_repo,     hf_hub_download,     hf_hub...

[View in documentation](hub.py_docs.md)

### `create_pr`

Occurrences: 8

Context: ...         token: bool | str | None = None,         create_pr: bool = False,         revision: str | None = Non...

[View in documentation](hub.py_docs.md)

### `create_repo`

Occurrences: 2

Context: ...stants,     create_branch,     create_commit,     create_repo,     hf_hub_download,     hf_hub_url,     list_re...

[View in documentation](hub.py_docs.md)

### `default_cache_path`

Occurrences: 2

Context: ...s.getenv("XDG_CACHE_HOME", "~/.cache"), "torch")) default_cache_path = constants.default_cache_path  # Determine defau...

[View in documentation](hub.py_docs.md)

### `define_sagemaker_information`

Occurrences: 2

Context: ...  return parsed.scheme in ("http", "https")   def define_sagemaker_information():     try:         instance_data = httpx.get(os....

[View in documentation](hub.py_docs.md)

### `deprecated_kwargs`

Occurrences: 8

Context: ... True,     _commit_hash: str | None = None,     **deprecated_kwargs, ) -> str | None:     """     Tries to locate sev...

[View in documentation](hub.py_docs.md)

### `dlc_container_used`

Occurrences: 3

Context: ...ron["ECS_CONTAINER_METADATA_URI"]).json()         dlc_container_used = instance_data["Image"]         dlc_tag = instan...

[View in documentation](hub.py_docs.md)

### `dlc_tag`

Occurrences: 3

Context: ...c_container_used = instance_data["Image"]         dlc_tag = instance_data["Image"].split(":")[1]     except...

[View in documentation](hub.py_docs.md)

### `download_url`

Occurrences: 1

Context: ...e resolved_files      return resolved_files   def download_url(url, proxies=None):     """     Downloads a given...

[View in documentation](hub.py_docs.md)

### `environment_variables`

Occurrences: 1

Context: ...ingface.co/docs/huggingface_hub/package_reference/environment_variables. # # In code, use `HF_HUB_CACHE` as the default c...

[View in documentation](hub.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...po(repo_id=repo_id, token=token, private=private, exist_ok=True)         return url.repo_id      def _get_fi...

[View in documentation](hub.py_docs.md)

### `existing_files`

Occurrences: 8

Context: ...]      path_or_repo_id = str(path_or_repo_id)     existing_files = []     for filename in full_filenames:         ...

[View in documentation](hub.py_docs.md)

### `extract_commit_hash`

Occurrences: 1

Context: ...      ua += "; " + user_agent     return ua   def extract_commit_hash(resolved_file: str | None, commit_hash: str | Non...

[View in documentation](hub.py_docs.md)

### `file_counter`

Occurrences: 4

Context: ...dir = str(cache_dir)      existing_files = []     file_counter = 0     if _commit_hash is not None and not force...

[View in documentation](hub.py_docs.md)

### `file_download`

Occurrences: 1

Context: ...   try_to_load_from_cache, ) from huggingface_hub.file_download import REGEX_COMMIT_HASH, http_get from huggingfa...

[View in documentation](hub.py_docs.md)

### `files_timestamps`

Occurrences: 6

Context: ... str | os.PathLike,         repo_id: str,         files_timestamps: dict[str, float],         commit_message: str | ...

[View in documentation](hub.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...token, user_agent=http_user_agent()),             follow_redirects=False,             timeout=10,         )     exce...

[View in documentation](hub.py_docs.md)

### `force_download`

Occurrences: 12

Context: ...lse):     cache_dir: str | os.PathLike | None     force_download: bool     proxies: dict[str, str] | None     loca...

[View in documentation](hub.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...aded.     """     warnings.warn(         f"Using `from_pretrained` with the url of a file (here {url}) is deprecate...

[View in documentation](hub.py_docs.md)

### `from_template`

Occurrences: 1

Context: ...me="transformers")         model_card = ModelCard.from_template(card_data, model_description=model_description)  ...

[View in documentation](hub.py_docs.md)

### `full_filename`

Occurrences: 2

Context: ...che_file_to_return(     path_or_repo_id: str,     full_filename: str,     cache_dir: str | Path | None = None,   ...

[View in documentation](hub.py_docs.md)

### `full_filenames`

Occurrences: 9

Context: ...subfolder = ""      # Add folder to filenames     full_filenames = [os.path.join(subfolder, file) for file in file...

[View in documentation](hub.py_docs.md)

### `futures`

Occurrences: 3

Context: ...t tempfile import warnings from concurrent import futures from pathlib import Path from typing import Typed...

[View in documentation](hub.py_docs.md)

### `get_checkpoint_shard_files`

Occurrences: 1

Context: ...nteger followed by the unit, e.g., '5GB'.")   def get_checkpoint_shard_files(     pretrained_model_name_or_path,     index_fil...

[View in documentation](hub.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... = "additional_chat_templates"   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name   class...

[View in documentation](hub.py_docs.md)

### `get_session`

Occurrences: 2

Context: ... RevisionNotFoundError,     build_hf_headers,     get_session,     hf_raise_for_status, )  from . import __vers...

[View in documentation](hub.py_docs.md)

### `get_torch_version`

Occurrences: 2

Context: ...port_utils import (     ENV_VARS_TRUE_VALUES,     get_torch_version,     is_torch_available,     is_training_run_on_s...

[View in documentation](hub.py_docs.md)

### `has_file`

Occurrences: 1

Context: ...rl, f, proxies=proxies)     return tmp_file   def has_file(     path_or_repo: str | os.PathLike,     filenam...

[View in documentation](hub.py_docs.md)

### `has_file_in_cache`

Occurrences: 4

Context: ...repo_type,         cache_dir=cache_dir,     )     has_file_in_cache = isinstance(cached_path, str)      # If local_fi...

[View in documentation](hub.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...e_branch,     create_commit,     create_repo,     hf_hub_download,     hf_hub_url,     list_repo_tree,     snapshot...

[View in documentation](hub.py_docs.md)

### `hf_hub_url`

Occurrences: 2

Context: ...commit,     create_repo,     hf_hub_download,     hf_hub_url,     list_repo_tree,     snapshot_download,     t...

[View in documentation](hub.py_docs.md)

### `hf_raise_for_status`

Occurrences: 2

Context: ...Error,     build_hf_headers,     get_session,     hf_raise_for_status, )  from . import __version__, logging from .gene...

[View in documentation](hub.py_docs.md)

### `http_get`

Occurrences: 2

Context: ...gface_hub.file_download import REGEX_COMMIT_HASH, http_get from huggingface_hub.utils import (     EntryNotF...

[View in documentation](hub.py_docs.md)

### `http_user_agent`

Occurrences: 3

Context: ...count_id,     }     return sagemaker_object   def http_user_agent(user_agent: dict | str | None = None) -> str:    ...

[View in documentation](hub.py_docs.md)

### `httpx`

Occurrences: 6

Context: ...se import urlparse from uuid import uuid4  import httpx import huggingface_hub from huggingface_hub impor...

[View in documentation](hub.py_docs.md)

### `huggingface_hub`

Occurrences: 7

Context: ...parse from uuid import uuid4  import httpx import huggingface_hub from huggingface_hub import (     _CACHED_NO_EXIS...

[View in documentation](hub.py_docs.md)

### `huggingface_hub.file_download`

Occurrences: 1

Context: ...shot_download,     try_to_load_from_cache, ) from huggingface_hub.file_download import REGEX_COMMIT_HASH, http_get from huggingfa...

[View in documentation](hub.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ..._download import REGEX_COMMIT_HASH, http_get from huggingface_hub.utils import (     EntryNotFoundError,     GatedRepoErr...

[View in documentation](hub.py_docs.md)

### `ignore_metadata_errors`

Occurrences: 8

Context: ...-finetuned-bert")         ```         """         ignore_metadata_errors = deprecated_kwargs.pop("ignore_metadata_errors",...

[View in documentation](hub.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ng from .generic import working_or_temp_dir from .import_utils import (     ENV_VARS_TRUE_VALUES,     get_torch_...

[View in documentation](hub.py_docs.md)

### `index_filename`

Occurrences: 5

Context: ...ard_files(     pretrained_model_name_or_path,     index_filename,     cache_dir=None,     force_download=False,   ...

[View in documentation](hub.py_docs.md)

### `instance_data`

Occurrences: 3

Context: ... define_sagemaker_information():     try:         instance_data = httpx.get(os.environ["ECS_CONTAINER_METADATA_UR...

[View in documentation](hub.py_docs.md)

### `int_size`

Occurrences: 9

Context: ...**10)     if size.upper().endswith("GB"):         int_size = int(size[:-2]) * (10**9)         return int_siz...

[View in documentation](hub.py_docs.md)

### `is_ci`

Occurrences: 1

Context: ...upper() in ENV_VARS_TRUE_VALUES:         ua += "; is_ci/true"     if isinstance(user_agent, dict):       ...

[View in documentation](hub.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ..._dir, CHAT_TEMPLATE_DIR)     if not templates_dir.is_dir():         return []     return [entry.stem for e...

[View in documentation](hub.py_docs.md)

### `is_done`

Occurrences: 1

Context: ...self.jobs = [] if jobs is None else jobs      def is_done(self):         return all(job.done() for job in s...

[View in documentation](hub.py_docs.md)

### `is_file`

Occurrences: 1

Context: ...tem for entry in templates_dir.iterdir() if entry.is_file() and entry.name.endswith(".jinja")]   def is_rem...

[View in documentation](hub.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ... = huggingface_hub.constants.HF_HUB_OFFLINE   def is_offline_mode():     return _is_offline_mode   torch_cache_home...

[View in documentation](hub.py_docs.md)

### `is_remote_url`

Occurrences: 1

Context: ...s_file() and entry.name.endswith(".jinja")]   def is_remote_url(url_or_filename):     parsed = urlparse(url_or_fi...

[View in documentation](hub.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... ENV_VARS_TRUE_VALUES,     get_torch_version,     is_torch_available,     is_training_run_on_sagemaker, )   LEGACY_PRO...

[View in documentation](hub.py_docs.md)

### `is_training_run_on_sagemaker`

Occurrences: 2

Context: ...   get_torch_version,     is_torch_available,     is_training_run_on_sagemaker, )   LEGACY_PROCESSOR_CHAT_TEMPLATE_FILE = "chat_...

[View in documentation](hub.py_docs.md)

### `json`

Occurrences: 7

Context: ... related to download and cache models """  import json import os import re import sys import tempfile im...

[View in documentation](hub.py_docs.md)

### `library_name`

Occurrences: 1

Context: ... ModelCardData(tags=[] if tags is None else tags, library_name="transformers")         model_card = ModelCard.fr...

[View in documentation](hub.py_docs.md)

### `list_repo_templates`

Occurrences: 1

Context: ...       return resolved_file     return None   def list_repo_templates(     repo_id: str,     *,     local_files_only: b...

[View in documentation](hub.py_docs.md)

### `list_repo_tree`

Occurrences: 2

Context: ...te_repo,     hf_hub_download,     hf_hub_url,     list_repo_tree,     snapshot_download,     try_to_load_from_cach...

[View in documentation](hub.py_docs.md)

### `local`

Occurrences: 15

Context: ...own, the method will list jinja template from the local cache - if any.     """      if not local_files_o...

[View in documentation](hub.py_docs.md)

### `local_files_only`

Occurrences: 21

Context: ...load: bool     proxies: dict[str, str] | None     local_files_only: bool     token: str | bool | None     revision: ...

[View in documentation](hub.py_docs.md)

### `max_shard_size`

Occurrences: 4

Context: ...         token: bool | str | None = None,         max_shard_size: int | str | None = "5GB",         create_pr: boo...

[View in documentation](hub.py_docs.md)

### `missing_entries`

Occurrences: 5

Context: ...nd _raise_exceptions_for_missing_entries:         missing_entries = [original for original, resolved in zip(full_fi...

[View in documentation](hub.py_docs.md)

### `model_card`

Occurrences: 10

Context: ...ew empty model card and eventually tag it         model_card = create_and_tag_model_card(             repo_id,...

[View in documentation](hub.py_docs.md)

### `model_description`

Occurrences: 3

Context: ... create a simple model card from template         model_description = "This is the model card of a 🤗 transformers mod...

[View in documentation](hub.py_docs.md)

### `model_id`

Occurrences: 2

Context: ..._CO_PREFIX = HUGGINGFACE_CO_RESOLVE_ENDPOINT + "/{model_id}/resolve/{revision}/{filename}" HUGGINGFACE_CO_EX...

[View in documentation](hub.py_docs.md)

### `model_tag`

Occurrences: 3

Context: ...            model_card.data.tags = []         for model_tag in tags:             if model_tag not in model_ca...

[View in documentation](hub.py_docs.md)

### `model_weights_file`

Occurrences: 2

Context: ...oad a model weight from the Hub and cache it.     model_weights_file = cached_file("google-bert/bert-base-uncased", "p...

[View in documentation](hub.py_docs.md)

### `modified_files`

Occurrences: 5

Context: ...age = f"Upload {self.__class__.__name__}"         modified_files = [             f             for f in os.listdir...

[View in documentation](hub.py_docs.md)

### `object_class`

Occurrences: 2

Context: ...      ```python         from transformers import {object_class}          {object} = {object_class}.from_pretrain...

[View in documentation](hub.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...gs,     ) -> str:         """         Upload the {object_files} to the 🤗 Model Hub.          Parameters:        ...

[View in documentation](hub.py_docs.md)

### `package_reference`

Occurrences: 1

Context: ...page: https://huggingface.co/docs/huggingface_hub/package_reference/environment_variables. # # In code, use `HF_HUB_C...

[View in documentation](hub.py_docs.md)

### `path_in_repo`

Occurrences: 3

Context: ...           revision=revision,                     path_in_repo=CHAT_TEMPLATE_DIR,                     recursive=...

[View in documentation](hub.py_docs.md)

### `path_or_fileobj`

Occurrences: 2

Context: ...  CommitOperationAdd(                             path_or_fileobj=os.path.join(working_dir, file, f), path_in_repo=...

[View in documentation](hub.py_docs.md)

### `path_or_repo`

Occurrences: 12

Context: ...):             The name of the file to locate in `path_or_repo`.         cache_dir (`str` or `os.PathLike`, *opt...

[View in documentation](hub.py_docs.md)

### `path_or_repo_id`

Occurrences: 28

Context: ...ry/examples"   def _get_cache_file_to_return(     path_or_repo_id: str,     full_filename: str,     cache_dir: str ...

[View in documentation](hub.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...port warnings from concurrent import futures from pathlib import Path from typing import TypedDict from url...

[View in documentation](hub.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 8

Context: ...., '5GB'.")   def get_checkpoint_shard_files(     pretrained_model_name_or_path,     index_filename,     cache_dir=None,     forc...

[View in documentation](hub.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...            revision=revision,         )      def push_to_hub(         self,         repo_id: str,         use_...

[View in documentation](hub.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: ...e = cached_file("google-bert/bert-base-uncased", "pytorch_model.bin")     ```     """     file = cached_files(pat...

[View in documentation](hub.py_docs.md)

### `repo_id`

Occurrences: 55

Context: ...le     return None   def list_repo_templates(     repo_id: str,     *,     local_files_only: bool,     revi...

[View in documentation](hub.py_docs.md)

### `repo_name`

Occurrences: 1

Context: ...dir = repo_id             else:                 # repo_name: use it as repo_id                 repo_id = repo...

[View in documentation](hub.py_docs.md)

### `repo_path`

Occurrences: 1

Context: ....path.isdir(repo_path_or_name):                 # repo_path: infer repo_id from the path                 repo...

[View in documentation](hub.py_docs.md)

### `repo_path_or_name`

Occurrences: 10

Context: ...args.pop("ignore_metadata_errors", False)         repo_path_or_name = deprecated_kwargs.pop("repo_path_or_name", None...

[View in documentation](hub.py_docs.md)

### `repo_type`

Occurrences: 18

Context: ...None = None,     revision: str | None = None,     repo_type: str | None = None, ):     # We try to see if we ...

[View in documentation](hub.py_docs.md)

### `repo_url`

Occurrences: 12

Context: ...         token: bool | str | None = None,         repo_url: str | None = None,         organization: str | N...

[View in documentation](hub.py_docs.md)

### `resolved_file`

Occurrences: 16

Context: ...if we have a cached version (not up to date):     resolved_file = try_to_load_from_cache(         path_or_repo_id...

[View in documentation](hub.py_docs.md)

### `resolved_files`

Occurrences: 13

Context: ...can find all files correctly in the cache         resolved_files = [             _get_cache_file_to_return(path_or...

[View in documentation](hub.py_docs.md)

### `runs_distributed_training`

Occurrences: 2

Context: ...loads(os.getenv("SM_FRAMEWORK_PARAMS", "{}"))     runs_distributed_training = "sagemaker_distributed_dataparallel_enabled" in...

[View in documentation](hub.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ...= "5GB",         create_pr: bool = False,         safe_serialization: bool = True,         revision: str | None = None...

[View in documentation](hub.py_docs.md)

### `sagemaker_distributed_dataparallel_enabled`

Occurrences: 1

Context: ..._PARAMS", "{}"))     runs_distributed_training = "sagemaker_distributed_dataparallel_enabled" in sagemaker_params     account_id = os.getenv("...

[View in documentation](hub.py_docs.md)

### `sagemaker_object`

Occurrences: 2

Context: ...f "TRAINING_JOB_ARN" in os.environ else None      sagemaker_object = {         "sm_framework": os.getenv("SM_FRAMEWO...

[View in documentation](hub.py_docs.md)

### `sagemaker_params`

Occurrences: 2

Context: ...container_used = None         dlc_tag = None      sagemaker_params = json.loads(os.getenv("SM_FRAMEWORK_PARAMS", "{}...

[View in documentation](hub.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...)              # Save all files.             self.save_pretrained(                 work_dir,                 max_sh...

[View in documentation](hub.py_docs.md)

### `session_id`

Occurrences: 1

Context: ...s/{__version__}; python/{sys.version.split()[0]}; session_id/{SESSION_ID}"     if is_torch_available():       ...

[View in documentation](hub.py_docs.md)

### `shard_filenames`

Occurrences: 5

Context: ...) as f:         index = json.loads(f.read())      shard_filenames = sorted(set(index["weight_map"].values()))     s...

[View in documentation](hub.py_docs.md)

### `sharded_metadata`

Occurrences: 5

Context: ...s = sorted(set(index["weight_map"].values()))     sharded_metadata = index["metadata"]     sharded_metadata["all_che...

[View in documentation](hub.py_docs.md)

### `sm_account_id`

Occurrences: 1

Context: ...m_deep_learning_container_tag": dlc_tag,         "sm_account_id": account_id,     }     return sagemaker_object  ...

[View in documentation](hub.py_docs.md)

### `sm_deep_learning_container`

Occurrences: 1

Context: ...ed_training": runs_distributed_training,         "sm_deep_learning_container": dlc_container_used,         "sm_deep_learning_c...

[View in documentation](hub.py_docs.md)

### `sm_deep_learning_container_tag`

Occurrences: 1

Context: ...learning_container": dlc_container_used,         "sm_deep_learning_container_tag": dlc_tag,         "sm_account_id": account_id,  ...

[View in documentation](hub.py_docs.md)

### `sm_distributed_training`

Occurrences: 1

Context: ...ber_cpu": os.getenv("SM_NUM_CPUS", "0"),         "sm_distributed_training": runs_distributed_training,         "sm_deep_lea...

[View in documentation](hub.py_docs.md)

### `sm_framework`

Occurrences: 1

Context: ...iron else None      sagemaker_object = {         "sm_framework": os.getenv("SM_FRAMEWORK_MODULE", None),        ...

[View in documentation](hub.py_docs.md)

### `sm_number_cpu`

Occurrences: 1

Context: ...ber_gpu": os.getenv("SM_NUM_GPUS", "0"),         "sm_number_cpu": os.getenv("SM_NUM_CPUS", "0"),         "sm_dist...

[View in documentation](hub.py_docs.md)

### `sm_number_gpu`

Occurrences: 1

Context: ..._region": os.getenv("AWS_REGION", None),         "sm_number_gpu": os.getenv("SM_NUM_GPUS", "0"),         "sm_numb...

[View in documentation](hub.py_docs.md)

### `sm_region`

Occurrences: 1

Context: ... os.getenv("SM_FRAMEWORK_MODULE", None),         "sm_region": os.getenv("AWS_REGION", None),         "sm_numb...

[View in documentation](hub.py_docs.md)

### `snapshot_dir`

Occurrences: 2

Context: ...l files      # check local files     try:         snapshot_dir = snapshot_download(             repo_id=repo_id,...

[View in documentation](hub.py_docs.md)

### `snapshot_download`

Occurrences: 5

Context: ...download,     hf_hub_url,     list_repo_tree,     snapshot_download,     try_to_load_from_cache, ) from huggingface_h...

[View in documentation](hub.py_docs.md)

### `status_code`

Occurrences: 1

Context: ...fHubHTTPError as e:                 if e.response.status_code == 403 and create_pr:                     # If we...

[View in documentation](hub.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...import json import os import re import sys import tempfile import warnings from concurrent import futures fr...

[View in documentation](hub.py_docs.md)

### `template`

Occurrences: 4

Context: ...| bool | None = None, ) -> list[str]:     """List template files from a repo.      A template is a jinja fil...

[View in documentation](hub.py_docs.md)

### `templates_dir`

Occurrences: 3

Context: ...l repo means no local files         return []     templates_dir = Path(snapshot_dir, CHAT_TEMPLATE_DIR)     if no...

[View in documentation](hub.py_docs.md)

### `them`

Occurrences: 4

Context: ...s in a local folder and repo, downloads and cache them if necessary.      Args:         path_or_repo_id ...

[View in documentation](hub.py_docs.md)

### `tmp_fd`

Occurrences: 2

Context: ...mporary file).",         FutureWarning,     )     tmp_fd, tmp_file = tempfile.mkstemp()     with os.fdopen...

[View in documentation](hub.py_docs.md)

### `tmp_file`

Occurrences: 2

Context: ...file).",         FutureWarning,     )     tmp_fd, tmp_file = tempfile.mkstemp()     with os.fdopen(tmp_fd, "...

[View in documentation](hub.py_docs.md)

### `torch_cache_home`

Occurrences: 1

Context: ... is_offline_mode():     return _is_offline_mode   torch_cache_home = os.getenv("TORCH_HOME", os.path.join(os.getenv(...

[View in documentation](hub.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...th basic info about a request.     """     ua = f"transformers/{__version__}; python/{sys.version.split()[0]}; s...

[View in documentation](hub.py_docs.md)

### `transformers_modules`

Occurrences: 1

Context: ..., "modules")) TRANSFORMERS_DYNAMIC_MODULE_NAME = "transformers_modules" SESSION_ID = uuid4().hex  # Add deprecation warn...

[View in documentation](hub.py_docs.md)

### `try_to_load_from_cache`

Occurrences: 4

Context: ...l,     list_repo_tree,     snapshot_download,     try_to_load_from_cache, ) from huggingface_hub.file_download import REGE...

[View in documentation](hub.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rent import futures from pathlib import Path from typing import TypedDict from urllib.parse import urlpars...

[View in documentation](hub.py_docs.md)

### `url_or_filename`

Occurrences: 2

Context: ...ntry.name.endswith(".jinja")]   def is_remote_url(url_or_filename):     parsed = urlparse(url_or_filename)     retu...

[View in documentation](hub.py_docs.md)

### `urllib.parse`

Occurrences: 1

Context: ...lib import Path from typing import TypedDict from urllib.parse import urlparse from uuid import uuid4  import ht...

[View in documentation](hub.py_docs.md)

### `urlparse`

Occurrences: 2

Context: ... typing import TypedDict from urllib.parse import urlparse from uuid import uuid4  import httpx import huggi...

[View in documentation](hub.py_docs.md)

### `use_temp_dir`

Occurrences: 6

Context: ..._hub(         self,         repo_id: str,         use_temp_dir: bool | None = None,         commit_message: str ...

[View in documentation](hub.py_docs.md)

### `user_agent`

Occurrences: 16

Context: ...    return sagemaker_object   def http_user_agent(user_agent: dict | str | None = None) -> str:     """     Fo...

[View in documentation](hub.py_docs.md)

### `uuid`

Occurrences: 1

Context: ... TypedDict from urllib.parse import urlparse from uuid import uuid4  import httpx import huggingface_hub...

[View in documentation](hub.py_docs.md)

### `uuid4`

Occurrences: 2

Context: ...rom urllib.parse import urlparse from uuid import uuid4  import httpx import huggingface_hub from hugging...

[View in documentation](hub.py_docs.md)

### `wait_until_done`

Occurrences: 1

Context: ...urn all(job.done() for job in self.jobs)      def wait_until_done(self):         futures.wait(self.jobs)      def c...

[View in documentation](hub.py_docs.md)

### `warnings`

Occurrences: 7

Context: ...rt os import re import sys import tempfile import warnings from concurrent import futures from pathlib impor...

[View in documentation](hub.py_docs.md)

### `weight_map`

Occurrences: 4

Context: ....read())      shard_filenames = sorted(set(index["weight_map"].values()))     sharded_metadata = index["metada...

[View in documentation](hub.py_docs.md)

### `work_dir`

Occurrences: 5

Context: ...ng_dir=working_dir, use_temp_dir=use_temp_dir) as work_dir:             files_timestamps = self._get_files_t...

[View in documentation](hub.py_docs.md)

### `working_dir`

Occurrences: 20

Context: ... url.repo_id      def _get_files_timestamps(self, working_dir: str | os.PathLike):         """         Returns ...

[View in documentation](hub.py_docs.md)

### `working_or_temp_dir`

Occurrences: 2

Context: ... import __version__, logging from .generic import working_or_temp_dir from .import_utils import (     ENV_VARS_TRUE_VAL...

[View in documentation](hub.py_docs.md)

### `your_token`

Occurrences: 2

Context: ...h login` or by passing "                 "`token=<your_token>`"             ) from e         elif isinstance(e...

[View in documentation](hub.py_docs.md)

