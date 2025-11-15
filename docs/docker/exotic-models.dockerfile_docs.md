# Documentation for `docker/exotic-models.dockerfile`

## File Metadata

- **Full Path**: `docker/exotic-models.dockerfile`
- **File Size**: 1,709 bytes
- **File Type**: .dockerfile
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```dockerfile
FROM python:3.10-slim
ENV PYTHONDONTWRITEBYTECODE=1
ARG REF=main
USER root
RUN apt-get update && apt-get install -y libsndfile1-dev espeak-ng time git libgl1 g++ tesseract-ocr git-lfs curl
ENV UV_PYTHON=/usr/local/bin/python
RUN pip --no-cache-dir install uv && uv pip install --no-cache-dir -U pip setuptools
RUN uv pip install --no-cache-dir 'torch' 'torchaudio' 'torchvision' --index-url https://download.pytorch.org/whl/cpu
RUN uv pip install --no-cache-dir  --no-deps timm accelerate
RUN uv pip install -U --no-cache-dir pytesseract python-Levenshtein opencv-python nltk
# RUN uv pip install --no-cache-dir natten==0.15.1+torch210cpu -f https://shi-labs.com/natten/wheels
RUN uv pip install  --no-cache-dir "git+https://github.com/huggingface/transformers.git@${REF}#egg=transformers[testing, vision]" 'scikit-learn' 'torch-stft' 'nose'  'dataset'
# RUN git clone https://github.com/facebookresearch/detectron2.git
# RUN python3 -m pip install --no-cache-dir -e detectron2
RUN uv pip install 'git+https://github.com/facebookresearch/detectron2.git@92ae9f0b92aba5867824b4f12aa06a22a60a45d3' --no-build-isolation

# fetch test data and hub objects within CircleCI docker images to reduce even more connections
# we don't need a full clone of `transformers` to run `fetch_hub_objects_for_ci.py`
# the data are downloaded to the directory `/test_data` and during CircleCI's CI runtime, we need to move them to the root of `transformers`
RUN mkdir test_data && cd test_data && curl -O https://raw.githubusercontent.com/huggingface/transformers/${REF}/utils/fetch_hub_objects_for_ci.py && python3 fetch_hub_objects_for_ci.py


RUN uv pip uninstall transformers
RUN apt-get clean && rm -rf /var/lib/apt/lists/*

```

## High-Level Overview

This file `exotic-models.dockerfile` is located at `docker` in the Hugging Face Transformers repository.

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

- **Lines of Code**: 25
- **File Size**: 1,709 bytes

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

- **This file's keyword index**: [`exotic-models.dockerfile_kw.md`](./exotic-models.dockerfile_kw.md)
- **Original source**: `../../docker/exotic-models.dockerfile`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
