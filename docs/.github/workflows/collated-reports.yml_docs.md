# Documentation for `.github/workflows/collated-reports.yml`

## File Metadata

- **Full Path**: `.github/workflows/collated-reports.yml`
- **File Size**: 1,399 bytes
- **File Type**: .yml
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```yml
name: CI collated reports

on:
  workflow_call:
    inputs:
      job:
        required: true
        type: string
      report_repo_id:
        required: true
        type: string
      machine_type:
        required: true
        type: string
      gpu_name:
        description: Name of the GPU used for the job. Its enough that the value contains the name of the GPU, e.g. "noise-h100-more-noise". Case insensitive.
        required: true
        type: string

jobs:
  collated_reports:
    name: Collated reports
    runs-on: ubuntu-22.04
    if: always()
    steps:
      - uses: actions/checkout@v4
      - uses: actions/download-artifact@v4

      - name: Collated reports
        shell: bash
        env:
          ACCESS_REPO_INFO_TOKEN: ${{ secrets.ACCESS_REPO_INFO_TOKEN }}
          CI_SHA: ${{ github.sha }}
          TRANSFORMERS_CI_RESULTS_UPLOAD_TOKEN: ${{ secrets.TRANSFORMERS_CI_RESULTS_UPLOAD_TOKEN }}
        run: |
          pip install huggingface_hub
          python3 utils/collated_reports.py                  \
            --path .                                         \
            --machine-type ${{ inputs.machine_type }}        \
            --commit-hash ${{ env.CI_SHA }}                  \
            --job ${{ inputs.job }}                          \
            --report-repo-id ${{ inputs.report_repo_id }}    \
            --gpu-name ${{ inputs.gpu_name }}

```

## High-Level Overview

This file `collated-reports.yml` is located at `.github/workflows` in the Hugging Face Transformers repository.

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

- **Lines of Code**: 44
- **File Size**: 1,399 bytes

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

- **This file's keyword index**: [`collated-reports.yml_kw.md`](./collated-reports.yml_kw.md)
- **Original source**: `../../.github/workflows/collated-reports.yml`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
