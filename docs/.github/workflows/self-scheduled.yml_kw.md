# Keywords: self-scheduled.yml

**File**: `.github/workflows/self-scheduled.yml`
**Keywords extracted**: 51

---

## Keyword Index

### `DeepSpeed`

Occurrences: 5

Context: ...oid unknown test failures       - name: Pre build DeepSpeed *again* (for daily CI)         if: ${{ contains(i...

[View in documentation](self-scheduled.yml_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...uts.job == 'run_pipelines_torch_gpu' }}     name: PyTorch pipelines     strategy:       fail-fast: false   ...

[View in documentation](self-scheduled.yml_docs.md)

### `access_token`

Occurrences: 2

Context: ...    github_run_id: ${{ github.run_id }}           access_token: ${{ secrets.ACCESS_REPO_INFO_TOKEN }}         ru...

[View in documentation](self-scheduled.yml_docs.md)

### `build_ext`

Occurrences: 2

Context: ...build-isolation --config-settings="--build-option=build_ext" --config-settings="--build-option=-j8" --no-cach...

[View in documentation](self-scheduled.yml_docs.md)

### `check_failed_tests`

Occurrences: 1

Context: ...needs: send_results     uses: ./.github/workflows/check_failed_tests.yml     with:       docker: ${{ inputs.docker }} ...

[View in documentation](self-scheduled.yml_docs.md)

### `check_new_failures`

Occurrences: 2

Context: ...e report of new failures"         value: ${{ jobs.check_new_failures.outputs.report }}  env:   HF_HOME: /mnt/cache   T...

[View in documentation](self-scheduled.yml_docs.md)

### `ci_event`

Occurrences: 8

Context: ...        required: true         type: string       ci_event:         required: true         type: string     ...

[View in documentation](self-scheduled.yml_docs.md)

### `commit_sha`

Occurrences: 28

Context: ...        required: true         type: string       commit_sha:         required: false         type: string    ...

[View in documentation](self-scheduled.yml_docs.md)

### `extract_warnings`

Occurrences: 2

Context: ...   steps:       # Checkout in order to run `utils/extract_warnings.py`. Avoid **explicit** checkout (i.e. don't spec...

[View in documentation](self-scheduled.yml_docs.md)

### `failures_short`

Occurrences: 5

Context: ...achine_type}_run_pipelines_torch_gpu_test_reports/failures_short.txt"        - name: "Test suite reports artifacts...

[View in documentation](self-scheduled.yml_docs.md)

### `folder_slices`

Occurrences: 15

Context: ....cache/huggingface:/mnt/cache/     outputs:       folder_slices: ${{ steps.set-matrix.outputs.folder_slices }}   ...

[View in documentation](self-scheduled.yml_docs.md)

### `from_gh`

Occurrences: 1

Context: ...tput_dir warnings_in_ci --token "$access_token" --from_gh           echo "$(python3 -c 'import os; import j...

[View in documentation](self-scheduled.yml_docs.md)

### `github_run_id`

Occurrences: 2

Context: ...t warnings in CI artifacts         env:           github_run_id: ${{ github.run_id }}           access_token: ${{...

[View in documentation](self-scheduled.yml_docs.md)

### `literal_eval`

Occurrences: 2

Context: ...      python3 -c "import ast; folder_slices = ast.literal_eval(open('folder_slices.txt').read()); open('slice_id...

[View in documentation](self-scheduled.yml_docs.md)

### `machine_type`

Occurrences: 83

Context: ..., inputs.job)     strategy:       matrix:         machine_type: [aws-g5-4xlarge-cache, aws-g5-12xlarge-cache]   ...

[View in documentation](self-scheduled.yml_docs.md)

### `matrix_folders`

Occurrences: 9

Context: ... |           echo "$matrix_folders_raw"           matrix_folders="${matrix_folders_raw/'quantization/'/'quantizati...

[View in documentation](self-scheduled.yml_docs.md)

### `matrix_folders_raw`

Occurrences: 3

Context: ...ers }}         shell: bash         env:           matrix_folders_raw: ${{ matrix.folders }}         run: |           e...

