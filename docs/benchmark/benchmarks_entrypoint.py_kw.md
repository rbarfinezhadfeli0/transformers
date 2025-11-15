# Keywords: benchmarks_entrypoint.py

**File**: `benchmark/benchmarks_entrypoint.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...e benchmarking CLI.     """     parser = argparse.ArgumentParser(description="CLI for benchmarking the huggingface...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `DataFrame`

Occurrences: 10

Context: ...roper schemas             self.benchmarks_df = pd.DataFrame(                 columns=[                     "b...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `DataFrames`

Occurrences: 5

Context: ...      # For CSV export - store all data in pandas DataFrames (only if CSV collection is enabled)         if se...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...(dict, Json)     PSYCOPG2_AVAILABLE = True except ImportError:     PSYCOPG2_AVAILABLE = False   class ImportMod...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `ImportModuleException`

Occurrences: 3

Context: ...portError:     PSYCOPG2_AVAILABLE = False   class ImportModuleException(Exception):     pass   class MetricsRecorder:    ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `Json`

Occurrences: 2

Context: ... register_adapter     from psycopg2.extras import Json      register_adapter(dict, Json)     PSYCOPG2_AV...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `MetricsRecorder`

Occurrences: 3

Context: ...mportModuleException(Exception):     pass   class MetricsRecorder:     def __init__(         self,         connecti...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ... logger.setLevel(logging.INFO)  handler = logging.StreamHandler(sys.stdout) handler.setLevel(logging.INFO) format...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ..._msg, global_metrics_recorder)             except TypeError:                 # Fall back to the old signature...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ption):     pass   class MetricsRecorder:     def __init__(         self,         connection,         logger...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `_create_summary`

Occurrences: 2

Context: ..."benchmark_summary_{timestamp}.csv")         self._create_summary(summary_file)         files_created.append(summar...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `_export_pandas_data`

Occurrences: 2

Context: ...    # Export using pandas DataFrames         self._export_pandas_data(output_dir, timestamp, files_created)          se...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...rking the huggingface/transformers.")      parser.add_argument(         "repository",         type=str,         ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import importlib.util import json import logging ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benches_folder_path`

Occurrences: 6

Context: ...= os.path.dirname(os.path.realpath(__file__))     benches_folder_path = os.path.join(benchmarks_folder_path, "benches")...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmark_id`

Occurrences: 27

Context: ...e(                 columns=[                     "benchmark_id",                     "repository",              ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmark_modules`

Occurrences: 6

Context: ...over all benchmark modules in benches/ folder     benchmark_modules = []      if os.path.exists(benches_folder_path):...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmark_results`

Occurrences: 3

Context: ...)      def export_to_csv(self, output_dir: str = "benchmark_results"):         """         Export all collected data ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmark_summary_`

Occurrences: 1

Context: ...        summary_file = os.path.join(output_dir, f"benchmark_summary_{timestamp}.csv")         self._create_summary(sum...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmarks_df`

Occurrences: 8

Context: ...y DataFrames with proper schemas             self.benchmarks_df = pd.DataFrame(                 columns=[        ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmarks_file`

Occurrences: 4

Context: ...s         """         # Export benchmarks         benchmarks_file = os.path.join(output_dir, f"benchmarks_{timestam...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `benchmarks_folder_path`

Occurrences: 2

Context: ... return recorder   if __name__ == "__main__":     benchmarks_folder_path = os.path.dirname(os.path.realpath(__file__))    ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `close`

Occurrences: 3

Context: ...summary_df)} records at {summary_file}")      def close(self):         if self.use_database and self.conn...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `collect_csv_data`

Occurrences: 9

Context: ... commit_id: str,         commit_msg: str,         collect_csv_data: bool = True,     ):         self.conn = connecti...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `collect_device_measurements`

Occurrences: 1

Context: ...str} mode)")         return benchmark_id      def collect_device_measurements(self, benchmark_id: str, cpu_util, mem_megabytes,...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `collect_model_measurements`

Occurrences: 1

Context: ...mem MBs: {gpu_mem_megabytes}]"         )      def collect_model_measurements(self, benchmark_id: str, measurements: dict[str, ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `commit_id`

Occurrences: 16

Context: ...    repository: str,         branch: str,         commit_id: str,         commit_msg: str,         collect_cs...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ...                "commit_id",                     "commit_message",                     "metadata",                ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `commit_msg`

Occurrences: 13

Context: ...     branch: str,         commit_id: str,         commit_msg: str,         collect_csv_data: bool = True,     ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `cpu_util`

Occurrences: 8

Context: ...aFrame(                 columns=["benchmark_id", "cpu_util", "mem_megabytes", "gpu_util", "gpu_mem_megabytes...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `cpu_util_count`

Occurrences: 2

Context: ...unt column to be more descriptive             if "cpu_util_count" in device_agg.columns:                 device_ag...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `create_database_connection`

Occurrences: 2

Context: ...ption(f"failed to load python module: {e}")   def create_database_connection():     """     Try to create a database connectio...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `create_global_metrics_recorder`

Occurrences: 2

Context: ...ning in CSV-only mode")         return None   def create_global_metrics_recorder(     repository: str, branch: str, commit_id: str...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `created_at`

Occurrences: 2

Context: ...                 "metadata",                     "created_at",                 ]             )             sel...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `csv_output_dir`

