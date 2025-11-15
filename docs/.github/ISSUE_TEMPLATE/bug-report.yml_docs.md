# Documentation for `.github/ISSUE_TEMPLATE/bug-report.yml`

## File Metadata

- **Full Path**: `.github/ISSUE_TEMPLATE/bug-report.yml`
- **File Size**: 4,573 bytes
- **File Type**: .yml
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```yml
name: "\U0001F41B Bug Report"
description: Submit a bug report to help us improve transformers
labels: [ "bug" ]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for taking the time to fill out this bug report! 🤗

        Before you submit your bug report:

          - If it is your first time submitting, be sure to check our [bug report guidelines](https://github.com/huggingface/transformers/blob/main/CONTRIBUTING.md#did-you-find-a-bug)
          - Try our [docs bot](https://huggingface.co/spaces/huggingchat/hf-docs-chat) -- it might be able to help you with your issue

  - type: textarea
    id: system-info
    attributes:
      label: System Info
      description: Please share your system info with us. You can run the command `transformers env` and copy-paste its output below.
      placeholder: transformers version, platform, python version, ...
    validations:
      required: true

  - type: textarea
    id: who-can-help
    attributes:
      label: Who can help?
      description: |
        Your issue will be replied to more quickly if you can figure out the right person to tag with @
        If you know how to use git blame, that is the easiest way, otherwise, here is a rough guide of **who to tag**.

        All issues are read by one of the core maintainers, so if you don't know who to tag, just leave this blank and
        a core maintainer will ping the right person.

        Please tag fewer than 3 people.

        Models:

          - text models: @ArthurZucker @Cyrilvallez
          - vision models: @yonigozlan @molbap
          - audio models: @eustlb @ebezzam @vasqu
          - multimodal models: @zucchini-nlp
          - graph models: @clefourrier

        Library:

          - generate: @zucchini-nlp (visual-language models) or @gante (all others)
          - continuous batching: @remi-or @ArthurZucker @McPatate
          - pipelines: @Rocketknight1
          - tokenizers: @ArthurZucker and @itazap
          - trainer: @SunMarc
          - attention: @vasqu @ArthurZucker @CyrilVallez
          - model loading (from pretrained, etc): @CyrilVallez
          - distributed: @3outeille @ArthurZucker
          - CIs: @ydshieh

        Integrations:

          - ray/raytune: @richardliaw, @amogkam
          - Big Model Inference: @SunMarc
          - quantization: @SunMarc @MekkCyber
          - kernels: @MekkCyber @drbh
          - peft: @BenjaminBossan @githubnemo
        
        Devices/Backends:
        
          - AMD ROCm: @ivarflakstad
          - Intel XPU: @IlyasMoutawwakil
          - Ascend NPU: @ivarflakstad 

        Documentation: @stevhliu

        Model hub:

          - for issues with a model, report at https://discuss.huggingface.co/ and tag the model's creator.

        Research projects are not maintained and should be taken as is.

      placeholder: "@Username ..."

  - type: checkboxes
    id: information-scripts-examples
    attributes:
      label: Information
      description: 'The problem arises when using:'
      options:
        - label: "The official example scripts"
        - label: "My own modified scripts"

  - type: checkboxes
    id: information-tasks
    attributes:
      label: Tasks
      description: "The tasks I am working on are:"
      options:
        - label: "An officially supported task in the `examples` folder (such as GLUE/SQuAD, ...)"
        - label: "My own task or dataset (give details below)"

  - type: textarea
    id: reproduction
    validations:
      required: true
    attributes:
      label: Reproduction
      description: |
        Please provide a code sample that reproduces the problem you ran into. It can be a Colab link or just a code snippet.
        Please include relevant config information with your code, for example your Trainers, TRL, Peft, and DeepSpeed configs.
        If you have code snippets, error messages, stack traces please provide them here as well.
        Important! Use code tags to correctly format your code. See https://help.github.com/en/github/writing-on-github/creating-and-highlighting-code-blocks#syntax-highlighting
        Do not use screenshots, as they are hard to read and (more importantly) don't allow others to copy-and-paste your code.

      placeholder: |
        Steps to reproduce the behavior:

          1.
          2.
          3.


  - type: textarea
    id: expected-behavior
    validations:
      required: true
    attributes:
      label: Expected behavior
      description: "A clear and concise description of what you would expect to happen."

```

## High-Level Overview

This file `bug-report.yml` is located at `.github/ISSUE_TEMPLATE` in the Hugging Face Transformers repository.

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

This file is located in: `.github/ISSUE_TEMPLATE/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 127
- **File Size**: 4,573 bytes

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

Alternative implementations would depend on specific requirements and constraints.

## Testing & Usage Notes

Testing approach depends on the file type and its role in the project.

## Related Files

- See `.github/ISSUE_TEMPLATE/index.md` for an index of related files in this folder
- See `.github/ISSUE_TEMPLATE/doc.md` for folder-level documentation
- See `.github/ISSUE_TEMPLATE/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`bug-report.yml_kw.md`](./bug-report.yml_kw.md)
- **Original source**: `../../.github/ISSUE_TEMPLATE/bug-report.yml`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
