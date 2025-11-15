# Documentation for src/transformers/cli/add_new_model_like.py

## File Metadata

**Path:** `src/transformers/cli/add_new_model_like.py`
**Size:** 784 lines
**Purpose:** CLI tool to scaffold new models based on existing ones

## High-Level Overview

This powerful CLI tool automates the tedious process of adding a new model architecture to Transformers by copying and adapting an existing model. It handles:

- Creating model folder structure
- Generating modular model files (inheriting from existing models)
- Updating auto mappings
- Creating test files
- Generating documentation templates
- Running code formatters

### Use Case

When adding a new model that's similar to an existing one (e.g., a BERT variant), instead of manually copying and modifying hundreds of lines, this tool automates the scaffolding.

## Key Components

### ModelInfos Class (Lines 125-157)

Retrieves metadata about existing models:

```python
class ModelInfos:
    def __init__(self, lowercase_name: str):
        self.lowercase_name = lowercase_name
        self.paper_name = MODEL_NAMES_MAPPING[lowercase_name]
        self.config_class = CONFIG_MAPPING_NAMES[lowercase_name]
        self.tokenizer_class = ...
        self.image_processor_class = ...
```

### Core Functions

#### get_user_input() (Lines 675-783)

Interactive prompts to gather:
- Old model to base on
- New model name
- Which components to create (tokenizer, image processor, etc.)

#### create_modular_file() (Lines 408-458)

Generates a modular file that subclasses the old model:

```python
# Generated code:
from ..bert.modeling_bert import BertModel, BertConfig

class NewModelModel(BertModel):
    pass

class NewModelConfig(BertConfig):
    pass
```

#### _add_new_model_like_internal() (Lines 513-613)

Orchestrates the entire process:
1. Create model folder
2. Generate modular file
3. Create __init__.py
4. Update auto mappings
5. Generate tests
6. Create documentation
7. Run formatters
8. Convert modular to non-modular (optional)

## Inline Code Examples

### Example 1: Basic Usage

```bash
transformers add_new_model_like

# Interactive prompts:
# What model would you like to duplicate? llama
# What is the new model name? my_llama
# What is the fully cased name? MyLlama
# Do you want to create a new tokenizer? n
# ...
```

### Example 2: Programmatic Usage

```python
from transformers.cli.add_new_model_like import add_new_model_like

add_new_model_like(repo_path="/path/to/transformers")
```

### Example 3: Generated Structure

```
transformers/
└── models/
    └── my_llama/
        ├── __init__.py
        ├── modular_my_llama.py          # Generated modular file
        ├── configuration_my_llama.py     # Converted from modular
        ├── modeling_my_llama.py          # Converted from modular
        └── tokenization_my_llama.py      # Converted from modular
```

## Design & Architecture

### Modular Approach

The tool generates "modular" files first, which are simple subclasses:

```python
# Modular file (temporary)
from ..llama.configuration_llama import LlamaConfig

class MyLlamaConfig(LlamaConfig):
    pass
```

Then converts them to standalone files via `modular_model_converter.py`.

**Why modular first?**
- Simpler code generation
- Less error-prone than copying full implementations
- Easier to validate correctness

### LibCST for Code Analysis

Uses `libcst` library for robust Python parsing:

```python
class ClassFinder(CSTVisitor):
    def visit_ClassDef(self, node: cst.ClassDef):
        self.classes.append(node.name.value)
```

More reliable than regex for complex Python syntax.

### Auto Mappings Update

Automatically registers the new model in:
- `CONFIG_MAPPING_NAMES`
- `MODEL_NAMES_MAPPING`
- `TOKENIZER_MAPPING_NAMES`
- `IMAGE_PROCESSOR_MAPPING_NAMES`
- etc.

Ensures the Auto classes can discover the new model.

## Workflow

### Typical Workflow

1. **Choose base model:** Select similar existing model
2. **Run tool:** `transformers add_new_model_like`
3. **Review generated code:** Check modular_*.py
4. **Customize:** Modify generated classes as needed
5. **Convert:** Tool runs `modular_model_converter.py`
6. **Test:** Run generated tests
7. **Document:** Fill in generated doc template

### Post-Generation Checklist

- [ ] Update model configuration with correct defaults
- [ ] Implement model-specific forward pass modifications
- [ ] Add proper weight initialization
- [ ] Test numerical equivalence with reference implementation
- [ ] Fill out documentation template
- [ ] Add usage examples

## Related Files

- [add_new_model_like.py_kw.md](./add_new_model_like.py_kw.md) - Keywords
- [add_fast_image_processor.py_docs.md](./add_fast_image_processor.py_docs.md) - Related tool
- [../../../docs/index.md](../../../docs/index.md) - Global index
