# Keywords: safetensors_conversion.py

**File**: `src/transformers/safetensors_conversion.py`
**Keywords extracted**: 38

---

## Keyword Index

### `Discussion`

Occurrences: 2

Context: ...ptional  import httpx from huggingface_hub import Discussion, HfApi, get_repo_discussions  from .utils import ...

[View in documentation](safetensors_conversion.py_docs.md)

### `HfApi`

Occurrences: 4

Context: ...ort httpx from huggingface_hub import Discussion, HfApi, get_repo_discussions  from .utils import cached_...

[View in documentation](safetensors_conversion.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...from typing import Optional  import httpx from huggingface_hub import Discuss...

[View in documentation](safetensors_conversion.py_docs.md)

### `auto_conversion`

Occurrences: 1

Context: ...  sha = f"refs/pr/{pr.num}"      return sha   def auto_conversion(pretrained_model_name_or_path: str, ignore_errors...

[View in documentation](safetensors_conversion.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ..., HfApi, get_repo_discussions  from .utils import cached_file, http_user_agent, logging   logger = logging.get_...

[View in documentation](safetensors_conversion.py_docs.md)

### `cached_file_kwargs`

Occurrences: 7

Context: ...th: str, ignore_errors_during_conversion=False, **cached_file_kwargs):     try:         api = HfApi(token=cached_file_...

[View in documentation](safetensors_conversion.py_docs.md)

### `commit_id`

Occurrences: 2

Context: ...= api.list_repo_commits(model_id, token=token)[0].commit_id     for discussion in get_repo_discussions(repo_i...

[View in documentation](safetensors_conversion.py_docs.md)

### `event_id`

Occurrences: 3

Context: ...url, follow_redirects=True, json=data).json()     event_id = result["event_id"]      with httpx.stream("GET"...

[View in documentation](safetensors_conversion.py_docs.md)

### `file_exists`

Occurrences: 1

Context: ...e PR         # description.         sharded = api.file_exists(             pretrained_model_name_or_path,      ...

[View in documentation](safetensors_conversion.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...rivate, token]}      result = httpx.post(sse_url, follow_redirects=True, json=data).json()     event_id = result["ev...

[View in documentation](safetensors_conversion.py_docs.md)

### `get_conversion_pr_reference`

Occurrences: 2

Context: ...ning(f"Error during conversion: {repr(e)}")   def get_conversion_pr_reference(api: HfApi, model_id: str, **kwargs):     private...

[View in documentation](safetensors_conversion.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...file, http_user_agent, logging   logger = logging.get_logger(__name__)   def previous_pr(api: HfApi, model_id:...

[View in documentation](safetensors_conversion.py_docs.md)

### `get_repo_discussions`

Occurrences: 2

Context: ...px from huggingface_hub import Discussion, HfApi, get_repo_discussions  from .utils import cached_file, http_user_agent,...

[View in documentation](safetensors_conversion.py_docs.md)

### `git_reference`

Occurrences: 1

Context: ...i.list_repo_commits(model_id, revision=discussion.git_reference, token=token)              if main_commit == comm...

[View in documentation](safetensors_conversion.py_docs.md)

### `http_user_agent`

Occurrences: 2

Context: ...repo_discussions  from .utils import cached_file, http_user_agent, logging   logger = logging.get_logger(__name__) ...

[View in documentation](safetensors_conversion.py_docs.md)

### `httpx`

Occurrences: 3

Context: ...from typing import Optional  import httpx from huggingface_hub import Discussion, HfApi, ge...

[View in documentation](safetensors_conversion.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...from typing import Optional  import httpx from huggingface_hub import Discussion, HfApi, get_repo_discussions  f...

[View in documentation](safetensors_conversion.py_docs.md)

### `ignore_errors_during_conversion`

Occurrences: 2

Context: ...to_conversion(pretrained_model_name_or_path: str, ignore_errors_during_conversion=False, **cached_file_kwargs):     try:         ap...

[View in documentation](safetensors_conversion.py_docs.md)

### `is_pull_request`

Occurrences: 1

Context: ...le and discussion.status == "open" and discussion.is_pull_request:             commits = api.list_repo_commits(mode...

[View in documentation](safetensors_conversion.py_docs.md)

### `iter_lines`

Occurrences: 1

Context: ..._connection):         for line in _sse_connection.iter_lines():             line = line.decode()             i...

[View in documentation](safetensors_conversion.py_docs.md)

### `list_repo_commits`

Occurrences: 2

Context: ... -> Optional["Discussion"]:     main_commit = api.list_repo_commits(model_id, token=token)[0].commit_id     for discu...

[View in documentation](safetensors_conversion.py_docs.md)

### `main_commit`

Occurrences: 2

Context: ...: str, token: str) -> Optional["Discussion"]:     main_commit = api.list_repo_commits(model_id, token=token)[0]...

[View in documentation](safetensors_conversion.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...et_logger(__name__)   def previous_pr(api: HfApi, model_id: str, pr_title: str, token: str) -> Optional["Dis...

[View in documentation](safetensors_conversion.py_docs.md)

### `model_info`

Occurrences: 1

Context: ...fApi, model_id: str, **kwargs):     private = api.model_info(model_id).private      logger.info("Attempting to...

[View in documentation](safetensors_conversion.py_docs.md)

### `pr_title`

Occurrences: 5

Context: ...e__)   def previous_pr(api: HfApi, model_id: str, pr_title: str, token: str) -> Optional["Discussion"]:     ...

[View in documentation](safetensors_conversion.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...r/{pr.num}"      return sha   def auto_conversion(pretrained_model_name_or_path: str, ignore_errors_during_conversion=False, **ca...

[View in documentation](safetensors_conversion.py_docs.md)

### `previous_pr`

Occurrences: 3

Context: ...ing   logger = logging.get_logger(__name__)   def previous_pr(api: HfApi, model_id: str, pr_title: str, token: ...

[View in documentation](safetensors_conversion.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...PR. The repo does not appear to have a file named pytorch_model.bin or model.safetensors."             "If you ar...

[View in documentation](safetensors_conversion.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...mit_id     for discussion in get_repo_discussions(repo_id=model_id, token=token):         if discussion.tit...

[View in documentation](safetensors_conversion.py_docs.md)

### `resolved_archive_file`

Occurrences: 2

Context: ...son" if sharded else "model.safetensors"          resolved_archive_file = cached_file(pretrained_model_name_or_path, file...

[View in documentation](safetensors_conversion.py_docs.md)

### `safetensors_convert_space_url`

Occurrences: 2

Context: ...vert .bin model on the fly to safetensors.")      safetensors_convert_space_url = "https://safetensors-convert.hf.space"     sse_...

[View in documentation](safetensors_conversion.py_docs.md)

### `spawn_conversion`

Occurrences: 2

Context: ...          return discussion     return None   def spawn_conversion(token: str, private: bool, model_id: str):     lo...

[View in documentation](safetensors_conversion.py_docs.md)

### `sse_connection`

Occurrences: 2

Context: ...h httpx.stream("GET", f"{sse_url}/{event_id}") as sse_connection:         try:             logger.debug("Spawning ...

[View in documentation](safetensors_conversion.py_docs.md)

### `sse_url`

Occurrences: 3

Context: ..._url = "https://safetensors-convert.hf.space"     sse_url = f"{safetensors_convert_space_url}/call/run"    ...

[View in documentation](safetensors_conversion.py_docs.md)

### `start`

Occurrences: 2

Context: ...safetensors_convert_space_url}/call/run"      def start(_sse_connection):         for line in _sse_connec...

[View in documentation](safetensors_conversion.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import httpx from huggingface_hu...

[View in documentation](safetensors_conversion.py_docs.md)

### `use_safetensors`

Occurrences: 1

Context: ...           "If you are loading with variant, use `use_safetensors=False` to load the original model."         )    ...

[View in documentation](safetensors_conversion.py_docs.md)

