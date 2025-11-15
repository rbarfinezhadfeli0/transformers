# Documentation for src/transformers/cli/add_fast_image_processor.py

## File Metadata

**Path:** `src/transformers/cli/add_fast_image_processor.py`
**Size:** 516 lines
**Purpose:** CLI tool to generate fast (torchvision-based) image processors from slow ones

## High-Level Overview

This module automates the creation of "fast" image processors that use torchvision operations instead of pure Python/PIL. Fast image processors offer significant performance improvements through GPU acceleration and optimized operations.

### What It Does

1. Analyzes existing slow image processor
2. Generates fast image processor class inheriting from `BaseImageProcessorFast`
3. Updates model `__init__.py` to register the fast processor
4. Adds fast processor to auto mappings
5. Updates documentation
6. Adds tests
7. Runs code formatters

### Generated File Structure

```python
# Example: modeling_xxx_fast.py
class XXXImageProcessorFast(BaseImageProcessorFast):
    resample = PILImageResampling.BILINEAR
    image_mean = [0.5, 0.5, 0.5]
    image_std = [0.5, 0.5, 0.5]
    # ... default values extracted from slow processor
```

## Key Functions

### add_fast_image_processor(model_name: str)

Main entry point that orchestrates the process:

```python
def add_fast_image_processor(model_name: str):
    # 1. Find slow image processor
    # 2. Extract class name
    # 3. Add to model __init__.py
    # 4. Add to auto mappings
    # 5. Add to documentation
    # 6. Add to tests
    # 7. Create fast processor file
```

### add_fast_image_processor_file(...)

Creates the actual fast processor Python file:

- Parses slow processor's `__init__` method
- Extracts default values for image processing params
- Generates class with appropriate defaults
- Adds necessary imports

## Inline Code Examples

### Example 1: Basic Usage

```bash
transformers add_fast_image_processor vit
```

This generates `src/transformers/models/vit/image_processing_vit_fast.py`.

### Example 2: Programmatic Usage

```python
from transformers.cli.add_fast_image_processor import add_fast_image_processor

add_fast_image_processor(model_name="resnet")
```

### Example 3: Resulting Fast Processor

```python
# Generated: image_processing_vit_fast.py
from ...image_processing_utils_fast import BaseImageProcessorFast
from ...image_utils import PILImageResampling
from ...utils import auto_docstring

@auto_docstring
class ViTImageProcessorFast(BaseImageProcessorFast):
    resample = PILImageResampling.BILINEAR
    image_mean = [0.5, 0.5, 0.5]
    image_std = [0.5, 0.5, 0.5]
    size = {"height": 224, "width": 224}
    do_resize = True
    do_center_crop = False
    do_rescale = True
    do_normalize = True
    do_convert_rgb = True
```

## Design & Architecture

### Code Generation Strategy

The tool uses **regex-based parsing** to extract information from the slow processor:

```python
pattern = r"class (\w*ImageProcessor)"
image_processor_name = re.findall(pattern, content_base_file)
```

**Pros:** Simple, no AST parsing needed for basic extraction
**Cons:** Fragile if code structure varies

### Template-Based Generation

Generates code using f-strings with fixed templates:

```python
content = (
    f"@auto_docstring\n"
    f"class {fast_image_processor_name}(BaseImageProcessorFast):\n"
    f"    resample = {default_args_dict.get('resample')}\n"
    # ...
)
```

### Integration Points

The tool modifies multiple files:
1. **Model __init__.py** - Add import statement
2. **Auto mappings** - Register in `image_processing_auto.py`
3. **Documentation** - Add autodoc directives
4. **Tests** - Update test file with fast processor

## Workflow & Best Practices

### Typical Workflow

1. **Implement slow processor** - Standard PIL/Python implementation
2. **Run add_fast_image_processor** - Generate fast version
3. **Review generated code** - Check defaults, add custom preprocessing if needed
4. **Test both processors** - Ensure numerical equivalence
5. **Benchmark** - Verify performance improvement

### When to Use Fast Processors

**Use when:**
- Image preprocessing is a bottleneck
- Running on GPU-enabled systems
- Processing large batches

**Skip when:**
- Preprocessing involves custom operations not in torchvision
- CPU-only deployment
- Tiny batch sizes (overhead dominates)

## Related Files

- [add_fast_image_processor.py_kw.md](./add_fast_image_processor.py_kw.md) - Keywords
- [add_new_model_like.py_docs.md](./add_new_model_like.py_docs.md) - Related model scaffolding tool
- [../../../docs/index.md](../../../docs/index.md) - Global index
