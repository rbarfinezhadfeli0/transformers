# Keywords: test_expectations.py

**File**: `tests/utils/test_expectations.py`
**Keywords extracted**: 13

---

## Keyword Index

### `Expectations`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import Expectations   class ExpectationsTest(unittest.TestCase):     ...

[View in documentation](test_expectations.py_docs.md)

### `ExpectationsTest`

Occurrences: 1

Context: ...formers.testing_utils import Expectations   class ExpectationsTest(unittest.TestCase):     def test_expectations(sel...

[View in documentation](test_expectations.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rt Expectations   class ExpectationsTest(unittest.TestCase):     def test_expectations(self):         # We u...

[View in documentation](test_expectations.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... no default excpectation and no match is found, a ValueError is raised.         expectations = Expectations({(...

[View in documentation](test_expectations.py_docs.md)

### `check`

Occurrences: 8

Context: ...xpu", 3): 7,             }         )          def check(expected_id, device_prop):             found_id =...

[View in documentation](test_expectations.py_docs.md)

### `device_prop`

Occurrences: 3

Context: ...      }         )          def check(expected_id, device_prop):             found_id = expectations.find_expect...

[View in documentation](test_expectations.py_docs.md)

### `expected_id`

Occurrences: 3

Context: ...3): 7,             }         )          def check(expected_id, device_prop):             found_id = expectation...

[View in documentation](test_expectations.py_docs.md)

### `find_expectation`

Occurrences: 2

Context: ...device_prop):             found_id = expectations.find_expectation(device_prop)             assert found_id == expec...

[View in documentation](test_expectations.py_docs.md)

### `found_id`

Occurrences: 3

Context: ... def check(expected_id, device_prop):             found_id = expectations.find_expectation(device_prop)     ...

[View in documentation](test_expectations.py_docs.md)

### `test_expectations`

Occurrences: 1

Context: ...lass ExpectationsTest(unittest.TestCase):     def test_expectations(self):         # We use the expectations below to...

[View in documentation](test_expectations.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import unittest  from transformers.testing_utils import Expectations   class ExpectationsTest(unit...

[View in documentation](test_expectations.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import unittest  from transformers.testing_utils import Expectations   class ExpectationsTest(unit...

[View in documentation](test_expectations.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import unittest  from transformers.testing_utils import Expectati...

[View in documentation](test_expectations.py_docs.md)