[View in documentation](self-scheduled.yml_docs.md)

### `matrix_machine_type`

Occurrences: 25

Context: ...ormers         shell: bash         env:           matrix_machine_type: ${{ matrix.machine_type }}         run: |       ...

[View in documentation](self-scheduled.yml_docs.md)

### `model_jobs`

Occurrences: 2

Context: ...tputs.slice_ids) }}     uses: ./.github/workflows/model_jobs.yml     with:       folder_slices: ${{ needs.setu...

[View in documentation](self-scheduled.yml_docs.md)

### `num_splits`

Occurrences: 1

Context: ...utils/split_model_tests.py --subdirs "$subdirs" --num_splits "$NUM_SLICES" > folder_slices.txt             ech...

[View in documentation](self-scheduled.yml_docs.md)

### `output_dir`

Occurrences: 1

Context: ..._warnings.py --workflow_run_id "$github_run_id" --output_dir warnings_in_ci --token "$access_token" --from_gh ...

[View in documentation](self-scheduled.yml_docs.md)

### `pr_number`

Occurrences: 3

Context: ...       required: false         type: string       pr_number:         required: false         type: string    ...

[View in documentation](self-scheduled.yml_docs.md)

### `print_env`

Occurrences: 5

Context: ...ansformers         run: |           python3 utils/print_env.py        - name: Show installed libraries and th...

[View in documentation](self-scheduled.yml_docs.md)

### `pytest_marker`

Occurrences: 3

Context: ...       required: false         type: string       pytest_marker:         required: false         type: string    ...

[View in documentation](self-scheduled.yml_docs.md)

### `quantization_matrix`

Occurrences: 6

Context: ...: ${{ steps.set-matrix.outputs.slice_ids }}       quantization_matrix: ${{ steps.set-matrix-quantization.outputs.quanti...

[View in documentation](self-scheduled.yml_docs.md)

### `quantization_tests`

Occurrences: 4

Context: ...3 -c 'import ast; import os; tests = os.getcwd(); quantization_tests = os.listdir(os.path.join(tests, "quantization"))...

[View in documentation](self-scheduled.yml_docs.md)

### `report_name_prefix`

Occurrences: 1

Context: ...eport_repo_id: ${{ inputs.report_repo_id }}       report_name_prefix: run_trainer_and_fsdp_gpu     secrets: inherit   ...

[View in documentation](self-scheduled.yml_docs.md)

### `report_repo_id`

Occurrences: 9

Context: ...       required: false         type: string       report_repo_id:         required: true         type: string     ...

[View in documentation](self-scheduled.yml_docs.md)

### `run_examples_gpu`

Occurrences: 3

Context: ...e_type }}_run_pipelines_torch_gpu_test_reports    run_examples_gpu:     if: ${{ inputs.job == 'run_examples_gpu' }} ...

[View in documentation](self-scheduled.yml_docs.md)

### `run_extract_warnings`

Occurrences: 2

Context: ...v.machine_type }}_run_kernels_gpu_test_reports    run_extract_warnings:     # Let's only do this for the job `run_models...

[View in documentation](self-scheduled.yml_docs.md)

### `run_id`

Occurrences: 1

