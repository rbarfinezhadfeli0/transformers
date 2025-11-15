# Keywords: download_glue_data.py

**File**: `utils/download_glue_data.py`
**Keywords extracted**: 35

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...asks   def main(arguments):     parser = argparse.ArgumentParser()     parser.add_argument("--data_dir", help="dir...

[View in documentation](download_glue_data.py_docs.md)

### `GoogleAccessId`

Occurrences: 1

Context: ...sentations.appspot.com/tsvsWithoutLabels%2FAX.tsv?GoogleAccessId=firebase-adminsdk-0khhl@mtl-sentence-representati...

[View in documentation](download_glue_data.py_docs.md)

### `SentEval`

Occurrences: 3

Context: ...RPC. You can either use the version hosted by the SentEval team, which is already tokenized, or you can down...

[View in documentation](download_glue_data.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ot os.path.isfile(mrpc_train_file):         raise ValueError(f"Train data not found at {mrpc_train_file}")    ...

[View in documentation](download_glue_data.py_docs.md)

### `ZipFile`

Occurrences: 1

Context: ...ieve(TASK2PATH[task], data_file)     with zipfile.ZipFile(data_file) as zip_ref:         zip_ref.extractall...

[View in documentation](download_glue_data.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--data_dir", help="directory to save data to", t...

[View in documentation](download_glue_data.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...* hosting the extracted data. Hooray! """  import argparse import os import sys import urllib.request import...

[View in documentation](download_glue_data.py_docs.md)

### `data_dir`

Occurrences: 14

Context: ...phrase_test.txt"   def download_and_extract(task, data_dir):     print(f"Downloading and extracting {task}.....

[View in documentation](download_glue_data.py_docs.md)

### `data_fh`

Occurrences: 6

Context: ...        open(mrpc_train_file, encoding="utf8") as data_fh,         open(os.path.join(mrpc_dir, "train.tsv")...

[View in documentation](download_glue_data.py_docs.md)

### `data_file`

Occurrences: 6

Context: ...rint(f"Downloading and extracting {task}...")     data_file = f"{task}.zip"     urllib.request.urlretrieve(TA...

[View in documentation](download_glue_data.py_docs.md)

### `dev_fh`

Occurrences: 3

Context: ...in(mrpc_dir, "dev.tsv"), "w", encoding="utf8") as dev_fh,     ):         header = data_fh.readline()      ...

[View in documentation](download_glue_data.py_docs.md)

### `dev_ids`

Occurrences: 5

Context: ...trieve(TASK2PATH["MRPC"], os.path.join(mrpc_dir, "dev_ids.tsv"))      dev_ids = []     with open(os.path.jo...

[View in documentation](download_glue_data.py_docs.md)

### `download_and_extract`

Occurrences: 2

Context: ...eval/senteval_data/msr_paraphrase_test.txt"   def download_and_extract(task, data_dir):     print(f"Downloading and extr...

[View in documentation](download_glue_data.py_docs.md)

### `download_diagnostic`

Occurrences: 2

Context: ...d1, id2, s1, s2))     print("\tCompleted!")   def download_diagnostic(data_dir):     print("Downloading and extracting ...

[View in documentation](download_glue_data.py_docs.md)

### `format_mrpc`

Occurrences: 2

Context: ...remove(data_file)     print("\tCompleted!")   def format_mrpc(data_dir, path_to_data):     print("Processing MR...

[View in documentation](download_glue_data.py_docs.md)

### `get_tasks`

Occurrences: 2

Context: ..._file)     print("\tCompleted!")     return   def get_tasks(task_names):     task_names = task_names.split(",...

[View in documentation](download_glue_data.py_docs.md)

### `glue_data`

Occurrences: 1

Context: ...p="directory to save data to", type=str, default="glue_data")     parser.add_argument(         "--tasks", hel...

[View in documentation](download_glue_data.py_docs.md)

### `ids_fh`

Occurrences: 2

Context: ...oin(mrpc_dir, "dev_ids.tsv"), encoding="utf8") as ids_fh:         for row in ids_fh:             dev_ids.a...

[View in documentation](download_glue_data.py_docs.md)

### `mrpc_dir`

Occurrences: 10

Context: ...ath_to_data):     print("Processing MRPC...")     mrpc_dir = os.path.join(data_dir, "MRPC")     if not os.pa...

[View in documentation](download_glue_data.py_docs.md)

### `mrpc_test_file`

Occurrences: 6

Context: ...path_to_data, "msr_paraphrase_train.txt")         mrpc_test_file = os.path.join(path_to_data, "msr_paraphrase_test...

[View in documentation](download_glue_data.py_docs.md)

### `mrpc_train_file`

Occurrences: 6

Context: ...  os.mkdir(mrpc_dir)     if path_to_data:         mrpc_train_file = os.path.join(path_to_data, "msr_paraphrase_trai...

[View in documentation](download_glue_data.py_docs.md)

### `msr_paraphrase_test`

Occurrences: 4

Context: ...91F9EAFF4B1B8BCE8F21B20B1B61 | tr -d $'\r' > MRPC/msr_paraphrase_test.txt rm MRPC/_* rm MSRParaphraseCorpus.msi  1/30/1...

[View in documentation](download_glue_data.py_docs.md)

### `msr_paraphrase_text`

Occurrences: 1

Context: ...extracted MRPC data, msr_paraphrase_train.txt and msr_paraphrase_text.txt",         type=str,         default="",     )...

[View in documentation](download_glue_data.py_docs.md)

### `msr_paraphrase_train`

Occurrences: 5

Context: ...3DBE877E4DB192D17C0256E90F1D | tr -d $'\r' > MRPC/msr_paraphrase_train.txt cat MRPC/_D7B391F9EAFF4B1B8BCE8F21B20B1B61 | ...

[View in documentation](download_glue_data.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...=str,         default="",     )     args = parser.parse_args(arguments)      if not os.path.isdir(args.data_di...

[View in documentation](download_glue_data.py_docs.md)

### `path_to_data`

Occurrences: 4

Context: ...print("\tCompleted!")   def format_mrpc(data_dir, path_to_data):     print("Processing MRPC...")     mrpc_dir = ...

[View in documentation](download_glue_data.py_docs.md)

### `path_to_mrpc`

Occurrences: 2

Context: ...t="all"     )     parser.add_argument(         "--path_to_mrpc",         help="path to directory containing extr...

[View in documentation](download_glue_data.py_docs.md)

### `senteval_data`

Occurrences: 2

Context: ..._TRAIN = "https://dl.fbaipublicfiles.com/senteval/senteval_data/msr_paraphrase_train.txt" MRPC_TEST = "https://dl...

[View in documentation](download_glue_data.py_docs.md)

### `task_name`

Occurrences: 4

Context: ... = TASKS     else:         tasks = []         for task_name in task_names:             if task_name not in TA...

[View in documentation](download_glue_data.py_docs.md)

### `task_names`

Occurrences: 5

Context: ... print("\tCompleted!")     return   def get_tasks(task_names):     task_names = task_names.split(",")     if "...

[View in documentation](download_glue_data.py_docs.md)

### `test_fh`

Occurrences: 3

Context: ...n(mrpc_dir, "test.tsv"), "w", encoding="utf8") as test_fh,     ):         header = data_fh.readline()      ...

[View in documentation](download_glue_data.py_docs.md)

### `train_fh`

Occurrences: 3

Context: ...(mrpc_dir, "train.tsv"), "w", encoding="utf8") as train_fh,         open(os.path.join(mrpc_dir, "dev.tsv"), ...

[View in documentation](download_glue_data.py_docs.md)

### `urllib.request`

Occurrences: 6

Context: ... """  import argparse import os import sys import urllib.request import zipfile   TASKS = ["CoLA", "SST", "MRPC", ...

[View in documentation](download_glue_data.py_docs.md)

### `zip_ref`

Occurrences: 2

Context: ...data_file)     with zipfile.ZipFile(data_file) as zip_ref:         zip_ref.extractall(data_dir)     os.remo...

[View in documentation](download_glue_data.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...import os import sys import urllib.request import zipfile   TASKS = ["CoLA", "SST", "MRPC", "QQP", "STS", "...

[View in documentation](download_glue_data.py_docs.md)

