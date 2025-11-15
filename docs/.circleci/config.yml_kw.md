# Keywords: config.yml

**File**: `.circleci/config.yml`
**Keywords extracted**: 41

---

## Keyword Index

### `check_all`

Occurrences: 1

Context: ...        - run: python utils/check_docstrings.py --check_all      check_repository_consistency:         workin...

[View in documentation](config.yml_docs.md)

### `check_circleci_user`

Occurrences: 4

Context: ...   # Ensure running with CircleCI/huggingface     check_circleci_user:         docker:             - image: python:3.10...

[View in documentation](config.yml_docs.md)

### `check_code_quality`

Occurrences: 4

Context: ..._path: test_preparation/generated_config.yml      check_code_quality:         working_directory: ~/transformers       ...

[View in documentation](config.yml_docs.md)

### `check_config_attributes`

Occurrences: 1

Context: ...fig_docstrings.py             - run: python utils/check_config_attributes.py             - run: python utils/check_doctest_...

[View in documentation](config.yml_docs.md)

### `check_config_docstrings`

Occurrences: 1

Context: ...ipeline_typing.py             - run: python utils/check_config_docstrings.py             - run: python utils/check_config_a...

[View in documentation](config.yml_docs.md)

### `check_copies`

Occurrences: 1

Context: ...ers/installed.txt             - run: python utils/check_copies.py             - run: python utils/check_modular_...

[View in documentation](config.yml_docs.md)

### `check_doc_toc`

Occurrences: 1

Context: ...s.py --check_only             - run: python utils/check_doc_toc.py             - run: python utils/check_docstrin...

[View in documentation](config.yml_docs.md)

### `check_docstrings`

Occurrences: 2

Context: .../check_doc_toc.py             - run: python utils/check_docstrings.py --check_all      check_repository_consistency:...

[View in documentation](config.yml_docs.md)

### `check_doctest_list`

Occurrences: 1

Context: ...fig_attributes.py             - run: python utils/check_doctest_list.py             - run: make deps_table_check_updat...

[View in documentation](config.yml_docs.md)

### `check_dummies`

Occurrences: 1

Context: ...lar_conversion.py             - run: python utils/check_dummies.py             - run: python utils/check_repo.py ...

[View in documentation](config.yml_docs.md)

### `check_inits`

Occurrences: 1

Context: ...ils/check_repo.py             - run: python utils/check_inits.py             - run: python utils/check_pipeline...

[View in documentation](config.yml_docs.md)

### `check_modular_conversion`

Occurrences: 1

Context: ...s/check_copies.py             - run: python utils/check_modular_conversion.py             - run: python utils/check_dummies....

[View in documentation](config.yml_docs.md)

### `check_only`

Occurrences: 2

Context: ...       - run: python utils/custom_init_isort.py --check_only             - run: python utils/sort_auto_mapping...

[View in documentation](config.yml_docs.md)

### `check_pipeline_typing`

Occurrences: 1

Context: ...ls/check_inits.py             - run: python utils/check_pipeline_typing.py             - run: python utils/check_config_d...

[View in documentation](config.yml_docs.md)

### `check_repo`

Occurrences: 1

Context: .../check_dummies.py             - run: python utils/check_repo.py             - run: python utils/check_inits.py...

[View in documentation](config.yml_docs.md)

### `check_repository_consistency`

Occurrences: 4

Context: ...python utils/check_docstrings.py --check_all      check_repository_consistency:         working_directory: ~/transformers       ...

[View in documentation](config.yml_docs.md)

### `configuration_path`

Occurrences: 2

Context: ...ration/transformed_artifacts.json                 configuration_path: test_preparation/generated_config.yml      # To ...

[View in documentation](config.yml_docs.md)

### `create_circleci_config`

Occurrences: 2

Context: ..." && echo $GIT_COMMIT_MESSAGE && python .circleci/create_circleci_config.py --fetcher_folder test_preparation             ...

[View in documentation](config.yml_docs.md)

### `custom_init_isort`

Occurrences: 1

Context: ...src utils --check             - run: python utils/custom_init_isort.py --check_only             - run: python utils/s...

[View in documentation](config.yml_docs.md)

### `deps_table_check_updated`

Occurrences: 1

Context: ...ils/check_doctest_list.py             - run: make deps_table_check_updated             - run: python utils/update_metadata.p...

[View in documentation](config.yml_docs.md)

