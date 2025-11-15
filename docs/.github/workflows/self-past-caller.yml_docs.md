# Documentation for `.github/workflows/self-past-caller.yml`

## File Metadata

- **Full Path**: `.github/workflows/self-past-caller.yml`
- **File Size**: 1,124 bytes
- **File Type**: .yml
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```yml
name: Self-hosted runner (past-ci)


on:
  workflow_call:
    inputs:
      framework:
        required: true
        type: string
      version:
        required: true
        type: string
      # Use this to control the commit to test against
      sha:
        default: 'main'
        required: false
        type: string

jobs:
  model-ci:
    name: Model CI
    uses: ./.github/workflows/self-scheduled.yml
    with:
      job: run_models_gpu
      slack_report_channel: "#transformers-ci-past-future"
      runner: past-ci
      docker: huggingface/transformers-${{ inputs.framework }}-past-${{ inputs.version }}-gpu
      ci_event: Past CI - ${{ inputs.framework }}-${{ inputs.version }}
    secrets: inherit

  deepspeed-ci:
    name: DeepSpeed CI
    uses: ./.github/workflows/self-scheduled.yml
    with:
      job: run_torch_cuda_extensions_gpu
      slack_report_channel: "#transformers-ci-past-future"
      runner: past-ci
      docker: huggingface/transformers-${{ inputs.framework }}-past-${{ inputs.version }}-gpu
      ci_event: Past CI - ${{ inputs.framework }}-${{ inputs.version }}
    secrets: inherit

```

## High-Level Overview

This file `self-past-caller.yml` is located at `.github/workflows` in the Hugging Face Transformers repository.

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

- **Lines of Code**: 41
- **File Size**: 1,124 bytes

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

- **This file's keyword index**: [`self-past-caller.yml_kw.md`](./self-past-caller.yml_kw.md)
- **Original source**: `../../.github/workflows/self-past-caller.yml`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
