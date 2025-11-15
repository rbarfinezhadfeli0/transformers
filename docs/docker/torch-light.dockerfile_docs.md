# Documentation for `docker/torch-light.dockerfile`

## File Metadata

- **Full Path**: `docker/torch-light.dockerfile`
- **File Size**: 1,310 bytes
- **File Type**: .dockerfile
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```dockerfile
FROM python:3.10-slim
ENV PYTHONDONTWRITEBYTECODE=1
ARG REF=main
USER root
RUN apt-get update &&  apt-get install -y --no-install-recommends libsndfile1-dev espeak-ng time git g++ cmake pkg-config openssh-client git-lfs ffmpeg curl
ENV UV_PYTHON=/usr/local/bin/python
RUN pip --no-cache-dir install uv && uv pip install --no-cache-dir -U pip setuptools
RUN uv pip install --no-cache-dir 'torch' 'torchaudio' 'torchvision' 'torchcodec' --index-url https://download.pytorch.org/whl/cpu
RUN uv pip install --no-deps timm accelerate --extra-index-url https://download.pytorch.org/whl/cpu
RUN uv pip install --no-cache-dir librosa "git+https://github.com/huggingface/transformers.git@${REF}#egg=transformers[sklearn,sentencepiece,vision,testing,tiktoken,num2words,video]"

# fetch test data and hub objects within CircleCI docker images to reduce even more connections
# we don't need a full clone of `transformers` to run `fetch_hub_objects_for_ci.py`
# the data are downloaded to the directory `/test_data` and during CircleCI's CI runtime, we need to move them to the root of `transformers`
RUN mkdir test_data && cd test_data && curl -O https://raw.githubusercontent.com/huggingface/transformers/${REF}/utils/fetch_hub_objects_for_ci.py && python3 fetch_hub_objects_for_ci.py

RUN uv pip uninstall transformers

```

## High-Level Overview

This file `torch-light.dockerfile` is located at `docker` in the Hugging Face Transformers repository.

**File Type**: .dockerfile

This file serves a specific purpose in the repository structure.

## Detailed Walkthrough

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `docker/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 18
- **File Size**: 1,310 bytes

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

- **This file's keyword index**: [`torch-light.dockerfile_kw.md`](./torch-light.dockerfile_kw.md)
- **Original source**: `../../docker/torch-light.dockerfile`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
