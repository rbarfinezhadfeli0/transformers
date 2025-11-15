# Keywords: extract_warnings.py

**File**: `utils/extract_warnings.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...  return values.split(",")      parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](extract_warnings.py_docs.md)

### `DeprecationWarning`

Occurrences: 1

Context: ...d_argument(         "--targets",         default="DeprecationWarning,UserWarning,FutureWarning",         type=list_str...

[View in documentation](extract_warnings.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...,         default="DeprecationWarning,UserWarning,FutureWarning",         type=list_str,         help="Comma-sepa...

[View in documentation](extract_warnings.py_docs.md)

### `GitHub`

Occurrences: 3

Context: ...orkflow_run_id", type=str, required=True, help="A GitHub Actions workflow run id.")     parser.add_argumen...

[View in documentation](extract_warnings.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ... "--targets",         default="DeprecationWarning,UserWarning,FutureWarning",         type=list_str,         he...

[View in documentation](extract_warnings.py_docs.md)

### `ZipFile`

Occurrences: 1

Context: ...)     else:         try:             with zipfile.ZipFile(artifact_path) as z:                 for filename...

[View in documentation](extract_warnings.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument("--workflow_run_id", type=str, required=True, hel...

[View in documentation](extract_warnings.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import os import time import zipfile ...

[View in documentation](extract_warnings.py_docs.md)

### `artifact_dir`

Occurrences: 3

Context: ...  return selected_warnings   def extract_warnings(artifact_dir, targets):     """Extract warnings from all artif...

[View in documentation](extract_warnings.py_docs.md)

### `artifact_path`

Occurrences: 5

Context: ...me__)   def extract_warnings_from_single_artifact(artifact_path, targets):     """Extract warnings from a downloa...

[View in documentation](extract_warnings.py_docs.md)

### `artifacts`

Occurrences: 9

Context: ...True,         help="Where to store the downloaded artifacts and other result files.",     )     parser.add_ar...

[View in documentation](extract_warnings.py_docs.md)

### `download_artifact`

Occurrences: 2

Context: ...port zipfile  from get_ci_error_statistics import download_artifact, get_artifacts_links  from transformers import lo...

[View in documentation](extract_warnings.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...F-8") as fp:             json.dump(artifacts, fp, ensure_ascii=False, indent=4)          # download artifacts   ...

[View in documentation](extract_warnings.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ss     else:         os.makedirs(args.output_dir, exist_ok=True)          # get download links         artif...

[View in documentation](extract_warnings.py_docs.md)

### `extract_warnings`

Occurrences: 2

Context: ...            )      return selected_warnings   def extract_warnings(artifact_dir, targets):     """Extract warnings f...

[View in documentation](extract_warnings.py_docs.md)

### `extract_warnings_from_single_artifact`

Occurrences: 2

Context: ...ing   logger = logging.get_logger(__name__)   def extract_warnings_from_single_artifact(artifact_path, targets):     """Extract warnings ...

[View in documentation](extract_warnings.py_docs.md)

### `file_path`

Occurrences: 3

Context: ...ilename in os.listdir(artifact_path):             file_path = os.path.join(artifact_path, filename)          ...

[View in documentation](extract_warnings.py_docs.md)

### `from_gh`

Occurrences: 6

Context: ...rip()                 buffer.append(line)      if from_gh:         for filename in os.listdir(artifact_path...

[View in documentation](extract_warnings.py_docs.md)

### `get_artifacts_links`

Occurrences: 2

Context: ...get_ci_error_statistics import download_artifact, get_artifacts_links  from transformers import logging   logger = logg...

[View in documentation](extract_warnings.py_docs.md)

### `get_ci_error_statistics`

Occurrences: 1

Context: ...t json import os import time import zipfile  from get_ci_error_statistics import download_artifact, get_artifacts_links  fr...

[View in documentation](extract_warnings.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...om transformers import logging   logger = logging.get_logger(__name__)   def extract_warnings_from_single_arti...

[View in documentation](extract_warnings.py_docs.md)

### `json`

Occurrences: 5

Context: ...import argparse import json import os import time import zipfile  from get_ci...

[View in documentation](extract_warnings.py_docs.md)

### `list_str`

Occurrences: 2

Context: ...ed_warnings   if __name__ == "__main__":      def list_str(values):         return values.split(",")      pa...

[View in documentation](extract_warnings.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ct, get_artifacts_links  from transformers import logging   logger = logging.get_logger(__name__)   def ext...

[View in documentation](extract_warnings.py_docs.md)

### `output_dir`

Occurrences: 6

Context: ...low run id.")     parser.add_argument(         "--output_dir",         type=str,         required=True,       ...

[View in documentation](extract_warnings.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...gs from its artifacts.",     )      args = parser.parse_args()      from_gh = args.from_gh     if from_gh:    ...

[View in documentation](extract_warnings.py_docs.md)

### `parse_line`

Occurrences: 3

Context: ...elected_warnings = set()     buffer = []      def parse_line(fp):         for line in fp:             if isins...

[View in documentation](extract_warnings.py_docs.md)

### `selected_warnings`

Occurrences: 12

Context: ...rom a downloaded artifact (in .zip format)"""     selected_warnings = set()     buffer = []      def parse_line(fp): ...

[View in documentation](extract_warnings.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...dd_argument(         "--from_gh",         action="store_true",         help="If running from a GitHub action w...

[View in documentation](extract_warnings.py_docs.md)

### `time`

Occurrences: 2

Context: ...import argparse import json import os import time import zipfile  from get_ci_error_statistics impo...

[View in documentation](extract_warnings.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...port download_artifact, get_artifacts_links  from transformers import logging   logger = logging.get_logger(__na...

[View in documentation](extract_warnings.py_docs.md)

### `workflow_run_id`

Occurrences: 2

Context: ... # Required parameters     parser.add_argument("--workflow_run_id", type=str, required=True, help="A GitHub Actions...

[View in documentation](extract_warnings.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...argparse import json import os import time import zipfile  from get_ci_error_statistics import download_art...

[View in documentation](extract_warnings.py_docs.md)

