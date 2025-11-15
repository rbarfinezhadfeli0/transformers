# Keywords: add-model-like.yml

**File**: `.github/workflows/add-model-like.yml`
**Keywords extracted**: 16

---

## Keyword Index

### `PyTorch`

Occurrences: 1

Context: ...           make fix-copies        - name: Run all PyTorch modeling test         run: |           . ~/venv/b...

[View in documentation](add-model-like.yml_docs.md)

### `add_distilbert_like_config`

Occurrences: 1

Context: ...s add-new-model-like --config_file tests/fixtures/add_distilbert_like_config.json --path_to_repo .           make style       ...

[View in documentation](add-model-like.yml_docs.md)

### `bert_new`

Occurrences: 1

Context: ...loadfile -s --make-reports=tests_new_models tests/bert_new/test_modeling_bert_new.py        - name: Run styl...

[View in documentation](add-model-like.yml_docs.md)

### `config_file`

Occurrences: 1

Context: ...ivate           transformers add-new-model-like --config_file tests/fixtures/add_distilbert_like_config.json --...

[View in documentation](add-model-like.yml_docs.md)

### `failures_short`

Occurrences: 1

Context: ...ys() }}         run: cat reports/tests_new_models/failures_short.txt        - name: Test suite reports artifacts  ...

[View in documentation](add-model-like.yml_docs.md)

### `path_to_repo`

Occurrences: 1

Context: ... tests/fixtures/add_distilbert_like_config.json --path_to_repo .           make style           make fix-copies ...

[View in documentation](add-model-like.yml_docs.md)

### `pull_request`

Occurrences: 1

Context: ...     - none # put main here when this is fixed   #pull_request:   #  paths:   #    - "src/**"   #    - "tests/**...

[View in documentation](add-model-like.yml_docs.md)

### `run_all_tests_new_models_test_reports`

Occurrences: 1

Context: .../upload-artifact@v4         with:           name: run_all_tests_new_models_test_reports           path: reports/tests_new_models ...

[View in documentation](add-model-like.yml_docs.md)

### `run_tests_templates_like`

Occurrences: 1

Context: ...  types: [opened, synchronize, reopened]  jobs:   run_tests_templates_like:     name: "Add new model like template tests"   ...

[View in documentation](add-model-like.yml_docs.md)

### `test_modeling_bert_new`

Occurrences: 1

Context: ...-s --make-reports=tests_new_models tests/bert_new/test_modeling_bert_new.py        - name: Run style changes         run: ...

[View in documentation](add-model-like.yml_docs.md)

### `tests_model_like`

Occurrences: 1

Context: ...  with:           path: ~/venv/           key: v4-tests_model_like-${{ hashFiles('setup.py') }}        - name: Creat...

[View in documentation](add-model-like.yml_docs.md)

### `tests_new_models`

Occurrences: 3

Context: ... -m pytest -n 2 --dist=loadfile -s --make-reports=tests_new_models tests/bert_new/test_modeling_bert_new.py        -...

[View in documentation](add-model-like.yml_docs.md)

### `transformers_install`

Occurrences: 2

Context: ...ivate           python setup.py develop           transformers_install=$(pip list -e | grep transformers)           tran...

[View in documentation](add-model-like.yml_docs.md)

### `transformers_install_array`

Occurrences: 2

Context: ...tall=$(pip list -e | grep transformers)           transformers_install_array=($transformers_install)           transformers_lo...

[View in documentation](add-model-like.yml_docs.md)

### `transformers_loc`

Occurrences: 3

Context: ...s_install_array=($transformers_install)           transformers_loc=${transformers_install_array[-1]}           trans...

[View in documentation](add-model-like.yml_docs.md)

### `transformers_repo_loc`

Occurrences: 3

Context: ...s_loc=${transformers_install_array[-1]}           transformers_repo_loc=$(pwd .)           if [ "$transformers_loc" != "$...

[View in documentation](add-model-like.yml_docs.md)

