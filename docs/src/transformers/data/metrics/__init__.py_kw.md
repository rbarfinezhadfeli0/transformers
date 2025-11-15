# Keywords: __init__.py

**File**: `src/transformers/data/metrics/__init__.py`
**Keywords extracted**: 23

---

## Keyword Index

### `FutureWarning`

Occurrences: 5

Context: ..., labels):     warnings.warn(DEPRECATION_WARNING, FutureWarning)     requires_backends(simple_accuracy, "sklearn"...

[View in documentation](__init__.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ..._accuracy(preds, labels)}     else:         raise KeyError(task_name)   def xnli_compute_metrics(task_name, ...

[View in documentation](__init__.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...)     if len(preds) != len(labels):         raise ValueError(f"Predictions and labels have mismatched lengths ...

[View in documentation](__init__.py_docs.md)

### `acc_and_f1`

Occurrences: 5

Context: ...learn")     return (preds == labels).mean()   def acc_and_f1(preds, labels):     warnings.warn(DEPRECATION_WAR...

[View in documentation](__init__.py_docs.md)

### `f1_score`

Occurrences: 2

Context: ...arsonr, spearmanr     from sklearn.metrics import f1_score, matthews_corrcoef   DEPRECATION_WARNING = (     ...

[View in documentation](__init__.py_docs.md)

### `glue_compute_metrics`

Occurrences: 2

Context: ...: (pearson_corr + spearman_corr) / 2,     }   def glue_compute_metrics(task_name, preds, labels):     warnings.warn(DEPR...

[View in documentation](__init__.py_docs.md)

### `is_sklearn_available`

Occurrences: 2

Context: ...e License.  import warnings  from ...utils import is_sklearn_available, requires_backends   if is_sklearn_available():  ...

[View in documentation](__init__.py_docs.md)

### `matthews_corrcoef`

Occurrences: 2

Context: ...earmanr     from sklearn.metrics import f1_score, matthews_corrcoef   DEPRECATION_WARNING = (     "This metric will b...

[View in documentation](__init__.py_docs.md)

### `pearson_and_spearman`

Occurrences: 3

Context: ...        "acc_and_f1": (acc + f1) / 2,     }   def pearson_and_spearman(preds, labels):     warnings.warn(DEPRECATION_WAR...

[View in documentation](__init__.py_docs.md)

### `pearson_corr`

Occurrences: 3

Context: ...res_backends(pearson_and_spearman, "sklearn")     pearson_corr = pearsonr(preds, labels)[0]     spearman_corr = ...

[View in documentation](__init__.py_docs.md)

### `pearsonr`

Occurrences: 2

Context: ..._sklearn_available():     from scipy.stats import pearsonr, spearmanr     from sklearn.metrics import f1_sco...

[View in documentation](__init__.py_docs.md)

### `requires_backends`

Occurrences: 6

Context: ...nings  from ...utils import is_sklearn_available, requires_backends   if is_sklearn_available():     from scipy.stats...

[View in documentation](__init__.py_docs.md)

### `run_glue`

Occurrences: 1

Context: ...rs/blob/main/examples/pytorch/text-classification/run_glue.py" )   def simple_accuracy(preds, labels):     w...

[View in documentation](__init__.py_docs.md)

### `scipy.stats`

Occurrences: 1

Context: ...es_backends   if is_sklearn_available():     from scipy.stats import pearsonr, spearmanr     from sklearn.metri...

[View in documentation](__init__.py_docs.md)

### `simple_accuracy`

Occurrences: 11

Context: .../pytorch/text-classification/run_glue.py" )   def simple_accuracy(preds, labels):     warnings.warn(DEPRECATION_WAR...

[View in documentation](__init__.py_docs.md)

### `sklearn.metrics`

Occurrences: 1

Context: ...m scipy.stats import pearsonr, spearmanr     from sklearn.metrics import f1_score, matthews_corrcoef   DEPRECATION_...

[View in documentation](__init__.py_docs.md)

### `spearman_corr`

Occurrences: 3

Context: ...    pearson_corr = pearsonr(preds, labels)[0]     spearman_corr = spearmanr(preds, labels)[0]     return {       ...

[View in documentation](__init__.py_docs.md)

### `task_name`

Occurrences: 16

Context: ...arman_corr) / 2,     }   def glue_compute_metrics(task_name, preds, labels):     warnings.warn(DEPRECATION_WA...

[View in documentation](__init__.py_docs.md)

### `warnings`

Occurrences: 6

Context: ...ions and # limitations under the License.  import warnings  from ...utils import is_sklearn_available, requi...

[View in documentation](__init__.py_docs.md)

### `xnli_compute_metrics`

Occurrences: 2

Context: ...    else:         raise KeyError(task_name)   def xnli_compute_metrics(task_name, preds, labels):     warnings.warn(DEPR...

[View in documentation](__init__.py_docs.md)

### `y_pred`

Occurrences: 1

Context: ...y(preds, labels)     f1 = f1_score(y_true=labels, y_pred=preds)     return {         "acc": acc,         "...

[View in documentation](__init__.py_docs.md)

### `y_true`

Occurrences: 1

Context: ... simple_accuracy(preds, labels)     f1 = f1_score(y_true=labels, y_pred=preds)     return {         "acc":...

[View in documentation](__init__.py_docs.md)

