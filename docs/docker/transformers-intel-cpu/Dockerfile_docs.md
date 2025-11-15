# Documentation for `docker/transformers-intel-cpu/Dockerfile`

## File Metadata

- **Full Path**: `docker/transformers-intel-cpu/Dockerfile`
- **File Size**: 2,262 bytes
- **File Type**: no extension
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```
FROM intel/deep-learning-essentials:2025.1.3-0-devel-ubuntu24.04 AS base
LABEL maintainer="Hugging Face"
SHELL ["/bin/bash", "-c"]

ARG PYTHON_VERSION=3.12
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y software-properties-common && \
    add-apt-repository -y ppa:deadsnakes/ppa && \
    apt-get update

RUN apt-get update && \
    apt-get -y install \
    apt-utils \
    build-essential \
    ca-certificates \
    clinfo \
    curl \
    git \
    git-lfs \
    vim \
    numactl \
    gnupg2 \
    gpg-agent \
    python3-dev \
    python3-opencv \
    unzip \
    ffmpeg \
    tesseract-ocr \
    espeak-ng \
    wget \
    ncurses-term \
    google-perftools \
    libjemalloc-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Use virtual env because Ubuntu:24 does not allowed pip on original python
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:$PATH"
ENV VIRTUAL_ENV="/opt/venv"
ENV UV_PYTHON_INSTALL_DIR=/opt/uv/python
RUN uv venv --python ${PYTHON_VERSION} --seed ${VIRTUAL_ENV}
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

RUN pip install --upgrade pip wheel
RUN pip install torch torchvision torchaudio torchcodec --index-url https://download.pytorch.org/whl/cpu --no-cache-dir
RUN pip install av pyctcdecode pytesseract decord galore-torch fire scipy scikit-learn sentencepiece sentence_transformers sacremoses nltk rouge_score librosa soundfile mpi4py pytorch_msssim
RUN pip install onnx optimum onnxruntime
RUN pip install autoawq
RUN pip install gptqmodel --no-build-isolation
RUN pip install -U datasets timm transformers accelerate peft diffusers opencv-python kenlm evaluate
RUN pip install -U intel-openmp

# install bitsandbytes
RUN git clone https://github.com/bitsandbytes-foundation/bitsandbytes.git && cd bitsandbytes/ && \
    cmake -DCOMPUTE_BACKEND=cpu -S . && make && pip install . && cd ../

# CPU don't need triton
RUN pip uninstall triton -y

ENV LD_PRELOAD=${LD_PRELOAD}:/opt/venv/lib/libiomp5.so:/usr/lib/x86_64-linux-gnu/libtcmalloc.so.4
ENV KMP_AFFINITY=granularity=fine,compact,1,0

RUN touch /entrypoint.sh
RUN chmod +x /entrypoint.sh
RUN echo "#!/bin/bash" >> /entrypoint.sh
RUN echo "/bin/bash" >> /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]

```

## High-Level Overview

This file `Dockerfile` is located at `docker/transformers-intel-cpu` in the Hugging Face Transformers repository.

**File Type**: Unknown

This file serves a specific purpose in the repository structure.

## Detailed Walkthrough

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `docker/transformers-intel-cpu/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 72
- **File Size**: 2,262 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `docker/transformers-intel-cpu/index.md` for an index of related files in this folder
- See `docker/transformers-intel-cpu/doc.md` for folder-level documentation
- See `docker/transformers-intel-cpu/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`Dockerfile_kw.md`](./Dockerfile_kw.md)
- **Original source**: `../../docker/transformers-intel-cpu/Dockerfile`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
