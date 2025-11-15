# Keywords: CONTRIBUTING.md

**File**: `CONTRIBUTING.md`
**Keywords extracted**: 41

---

## Keyword Index

### `AutoModel`

Occurrences: 1

Context: ... paper link, and basic usage with `Pipeline` and `AutoModel` - Add the model to the appropriate TOC files  ☐ ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `AutoProcessor`

Occurrences: 1

Context: ..._pretrained("org/model-name")         processor = AutoProcessor.from_pretrained("org/model-name")          inputs...

[View in documentation](CONTRIBUTING.md_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...ers/issues/36978) - Fast processors inherit from `BaseImageProcessorFast` - Examples: `LlavaOnevisionImageProcessorFast`, ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `GitHub`

Occurrences: 6

Context: ...was not already reported** (use the search bar on GitHub under Issues). Your issue should also be related ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...<!--- Copyright 2020 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](CONTRIBUTING.md_docs.md)

### `IntegrationTest`

Occurrences: 1

Context: ...with exact output matching**  At minimum, add an `IntegrationTest` class that tests end-to-end generation (processi...

[View in documentation](CONTRIBUTING.md_docs.md)

### `LlavaOnevisionImageProcessorFast`

Occurrences: 1

Context: ...nherit from `BaseImageProcessorFast` - Examples: `LlavaOnevisionImageProcessorFast`, `Idefics2ImageProcessorFast`  ☐ **3. Create a w...

[View in documentation](CONTRIBUTING.md_docs.md)

### `ModelTester`

Occurrences: 1

Context: ...u are adding a new model, make sure you use      `ModelTester.all_model_classes = (MyModel, MyModelWithLMHead,....

[View in documentation](CONTRIBUTING.md_docs.md)

### `MyModel`

Occurrences: 1

Context: ...re you use      `ModelTester.all_model_classes = (MyModel, MyModelWithLMHead,...)` to trigger the common te...

[View in documentation](CONTRIBUTING.md_docs.md)

### `MyModelForConditionalGeneration`

Occurrences: 1

Context: ...def test_model_integration(self):         model = MyModelForConditionalGeneration.from_pretrained("org/model-name")         process...

[View in documentation](CONTRIBUTING.md_docs.md)

### `MyModelIntegrationTest`

Occurrences: 1

Context: ...d real inputs - Example pattern:  ```python class MyModelIntegrationTest(unittest.TestCase):     @slow     def test_model_...

[View in documentation](CONTRIBUTING.md_docs.md)

### `PowerShell`

Occurrences: 1

Context: ...iable.  You can now use `make` from any terminal (PowerShell, cmd.exe, etc.)! 🎉  ### Sync a forked repository ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...our **OS type and version** and **Python**, and **PyTorch** versions when applicable. * A short, self-conta...

[View in documentation](CONTRIBUTING.md_docs.md)

### `TestCase`

Occurrences: 1

Context: ...  ```python class MyModelIntegrationTest(unittest.TestCase):     @slow     def test_model_integration(self):...

[View in documentation](CONTRIBUTING.md_docs.md)

### `add_new_model_like`

Occurrences: 1

Context: ...gface/transformers/blob/main/src/transformers/cli/add_new_model_like.py) to generate a modular skeleton and get starte...

[View in documentation](CONTRIBUTING.md_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ... a new model, make sure you use      `ModelTester.all_model_classes = (MyModel, MyModelWithLMHead,...)` to trigger th...

[View in documentation](CONTRIBUTING.md_docs.md)

### `auto_docstring`

Occurrences: 1

Context: ...anguage patterns - Use provided decorators like (`auto_docstring`, `can_return_tuple`, `check_model_inputs` and `_...

[View in documentation](CONTRIBUTING.md_docs.md)

### `build_dir`

Occurrences: 1

Context: ...  doc-builder build transformers docs/source/en --build_dir ~/tmp/test-build    ```     This will build the d...

[View in documentation](CONTRIBUTING.md_docs.md)

### `can_return_tuple`

Occurrences: 1

Context: ... Use provided decorators like (`auto_docstring`, `can_return_tuple`, `check_model_inputs` and `_can_record_outputs`)...

[View in documentation](CONTRIBUTING.md_docs.md)

### `check_model_inputs`

Occurrences: 1

Context: ...tors like (`auto_docstring`, `can_return_tuple`, `check_model_inputs` and `_can_record_outputs`) where relevant.  - Do...

[View in documentation](CONTRIBUTING.md_docs.md)

### `convert_llava_onevision_weights_to_hf`

Occurrences: 2

Context: ...les and documentation in the script - Examples: [`convert_llava_onevision_weights_to_hf.py`](https://github.com/huggingface/transformers/...

[View in documentation](CONTRIBUTING.md_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...:         model = MyModelForConditionalGeneration.from_pretrained("org/model-name")         processor = AutoProcess...

[View in documentation](CONTRIBUTING.md_docs.md)

### `llava_onevision`

Occurrences: 2

Context: ...ce/transformers/blob/main/src/transformers/models/llava_onevision/convert_llava_onevision_weights_to_hf.py), [`conv...

[View in documentation](CONTRIBUTING.md_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...s="pt")         output = model.generate(**inputs, max_new_tokens=20)          EXPECTED_TEXT = "exact expected outp...

[View in documentation](CONTRIBUTING.md_docs.md)

### `model_doc`

Occurrences: 2

Context: ...tion:  - Create if the cli hasn't `docs/source/en/model_doc/<model_name>.md` with usage examples - Include mo...

[View in documentation](CONTRIBUTING.md_docs.md)

### `model_name`

Occurrences: 7

Context: ... modular architecture pattern. Create a `modular_<model_name>.py` file using the modular model converter:  - U...

[View in documentation](CONTRIBUTING.md_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ...c methods must have informative docstrings (see [`modeling_bert.py`](https://github.com/huggingface/transformers/...

[View in documentation](CONTRIBUTING.md_docs.md)

### `modified_file`

Occurrences: 1

Context: ...locally with `git commit`:     ```bash    git add modified_file.py    git commit    ```     Please remember to wr...

[View in documentation](CONTRIBUTING.md_docs.md)

### `modular_model_converter`

Occurrences: 2

Context: ...dular file is correct, run:  ```bash python utils/modular_model_converter.py <model_name> ```  This will generate the separ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `modular_transformers`

Occurrences: 2

Context: ...formers](https://huggingface.co/docs/transformers/modular_transformers).  ### Vision-Language Model Contribution Checkli...

[View in documentation](CONTRIBUTING.md_docs.md)

### `my_new_model`

Occurrences: 3

Context: ...ng      `RUN_SLOW=1 python -m pytest tests/models/my_new_model/test_my_new_model.py`. - If you are adding a new ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `pr_checks`

Occurrences: 2

Context: ...Request](https://huggingface.co/docs/transformers/pr_checks) guide.     If you're modifying documents under t...

[View in documentation](CONTRIBUTING.md_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt")         output = model.generate(**inputs, m...

[View in documentation](CONTRIBUTING.md_docs.md)

### `test_model_integration`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_model_integration(self):         model = MyModelForConditionalGener...

[View in documentation](CONTRIBUTING.md_docs.md)

### `test_modeling_llava_onevision`

Occurrences: 1

Context: ...CTED_TEXT) ```  See `tests/models/llava_onevision/test_modeling_llava_onevision.py` for complete examples.  ☐ **5. Update documen...

[View in documentation](CONTRIBUTING.md_docs.md)

### `test_my_new_model`

Occurrences: 1

Context: ...SLOW=1 python -m pytest tests/models/my_new_model/test_my_new_model.py`. - If you are adding a new tokenizer, write t...

[View in documentation](CONTRIBUTING.md_docs.md)

### `test_tokenization_`

Occurrences: 1

Context: ...1 python -m pytest tests/models/{your_model_name}/test_tokenization_{your_model_name}.py` passes. - CircleCI does not ...

[View in documentation](CONTRIBUTING.md_docs.md)

### `testing_utils`

Occurrences: 2

Context: ...s and additional information can be found in the [testing_utils.py](https://github.com/huggingface/transformers/b...

[View in documentation](CONTRIBUTING.md_docs.md)

### `transformers_as_backend`

Occurrences: 1

Context: ...ementation in ["Transformers modeling backend"](./transformers_as_backend#multimodal-models)  To verify your modular file i...

[View in documentation](CONTRIBUTING.md_docs.md)

### `transformers_cli`

Occurrences: 1

Context: ...sitory:  ```bash python src/transformers/commands/transformers_cli.py env ```  ### Do you want a new feature?  If th...

[View in documentation](CONTRIBUTING.md_docs.md)

### `your_model_name`

Occurrences: 2

Context: ...e      `RUN_SLOW=1 python -m pytest tests/models/{your_model_name}/test_tokenization_{your_model_name}.py` passes. ...

[View in documentation](CONTRIBUTING.md_docs.md)

