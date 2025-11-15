# Documentation for src/transformers/cli/download.py

## File Metadata

**Path:** `src/transformers/cli/download.py`
**Size:** 41 lines
**Purpose:** CLI command to download models and tokenizers from the Hugging Face Hub

## Original Source

```python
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
from typing import Annotated, Optional

import typer


def download(
    model_id: Annotated[str, typer.Argument(help="The model ID to download")],
    cache_dir: Annotated[Optional[str], typer.Option(help="Directory where to save files.")] = None,
    force_download: Annotated[
        bool, typer.Option(help="If set, the files will be downloaded even if they are already cached locally.")
    ] = False,
    trust_remote_code: Annotated[
        bool,
        typer.Option(
            help="Whether or not to allow for custom models defined on the Hub in their own modeling files. Use only if you've reviewed the code as it will execute on your local machine"
        ),
    ] = False,
):
    """Download a model and its tokenizer from the Hub."""
    from ..models.auto import AutoModel, AutoTokenizer

    AutoModel.from_pretrained(
        model_id, cache_dir=cache_dir, force_download=force_download, trust_remote_code=trust_remote_code
    )
    AutoTokenizer.from_pretrained(
        model_id, cache_dir=cache_dir, force_download=force_download, trust_remote_code=trust_remote_code
    )
```

## High-Level Overview

The `download.py` file implements a simple but essential CLI command for pre-downloading models and tokenizers from the Hugging Face Hub to local cache. This is particularly useful for:

- **Offline Usage:** Pre-fetch models before working in environments without internet access
- **CI/CD Pipelines:** Cache models during build/setup stages
- **Performance:** Avoid download latency during inference/training
- **Disk Management:** Explicitly control where models are stored

### Key Responsibilities

1. Accepts model identifier and download configuration via CLI arguments
2. Downloads both model and tokenizer using Auto classes
3. Handles caching, force re-download, and remote code execution policies

## Detailed Walkthrough

### Import Statements (Lines 14-16)

```python
from typing import Annotated, Optional
import typer
```

**Annotated:** Type hint that allows attaching metadata to types (used by Typer for CLI argument configuration)
**Optional:** Indicates a parameter can be None
**typer:** Modern CLI framework that uses Python type hints to generate CLI interfaces

### Function Signature (Lines 19-31)

```python
def download(
    model_id: Annotated[str, typer.Argument(help="The model ID to download")],
    cache_dir: Annotated[Optional[str], typer.Option(help="Directory where to save files.")] = None,
    force_download: Annotated[
        bool, typer.Option(help="If set, the files will be downloaded even if they are already cached locally.")
    ] = False,
    trust_remote_code: Annotated[
        bool,
        typer.Option(
            help="Whether or not to allow for custom models defined on the Hub in their own modeling files. Use only if you've reviewed the code as it will execute on your local machine"
        ),
    ] = False,
):
```

#### Parameter: `model_id`

- **Type:** String (required positional argument)
- **Purpose:** Hub model identifier (e.g., "bert-base-uncased", "meta-llama/Llama-2-7b")
- **Validation:** Typer ensures this argument is provided; will error if missing
- **Format:** Typically "organization/model-name" or just "model-name"

#### Parameter: `cache_dir`

- **Type:** Optional string (CLI option: `--cache-dir`)
- **Default:** None (uses default HuggingFace cache: `~/.cache/huggingface/`)
- **Purpose:** Custom directory for storing downloaded files
- **Use Case:** Useful for shared filesystems, Docker containers, or custom disk layouts

#### Parameter: `force_download`

- **Type:** Boolean (CLI flag: `--force-download`)
- **Default:** False
- **Purpose:** Re-download files even if already cached
- **Use Case:** Update corrupted cache, get latest model revisions, testing

#### Parameter: `trust_remote_code`

- **Type:** Boolean (CLI flag: `--trust-remote-code`)
- **Default:** False (secure by default)
- **Purpose:** Allow execution of custom modeling code from Hub
- **Security Warning:** Only enable after reviewing the model's code, as it executes arbitrary Python
- **Use Case:** Required for models with custom architectures not in standard Transformers

### Function Body (Lines 33-40)

```python
from ..models.auto import AutoModel, AutoTokenizer
```

**Lazy Import:** Imports are inside the function to avoid loading transformers.models at module import time, improving CLI startup performance.

