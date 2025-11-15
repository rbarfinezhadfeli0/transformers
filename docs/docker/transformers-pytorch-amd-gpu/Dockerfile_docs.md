# Documentation for `docker/transformers-pytorch-amd-gpu/Dockerfile`

## File Metadata

- **Full Path**: `docker/transformers-pytorch-amd-gpu/Dockerfile`
- **File Size**: 2,036 bytes
- **File Type**: no extension
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```
FROM rocm/pytorch:rocm7.1_ubuntu22.04_py3.10_pytorch_release_2.8.0
LABEL maintainer="Hugging Face"

ARG DEBIAN_FRONTEND=noninteractive

RUN apt update && \
    apt install -y --no-install-recommends git libsndfile1-dev tesseract-ocr espeak-ng python3 python3-dev python3-pip python3-dev ffmpeg git-lfs && \
    apt clean && \
    rm -rf /var/lib/apt/lists/*

RUN git lfs install

RUN python3 -m pip install --no-cache-dir --upgrade pip numpy importlib-metadata setuptools wheel ninja pytesseract "itsdangerous<2.1.0"
RUN python3 -m pip install --no-cache-dir --no-build-isolation git+https://github.com/facebookresearch/detectron2.git

ARG REF=main
WORKDIR /

# Invalidate docker cache from here if new commit is available.
ADD https://api.github.com/repos/huggingface/transformers/git/refs/heads/main version.json
RUN git clone https://github.com/huggingface/transformers && cd transformers && git checkout $REF

# Install transformers
RUN python3 -m pip install --no-cache-dir -e ./transformers[dev-torch,testing,video,audio]

# When installing in editable mode, `transformers` is not recognized as a package.
# this line must be added in order for python to be aware of transformers.
RUN cd transformers && python3 setup.py develop

# Remove nvml and nvidia-ml-py as it is not compatible with ROCm. apex is not tested on NVIDIA either.
RUN python3 -m pip uninstall py3nvml pynvml nvidia-ml-py apex -y

# `kernels` may causes many failing tests
RUN python3 -m pip uninstall -y kernels

# On ROCm, torchcodec is required to decode audio files and 0.4 or 0.6 fails
RUN python3 -m pip install --no-cache-dir "torchcodec==0.5"

# Install flash attention from source. Tested with commit 6387433156558135a998d5568a9d74c1778666d8
RUN git clone https://github.com/ROCm/flash-attention/ -b tridao && \
    cd flash-attention && \
    GPU_ARCHS="gfx942" python setup.py install  
# GPU_ARCHS builds for MI300, MI325 but not MI355: we would need to add `;gfx950` but it takes too long to build.

RUN python3 -m pip install --no-cache-dir einops

```

## High-Level Overview

This file `Dockerfile` is located at `docker/transformers-pytorch-amd-gpu` in the Hugging Face Transformers repository.

**File Type**: Unknown

This file serves a specific purpose in the repository structure.

## Detailed Walkthrough

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `docker/transformers-pytorch-amd-gpu/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 46
- **File Size**: 2,036 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `docker/transformers-pytorch-amd-gpu/index.md` for an index of related files in this folder
- See `docker/transformers-pytorch-amd-gpu/doc.md` for folder-level documentation
- See `docker/transformers-pytorch-amd-gpu/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`Dockerfile_kw.md`](./Dockerfile_kw.md)
- **Original source**: `../../docker/transformers-pytorch-amd-gpu/Dockerfile`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
