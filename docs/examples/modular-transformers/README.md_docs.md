# Documentation for `examples/modular-transformers/README.md`

## File Metadata

- **Full Path**: `examples/modular-transformers/README.md`
- **File Size**: 1,320 bytes
- **File Type**: .md
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```md
# Using the `modular_converter` linter

`pip install libcst` is a must!

# `sh examples/modular-transformers/convert_examples.sh` to get the converted outputs

The modular converter is a new `linter` specific to `transformers`. It allows us to unpack inheritance in python to convert a modular file like `modular_gemma.py` into a `single model single file`. 

Examples of possible usage are available in the `examples/modular-transformers`, or `modular_gemma` for a full model usage.

`python utils/modular_model_converter.py --files_to_parse "/Users/arthurzucker/Work/transformers/examples/modular-transformers/modular_my_new_model2.py"`

## How it works
We use the `libcst` parser to produce an AST representation of the `modular_xxx.py` file. For any imports that are made from `transformers.models.modeling_xxxx` we parse the source code of that module, and build a class dependency mapping, which allows us to unpack the modularerence dependencies.

The code from the `modular` file and the class dependency mapping are "merged" to produce the single model single file. 
We use ruff to automatically remove the potential duplicate imports.

## Why we use libcst instead of the native AST?
AST is super powerful, but it does not keep the `docstring`, `comment` or code formatting. Thus we decided to go with `libcst`
```

## High-Level Overview

This file `README.md` is located at `examples/modular-transformers` in the Hugging Face Transformers repository.

**File Type**: Markdown documentation

This file contains human-readable documentation in Markdown format.

## Detailed Walkthrough

### Document Structure

This Markdown document contains 4 sections:

1. Using the `modular_converter` linter
2. `sh examples/modular-transformers/convert_examples.sh` to get the converted outputs
3. How it works
4. Why we use libcst instead of the native AST?

## Inline Code Examples

No executable code examples applicable for this file type.

## Design & Architecture

### Location in Project Structure

This file is located in: `examples/modular-transformers/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 20
- **File Size**: 1,320 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `examples/modular-transformers/index.md` for an index of related files in this folder
- See `examples/modular-transformers/doc.md` for folder-level documentation
- See `examples/modular-transformers/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`README.md_kw.md`](./README.md_kw.md)
- **Original source**: `../../examples/modular-transformers/README.md`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