### `fetch_all`

Occurrences: 1

Context: ...           - run: python utils/tests_fetcher.py --fetch_all | tee tests_fetched_summary.txt || true          ...

[View in documentation](config.yml_docs.md)

### `fetch_all_tests`

Occurrences: 2

Context: ...     # To run all tests for the nightly build     fetch_all_tests:         working_directory: ~/transformers       ...

[View in documentation](config.yml_docs.md)

### `fetch_tests`

Occurrences: 3

Context: ...              fi     # Fetch the tests to run     fetch_tests:         working_directory: ~/transformers       ...

[View in documentation](config.yml_docs.md)

### `fetcher_folder`

Occurrences: 2

Context: ...E && python .circleci/create_circleci_config.py --fetcher_folder test_preparation             - run: |            ...

[View in documentation](config.yml_docs.md)

### `filter_tests`

Occurrences: 2

Context: ...           - run: python utils/tests_fetcher.py --filter_tests || true             - run: export "GIT_COMMIT_MES...

[View in documentation](config.yml_docs.md)

### `generated_config`

Occurrences: 6

Context: ...run: |                 if [ ! -s test_preparation/generated_config.yml ]; then                     echo "No tests to...

[View in documentation](config.yml_docs.md)

### `git_url`

Occurrences: 2

Context: ...and:                 - equal: [<<pipeline.project.git_url>>, https://github.com/huggingface/transformers]  ...

[View in documentation](config.yml_docs.md)

### `job_number`

Occurrences: 4

Context: ...}/${CIRCLE_PROJECT_REPONAME}"                     job_number=${CIRCLE_BUILD_NUM}                     url="http...

[View in documentation](config.yml_docs.md)

### `process_test_artifacts`

Occurrences: 2

Context: ...      command: |                     python utils/process_test_artifacts.py              # To avoid too long generated_con...

[View in documentation](config.yml_docs.md)

### `project_slug`

Occurrences: 4

Context: .../`                 command: |                     project_slug="gh/${CIRCLE_PROJECT_USERNAME}/${CIRCLE_PROJECT_R...

[View in documentation](config.yml_docs.md)

### `resource_class`

Occurrences: 3

Context: ...er:             - image: python:3.10-slim         resource_class: small         parallelism: 1         steps:     ...

[View in documentation](config.yml_docs.md)

### `setup_and_quality`

Occurrences: 1

Context: ...heck_docstrings.py  workflows:     version: 2     setup_and_quality:         when:             and:                 -...

[View in documentation](config.yml_docs.md)

### `sort_auto_mappings`

Occurrences: 1

Context: ...t.py --check_only             - run: python utils/sort_auto_mappings.py --check_only             - run: python utils/c...

[View in documentation](config.yml_docs.md)

### `store_artifacts`

Occurrences: 8

Context: ...agent step halt                 fi              - store_artifacts:                 path: test_preparation          ...

[View in documentation](config.yml_docs.md)

### `test_file_`

Occurrences: 2

Context: ...ot pass a nested dict, which is why we create the test_file_... parameters for every single job              -...

[View in documentation](config.yml_docs.md)

### `test_preparation`

Occurrences: 18

Context: ...&& source "$BASH_ENV"             - run: mkdir -p test_preparation             - run: python utils/tests_fetcher.py ...

[View in documentation](config.yml_docs.md)

### `tests_fetched_summary`

Occurrences: 2

Context: ...       - run: python utils/tests_fetcher.py | tee tests_fetched_summary.txt || true             - run: python utils/tests...

[View in documentation](config.yml_docs.md)

### `tests_fetcher`

Occurrences: 4

Context: ... test_preparation             - run: python utils/tests_fetcher.py | tee tests_fetched_summary.txt || true       ...

[View in documentation](config.yml_docs.md)

### `transformed_artifacts`

Occurrences: 4

Context: ...artifacts:                 path: test_preparation/transformed_artifacts.json             - store_artifacts:              ...

[View in documentation](config.yml_docs.md)

### `update_metadata`

Occurrences: 1

Context: ...ble_check_updated             - run: python utils/update_metadata.py --check-only             - run: python utils/c...

[View in documentation](config.yml_docs.md)

### `working_directory`

Occurrences: 4

Context: ...# Fetch the tests to run     fetch_tests:         working_directory: ~/transformers         docker:             - ima...

[View in documentation](config.yml_docs.md)

