# Documentation for `.github/workflows/get-pr-number.yml`

## File Metadata

- **Full Path**: `.github/workflows/get-pr-number.yml`
- **File Size**: 1,371 bytes
- **File Type**: .yml
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```yml
name: Get PR number
on:
  workflow_call:
    outputs:
      PR_NUMBER:
        description: "The extracted PR number"
        value: ${{ jobs.get-pr-number.outputs.PR_NUMBER }}

jobs:
  get-pr-number:
    runs-on: ubuntu-22.04
    name: Get PR number
    outputs:
      PR_NUMBER: ${{ steps.set_pr_number.outputs.PR_NUMBER }}
    steps:
      - name: Get PR number
        shell: bash
        env:
          issue_number: ${{ github.event.issue.number }}
          is_pull_request_issue: ${{ github.event.issue.pull_request != null }}
          pr_number: ${{ github.event.pull_request.number }}
          is_pull_request: ${{ github.event.pull_request != null }}
          event_number: ${{ github.event.number }}
        run: |
          if [[ "$issue_number" != "" && "$is_pull_request_issue" == "true" ]]; then
            echo "PR_NUMBER=$issue_number" >> $GITHUB_ENV
          elif [[ "$pr_number" != "" ]]; then
            echo "PR_NUMBER=$pr_number" >> $GITHUB_ENV
          elif [[ "$is_pull_request" == "true" ]]; then
            echo "PR_NUMBER=$event_number" >> $GITHUB_ENV
          else
            echo "PR_NUMBER=" >> $GITHUB_ENV
          fi

      - name: Check PR number
        shell: bash
        run: |
          echo "$PR_NUMBER"

      - name: Set PR number
        id: set_pr_number
        run: echo "PR_NUMBER=$PR_NUMBER" >> "$GITHUB_OUTPUT"

```

## High-Level Overview

This file `get-pr-number.yml` is located at `.github/workflows` in the Hugging Face Transformers repository.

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

- **Lines of Code**: 43
- **File Size**: 1,371 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `.github/workflows/index.md` for an index of related files in this folder
- See `.github/workflows/doc.md` for folder-level documentation
- See `.github/workflows/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`get-pr-number.yml_kw.md`](./get-pr-number.yml_kw.md)
- **Original source**: `../../.github/workflows/get-pr-number.yml`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