Occurrences: 4

Context: ...gs.commit_id, args.commit_msg, generate_csv, args.csv_output_dir   def import_from_path(module_name, file_path):  ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `datetime`

Occurrences: 6

Context: ...ort logging import os import sys import uuid from datetime import datetime  import pandas as pd   try:     f...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `device_agg`

Occurrences: 9

Context: ...len(self.device_measurements_df) > 0:             device_agg = (                 self.device_measurements_df.g...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `device_file`

Occurrences: 4

Context: ...}")          # Export device measurements         device_file = os.path.join(output_dir, f"device_measurements_...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `device_measurement_count`

Occurrences: 1

Context: ...g = device_agg.rename(columns={"cpu_util_count": "device_measurement_count"})              # Merge with summary             ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `device_measurements`

Occurrences: 1

Context: ...    cur.execute(                     "INSERT INTO device_measurements (benchmark_id, cpu_util, mem_megabytes, gpu_util,...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `device_measurements_`

Occurrences: 1

Context: ...         device_file = os.path.join(output_dir, f"device_measurements_{timestamp}.csv")         self.device_measurements...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `device_measurements_df`

Occurrences: 8

Context: ...                 ]             )             self.device_measurements_df = pd.DataFrame(                 columns=["benchma...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `exec_module`

Occurrences: 1

Context: ...modules[module_name] = module         spec.loader.exec_module(module)         return module     except Exceptio...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `export_to_csv`

Occurrences: 2

Context: ...chmark #{benchmark_id}: {measurements}")      def export_to_csv(self, output_dir: str = "benchmark_results"):    ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `failed_benchmarks`

Occurrences: 4

Context: ... generate_csv)      successful_benchmarks = 0     failed_benchmarks = 0      # Automatically discover all benchmark m...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...sv_output_dir   def import_from_path(module_name, file_path):     try:         spec = importlib.util.spec_fro...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `files_created`

Occurrences: 8

Context: ... datetime.now().strftime("%Y%m%d_%H%M%S")         files_created = []          # Export using pandas DataFrames   ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `first_compile_generate_time_secs`

Occurrences: 1

Context: ...me_to_next_token_mean_secs",                     "first_compile_generate_time_secs",                     "second_compile_generate_ti...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `first_eager_forward_pass_time_secs`

Occurrences: 1

Context: ...          "model_load_time",                     "first_eager_forward_pass_time_secs",                     "second_eager_forward_pass_...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `first_eager_generate_time_secs`

Occurrences: 1

Context: ...ger_forward_pass_time_secs",                     "first_eager_generate_time_secs",                     "second_eager_generate_time...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `fourth_compile_generate_time_secs`

Occurrences: 1

Context: ...compile_generate_time_secs",                     "fourth_compile_generate_time_secs",                 ]             )         else:  ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `generate_csv`

Occurrences: 8

Context: ...d by default, only enabled when --csv is used     generate_csv = args.csv      return args.repository, args.bran...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `global_metrics_recorder`

Occurrences: 4

Context: ...nts()      # Create a global metrics recorder     global_metrics_recorder = create_global_metrics_recorder(repository, bran...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `gpu_mem_megabytes`

Occurrences: 8

Context: ...rk_id", "cpu_util", "mem_megabytes", "gpu_util", "gpu_mem_megabytes", "time"]             )             self.model_me...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `gpu_util`

Occurrences: 8

Context: ...ns=["benchmark_id", "cpu_util", "mem_megabytes", "gpu_util", "gpu_mem_megabytes", "time"]             )     ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...rks_df = pd.concat([self.benchmarks_df, new_row], ignore_index=True)          mode_info = []         if self.use...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `import_from_path`