**Auto Classes:** These factory classes automatically determine the correct model/tokenizer class based on configuration files in the model repository.

```python
AutoModel.from_pretrained(
    model_id, cache_dir=cache_dir, force_download=force_download, trust_remote_code=trust_remote_code
)
```

**Model Download:**
- Fetches model configuration, weights, and related files
- Downloads to cache (or specified directory)
- Returns model instance (though the return value is discarded here)

**Download Components:**
- `config.json`: Model architecture specification
- `pytorch_model.bin` or similar: Model weights
- Additional files: generation_config.json, etc.

```python
AutoTokenizer.from_pretrained(
    model_id, cache_dir=cache_dir, force_download=force_download, trust_remote_code=trust_remote_code
)
```

**Tokenizer Download:**
- Fetches tokenizer configuration and vocabulary files
- Examples: vocab.txt, tokenizer.json, special_tokens_map.json
- Returns tokenizer instance (discarded)

## Inline Code Examples

### Example 1: Basic Download

```bash
# Command line usage
transformers download bert-base-uncased
```

```python
# Programmatic equivalent
from transformers.cli.download import download

download(model_id="bert-base-uncased")
# Downloads to ~/.cache/huggingface/hub/
```

### Example 2: Custom Cache Directory

```bash
transformers download gpt2 --cache-dir /mnt/models/
```

```python
download(
    model_id="gpt2",
    cache_dir="/mnt/models/"
)
# Models stored in /mnt/models/ instead of default cache
```

### Example 3: Force Re-download

```bash
transformers download roberta-base --force-download
```

```python
download(
    model_id="roberta-base",
    force_download=True
)
# Re-downloads even if already cached (useful if cache corrupted)
```

### Example 4: Downloading Models with Custom Code

```bash
transformers download microsoft/phi-2 --trust-remote-code
```

```python
download(
    model_id="microsoft/phi-2",
    trust_remote_code=True
)
# SECURITY WARNING: Only use with models you trust!
```

### Example 5: Batch Download Script

```python
# Download multiple models for offline use
models_to_download = [
    "bert-base-uncased",
    "gpt2",
    "t5-small",
    "facebook/bart-base"
]

for model_id in models_to_download:
    print(f"Downloading {model_id}...")
    download(model_id=model_id, cache_dir="/data/models/")
    print(f"✓ {model_id} downloaded successfully")
```

## Design & Architecture

### CLI Integration

This function integrates into the Transformers CLI via the `transformers.py` app:

```python
# In transformers.py
from transformers.cli.download import download
app.command()(download)
```

Typer automatically generates:
- Argument parsing
- Help text (`transformers download --help`)
- Type validation
- Error messages

### Separation from Core Library

The download functionality is CLI-specific because:
- Most users download implicitly via `from_pretrained()` calls
- CLI provides explicit pre-caching for specific workflows
- Keeps core library focused on inference/training

### Auto Classes Pattern

Using `AutoModel` and `AutoTokenizer` provides:
- **Model Agnostic:** Works with any model architecture
- **Configuration-Driven:** Automatically selects correct classes
- **Future-Proof:** New models work automatically

## Performance & Complexity

### Time Complexity

**Network-Bound:** O(n) where n is total file size to download
**Disk I/O:** O(n) for writing files

Typical download times:
- Small model (BERT-base): 1-2 minutes on fast connection (~400MB)
- Medium model (GPT-2): 3-5 minutes (~500MB)
- Large model (Llama-2-7b): 15-30 minutes (~13GB)

### Space Complexity

**Disk Usage:**
- Models: 100MB (small) to 150GB+ (very large)
- Tokenizers: Typically < 10MB
- Cache structure: Additional metadata files

### Optimization Considerations

**Already Optimized:**
- HuggingFace Hub uses CDN for fast downloads
- Partial downloads resume if interrupted
- Cached files reused across sessions

**Potential Improvements:**
- Parallel downloads of multiple files (currently sequential)
- Progress bars for user feedback
- Selective download (model OR tokenizer, not both)

## Security & Safety Considerations

### Critical Security Parameter: `trust_remote_code`

**Default: False (Secure)**

When `False`:
- Only allows standard Transformers model classes
- No arbitrary code execution from Hub

When `True`:
- Downloads and executes Python files from model repo
- **Risk:** Malicious code could steal data, install malware, etc.
- **Mitigation:** Only use with models from trusted sources

