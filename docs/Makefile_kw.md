# Keywords: Makefile

**File**: `Makefile`
**Keywords extracted**: 35

---

## Keyword Index

### `SageMaker`

Occurrences: 1

Context: ...ch_compile=false,true --multirun  # Run tests for SageMaker DLC release  test-sagemaker: # install sagemaker ...

[View in documentation](Makefile_docs.md)

### `add_dates`

Occurrences: 1

Context: ...y 	python utils/check_docstrings.py 	python utils/add_dates.py  # this target runs checks on all files  quali...

[View in documentation](Makefile_docs.md)

### `autogenerate_code`

Occurrences: 3

Context: ...exit 1) 	@rm md5sum.saved  # autogenerating code  autogenerate_code: deps_table_update  # Check that the repo is in a...

[View in documentation](Makefile_docs.md)

### `bdist_wheel`

Occurrences: 1

Context: ...ease: 	rm -rf dist 	rm -rf build 	python setup.py bdist_wheel 	python setup.py sdist 	python utils/check_build....

[View in documentation](Makefile_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...commit=diff backend.model=google/gemma-2b backend.cache_implementation=null,static backend.torch_compile=false,true --mu...

[View in documentation](Makefile_docs.md)

### `check_all`

Occurrences: 1

Context: ...ck_doc_toc.py 	python utils/check_docstrings.py --check_all   # Format source code automatically and check is...

[View in documentation](Makefile_docs.md)

### `check_build`

Occurrences: 1

Context: ... bdist_wheel 	python setup.py sdist 	python utils/check_build.py ...

[View in documentation](Makefile_docs.md)

### `check_config_attributes`

Occurrences: 1

Context: ...on utils/check_config_docstrings.py 	python utils/check_config_attributes.py 	python utils/check_doctest_list.py 	python ut...

[View in documentation](Makefile_docs.md)

### `check_config_docstrings`

Occurrences: 1

Context: ...thon utils/check_pipeline_typing.py 	python utils/check_config_docstrings.py 	python utils/check_config_attributes.py 	pyth...

[View in documentation](Makefile_docs.md)

### `check_copies`

Occurrences: 2

Context: ... in a good state  repo-consistency: 	python utils/check_copies.py 	python utils/check_modular_conversion.py 	pyt...

[View in documentation](Makefile_docs.md)

### `check_dirs`

Occurrences: 6

Context: ... one (don't use quotes!) export PYTHONPATH = src  check_dirs := examples tests src utils scripts benchmark ben...

[View in documentation](Makefile_docs.md)

### `check_doc_toc`

Occurrences: 2

Context: .../sort_auto_mappings.py --check_only 	python utils/check_doc_toc.py 	python utils/check_docstrings.py --check_all ...

[View in documentation](Makefile_docs.md)

### `check_docstrings`

Occurrences: 3

Context: ...ils/update_metadata.py --check-only 	python utils/check_docstrings.py 	python utils/add_dates.py  # this target runs...

[View in documentation](Makefile_docs.md)

### `check_doctest_list`

Occurrences: 2

Context: ...on utils/check_config_attributes.py 	python utils/check_doctest_list.py 	python utils/update_metadata.py --check-only ...

[View in documentation](Makefile_docs.md)

### `check_dummies`

Occurrences: 2

Context: ...n utils/check_modular_conversion.py 	python utils/check_dummies.py 	python utils/check_repo.py 	python utils/chec...

[View in documentation](Makefile_docs.md)

### `check_init_weights_data`

Occurrences: 1

Context: ...mies.py 	python utils/check_repo.py 	python utils/check_init_weights_data.py 	python utils/check_inits.py 	python utils/che...

[View in documentation](Makefile_docs.md)

### `check_inits`

Occurrences: 1

Context: ...on utils/check_init_weights_data.py 	python utils/check_inits.py 	python utils/check_pipeline_typing.py 	python...

[View in documentation](Makefile_docs.md)

### `check_modular_conversion`

Occurrences: 2

Context: ...ency: 	python utils/check_copies.py 	python utils/check_modular_conversion.py 	python utils/check_dummies.py 	python utils/c...

[View in documentation](Makefile_docs.md)

### `check_only`

Occurrences: 1

Context: ...conftest.py 	python utils/sort_auto_mappings.py --check_only 	python utils/check_doc_toc.py 	python utils/chec...

[View in documentation](Makefile_docs.md)

### `check_pipeline_typing`

Occurrences: 2

Context: ...ata.py 	python utils/check_inits.py 	python utils/check_pipeline_typing.py 	python utils/check_config_docstrings.py 	pyth...

[View in documentation](Makefile_docs.md)

### `check_repo`

Occurrences: 1

Context: ...n.py 	python utils/check_dummies.py 	python utils/check_repo.py 	python utils/check_init_weights_data.py 	pyth...

[View in documentation](Makefile_docs.md)

### `current_branch`

Occurrences: 2

Context: ...2  exclude_folders :=  ""  modified_only_fixup: 	@current_branch=$$(git branch --show-current); \ 	if [ "$$current...

[View in documentation](Makefile_docs.md)

### `dependency_versions_table`

Occurrences: 2

Context: ...dified"; \ 		fi; \ 	fi  # Update src/transformers/dependency_versions_table.py  deps_table_update: 	@python setup.py deps_tab...

[View in documentation](Makefile_docs.md)

### `deps_table_check_updated`

Occurrences: 1

Context: ...able_update: 	@python setup.py deps_table_update  deps_table_check_updated: 	@md5sum src/transformers/dependency_versions_ta...

[View in documentation](Makefile_docs.md)

### `deps_table_update`

Occurrences: 5

Context: ....PHONY: deps_table_update modified_only_fixup extra_style_checks quality st...

[View in documentation](Makefile_docs.md)

### `exclude_folders`

Occurrences: 5

Context: ...s tests src utils scripts benchmark benchmark_v2  exclude_folders :=  ""  modified_only_fixup: 	@current_branch=$$(...

[View in documentation](Makefile_docs.md)

### `extra_style_checks`

Occurrences: 4

Context: ....PHONY: deps_table_update modified_only_fixup extra_style_checks quality style fixup fix-copies test test-examples...

[View in documentation](Makefile_docs.md)

### `fix_and_overwrite`

Occurrences: 7

Context: ...auto_mappings.py 	python utils/check_doc_toc.py --fix_and_overwrite  # this target runs checks on all files and poten...

[View in documentation](Makefile_docs.md)

### `get_modified_files`

Occurrences: 1

Context: ...le; \ 	else \ 		modified_py_files=$$(python utils/get_modified_files.py $(check_dirs)); \ 		if [ -n "$$modified_py_fil...

[View in documentation](Makefile_docs.md)

### `modified_only_fixup`

Occurrences: 3

Context: ....PHONY: deps_table_update modified_only_fixup extra_style_checks quality style fixup fix-copies...

[View in documentation](Makefile_docs.md)

### `modified_py_files`

Occurrences: 5

Context: ...arget instead..."; \ 		$(MAKE) style; \ 	else \ 		modified_py_files=$$(python utils/get_modified_files.py $(check_dir...

[View in documentation](Makefile_docs.md)

### `post_release`

Occurrences: 2

Context: ...--patch  post-release: 	python utils/release.py --post_release  post-patch: 	python utils/release.py --post_rele...

[View in documentation](Makefile_docs.md)

### `sort_auto_mappings`

Occurrences: 2

Context: ... $(check_dirs) setup.py conftest.py 	python utils/sort_auto_mappings.py --check_only 	python utils/check_doc_toc.py 	p...

[View in documentation](Makefile_docs.md)

### `torch_compile`

Occurrences: 1

Context: ... backend.cache_implementation=null,static backend.torch_compile=false,true --multirun  # Run tests for SageMaker ...

[View in documentation](Makefile_docs.md)

### `update_metadata`

Occurrences: 1

Context: ...	python utils/check_doctest_list.py 	python utils/update_metadata.py --check-only 	python utils/check_docstrings.py...

[View in documentation](Makefile_docs.md)