Occurrences: 3

Context: ...mmit_msg, generate_csv, args.csv_output_dir   def import_from_path(module_name, file_path):     try:         spec = ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `importlib.util`

Occurrences: 3

Context: ...tations under the License. import argparse import importlib.util import json import logging import os import sys i...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `initialise_benchmark`

Occurrences: 1

Context: ...       self.model_measurements_df = None      def initialise_benchmark(self, metadata: dict[str, str]) -> str:         "...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `json`

Occurrences: 2

Context: ...nse. import argparse import importlib.util import json import logging import os import sys import uuid f...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `logging`

Occurrences: 7

Context: ...argparse import importlib.util import json import logging import os import sys import uuid from datetime im...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `mem_megabytes`

Occurrences: 8

Context: ...            columns=["benchmark_id", "cpu_util", "mem_megabytes", "gpu_util", "gpu_mem_megabytes", "time"]       ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `metrics_recorder`

Occurrences: 1

Context: ...as an updated run_benchmark function that accepts metrics_recorder             try:                 # Try the new si...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `mode_info`

Occurrences: 5

Context: ...chmarks_df, new_row], ignore_index=True)          mode_info = []         if self.use_database:             mo...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `mode_str`

Occurrences: 2

Context: ...data:             mode_info.append("CSV")         mode_str = " + ".join(mode_info) if mode_info else "no sto...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model`

Occurrences: 6

Context: ... measurements: dict[str, float]):         # Store model measurements for CSV export (if enabled)         ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model_df`

Occurrences: 2

Context: ...model measurements to avoid conflicts             model_df = self.model_measurements_df.drop(columns=["time"...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model_file`

Occurrences: 4

Context: ...rt model measurements (already flattened)         model_file = os.path.join(output_dir, f"model_measurements_{...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model_load_time`

Occurrences: 1

Context: ...                     "time",                     "model_load_time",                     "first_eager_forward_pass_t...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model_measurements`

Occurrences: 1

Context: ...              """                     INSERT INTO model_measurements (                         benchmark_id,          ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model_measurements_`

Occurrences: 1

Context: ...)         model_file = os.path.join(output_dir, f"model_measurements_{timestamp}.csv")         self.model_measurements_...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `model_measurements_df`

Occurrences: 8

Context: ...egabytes", "time"]             )             self.model_measurements_df = pd.DataFrame(                 columns=[        ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `module_from_spec`

Occurrences: 1

Context: ..._name, file_path)         module = importlib.util.module_from_spec(spec)         sys.modules[module_name] = module  ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `module_name`

Occurrences: 10

Context: ...e_csv, args.csv_output_dir   def import_from_path(module_name, file_path):     try:         spec = importlib.ut...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `module_path`

Occurrences: 2

Context: ...    for module_name in benchmark_modules:         module_path = os.path.join(benches_folder_path, module_name) ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `new_row`

Occurrences: 6

Context: ...        # Add row to pandas DataFrame             new_row = pd.DataFrame(                 [                ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `output_dir`

Occurrences: 11

Context: ...d}: {measurements}")      def export_to_csv(self, output_dir: str = "benchmark_results"):         """         ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `pandas`

Occurrences: 11

Context: ...import uuid from datetime import datetime  import pandas as pd   try:     from psycopg2.extensions import ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...t: benchmark_results).",     )      args = parser.parse_args()      # CSV is disabled by default, only enabled...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `parse_arguments`

Occurrences: 2

Context: ...atter(formatter) logger.addHandler(handler)   def parse_arguments() -> tuple[str, str, str, str, bool, str]:     ""...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `psycopg2`

Occurrences: 5

Context: ...ort datetime  import pandas as pd   try:     from psycopg2.extensions import register_adapter     from psyco...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `psycopg2.extensions`

Occurrences: 1

Context: ...ort datetime  import pandas as pd   try:     from psycopg2.extensions import register_adapter     from psycopg2.extras ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `psycopg2.extras`

Occurrences: 1

Context: ...copg2.extensions import register_adapter     from psycopg2.extras import Json      register_adapter(dict, Json)    ...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `register_adapter`

Occurrences: 2

Context: ... as pd   try:     from psycopg2.extensions import register_adapter     from psycopg2.extras import Json      registe...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `reset_index`

Occurrences: 1

Context: ..._agg.columns]             device_agg = device_agg.reset_index()              # Rename count column to be more d...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `row_data`

