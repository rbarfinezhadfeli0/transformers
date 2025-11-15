# Documentation for `docker/transformers-pytorch-deepspeed-amd-gpu/Dockerfile`

## File Metadata

- **Full Path**: `docker/transformers-pytorch-deepspeed-amd-gpu/Dockerfile`
- **File Size**: 2,018 bytes
- **File Type**: no extension
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```
FROM rocm/dev-ubuntu-22.04:6.2.4
LABEL maintainer="Hugging Face"

ARG DEBIAN_FRONTEND=noninteractive
ARG PYTORCH='2.6.0'
ARG TORCH_VISION='0.21.0'
ARG TORCH_AUDIO='2.6.0'
ARG ROCM='6.2.4'

RUN apt update && \
    apt install -y --no-install-recommends \
    libaio-dev \
    git \
    # These are required to build deepspeed.
    python3-dev \
    python-is-python3 \
    rocrand-dev \
    rocthrust-dev \
    rocblas-dev \
    hipsolver-dev \
    hipsparse-dev \
    hipblas-dev \
    hipblaslt-dev && \
    apt clean && \
    rm -rf /var/lib/apt/lists/*

RUN python3 -m pip install --no-cache-dir --upgrade pip ninja "pydantic>=2.0.0"
RUN python3 -m pip uninstall -y apex torch torchvision torchaudio
RUN python3 -m pip install torch==$PYTORCH torchvision==$TORCH_VISION torchaudio==$TORCH_AUDIO --index-url https://download.pytorch.org/whl/rocm$ROCM --no-cache-dir

# Pre-build DeepSpeed, so it's be ready for testing (to avoid timeout)
RUN DS_BUILD_CPU_ADAM=1 DS_BUILD_FUSED_ADAM=1 python3 -m pip install deepspeed --no-build-isolation --config-settings="--build-option=build_ext" --config-settings="--build-option=-j8" --no-cache-dir -v --disable-pip-version-check 2>&1

ARG REF=main
WORKDIR /

# Invalidate docker cache from here if new commit is available.
ADD https://api.github.com/repos/huggingface/transformers/git/refs/heads/main version.json
RUN git clone https://github.com/huggingface/transformers && cd transformers && git checkout $REF

RUN python3 -m pip install --no-cache-dir ./transformers[accelerate,testing,sentencepiece,sklearn]

# When installing in editable mode, `transformers` is not recognized as a package.
# this line must be added in order for python to be aware of transformers.
RUN cd transformers && python3 setup.py develop

RUN python3 -c "from deepspeed.launcher.runner import main"

# Remove nvml as it is not compatible with ROCm
RUN python3 -m pip uninstall py3nvml pynvml nvidia-ml-py apex -y

# `kernels` may causes many failing tests
RUN python3 -m pip uninstall -y kernels

```

## High-Level Overview

This file `Dockerfile` is located at `docker/transformers-pytorch-deepspeed-amd-gpu` in the Hugging Face Transformers repository.

**File Type**: Unknown

This file serves a specific purpose in the repository structure.

## Detailed Walkthrough

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `docker/transformers-pytorch-deepspeed-amd-gpu/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 54
- **File Size**: 2,018 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `docker/transformers-pytorch-deepspeed-amd-gpu/index.md` for an index of related files in this folder
- See `docker/transformers-pytorch-deepspeed-amd-gpu/doc.md` for folder-level documentation
- See `docker/transformers-pytorch-deepspeed-amd-gpu/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`Dockerfile_kw.md`](./Dockerfile_kw.md)
- **Original source**: `../../docker/transformers-pytorch-deepspeed-amd-gpu/Dockerfile`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
