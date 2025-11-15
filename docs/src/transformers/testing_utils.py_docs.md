# Documentation for `src/transformers/testing_utils.py`

## File Metadata

- **Full Path**: `src/transformers/testing_utils.py`
- **File Size**: 148,848 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2020 The HuggingFace Team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import ast
import collections
import contextlib
import copy
import doctest
import functools
import gc
import importlib
import inspect
import logging
import multiprocessing
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import types
import unittest
from collections import UserDict, defaultdict
from collections.abc import Callable, Generator, Iterable, Iterator, Mapping
from dataclasses import MISSING, fields
from functools import cache, wraps
from io import StringIO
from pathlib import Path
from typing import Any, Optional, Union
from unittest import mock
from unittest.mock import patch

import httpx
import urllib3
from huggingface_hub import create_repo, delete_repo
from packaging import version

from transformers import Trainer
from transformers import logging as transformers_logging

from .integrations import (
    is_clearml_available,
    is_optuna_available,
    is_ray_available,
    is_swanlab_available,
    is_tensorboard_available,
    is_trackio_available,
    is_wandb_available,
)
from .integrations.deepspeed import is_deepspeed_available
from .utils import (
    ACCELERATE_MIN_VERSION,
    GGUF_MIN_VERSION,
    TRITON_MIN_VERSION,
    is_accelerate_available,
    is_apex_available,
    is_apollo_torch_available,
    is_aqlm_available,
    is_auto_awq_available,
    is_auto_gptq_available,
    is_auto_round_available,
    is_av_available,
    is_bitsandbytes_available,
    is_bs4_available,
    is_compressed_tensors_available,
    is_cv2_available,
    is_cython_available,
    is_decord_available,
    is_detectron2_available,
    is_eetq_available,
    is_essentia_available,
    is_faiss_available,
    is_fbgemm_gpu_available,
    is_flash_attn_2_available,
    is_flash_attn_3_available,
    is_flute_available,
    is_fp_quant_available,
    is_fsdp_available,
    is_ftfy_available,
    is_g2p_en_available,
    is_galore_torch_available,
    is_gguf_available,
    is_gptqmodel_available,
    is_grokadamw_available,
    is_hadamard_available,
    is_hqq_available,
    is_huggingface_hub_greater_or_equal,
    is_ipex_available,
    is_jinja_available,
    is_jmespath_available,
    is_jumanpp_available,
    is_kernels_available,
    is_levenshtein_available,
    is_librosa_available,
    is_liger_kernel_available,
    is_lomo_available,
    is_mistral_common_available,
    is_natten_available,
    is_nltk_available,
    is_onnx_available,
    is_openai_available,
    is_optimum_available,
    is_optimum_quanto_available,
    is_pandas_available,
    is_peft_available,
    is_phonemizer_available,
    is_pretty_midi_available,
    is_psutil_available,
    is_pyctcdecode_available,
    is_pytesseract_available,
    is_pytest_available,
    is_pytorch_quantization_available,
    is_quark_available,
    is_qutlass_available,
    is_rjieba_available,
    is_sacremoses_available,
    is_schedulefree_available,
    is_scipy_available,
    is_sentencepiece_available,
    is_seqio_available,
    is_spacy_available,
    is_speech_available,
    is_spqr_available,
    is_sudachi_available,
    is_sudachi_projection_available,
    is_tiktoken_available,
    is_timm_available,
    is_tokenizers_available,
    is_torch_available,
    is_torch_bf16_available_on_device,
    is_torch_fp16_available_on_device,
    is_torch_greater_or_equal,
    is_torch_hpu_available,
    is_torch_mlu_available,
    is_torch_neuroncore_available,
    is_torch_npu_available,
    is_torch_optimi_available,
    is_torch_tensorrt_fx_available,
    is_torch_tf32_available,
    is_torch_xla_available,
    is_torch_xpu_available,
    is_torchao_available,
    is_torchaudio_available,
    is_torchcodec_available,
    is_torchvision_available,
    is_triton_available,
    is_vision_available,
    is_vptq_available,
    strtobool,
)


if is_accelerate_available():
    from accelerate.state import AcceleratorState, PartialState
    from accelerate.utils.imports import is_fp8_available


if is_pytest_available():
    from _pytest.doctest import (
        Module,
        _get_checker,
        _get_continue_on_failure,
        _get_runner,
        _is_mocked,
        _patch_unwrap_mock_aware,
        get_optionflags,
    )
    from _pytest.outcomes import skip
    from _pytest.pathlib import import_path
    from pytest import DoctestItem
