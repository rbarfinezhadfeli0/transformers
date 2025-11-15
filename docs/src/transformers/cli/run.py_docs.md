# Documentation for src/transformers/cli/run.py

## File Metadata

**Path:** `src/transformers/cli/run.py`
**Size:** 102 lines
**Purpose:** CLI command to run transformers pipelines on input files

## High-Level Overview

The `run.py` module enables batch inference via the Transformers pipeline API directly from the command line. It bridges file I/O with the Pipeline abstraction, allowing users to process datasets without writing Python code.

### Key Features

- Execute any supported pipeline task (text-classification, NER, translation, etc.)
- Read from various formats (JSON, CSV, pipe-delimited)
- Write results to files
- Support multi-column inputs for complex tasks

## Detailed Walkthrough

### Main Function: `run()` (Lines 29-88)

**Parameters:**
- `task`: The pipeline task to execute (e.g., TEXT_CLASSIFICATION, NER)
- `input/output`: File paths for data I/O
- `model`: Model identifier or path
- `format`: Input file format (auto-inferred or specified)
- `device`: CPU (-1) or GPU (0, 1, ...)
- `column`: Column names for multi-column CSV/JSON inputs

**Execution Flow:**
1. Initialize pipeline with specified task and model
2. Create data reader based on format
3. Iterate through input, apply pipeline
4. Save results to output file

### Format Inference (Lines 90-101)

```python
def _try_infer_format_from_ext(path: str) -> str:
    if not path:
        return "pipe"

    for ext in PipelineDataFormat.SUPPORTED_FORMATS:
        if path.endswith(ext):
            return ext

    raise Exception(...)
```

Automatically detects input format from file extension, defaulting to pipe-delimited if ambiguous.

## Inline Code Examples

### Example 1: Text Classification

```bash
transformers run text-classification \\
  --input reviews.txt \\
  --output results.json \\
  --model distilbert-base-uncased-finetuned-sst-2-english
```

### Example 2: Named Entity Recognition

```bash
transformers run ner \\
  --input documents.csv \\
  --output entities.json \\
  --column text \\
  --format csv
```

### Example 3: GPU Inference

```bash
transformers run translation \\
  --input english.txt \\
  --output french.txt \\
  --model Helsinki-NLP/opus-mt-en-fr \\
  --device 0
```

## Design & Architecture

The run command follows a **pipeline pattern** where data flows through:
1. **Reader** (PipelineDataFormat) → parses input
2. **Pipeline** (task-specific) → processes data
3. **Writer** (PipelineDataFormat) → saves output

This separation allows format and task to vary independently.

## Related Files

- [run.py_kw.md](./run.py_kw.md) - Keywords
- [../../../docs/index.md](../../../docs/index.md) - Global index