### Verification Checklist Before Using `--trust-remote-code`

1. Check model author reputation
2. Review model's code files on Hub (modeling_xxx.py)
3. Look for community feedback/issues
4. Consider using in isolated environment (container, VM)

### Cache Security

**Default Cache Location:** `~/.cache/huggingface/`

**Risks:**
- Models may contain embedded data from training
- Shared systems: other users may access cached models
- Disk space exhaustion

**Mitigations:**
- Use custom `cache_dir` with appropriate permissions
- Regular cache cleanup
- Monitor disk usage

### Network Security

Downloads use HTTPS to Hugging Face Hub:
- TLS encryption prevents MITM attacks
- Files include checksums for integrity verification

## Alternatives & Variants

### Alternative 1: Direct huggingface_hub Usage

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="bert-base-uncased",
    cache_dir="/data/models/"
)
```

**Pros:** More fine-grained control, download entire repo
**Cons:** Doesn't validate model compatibility with Transformers

### Alternative 2: Pipeline-Based Download

```python
from transformers import pipeline

# Download happens automatically
pipe = pipeline("text-classification", model="distilbert-base-uncased")
```

**Pros:** Simpler for end users
**Cons:** Downloads during first use, not pre-cached

### Alternative 3: Selective Download

```python
# Download only tokenizer
from transformers import AutoTokenizer
AutoTokenizer.from_pretrained("gpt2")

# Download only model
from transformers import AutoModel
AutoModel.from_pretrained("gpt2")
```

**Pros:** Saves bandwidth/disk if only one component needed
**Cons:** Requires more knowledge of what you need

## Testing & Usage Notes

### Unit Testing

```python
import unittest
from unittest.mock import patch, MagicMock
from transformers.cli.download import download

class TestDownloadCommand(unittest.TestCase):
    @patch('transformers.cli.download.AutoModel.from_pretrained')
    @patch('transformers.cli.download.AutoTokenizer.from_pretrained')
    def test_download_basic(self, mock_tokenizer, mock_model):
        """Test basic download functionality."""
        download(model_id="bert-base-uncased")

        mock_model.assert_called_once_with(
            "bert-base-uncased",
            cache_dir=None,
            force_download=False,
            trust_remote_code=False
        )
        mock_tokenizer.assert_called_once()

    @patch('transformers.cli.download.AutoModel.from_pretrained')
    @patch('transformers.cli.download.AutoTokenizer.from_pretrained')
    def test_download_with_custom_cache(self, mock_tokenizer, mock_model):
        """Test download with custom cache directory."""
        download(
            model_id="gpt2",
            cache_dir="/tmp/cache"
        )

        assert mock_model.call_args[1]['cache_dir'] == "/tmp/cache"
```

### Integration Testing

```python
import tempfile
import os
from transformers.cli.download import download

def test_download_integration():
    """Integration test: actually download a small model."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Download a tiny model for testing
        download(
            model_id="hf-internal-testing/tiny-random-bert",
            cache_dir=tmpdir
        )

        # Verify files were downloaded
        assert os.path.exists(tmpdir)
        files = os.listdir(tmpdir)
        assert len(files) > 0  # Some files downloaded
```

### Common Issues

**Issue 1: Network Timeout**
```
HTTPSConnectionPool(...): Read timed out
```
**Solution:** Retry with better connection or increase timeout via environment variable

**Issue 2: Insufficient Disk Space**
```
OSError: [Errno 28] No space left on device
```
**Solution:** Free up space or use `--cache-dir` pointing to larger volume

**Issue 3: Model Not Found**
```
HuggingFaceHubHTTPError: 404 Client Error
```
**Solution:** Verify model ID spelling, check if model exists on Hub

## Related Files

- [download.py_kw.md](./download.py_kw.md) - Keywords for this file
- [transformers.py_docs.md](./transformers.py_docs.md) - CLI app that registers this command
- [serve.py_docs.md](./serve.py_docs.md) - Uses downloaded models for serving
- [../../../docs/index.md](../../../index.md) - Global documentation index

## Conclusion

The `download.py` module provides a straightforward CLI interface for pre-downloading Hugging Face models and tokenizers. Its simplicity belies its importance in offline workflows, CI/CD pipelines, and production deployments where explicit cache management is crucial. By leveraging Auto classes and Typer's type-hint-based CLI generation, it achieves maximum functionality with minimal code.
