# Documentation for `docker/README.md`

## File Metadata

- **Full Path**: `docker/README.md`
- **File Size**: 1,115 bytes
- **File Type**: .md
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```md
# Dockers for `transformers`

In this folder you will find various docker files, and some subfolders. 
- dockerfiles (ex: `consistency.dockerfile`) present under `~/docker` are used for our "fast" CIs. You should be able to use them for tasks that only need CPU. For example `torch-light` is a very light weights container (703MiB). 
- subfolders contain dockerfiles used for our `slow` CIs, which *can* be used for GPU tasks, but they are **BIG** as they were not specifically designed for a single model / single task. Thus the `~/docker/transformers-pytorch-gpu` includes additional dependencies to allow us to run ALL model tests (say `librosa` or `tesseract`, which you do not need to run LLMs)

Note that in both case, you need to run `uv pip install -e .`, which should take around 5 seconds. We do it outside the dockerfile for the need of our CI: we checkout a new branch each time, and the `transformers` code is thus updated. 

We are open to contribution, and invite the community to create dockerfiles with potential arguments that properly choose extras depending on the model's dependencies! :hugs: 

```

## High-Level Overview

This file `README.md` is located at `docker` in the Hugging Face Transformers repository.

**File Type**: Markdown documentation

This file contains human-readable documentation in Markdown format.

## Detailed Walkthrough

### Document Structure

This Markdown document contains 1 sections:

1. Dockers for `transformers`

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `docker/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 10
- **File Size**: 1,115 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `docker/index.md` for an index of related files in this folder
- See `docker/doc.md` for folder-level documentation
- See `docker/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`README.md_kw.md`](./README.md_kw.md)
- **Original source**: `../../docker/README.md`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
