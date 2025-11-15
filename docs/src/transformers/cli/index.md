# Index of `src/transformers/cli/`

## Overview

The `src/transformers/cli/` folder contains the command-line interface (CLI) implementation for the Hugging Face Transformers library. This folder provides a collection of utility commands for working with models, running inference, serving models via API, and managing model development workflows.

The CLI is built using Typer, a modern Python CLI framework that leverages type hints to automatically generate command-line arguments and help text. All commands are accessible via the `transformers` console script.

## Subfolders

This folder contains no subfolders - all CLI commands are implemented as Python modules at the top level.

## Files

| Filename | Description | Documentation Links |
|----------|-------------|-------------------|
| `__init__.py` | Package initialization file (minimal, license header only) | [Docs](./__init__.py_docs.md) \| [Keywords](./__init__.py_kw.md) \| [Source](../../../../src/transformers/cli/__init__.py) |
| `add_fast_image_processor.py` | CLI tool to generate fast (torchvision-based) image processors | [Docs](./add_fast_image_processor.py_docs.md) \| [Keywords](./add_fast_image_processor.py_kw.md) \| [Source](../../../../src/transformers/cli/add_fast_image_processor.py) |
| `add_new_model_like.py` | CLI tool to scaffold new models based on existing ones | [Docs](./add_new_model_like.py_docs.md) \| [Keywords](./add_new_model_like.py_kw.md) \| [Source](../../../../src/transformers/cli/add_new_model_like.py) |
| `chat.py` | Interactive chat interface for conversational models | [Docs](./chat.py_docs.md) \| [Keywords](./chat.py_kw.md) \| [Source](../../../../src/transformers/cli/chat.py) |
| `download.py` | Download models and tokenizers from Hugging Face Hub | [Docs](./download.py_docs.md) \| [Keywords](./download.py_kw.md) \| [Source](../../../../src/transformers/cli/download.py) |
| `run.py` | Run pipeline inference on input files | [Docs](./run.py_docs.md) \| [Keywords](./run.py_kw.md) \| [Source](../../../../src/transformers/cli/run.py) |
| `serve.py` | OpenAI-compatible API server for model serving | [Docs](./serve.py_docs.md) \| [Keywords](./serve.py_kw.md) \| [Source](../../../../src/transformers/cli/serve.py) |
| `system.py` | System information and version reporting | [Docs](./system.py_docs.md) \| [Keywords](./system.py_kw.md) \| [Source](../../../../src/transformers/cli/system.py) |
| `transformers.py` | Main CLI entry point and command dispatcher | [Docs](./transformers.py_docs.md) \| [Keywords](./transformers.py_kw.md) \| [Source](../../../../src/transformers/cli/transformers.py) |

## Navigation Hints

### For New Users

1. **Start here:** [transformers.py_docs.md](./transformers.py_docs.md) - Understand the main CLI entry point
2. **Try a simple command:** [download.py_docs.md](./download.py_docs.md) - Learn to download models
3. **Explore interactive features:** [chat.py_docs.md](./chat.py_docs.md) - Chat with models

### For Developers

1. **Model serving:** [serve.py_docs.md](./serve.py_docs.md) - Deploy models with OpenAI-compatible API
2. **Model development:** [add_new_model_like.py_docs.md](./add_new_model_like.py_docs.md) - Scaffold new model architectures
3. **Performance optimization:** [add_fast_image_processor.py_docs.md](./add_fast_image_processor.py_docs.md) - Create fast image processors

### For CI/CD and Automation

1. **Batch processing:** [run.py_docs.md](./run.py_docs.md) - Run pipelines on datasets
2. **Environment debugging:** [system.py_docs.md](./system.py_docs.md) - System information reporting
3. **Pre-caching:** [download.py_docs.md](./download.py_docs.md) - Pre-download models for offline use

## CLI Command Quick Reference

```bash
# Show all available commands
transformers --help

# Download a model
transformers download bert-base-uncased

# Start an API server
transformers serve --port 8000

# Chat with a model
transformers chat http://localhost:8000/v1 gpt2

# Run pipeline inference
transformers run text-classification --input data.txt --output results.json

# Check system information
transformers env

# Get version
transformers version

# Developer tools
transformers add_new_model_like
transformers add_fast_image_processor vit
```

## Related Documentation

- [doc.md](./doc.md) - Comprehensive documentation for the CLI folder
- [sub.md](./sub.md) - Keyword index for all files in this folder
- [../../../index.md](../../../index.md) - Global repository index
- [../../../keywords.md](../../../keywords.md) - Global keyword index
- [../../../comprehensive_book.md](../../../comprehensive_book.md) - Full repository documentation book
