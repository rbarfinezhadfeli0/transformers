# Keywords: conftest.py

**File**: `conftest.py`
**Keywords extracted**: 76

---

## Keyword Index

### `CustomOutputChecker`

Occurrences: 2

Context: ...")  OutputChecker = doctest.OutputChecker   class CustomOutputChecker(OutputChecker):     def check_output(self, want, ...

[View in documentation](conftest.py_docs.md)

### `DocTestParser`

Occurrences: 1

Context: ...t.doctest.DoctestModule = HfDoctestModule doctest.DocTestParser = HfDocTestParser  if is_torch_available():     i...

[View in documentation](conftest.py_docs.md)

### `DoctestModule`

Occurrences: 1

Context: ...tputChecker = CustomOutputChecker _pytest.doctest.DoctestModule = HfDoctestModule doctest.DocTestParser = HfDocTe...

[View in documentation](conftest.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ...c")) sys.path.insert(1, git_repo_path)  # silence FutureWarning warnings in tests since often we can't act on the...

[View in documentation](conftest.py_docs.md)

### `HfDocTestParser`

Occurrences: 2

Context: ...s.testing_utils import (     HfDoctestModule,     HfDocTestParser,     is_torch_available,     patch_testing_method...

[View in documentation](conftest.py_docs.md)

### `HfDoctestModule`

Occurrences: 2

Context: ...est  from transformers.testing_utils import (     HfDoctestModule,     HfDocTestParser,     is_torch_available,    ...

[View in documentation](conftest.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](conftest.py_docs.md)

### `ModelTest`

Occurrences: 1

Context: ...smatched_shapes",     "test_model_is_small",     "ModelTest::test_pipeline_",  # None of the pipeline tests f...

[View in documentation](conftest.py_docs.md)

### `ModelTester`

Occurrences: 1

Context: ...delTest inherits from) are running on device     "ModelTester::test_pipeline_",     "/repo_utils/",     "/utils...

[View in documentation](conftest.py_docs.md)

### `OutputChecker`

Occurrences: 5

Context: ...T = doctest.register_optionflag("IGNORE_RESULT")  OutputChecker = doctest.OutputChecker   class CustomOutputCheck...

[View in documentation](conftest.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 1

Context: ...st_pipeline_",  # None of the pipeline tests from PipelineTesterMixin (of which XxxModelTest inherits from) are running...

[View in documentation](conftest.py_docs.md)

### `XxxModelTest`

Occurrences: 1

Context: ...pipeline tests from PipelineTesterMixin (of which XxxModelTest inherits from) are running on device     "ModelTe...

[View in documentation](conftest.py_docs.md)

### `_pytest`

Occurrences: 2

Context: ...rom os.path import abspath, dirname, join  import _pytest import pytest  from transformers.testing_utils im...

[View in documentation](conftest.py_docs.md)

### `abspath`

Occurrences: 2

Context: ...os import sys import warnings from os.path import abspath, dirname, join  import _pytest import pytest  fro...

[View in documentation](conftest.py_docs.md)

### `accelerate_tests`

Occurrences: 1

Context: ...ronment")     config.addinivalue_line("markers", "accelerate_tests: mark test that require accelerate")     config.a...

[View in documentation](conftest.py_docs.md)

### `add_marker`

Occurrences: 1

Context: ... test_name in NOT_DEVICE_TESTS):             item.add_marker(pytest.mark.not_device_test)   def pytest_addopti...

[View in documentation](conftest.py_docs.md)

### `addinivalue_line`

Occurrences: 8

Context: ...rning)   def pytest_configure(config):     config.addinivalue_line("markers", "is_pipeline_test: mark test to run on...

[View in documentation](conftest.py_docs.md)

### `check_output`

Occurrences: 2

Context: ...class CustomOutputChecker(OutputChecker):     def check_output(self, want, got, optionflags):         if IGNORE_...

[View in documentation](conftest.py_docs.md)

### `doctest`

Occurrences: 6

Context: ...ally # by pytest before any tests are run  import doctest import os import sys import warnings from os.path...

[View in documentation](conftest.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...onality")     config.addinivalue_line("markers", "flash_attn_test: mark test which tests flash attention functional...

[View in documentation](conftest.py_docs.md)

### `git_repo_path`

Occurrences: 2

Context: ...en switching between checkouts and running tests. git_repo_path = abspath(join(dirname(__file__), "src")) sys.pat...

[View in documentation](conftest.py_docs.md)

### `is_pipeline_test`

Occurrences: 1

Context: ...(config):     config.addinivalue_line("markers", "is_pipeline_test: mark test to run only when pipelines are tested"...

[View in documentation](conftest.py_docs.md)

### `is_staging_test`

Occurrences: 1

Context: ... tested")     config.addinivalue_line("markers", "is_staging_test: mark test to run only in the staging environment...

[View in documentation](conftest.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...t (     HfDoctestModule,     HfDocTestParser,     is_torch_available,     patch_testing_methods_to_collect_info,     p...

[View in documentation](conftest.py_docs.md)

### `make_reports`

Occurrences: 3

Context: ...ng_utils import pytest_terminal_summary_main      make_reports = terminalreporter.config.getoption("--make-repor...

[View in documentation](conftest.py_docs.md)

### `not_device_test`

Occurrences: 2

Context: ...elerate")     config.addinivalue_line("markers", "not_device_test: mark the tests always running on cpu")     confi...

[View in documentation](conftest.py_docs.md)

### `os.path`

Occurrences: 1

Context: ...doctest import os import sys import warnings from os.path import abspath, dirname, join  import _pytest imp...

[View in documentation](conftest.py_docs.md)

### `patch_testing_methods_to_collect_info`

Occurrences: 2

Context: ...     HfDocTestParser,     is_torch_available,     patch_testing_methods_to_collect_info,     patch_torch_compile_force_graph, )   NOT_DEV...

[View in documentation](conftest.py_docs.md)

### `patch_torch_compile_force_graph`

Occurrences: 2

Context: ...e,     patch_testing_methods_to_collect_info,     patch_torch_compile_force_graph, )   NOT_DEVICE_TESTS = {     "test_tokenization"...

[View in documentation](conftest.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...ic settings - this file is run automatically # by pytest before any tests are run  import doctest import o...

[View in documentation](conftest.py_docs.md)

### `pytest_addoption`

Occurrences: 1

Context: ...tem.add_marker(pytest.mark.not_device_test)   def pytest_addoption(parser):     from transformers.testing_utils impo...

[View in documentation](conftest.py_docs.md)

### `pytest_addoption_shared`

Occurrences: 2

Context: ...rser):     from transformers.testing_utils import pytest_addoption_shared      pytest_addoption_shared(parser)   def pytest...

[View in documentation](conftest.py_docs.md)

### `pytest_collection_modifyitems`

Occurrences: 1

Context: ...["DISABLE_SAFETENSORS_CONVERSION"] = "true"   def pytest_collection_modifyitems(items):     for item in items:         if any(tes...

[View in documentation](conftest.py_docs.md)

### `pytest_configure`

Occurrences: 1

Context: ...er(action="ignore", category=FutureWarning)   def pytest_configure(config):     config.addinivalue_line("markers", "...

[View in documentation](conftest.py_docs.md)

### `pytest_sessionfinish`

Occurrences: 1

Context: ...ary_main(terminalreporter, id=make_reports)   def pytest_sessionfinish(session, exitstatus):     # If no tests are colle...

[View in documentation](conftest.py_docs.md)

### `pytest_terminal_summary`

Occurrences: 1

Context: ...shared      pytest_addoption_shared(parser)   def pytest_terminal_summary(terminalreporter):     from transformers.testing_...

[View in documentation](conftest.py_docs.md)

### `pytest_terminal_summary_main`

Occurrences: 2

Context: ...rter):     from transformers.testing_utils import pytest_terminal_summary_main      make_reports = terminalreporter.config.getop...

[View in documentation](conftest.py_docs.md)

### `register_optionflag`

Occurrences: 1

Context: ...om flag to ignore output. IGNORE_RESULT = doctest.register_optionflag("IGNORE_RESULT")  OutputChecker = doctest.OutputC...

[View in documentation](conftest.py_docs.md)

### `repo_utils`

Occurrences: 1

Context: ...n device     "ModelTester::test_pipeline_",     "/repo_utils/",     "/utils/", }  # allow having multiple repo...

[View in documentation](conftest.py_docs.md)

### `test_beam_constraints`

Occurrences: 1

Context: ...tion_mistral_common",     "test_processing",     "test_beam_constraints",     "test_configuration_utils",     "test_data_...

[View in documentation](conftest.py_docs.md)

### `test_can_load_ignoring_mismatched_shapes`

Occurrences: 1

Context: ...del_weights_reload_no_missing_tied_weights",     "test_can_load_ignoring_mismatched_shapes",     "test_model_is_small",     "ModelTest::test...

[View in documentation](conftest.py_docs.md)

### `test_can_use_safetensors`

Occurrences: 1

Context: ...nput_name",     "test_correct_missing_keys",     "test_can_use_safetensors",     "test_load_save_without_tied_weights",     ...

[View in documentation](conftest.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...  "test_optimization",     "test_retrieval",     "test_config",     "test_from_pretrained_no_checkpoint",     "...

[View in documentation](conftest.py_docs.md)

### `test_configuration_utils`

Occurrences: 1

Context: ...st_processing",     "test_beam_constraints",     "test_configuration_utils",     "test_data_collator",     "test_trainer_cal...

[View in documentation](conftest.py_docs.md)

### `test_correct_missing_keys`

Occurrences: 1

Context: ...beddings",     "test_model_main_input_name",     "test_correct_missing_keys",     "test_can_use_safetensors",     "test_load_...

[View in documentation](conftest.py_docs.md)

### `test_data_collator`

Occurrences: 1

Context: ...onstraints",     "test_configuration_utils",     "test_data_collator",     "test_trainer_callback",     "test_trainer_...

[View in documentation](conftest.py_docs.md)

### `test_feature_extraction`

Occurrences: 1

Context: ...trainer_callback",     "test_trainer_utils",     "test_feature_extraction",     "test_image_processing",     "test_image_pr...

[View in documentation](conftest.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...enable_disable",     "test_torch_save_load",     "test_forward_signature",     "test_model_get_set_embeddings",     "test_...

[View in documentation](conftest.py_docs.md)

### `test_from_pretrained_no_checkpoint`

Occurrences: 1

Context: ...n",     "test_retrieval",     "test_config",     "test_from_pretrained_no_checkpoint",     "test_keep_in_fp32_modules",     "test_grad...

[View in documentation](conftest.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...heckpoint",     "test_keep_in_fp32_modules",     "test_gradient_checkpointing_backward_compatibility",     "test_gradient_checkpointing_enable_disable...

[View in documentation](conftest.py_docs.md)

### `test_gradient_checkpointing_enable_disable`

Occurrences: 1

Context: ...dient_checkpointing_backward_compatibility",     "test_gradient_checkpointing_enable_disable",     "test_torch_save_load",     "test_forward_s...

[View in documentation](conftest.py_docs.md)

### `test_image_processing`

Occurrences: 1

Context: ...ainer_utils",     "test_feature_extraction",     "test_image_processing",     "test_image_processor",     "test_image_tra...

[View in documentation](conftest.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...re_extraction",     "test_image_processing",     "test_image_processor",     "test_image_transforms",     "test_optimiza...

[View in documentation](conftest.py_docs.md)

### `test_image_transforms`

Occurrences: 1

Context: ...age_processing",     "test_image_processor",     "test_image_transforms",     "test_optimization",     "test_retrieval", ...

[View in documentation](conftest.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...ssing_keys",     "test_can_use_safetensors",     "test_load_save_without_tied_weights",     "test_tied_weights_keys",     "test_model_w...

[View in documentation](conftest.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ch_save_load",     "test_forward_signature",     "test_model_get_set_embeddings",     "test_model_main_input_name",     "test_cor...

[View in documentation](conftest.py_docs.md)

### `test_model_is_small`

Occurrences: 1

Context: ... "test_can_load_ignoring_mismatched_shapes",     "test_model_is_small",     "ModelTest::test_pipeline_",  # None of the...

[View in documentation](conftest.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...ature",     "test_model_get_set_embeddings",     "test_model_main_input_name",     "test_correct_missing_keys",     "test_can_...

[View in documentation](conftest.py_docs.md)

### `test_model_weights_reload_no_missing_tied_weights`

Occurrences: 1

Context: ...tied_weights",     "test_tied_weights_keys",     "test_model_weights_reload_no_missing_tied_weights",     "test_can_load_ignoring_mismatched_shapes",...

[View in documentation](conftest.py_docs.md)

### `test_name`

Occurrences: 2

Context: ...ems(items):     for item in items:         if any(test_name in item.nodeid for test_name in NOT_DEVICE_TESTS)...

[View in documentation](conftest.py_docs.md)

### `test_optimization`

Occurrences: 1

Context: ...age_processor",     "test_image_transforms",     "test_optimization",     "test_retrieval",     "test_config",     "t...

[View in documentation](conftest.py_docs.md)

### `test_pipeline_`

Occurrences: 2

Context: ...apes",     "test_model_is_small",     "ModelTest::test_pipeline_",  # None of the pipeline tests from PipelineTest...

[View in documentation](conftest.py_docs.md)

### `test_processing`

Occurrences: 1

Context: ...on",     "test_tokenization_mistral_common",     "test_processing",     "test_beam_constraints",     "test_configur...

[View in documentation](conftest.py_docs.md)

### `test_retrieval`

Occurrences: 1

Context: ..._image_transforms",     "test_optimization",     "test_retrieval",     "test_config",     "test_from_pretrained_no...

[View in documentation](conftest.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 1

Context: ...,     "test_load_save_without_tied_weights",     "test_tied_weights_keys",     "test_model_weights_reload_no_missing_tied_...

[View in documentation](conftest.py_docs.md)

### `test_tokenization`

Occurrences: 1

Context: ...ompile_force_graph, )   NOT_DEVICE_TESTS = {     "test_tokenization",     "test_tokenization_mistral_common",     "te...

[View in documentation](conftest.py_docs.md)

### `test_tokenization_mistral_common`

Occurrences: 1

Context: ...OT_DEVICE_TESTS = {     "test_tokenization",     "test_tokenization_mistral_common",     "test_processing",     "test_beam_constrain...

[View in documentation](conftest.py_docs.md)

### `test_torch_save_load`

Occurrences: 1

Context: ...test_gradient_checkpointing_enable_disable",     "test_torch_save_load",     "test_forward_signature",     "test_model_g...

[View in documentation](conftest.py_docs.md)

### `test_trainer_callback`

Occurrences: 1

Context: ...figuration_utils",     "test_data_collator",     "test_trainer_callback",     "test_trainer_utils",     "test_feature_ext...

[View in documentation](conftest.py_docs.md)

### `test_trainer_utils`

Occurrences: 1

Context: ...data_collator",     "test_trainer_callback",     "test_trainer_utils",     "test_feature_extraction",     "test_image_...

[View in documentation](conftest.py_docs.md)

### `testing_utils`

Occurrences: 3

Context: ...  import _pytest import pytest  from transformers.testing_utils import (     HfDoctestModule,     HfDocTestParser...

[View in documentation](conftest.py_docs.md)

### `torch`

Occurrences: 5

Context: ...kers", "torch_compile_test: mark test which tests torch compile functionality")     config.addinivalue_li...

[View in documentation](conftest.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ... on cpu")     config.addinivalue_line("markers", "torch_compile_test: mark test which tests torch compile functionalit...

[View in documentation](conftest.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...onality")     config.addinivalue_line("markers", "torch_export_test: mark test which tests torch export functionality...

[View in documentation](conftest.py_docs.md)

### `transformers.testing_utils`

Occurrences: 3

Context: ...dirname, join  import _pytest import pytest  from transformers.testing_utils import (     HfDoctestModule,     HfDocTestParser...

[View in documentation](conftest.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...e run  import doctest import os import sys import warnings from os.path import abspath, dirname, join  impor...

[View in documentation](conftest.py_docs.md)

