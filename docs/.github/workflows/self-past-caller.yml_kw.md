# Keywords: self-past-caller.yml

**File**: `.github/workflows/self-past-caller.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...}     secrets: inherit    deepspeed-ci:     name: DeepSpeed CI     uses: ./.github/workflows/self-scheduled.y...

[View in documentation](self-past-caller.yml_docs.md)

### `ci_event`

Occurrences: 2

Context: ...framework }}-past-${{ inputs.version }}-gpu       ci_event: Past CI - ${{ inputs.framework }}-${{ inputs.ver...

[View in documentation](self-past-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-pas...

[View in documentation](self-past-caller.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_torch_cuda_extensions_gpu       slack_report_channel: "#transformers-ci-pas...

[View in documentation](self-past-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 2

Context: ...led.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-past-future"       runner: pas...

[View in documentation](self-past-caller.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: Self-hosted runner (past-ci)   on:   workflow_call:     inputs:       framework:         required: t...

[View in documentation](self-past-caller.yml_docs.md)