Occurrences: 3

Context: ...DataFrame with flattened measurements             row_data = {"benchmark_id": benchmark_id, "time": datetime...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `run_benchmark`

Occurrences: 8

Context: ...  continue              # Check if the file has a run_benchmark function             try:                 logger....

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `second_compile_generate_time_secs`

Occurrences: 1

Context: ...compile_generate_time_secs",                     "second_compile_generate_time_secs",                     "third_compile_generate_tim...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `second_eager_forward_pass_time_secs`

Occurrences: 1

Context: ...ger_forward_pass_time_secs",                     "second_eager_forward_pass_time_secs",                     "first_eager_generate_time_...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `second_eager_generate_time_secs`

Occurrences: 1

Context: ...t_eager_generate_time_secs",                     "second_eager_generate_time_secs",                     "time_to_first_token_secs",...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `spec_from_file_location`

Occurrences: 1

Context: ...ile_path):     try:         spec = importlib.util.spec_from_file_location(module_name, file_path)         module = importli...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `storage_modes`

Occurrences: 5

Context: ...sg, generate_csv)      # Log the storage mode     storage_modes = []     if connection is not None:         stora...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...,     )      parser.add_argument("--csv", action="store_true", default=False, help="Enable CSV output files ge...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `successful_benchmarks`

Occurrences: 3

Context: ...branch, commit_id, commit_msg, generate_csv)      successful_benchmarks = 0     failed_benchmarks = 0      # Automaticall...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `summary_df`

Occurrences: 9

Context: ...          # Create empty summary file             summary_df = pd.DataFrame()             summary_df.to_csv(su...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `summary_file`

Occurrences: 8

Context: ...rehensive summary using pandas operations         summary_file = os.path.join(output_dir, f"benchmark_summary_{t...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `third_compile_generate_time_secs`

Occurrences: 1

Context: ...compile_generate_time_secs",                     "third_compile_generate_time_secs",                     "fourth_compile_generate_ti...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `time_to_first_token_secs`

Occurrences: 1

Context: ...d_eager_generate_time_secs",                     "time_to_first_token_secs",                     "time_to_second_token_secs"...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `time_to_next_token_mean_secs`

Occurrences: 1

Context: ... "time_to_third_token_secs",                     "time_to_next_token_mean_secs",                     "first_compile_generate_tim...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `time_to_second_token_secs`

Occurrences: 1

Context: ... "time_to_first_token_secs",                     "time_to_second_token_secs",                     "time_to_third_token_secs",...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `time_to_third_token_secs`

Occurrences: 1

Context: ..."time_to_second_token_secs",                     "time_to_third_token_secs",                     "time_to_next_token_mean_se...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `to_csv`

Occurrences: 5

Context: ...arks_{timestamp}.csv")         self.benchmarks_df.to_csv(benchmarks_file, index=False)         files_creat...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `use_database`

Occurrences: 7

Context: ...   ):         self.conn = connection         self.use_database = connection is not None         if self.use_data...

[View in documentation](benchmarks_entrypoint.py_docs.md)

### `uuid`

Occurrences: 2

Context: ...t json import logging import os import sys import uuid from datetime import datetime  import pandas as p...

[View in documentation](benchmarks_entrypoint.py_docs.md)

