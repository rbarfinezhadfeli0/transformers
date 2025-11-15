# Keywords: utils_qa.py

**File**: `examples/pytorch/question-answering/utils_qa.py`
**Keywords extracted**: 70

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](utils_qa.py_docs.md)

### `LogSumExp`

Occurrences: 2

Context: ...dent from torch in this file, using         # the LogSumExp trick).         scores = np.array([pred.pop("scor...

[View in documentation](utils_qa.py_docs.md)

### `Optional`

Occurrences: 9

Context: ... json import logging import os from typing import Optional  import numpy as np from tqdm.auto import tqdm   ...

[View in documentation](utils_qa.py_docs.md)

### `OrderedDict`

Occurrences: 6

Context: ...e have to fill.     all_predictions = collections.OrderedDict()     all_nbest_json = collections.OrderedDict() ...

[View in documentation](utils_qa.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...  """     if len(predictions) != 2:         raise ValueError("`predictions` should be a tuple with two element...

[View in documentation](utils_qa.py_docs.md)

### `all_end_logits`

Occurrences: 2

Context: ...tart_logits, end_logits).")     all_start_logits, all_end_logits = predictions      if len(predictions[0]) != len(...

[View in documentation](utils_qa.py_docs.md)

### `all_nbest_json`

Occurrences: 6

Context: ...  all_predictions = collections.OrderedDict()     all_nbest_json = collections.OrderedDict()     if version_2_with...

[View in documentation](utils_qa.py_docs.md)

### `all_predictions`

Occurrences: 10

Context: ...d(i)      # The dictionaries we have to fill.     all_predictions = collections.OrderedDict()     all_nbest_json = ...

[View in documentation](utils_qa.py_docs.md)

### `all_start_logits`

Occurrences: 2

Context: ...th two elements (start_logits, end_logits).")     all_start_logits, all_end_logits = predictions      if len(predict...

[View in documentation](utils_qa.py_docs.md)

### `best_non_null_pred`

Occurrences: 4

Context: ..."text"] == "":                 i += 1             best_non_null_pred = predictions[i]              # Then we compare t...

[View in documentation](utils_qa.py_docs.md)

### `cls_logits`

Occurrences: 2

Context: ...tart_top_index, end_top_log_probs, end_top_index, cls_logits = predictions      if len(predictions[0]) != len(...

[View in documentation](utils_qa.py_docs.md)

### `collections`

Occurrences: 9

Context: ...ing utilities for question answering. """  import collections import json import logging import os from typing ...

[View in documentation](utils_qa.py_docs.md)

### `end_index`

Occurrences: 16

Context: ...start_index in start_indexes:                 for end_index in end_indexes:                     # Don't consi...

[View in documentation](utils_qa.py_docs.md)

### `end_indexes`

Occurrences: 4

Context: ...[-1 : -n_best_size - 1 : -1].tolist()             end_indexes = np.argsort(end_logits)[-1 : -n_best_size - 1 : ...

[View in documentation](utils_qa.py_docs.md)

### `end_log_prob`

Occurrences: 4

Context: ...exes = start_top_index[feature_index]             end_log_prob = end_top_log_probs[feature_index]             en...

[View in documentation](utils_qa.py_docs.md)

### `end_logit`

Occurrences: 5

Context: ...art_logit": start_logits[0],                     "end_logit": end_logits[0],                 }              #...

[View in documentation](utils_qa.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...hould be a tuple with two elements (start_logits, end_logits).")     all_start_logits, all_end_logits = predic...

[View in documentation](utils_qa.py_docs.md)

### `end_n_top`

Occurrences: 4

Context: ...r_length: int = 30,     start_n_top: int = 5,     end_n_top: int = 5,     output_dir: Optional[str] = None,  ...

[View in documentation](utils_qa.py_docs.md)

### `end_top_index`

Occurrences: 2

Context: ...op_log_probs, start_top_index, end_top_log_probs, end_top_index, cls_logits = predictions      if len(predictions...

[View in documentation](utils_qa.py_docs.md)

### `end_top_log_probs`

Occurrences: 2

Context: ...ents.")     start_top_log_probs, start_top_index, end_top_log_probs, end_top_index, cls_logits = predictions      if ...

[View in documentation](utils_qa.py_docs.md)

### `example_id`

Occurrences: 2

Context: ...features_per_example[example_id_to_index[feature["example_id"]]].append(i)      # The dictionaries we have to ...

[View in documentation](utils_qa.py_docs.md)

### `example_id_to_index`

Occurrences: 4

Context: ... a map example to its corresponding features.     example_id_to_index = {k: i for i, k in enumerate(examples["id"])}   ...

[View in documentation](utils_qa.py_docs.md)

### `example_index`

Occurrences: 4

Context: ...      # Let's loop over all the examples!     for example_index, example in enumerate(tqdm(examples)):         # ...

[View in documentation](utils_qa.py_docs.md)

### `exp_scores`

Occurrences: 6

Context: ...ed.pop("score") for pred in predictions])         exp_scores = np.exp(scores - np.max(scores))         probs =...

[View in documentation](utils_qa.py_docs.md)

### `feature_index`

Occurrences: 13

Context: ...es associated to the current example.         for feature_index in feature_indices:             # We grab the pre...

[View in documentation](utils_qa.py_docs.md)

### `feature_indices`

Occurrences: 4

Context: ...atures associated to the current example.         feature_indices = features_per_example[example_index]          mi...

[View in documentation](utils_qa.py_docs.md)

### `feature_null_score`

Occurrences: 6

Context: ...    # Update minimum null prediction.             feature_null_score = start_logits[0] + end_logits[0]             if ...

[View in documentation](utils_qa.py_docs.md)

### `features_per_example`

Occurrences: 6

Context: ... {k: i for i, k in enumerate(examples["id"])}     features_per_example = collections.defaultdict(list)     for i, featur...

[View in documentation](utils_qa.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...r correspond                     # to part of the input_ids that are not in the context.                     ...

[View in documentation](utils_qa.py_docs.md)

### `j_index`

Occurrences: 4

Context: ...index = int(start_indexes[i])                     j_index = i * end_n_top + j                     end_index...

[View in documentation](utils_qa.py_docs.md)

### `json`

Occurrences: 19

Context: ...uestion answering. """  import collections import json import logging import os from typing import Optio...

[View in documentation](utils_qa.py_docs.md)

### `log_level`

Occurrences: 6

Context: ...tr] = None,     prefix: Optional[str] = None,     log_level: Optional[int] = logging.WARNING, ):     """     ...

[View in documentation](utils_qa.py_docs.md)

### `logging`

Occurrences: 10

Context: ...ering. """  import collections import json import logging import os from typing import Optional  import num...

[View in documentation](utils_qa.py_docs.md)

### `max_answer_length`

Occurrences: 8

Context: ...ive: bool = False,     n_best_size: int = 20,     max_answer_length: int = 30,     null_score_diff_threshold: float =...

[View in documentation](utils_qa.py_docs.md)

### `min_null_prediction`

Occurrences: 9

Context: ...es = features_per_example[example_index]          min_null_prediction = None         prelim_predictions = []          #...

[View in documentation](utils_qa.py_docs.md)

### `min_null_score`

Occurrences: 8

Context: ...es = features_per_example[example_index]          min_null_score = None         prelim_predictions = []          #...

[View in documentation](utils_qa.py_docs.md)

### `n_best`

Occurrences: 2

Context: ...    If provided, the dictionaries of predictions, n_best predictions (with their scores and logits) and, i...

[View in documentation](utils_qa.py_docs.md)

### `n_best_size`

Occurrences: 13

Context: ...],     version_2_with_negative: bool = False,     n_best_size: int = 20,     max_answer_length: int = 30,     n...

[View in documentation](utils_qa.py_docs.md)

### `n_end_top`

Occurrences: 1

Context: ... through all possibilities for the `n_start_top`/`n_end_top` greater start and end logits.             for i ...

[View in documentation](utils_qa.py_docs.md)

### `n_start_top`

Occurrences: 1

Context: ...          # Go through all possibilities for the `n_start_top`/`n_end_top` greater start and end logits.       ...

[View in documentation](utils_qa.py_docs.md)

### `nbest_file`

Occurrences: 6

Context: ...se f"{prefix}_predictions.json"         )         nbest_file = os.path.join(             output_dir, "nbest_pr...

[View in documentation](utils_qa.py_docs.md)

### `nbest_predictions`

Occurrences: 2

Context: ...est_file = os.path.join(             output_dir, "nbest_predictions.json" if prefix is None else f"{prefix}_nbest_pre...

[View in documentation](utils_qa.py_docs.md)

### `nbest_preds`

Occurrences: 2

Context: ...s, indent=4) + "\n")         logger.info(f"Saving nbest_preds to {nbest_file}.")         with open(nbest_file, ...

[View in documentation](utils_qa.py_docs.md)

### `null_odds`

Occurrences: 4

Context: ...file = os.path.join(                 output_dir, "null_odds.json" if prefix is None else f"{prefix}_null_odds...

[View in documentation](utils_qa.py_docs.md)

### `null_odds_file`

Occurrences: 6

Context: ...)         if version_2_with_negative:             null_odds_file = os.path.join(                 output_dir, "null...

[View in documentation](utils_qa.py_docs.md)

### `null_score`

Occurrences: 2

Context: ...edictions.append(min_null_prediction)             null_score = min_null_prediction["score"]          # Only ke...

[View in documentation](utils_qa.py_docs.md)

### `null_score_diff_threshold`

Occurrences: 3

Context: ...e: int = 20,     max_answer_length: int = 30,     null_score_diff_threshold: float = 0.0,     output_dir: Optional[str] = Non...

[View in documentation](utils_qa.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ing import os from typing import Optional  import numpy as np from tqdm.auto import tqdm   logger = loggi...

[View in documentation](utils_qa.py_docs.md)

### `offset_mapping`

Occurrences: 20

Context: ...n the original             # context.             offset_mapping = features[feature_index]["offset_mapping"]      ...

[View in documentation](utils_qa.py_docs.md)

### `output_dir`

Occurrences: 20

Context: ...,     null_score_diff_threshold: float = 0.0,     output_dir: Optional[str] = None,     prefix: Optional[str] ...

[View in documentation](utils_qa.py_docs.md)

### `p_mask`

Occurrences: 1

Context: ... unnecessary because of the                     # p_mask but let's not take any risk)                     ...

[View in documentation](utils_qa.py_docs.md)

### `postprocess_qa_predictions`

Occurrences: 1

Context: ...tqdm   logger = logging.getLogger(__name__)   def postprocess_qa_predictions(     examples,     features,     predictions: tup...

[View in documentation](utils_qa.py_docs.md)

### `postprocess_qa_predictions_with_beam_search`

Occurrences: 1

Context: ...dent=4) + "\n")      return all_predictions   def postprocess_qa_predictions_with_beam_search(     examples,     features,     predictions: tup...

[View in documentation](utils_qa.py_docs.md)

### `prediction_file`

Occurrences: 6

Context: ...ror(f"{output_dir} is not a directory.")          prediction_file = os.path.join(             output_dir, "predicti...

[View in documentation](utils_qa.py_docs.md)

### `prelim_predictions`

Occurrences: 7

Context: ...ndex]          min_null_prediction = None         prelim_predictions = []          # Looping through all the features ...

[View in documentation](utils_qa.py_docs.md)

### `score_diff`

Occurrences: 3

Context: ... null prediction using the threshold.             score_diff = null_score - best_non_null_pred["start_logit"] ...

[View in documentation](utils_qa.py_docs.md)

### `scores_diff_json`

Occurrences: 7

Context: ...redDict()     if version_2_with_negative:         scores_diff_json = collections.OrderedDict()      # Logging.     l...

[View in documentation](utils_qa.py_docs.md)

### `start_index`

Occurrences: 18

Context: ...: -n_best_size - 1 : -1].tolist()             for start_index in start_indexes:                 for end_index i...

[View in documentation](utils_qa.py_docs.md)

### `start_indexes`

Occurrences: 4

Context: ...t_size` greater start and end logits.             start_indexes = np.argsort(start_logits)[-1 : -n_best_size - 1 ...

[View in documentation](utils_qa.py_docs.md)

### `start_log_prob`

Occurrences: 4

Context: ...ctions of the model for this feature.             start_log_prob = start_top_log_probs[feature_index]             ...

[View in documentation](utils_qa.py_docs.md)

### `start_logit`

Occurrences: 5

Context: ..."score": feature_null_score,                     "start_logit": start_logits[0],                     "end_logit...

[View in documentation](utils_qa.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...predictions` should be a tuple with two elements (start_logits, end_logits).")     all_start_logits, all_end_log...

[View in documentation](utils_qa.py_docs.md)

### `start_n_top`

Occurrences: 3

Context: ...e: int = 20,     max_answer_length: int = 30,     start_n_top: int = 5,     end_n_top: int = 5,     output_dir:...

[View in documentation](utils_qa.py_docs.md)

### `start_top_index`

Occurrences: 2

Context: ...le with five elements.")     start_top_log_probs, start_top_index, end_top_log_probs, end_top_index, cls_logits = p...

[View in documentation](utils_qa.py_docs.md)

### `start_top_log_probs`

Occurrences: 2

Context: ...ions` should be a tuple with five elements.")     start_top_log_probs, start_top_index, end_top_log_probs, end_top_inde...

[View in documentation](utils_qa.py_docs.md)

### `token_is_max_context`

Occurrences: 10

Context: ..._index]["offset_mapping"]             # Optional `token_is_max_context`, if provided we will remove answers that do not ...

[View in documentation](utils_qa.py_docs.md)

### `torch`

Occurrences: 2

Context: ...res (we do it with numpy to stay independent from torch in this file, using         # the LogSumExp trick...

[View in documentation](utils_qa.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...m typing import Optional  import numpy as np from tqdm.auto import tqdm   logger = logging.getLogger(__n...

[View in documentation](utils_qa.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...m typing import Optional  import numpy as np from tqdm.auto import tqdm   logger = logging.getLogger(__name__...

[View in documentation](utils_qa.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ections import json import logging import os from typing import Optional  import numpy as np from tqdm.aut...

[View in documentation](utils_qa.py_docs.md)