else:
    Module = object
    DoctestItem = object


SMALL_MODEL_IDENTIFIER = "julien-c/bert-xsmall-dummy"
DUMMY_UNKNOWN_IDENTIFIER = "julien-c/dummy-unknown"
DUMMY_DIFF_TOKENIZER_IDENTIFIER = "julien-c/dummy-diff-tokenizer"
# Used to test Auto{Config, Model, Tokenizer} model_type detection.

# Used to test the hub
USER = "__DUMMY_TRANSFORMERS_USER__"
ENDPOINT_STAGING = "https://hub-ci.huggingface.co"

# Not critical, only usable on the sandboxed CI instance.
```

*Note: Showing first 200 lines of 4079 total lines. See original file for complete content.*

## High-Level Overview

This file `testing_utils.py` is located at `src/transformers` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import ast`
- `import collections`
- `import contextlib`
- `import copy`
- `import doctest`
- `import functools`
- `import gc`
- `import importlib`
- `import inspect`
- `import logging`
- `import multiprocessing`
- `import os`
- `import re`
- `import shlex`
- `import shutil`
- `import subprocess`
- `import sys`
- `import tempfile`
- `import threading`
- `import time`

*...and 22 more imports*

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`CaptureStd`**: A class implementing specific functionality
- **`CaptureStdout`**: A class implementing specific functionality
- **`CaptureStderr`**: A class implementing specific functionality
- **`CaptureLogger`**: A class implementing specific functionality
- **`TemporaryHubRepo`**: A class implementing specific functionality
- **`TestCasePlus`**: A class implementing specific functionality
- **`_RunOutput`**: A class implementing specific functionality
- **`SubprocessCallException`**: A class implementing specific functionality
- **`RequestCounter`**: A class implementing specific functionality
- **`HfDocTestParser`**: A class implementing specific functionality
- **`HfDoctestModule`**: A class implementing specific functionality
- **`Expectations`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`parse_flag_from_env()`**: Function providing specific functionality
- **`parse_int_from_env()`**: Function providing specific functionality
- **`is_staging_test()`**: Function providing specific functionality
- **`is_pipeline_test()`**: Function providing specific functionality
- **`is_agent_test()`**: Function providing specific functionality
- **`slow()`**: Function providing specific functionality
- **`tooslow()`**: Function providing specific functionality
- **`skip_if_not_implemented()`**: Function providing specific functionality
- **`apply_skip_if_not_implemented()`**: Function providing specific functionality
- **`custom_tokenizers()`**: Function providing specific functionality
- **`require_bs4()`**: Function providing specific functionality
- **`require_galore_torch()`**: Function providing specific functionality
- **`require_apollo_torch()`**: Function providing specific functionality
- **`require_torch_optimi()`**: Function providing specific functionality
- **`require_lomo()`**: Function providing specific functionality
- **`require_grokadamw()`**: Function providing specific functionality
- **`require_schedulefree()`**: Function providing specific functionality
- **`require_cv2()`**: Function providing specific functionality
- **`require_levenshtein()`**: Function providing specific functionality
- **`require_nltk()`**: Function providing specific functionality
- **`require_accelerate()`**: Function providing specific functionality
- **`require_triton()`**: Function providing specific functionality
- **`require_gguf()`**: Function providing specific functionality
- **`require_fsdp()`**: Function providing specific functionality
- **`require_g2p_en()`**: Function providing specific functionality
- **`require_rjieba()`**: Function providing specific functionality
- **`require_jinja()`**: Function providing specific functionality
- **`require_jmespath()`**: Function providing specific functionality
- **`require_onnx()`**: Function providing specific functionality
- **`require_timm()`**: Function providing specific functionality

*...and 152 more functions*

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.testing_utils import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 4,079
- **File Size**: 148,848 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of exec() - potential code execution risk
- Use of pickle - potential arbitrary code execution risk
- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

This file appears to be a test file. To run tests:

```bash
pytest src/transformers/testing_utils.py
```

## Related Files

- See `src/transformers/index.md` for an index of related files in this folder
- See `src/transformers/doc.md` for folder-level documentation
- See `src/transformers/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`testing_utils.py_kw.md`](./testing_utils.py_kw.md)
- **Original source**: `../../src/transformers/testing_utils.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
