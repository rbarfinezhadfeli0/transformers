# Documentation for `.github/conda/meta.yaml`

## File Metadata

- **Full Path**: `.github/conda/meta.yaml`
- **File Size**: 1,004 bytes
- **File Type**: .yaml
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```yaml
{% set name = "transformers" %}

package:
  name: "{{ name|lower }}"
  version: "{{ TRANSFORMERS_VERSION }}"

source:
  path: ../../

build:
  noarch: python

requirements:
  host:
    - python
    - pip
    - numpy >=1.17
    - dataclasses
    - huggingface_hub
    - packaging
    - filelock
    - requests
    - tqdm >=4.27
    - sacremoses
    - regex !=2019.12.17
    - protobuf
    - tokenizers >=0.11.1,!=0.11.3,<0.13
    - pyyaml >=5.1
    - safetensors
    - fsspec
  run:
    - python
    - numpy >=1.17
    - dataclasses
    - huggingface_hub
    - packaging
    - filelock
    - requests
    - tqdm >=4.27
    - sacremoses
    - regex !=2019.12.17
    - protobuf
    - tokenizers >=0.11.1,!=0.11.3,<0.13
    - pyyaml >=5.1
    - safetensors
    - fsspec

test:
  imports:
    - transformers

about:
  home: https://huggingface.co
  license: Apache License 2.0
  license_file: LICENSE
  summary: "🤗Transformers: State-of-the-art Natural Language Processing for Pytorch and TensorFlow 2.0."

```

## High-Level Overview

This file `meta.yaml` is located at `.github/conda` in the Hugging Face Transformers repository.

**File Type**: Configuration file

This file contains configuration data in a structured format, used to configure various aspects of the project.

## Detailed Walkthrough

### YAML Configuration

This YAML file contains configuration settings used by the project. YAML is a human-readable data serialization
format commonly used for configuration files.

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `.github/conda/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 57
- **File Size**: 1,004 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `.github/conda/index.md` for an index of related files in this folder
- See `.github/conda/doc.md` for folder-level documentation
- See `.github/conda/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`meta.yaml_kw.md`](./meta.yaml_kw.md)
- **Original source**: `../../.github/conda/meta.yaml`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
