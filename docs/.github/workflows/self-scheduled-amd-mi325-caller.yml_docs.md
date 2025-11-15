# Documentation for `.github/workflows/self-scheduled-amd-mi325-caller.yml`

## File Metadata

- **Full Path**: `.github/workflows/self-scheduled-amd-mi325-caller.yml`
- **File Size**: 2,535 bytes
- **File Type**: .yml
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```yml
name: Self-hosted runner scale set (AMD mi325 scheduled CI caller)

# Note: For every job in this workflow, the name of the runner scale set is finalized in the runner yaml i.e. huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml
# For example, 1gpu scale set: amd-mi325-ci-1gpu
#              2gpu scale set: amd-mi325-ci-2gpu

on:
  workflow_run:
    workflows: ["Self-hosted runner (AMD scheduled CI caller)"]
    branches: ["main"]
    types: [completed]
  push:
    branches:
      - run_amd_scheduled_ci_caller*

jobs:
  model-ci:
    name: Model CI
    uses: huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml@main
    with:
      job: run_models_gpu
      slack_report_channel: "#amd-hf-ci"
      runner_group: amd-mi325
      docker: huggingface/transformers-pytorch-amd-gpu
      ci_event: Scheduled CI (AMD) - mi325
      report_repo_id: optimum-amd/transformers_daily_ci
      env_file: /etc/podinfo/gha-gpu-isolation-settings
    secrets: inherit

  torch-pipeline:
    name: Torch pipeline CI
    uses: huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml@main
    with:
      job: run_pipelines_torch_gpu
      slack_report_channel: "#amd-hf-ci"
      runner_group: amd-mi325
      docker: huggingface/transformers-pytorch-amd-gpu
      ci_event: Scheduled CI (AMD) - mi325
      report_repo_id: optimum-amd/transformers_daily_ci
      env_file: /etc/podinfo/gha-gpu-isolation-settings
    secrets: inherit

  example-ci:
    name: Example CI
    uses: huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml@main
    with:
      job: run_examples_gpu
      slack_report_channel: "#amd-hf-ci"
      runner_group: amd-mi325
      docker: huggingface/transformers-pytorch-amd-gpu
      ci_event: Scheduled CI (AMD) - mi325
      report_repo_id: optimum-amd/transformers_daily_ci
      env_file: /etc/podinfo/gha-gpu-isolation-settings
    secrets: inherit

  deepspeed-ci:
    name: DeepSpeed CI
    uses: huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml@main
    with:
      job: run_torch_cuda_extensions_gpu
      slack_report_channel: "#amd-hf-ci"
      runner_group: amd-mi325
      docker: huggingface/transformers-pytorch-deepspeed-amd-gpu
      ci_event: Scheduled CI (AMD) - mi325
      report_repo_id: optimum-amd/transformers_daily_ci
      env_file: /etc/podinfo/gha-gpu-isolation-settings
    secrets: inherit

```

## High-Level Overview

This file `self-scheduled-amd-mi325-caller.yml` is located at `.github/workflows` in the Hugging Face Transformers repository.

**File Type**: Configuration file

This file contains configuration data in a structured format, used to configure various aspects of the project.

## Detailed Walkthrough

### YAML Configuration

This YAML file contains configuration settings used by the project. YAML is a human-readable data serialization
format commonly used for configuration files.

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `.github/workflows/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 68
- **File Size**: 2,535 bytes

## Security & Safety Considerations

**Potential security considerations found:**

- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `.github/workflows/index.md` for an index of related files in this folder
- See `.github/workflows/doc.md` for folder-level documentation
- See `.github/workflows/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`self-scheduled-amd-mi325-caller.yml_kw.md`](./self-scheduled-amd-mi325-caller.yml_kw.md)
- **Original source**: `../../.github/workflows/self-scheduled-amd-mi325-caller.yml`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