Context: ...         env:           github_run_id: ${{ github.run_id }}           access_token: ${{ secrets.ACCESS_REP...

[View in documentation](self-scheduled.yml_docs.md)

### `run_kernels_gpu`

Occurrences: 3

Context: ...rch_gpu_${{ env.matrix_folders }}_test_reports    run_kernels_gpu:     if: ${{ inputs.job == 'run_kernels_gpu' }}  ...

[View in documentation](self-scheduled.yml_docs.md)

### `run_models_gpu`

Occurrences: 9

Context: ...tup:     name: Setup     if: contains(fromJSON('["run_models_gpu", "run_trainer_and_fsdp_gpu", "run_quantization_t...

[View in documentation](self-scheduled.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 3

Context: ... run_trainer_and_fsdp_gpu     secrets: inherit    run_pipelines_torch_gpu:     if: ${{ inputs.job == 'run_pipelines_torch_g...

[View in documentation](self-scheduled.yml_docs.md)

### `run_quantization_torch_gpu`

Occurrences: 5

Context: ...('["run_models_gpu", "run_trainer_and_fsdp_gpu", "run_quantization_torch_gpu"]'), inputs.job)     strategy:       matrix:     ...

[View in documentation](self-scheduled.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 4

Context: ...a corresponding docker file. # # For example for `run_torch_cuda_extensions_gpu` the docker image is # `huggingface/transformers-...

[View in documentation](self-scheduled.yml_docs.md)

### `run_trainer_and_fsdp_gpu`

Occurrences: 7

Context: ...up     if: contains(fromJSON('["run_models_gpu", "run_trainer_and_fsdp_gpu", "run_quantization_torch_gpu"]'), inputs.job)   ...

[View in documentation](self-scheduled.yml_docs.md)

### `runner_type`

Occurrences: 5

Context: ...       required: false         type: string       runner_type:         required: false         type: string    ...

[View in documentation](self-scheduled.yml_docs.md)

### `selected_warnings`

Occurrences: 2

Context: ...import os; import json; fp = open("warnings_in_ci/selected_warnings.json"); d = json.load(fp); d = "\n".join(d); prin...

[View in documentation](self-scheduled.yml_docs.md)

### `send_results`

Occurrences: 3

Context: ...   path: warnings_in_ci/selected_warnings.json    send_results:     name: Slack Report     needs: [       setup,...

[View in documentation](self-scheduled.yml_docs.md)

### `setup_status`

Occurrences: 1

Context: ...s would be `skipped` if `setup` is skipped.       setup_status: ${{ needs.setup.result }}       slack_report_cha...

[View in documentation](self-scheduled.yml_docs.md)

### `slack_report_channel`

Occurrences: 5

Context: ...        required: true         type: string       slack_report_channel:         required: true         type: string     ...

[View in documentation](self-scheduled.yml_docs.md)

### `slice_id`

Occurrences: 6

Context: ...-g5-4xlarge-cache, aws-g5-12xlarge-cache]         slice_id: ${{ fromJSON(needs.setup.outputs.slice_ids) }}  ...

[View in documentation](self-scheduled.yml_docs.md)

### `slice_ids`

Occurrences: 7

Context: ...{ steps.set-matrix.outputs.folder_slices }}       slice_ids: ${{ steps.set-matrix.outputs.slice_ids }}       ...

[View in documentation](self-scheduled.yml_docs.md)

### `split_model_tests`

Occurrences: 1

Context: ..._models_gpu" ]; then             python3 ../utils/split_model_tests.py --subdirs "$subdirs" --num_splits "$NUM_SLICES...

[View in documentation](self-scheduled.yml_docs.md)

### `test_kernels`

Occurrences: 1

Context: ...type}_run_kernels_gpu_test_reports" tests/kernels/test_kernels.py        - name: Failure short reports         i...

[View in documentation](self-scheduled.yml_docs.md)

### `torch_extensions`

Occurrences: 1

Context: ...xtensions         run: rm -rf /github/home/.cache/torch_extensions/        # To avoid unknown test failures       - ...

[View in documentation](self-scheduled.yml_docs.md)

### `warnings_in_ci`

Occurrences: 7

Context: ... name: Create output directory         run: mkdir warnings_in_ci        - uses: actions/download-artifact@v4      ...

[View in documentation](self-scheduled.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...s-pytorch-deepspeed-latest-gpu/Dockerfile`  on:   workflow_call:     inputs:       job:         required: true   ...

[View in documentation](self-scheduled.yml_docs.md)

### `workflow_run_id`

Occurrences: 1

Context: ...: |           python3 utils/extract_warnings.py --workflow_run_id "$github_run_id" --output_dir warnings_in_ci --to...

[View in documentation](self-scheduled.yml_docs.md)

### `working_directory_prefix`

Occurrences: 2

Context: ...   continue-on-error: true         env:           working_directory_prefix: ${{ inputs.working-directory-prefix }}         r...

[View in documentation](self-scheduled.yml_docs.md)

