# Keywords: self-scheduled-intel-gaudi.yml

**File**: `.github/workflows/self-scheduled-intel-gaudi.yml`
**Keywords extracted**: 28

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...      pip install git+https://github.com/HabanaAI/DeepSpeed.git@1.20.0        - name: HL-SMI         run: |  ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `ci_event`

Occurrences: 3

Context: ...        required: true         type: string       ci_event:         required: true         type: string     ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `failures_short`

Occurrences: 3

Context: ...hine_type }}_run_pipelines_torch_gpu_test_reports/failures_short.txt        - name: "Test suite reports artifacts:...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `folder_slices`

Occurrences: 10

Context: ...: ${{ steps.set-matrix.outputs.slice_ids }}       folder_slices: ${{ steps.set-matrix.outputs.folder_slices }}   ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `machine_type`

Occurrences: 56

Context: ...egy:       fail-fast: false       matrix:         machine_type: [1gaudi, 2gaudi]         slice_id: ${{ fromJSON(...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `model_jobs_intel_gaudi`

Occurrences: 2

Context: ...tputs.slice_ids) }}     uses: ./.github/workflows/model_jobs_intel_gaudi.yml     with:       slice_id: ${{ matrix.slice_id...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `not_device_test`

Occurrences: 3

Context: ...es_torch_gpu_test_reports tests/pipelines -m "not not_device_test"        - name: Failure short reports         if:...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `num_splits`

Occurrences: 1

Context: ..._slices=$(python3 ../utils/split_model_tests.py --num_splits ${{ env.NUM_SLICES }})" >> $GITHUB_OUTPUT        ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `print_env`

Occurrences: 3

Context: ...   - name: Environment         run: python3 utils/print_env.py        - name: Show installed libraries and th...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `quantization_matrix`

Occurrences: 5

Context: ...{ steps.set-matrix.outputs.folder_slices }}       quantization_matrix: ${{ steps.set-matrix.outputs.quantization_matrix...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `quantization_tests`

Occurrences: 2

Context: ...rix=$(python3 -c 'import os; tests = os.getcwd(); quantization_tests = os.listdir(os.path.join(tests, "quantization"))...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `report_name_prefix`

Occurrences: 1

Context: ...ner_scale_set }}-${{ matrix.machine_type }}       report_name_prefix: run_trainer_and_fsdp_gpu     secrets: inherit   ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `report_repo_id`

Occurrences: 3

Context: ...        required: true         type: string       report_repo_id:         required: true         type: string  env...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `run_examples_gpu`

Occurrences: 3

Context: ...e_type }}_run_pipelines_torch_gpu_test_reports    run_examples_gpu:     if: ${{ inputs.job == 'run_examples_gpu' }} ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `run_models_gpu`

Occurrences: 6

Context: ...face  jobs:   setup:     if: contains(fromJSON('["run_models_gpu", "run_trainer_and_fsdp_gpu"]'), inputs.job)     ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 3

Context: ... run_trainer_and_fsdp_gpu     secrets: inherit    run_pipelines_torch_gpu:     if: ${{ inputs.job == 'run_pipelines_torch_g...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `run_quantization_torch_gpu`

Occurrences: 1

Context: ...atrix-quantization         if: ${{ inputs.job == 'run_quantization_torch_gpu' }}         name: Identify quantization method to...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 3

Context: ....machine_type }}_run_examples_gpu_test_reports    run_torch_cuda_extensions_gpu:     if: ${{ inputs.job == 'run_torch_cuda_extens...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `run_trainer_and_fsdp_gpu`

Occurrences: 7

Context: ...p:     if: contains(fromJSON('["run_models_gpu", "run_trainer_and_fsdp_gpu"]'), inputs.job)     name: Setup     runs-on: ubu...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `runner_scale_set`

Occurrences: 6

Context: ...        required: true         type: string       runner_scale_set:         required: true         type: string     ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `send_results`

Occurrences: 1

Context: ... }}_run_torch_cuda_extensions_gpu_test_reports    send_results:     name: Slack Report     needs:       [       ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `setup_status`

Occurrences: 1

Context: ....yml     with:       job: ${{ inputs.job }}       setup_status: ${{ needs.setup.result }}       slack_report_cha...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `slack_report_channel`

Occurrences: 3

Context: ...        required: true         type: string       slack_report_channel:         required: true         type: string     ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `slice_id`

Occurrences: 6

Context: ...x:         machine_type: [1gaudi, 2gaudi]         slice_id: ${{ fromJSON(needs.setup.outputs.slice_ids) }}  ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `slice_ids`

Occurrences: 6

Context: ...tup     runs-on: ubuntu-latest     outputs:       slice_ids: ${{ steps.set-matrix.outputs.slice_ids }}       ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `split_model_tests`

Occurrences: 1

Context: ...           echo "folder_slices=$(python3 ../utils/split_model_tests.py --num_splits ${{ env.NUM_SLICES }})" >> $GITHU...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `sys_nice`

Occurrences: 3

Context: ...   --env HABANA_VISIBLE_MODULES         --cap-add=sys_nice         --shm-size=64G     steps:       - name: C...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...Self-hosted runner (scheduled-intel-gaudi)  on:   workflow_call:     inputs:       job:         required: true   ...

[View in documentation](self-scheduled-intel-gaudi.yml_docs.md)

