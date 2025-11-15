# Keywords: squad_metrics.py

**File**: `src/transformers/data/metrics/squad_metrics.py`
**Keywords extracted**: 168

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 2

Context: ...port re import string  from ...models.bert import BasicTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](squad_metrics.py_docs.md)

### `HasAns`

Occurrences: 1

Context: ...ds)         merge_eval(evaluation, has_ans_eval, "HasAns")      if no_answer_qids:         no_ans_eval = m...

[View in documentation](squad_metrics.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](squad_metrics.py_docs.md)

### `NbestPrediction`

Occurrences: 2

Context: ...ple(  # pylint: disable=invalid-name             "NbestPrediction", ["text", "start_logit", "end_logit"]         ) ...

[View in documentation](squad_metrics.py_docs.md)

### `NoAns`

Occurrences: 1

Context: ...ids)         merge_eval(evaluation, no_ans_eval, "NoAns")      if no_answer_probs:         find_all_best_...

[View in documentation](squad_metrics.py_docs.md)

### `OrderedDict`

Occurrences: 11

Context: ...al = len(exact_scores)         return collections.OrderedDict(             [                 ("exact", 100.0 * ...

[View in documentation](squad_metrics.py_docs.md)

### `PrelimPrediction`

Occurrences: 2

Context: ...edtuple(  # pylint: disable=invalid-name         "PrelimPrediction", ["feature_index", "start_index", "end_index", "...

[View in documentation](squad_metrics.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...0))          if len(nbest) < 1:             raise ValueError("No valid predictions")          total_scores = [...

[View in documentation](squad_metrics.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ...ginal     # (whitespace tokenized) tokens and our WordPiece tokenized tokens. So     # now `orig_text` contai...

[View in documentation](squad_metrics.py_docs.md)

### `WordPieces`

Occurrences: 1

Context: ...                #                 # # De-tokenize WordPieces that have been split off.                 # tok_t...

[View in documentation](squad_metrics.py_docs.md)

### `_compute_softmax`

Occurrences: 3

Context: ...ex_and_score[i][0])     return best_indexes   def _compute_softmax(scores):     """Compute softmax probability over ...

[View in documentation](squad_metrics.py_docs.md)

### `_get_best_indexes`

Occurrences: 3

Context: ...g_end_position + 1)]     return output_text   def _get_best_indexes(logits, n_best_size):     """Get the n-best logit...

[View in documentation](squad_metrics.py_docs.md)

### `_strip_spaces`

Occurrences: 3

Context: ...n which case we just return `orig_text`.      def _strip_spaces(text):         ns_chars = []         ns_to_s_map ...

[View in documentation](squad_metrics.py_docs.md)

### `a_gold`

Occurrences: 4

Context: ...n normalize_answer(s).split()   def compute_exact(a_gold, a_pred):     return int(normalize_answer(a_gold)...

[View in documentation](squad_metrics.py_docs.md)

### `a_pred`

Occurrences: 4

Context: ...ize_answer(s).split()   def compute_exact(a_gold, a_pred):     return int(normalize_answer(a_gold) == norm...

[View in documentation](squad_metrics.py_docs.md)

### `all_examples`

Occurrences: 4

Context: ...eturn probs   def compute_predictions_logits(     all_examples,     all_features,     all_results,     n_best_si...

[View in documentation](squad_metrics.py_docs.md)

### `all_features`

Occurrences: 4

Context: ...compute_predictions_logits(     all_examples,     all_features,     all_results,     n_best_size,     max_answer...

[View in documentation](squad_metrics.py_docs.md)

### `all_nbest_json`

Occurrences: 6

Context: ...  all_predictions = collections.OrderedDict()     all_nbest_json = collections.OrderedDict()     scores_diff_json ...

[View in documentation](squad_metrics.py_docs.md)

### `all_predictions`

Occurrences: 10

Context: ...nd_index", "start_logit", "end_logit"]     )      all_predictions = collections.OrderedDict()     all_nbest_json = ...

[View in documentation](squad_metrics.py_docs.md)

### `all_results`

Occurrences: 4

Context: ...s_logits(     all_examples,     all_features,     all_results,     n_best_size,     max_answer_length,     do_l...

[View in documentation](squad_metrics.py_docs.md)

### `apply_no_ans_threshold`

Occurrences: 3

Context: ...nswers)      return exact_scores, f1_scores   def apply_no_ans_threshold(scores, na_probs, qid_to_has_ans, na_prob_thresh)...

[View in documentation](squad_metrics.py_docs.md)

### `best_exact`

Occurrences: 6

Context: ...exact_raw, f1_raw, na_probs, qid_to_has_ans):     best_exact, exact_thresh, has_ans_exact = find_best_thresh_v...

[View in documentation](squad_metrics.py_docs.md)

### `best_exact_thresh`

Occurrences: 2

Context: ...in_eval["best_exact"] = best_exact     main_eval["best_exact_thresh"] = exact_thresh     main_eval["best_f1"] = best_...

[View in documentation](squad_metrics.py_docs.md)

### `best_indexes`

Occurrences: 3

Context: ...e(logits), key=lambda x: x[1], reverse=True)      best_indexes = []     for i in range(len(index_and_score)):   ...

[View in documentation](squad_metrics.py_docs.md)

### `best_non_null_entry`

Occurrences: 12

Context: ... predictions")          total_scores = []         best_non_null_entry = None         for entry in nbest:             to...

[View in documentation](squad_metrics.py_docs.md)

### `best_score`

Occurrences: 8

Context: ...qid_to_has_ans[k])     cur_score = num_no_ans     best_score = cur_score     best_thresh = 0.0     qid_list = ...

[View in documentation](squad_metrics.py_docs.md)

### `best_thresh`

Occurrences: 6

Context: ...score = num_no_ans     best_score = cur_score     best_thresh = 0.0     qid_list = sorted(na_probs, key=lambda ...

[View in documentation](squad_metrics.py_docs.md)

### `cls_logits`

Occurrences: 1

Context: ...e.unique_id]              cur_null_score = result.cls_logits              # if we could have irrelevant answer...

[View in documentation](squad_metrics.py_docs.md)

### `collections`

Occurrences: 20

Context: ...lity that a question is unanswerable. """  import collections import json import math import re import string  ...

[View in documentation](squad_metrics.py_docs.md)

### `compute_exact`

Occurrences: 2

Context: ...n []     return normalize_answer(s).split()   def compute_exact(a_gold, a_pred):     return int(normalize_answer(...

[View in documentation](squad_metrics.py_docs.md)

### `compute_f1`

Occurrences: 2

Context: ...answer(a_gold) == normalize_answer(a_pred))   def compute_f1(a_gold, a_pred):     gold_toks = get_tokens(a_gol...

[View in documentation](squad_metrics.py_docs.md)

### `compute_predictions_log_probs`

Occurrences: 1

Context: ...dent=4) + "\n")      return all_predictions   def compute_predictions_log_probs(     all_examples,     all_features,     all_resu...

[View in documentation](squad_metrics.py_docs.md)

### `compute_predictions_logits`

Occurrences: 1

Context: ....append(score / total_sum)     return probs   def compute_predictions_logits(     all_examples,     all_features,     all_resu...

[View in documentation](squad_metrics.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...c_end + 1)]                  tok_text = tokenizer.convert_tokens_to_string(tok_tokens)                  # tok_text = " ".joi...

[View in documentation](squad_metrics.py_docs.md)

### `cur_null_score`

Occurrences: 2

Context: ...ique_id_to_result[feature.unique_id]              cur_null_score = result.cls_logits              # if we could ha...

[View in documentation](squad_metrics.py_docs.md)

### `cur_score`

Occurrences: 10

Context: ...k in qid_to_has_ans if not qid_to_has_ans[k])     cur_score = num_no_ans     best_score = cur_score     best_...

[View in documentation](squad_metrics.py_docs.md)

### `do_lower_case`

Occurrences: 10

Context: ...uation   def get_final_text(pred_text, orig_text, do_lower_case, verbose_logging=False):     """Project the token...

[View in documentation](squad_metrics.py_docs.md)

### `do_lowercase_and_remove_accent`

Occurrences: 1

Context: ...  else:                 do_lower_case = tokenizer.do_lowercase_and_remove_accent              final_text = get_final_text(tok_text...

[View in documentation](squad_metrics.py_docs.md)

### `doc_tokens`

Occurrences: 2

Context: ....end_index]                 orig_tokens = example.doc_tokens[orig_doc_start : (orig_doc_end + 1)]             ...

[View in documentation](squad_metrics.py_docs.md)

### `end_index`

Occurrences: 22

Context: ...limPrediction", ["feature_index", "start_index", "end_index", "start_logit", "end_logit"]     )      all_pred...

[View in documentation](squad_metrics.py_docs.md)

### `end_indexes`

Occurrences: 2

Context: ...xes(result.start_logits, n_best_size)             end_indexes = _get_best_indexes(result.end_logits, n_best_siz...

[View in documentation](squad_metrics.py_docs.md)

### `end_log_prob`

Occurrences: 12

Context: ...", "start_index", "end_index", "start_log_prob", "end_log_prob"]     )      _NbestPrediction = collections.named...

[View in documentation](squad_metrics.py_docs.md)

### `end_logit`

Occurrences: 14

Context: ...dex", "start_index", "end_index", "start_logit", "end_logit"]     )      all_predictions = collections.Ordere...

[View in documentation](squad_metrics.py_docs.md)

### `end_logits`

Occurrences: 5

Context: ...           end_indexes = _get_best_indexes(result.end_logits, n_best_size)             # if we could have irre...

[View in documentation](squad_metrics.py_docs.md)

### `end_n_top`

Occurrences: 3

Context: ...  output_null_log_odds_file,     start_n_top,     end_n_top,     version_2_with_negative,     tokenizer,     ...

[View in documentation](squad_metrics.py_docs.md)

### `end_orig_pos`

Occurrences: 2

Context: ...art_to_orig_index[pred.start_index]             # end_orig_pos = tok_end_to_orig_index[pred.end_index]          ...

[View in documentation](squad_metrics.py_docs.md)

### `end_position`

Occurrences: 3

Context: ...' in '{orig_text}'")         return orig_text     end_position = start_position + len(pred_text) - 1      (orig_...

[View in documentation](squad_metrics.py_docs.md)

### `end_top_index`

Occurrences: 1

Context: ...s[j_index]                     end_index = result.end_top_index[j_index]                      # We could hypothet...

[View in documentation](squad_metrics.py_docs.md)

### `exact_raw`

Occurrences: 4

Context: ...t   def find_all_best_thresh_v2(main_eval, preds, exact_raw, f1_raw, na_probs, qid_to_has_ans):     best_exac...

[View in documentation](squad_metrics.py_docs.md)

### `exact_scores`

Occurrences: 7

Context: ...he examples and the model predictions     """     exact_scores = {}     f1_scores = {}      for example in examp...

[View in documentation](squad_metrics.py_docs.md)

### `exact_thresh`

Occurrences: 4

Context: ...1_raw, na_probs, qid_to_has_ans):     best_exact, exact_thresh, has_ans_exact = find_best_thresh_v2(preds, exact...

[View in documentation](squad_metrics.py_docs.md)

### `exact_threshold`

Occurrences: 4

Context: ... exact, f1 = get_raw_scores(examples, preds)      exact_threshold = apply_no_ans_threshold(         exact, no_answe...

[View in documentation](squad_metrics.py_docs.md)

### `example_index`

Occurrences: 6

Context: ...atures:         example_index_to_features[feature.example_index].append(feature)      unique_id_to_result = {}   ...

[View in documentation](squad_metrics.py_docs.md)

### `example_index_to_features`

Occurrences: 6

Context: ...l_log_odds to: {output_null_log_odds_file}")      example_index_to_features = collections.defaultdict(list)     for feature i...

[View in documentation](squad_metrics.py_docs.md)

### `exp_scores`

Occurrences: 3

Context: ...e > max_score:             max_score = score      exp_scores = []     total_sum = 0.0     for score in scores:...

[View in documentation](squad_metrics.py_docs.md)

### `feature_index`

Occurrences: 12

Context: ...isable=invalid-name         "PrelimPrediction", ["feature_index", "start_index", "end_index", "start_logit", "end...

[View in documentation](squad_metrics.py_docs.md)

### `feature_null_score`

Occurrences: 3

Context: ...      if version_2_with_negative:                 feature_null_score = result.start_logits[0] + result.end_logits[0]  ...

[View in documentation](squad_metrics.py_docs.md)

### `final_text`

Occurrences: 11

Context: ...rig_text = " ".join(orig_tokens)                  final_text = get_final_text(tok_text, orig_text, do_lower_ca...

[View in documentation](squad_metrics.py_docs.md)

### `find_all_best_thresh`

Occurrences: 2

Context: ...0.0 * best_score / len(scores), best_thresh   def find_all_best_thresh(main_eval, preds, exact_raw, f1_raw, na_probs, qi...

[View in documentation](squad_metrics.py_docs.md)

### `find_all_best_thresh_v2`

Occurrences: 1

Context: ...t_thresh, 1.0 * has_ans_score / has_ans_cnt   def find_all_best_thresh_v2(main_eval, preds, exact_raw, f1_raw, na_probs, qi...

[View in documentation](squad_metrics.py_docs.md)

### `find_best_thresh`

Occurrences: 3

Context: ...ct     main_eval["has_ans_f1"] = has_ans_f1   def find_best_thresh(preds, scores, na_probs, qid_to_has_ans):     num...

[View in documentation](squad_metrics.py_docs.md)

### `find_best_thresh_v2`

Occurrences: 3

Context: ...   main_eval[f"{prefix}_{k}"] = new_eval[k]   def find_best_thresh_v2(preds, scores, na_probs, qid_to_has_ans):     num...

[View in documentation](squad_metrics.py_docs.md)

### `find_best_threshold`

Occurrences: 1

Context: ....0 which was modified by XLNet authors to update `find_best_threshold` scripts for SQuAD V2.0  In addition to basic fun...

[View in documentation](squad_metrics.py_docs.md)

### `get_final_text`

Occurrences: 3

Context: ...as_id_to_has_answer)      return evaluation   def get_final_text(pred_text, orig_text, do_lower_case, verbose_logg...

[View in documentation](squad_metrics.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   def normalize_answer(s):     """Lower...

[View in documentation](squad_metrics.py_docs.md)

### `get_raw_scores`

Occurrences: 2

Context: ...ecall) / (precision + recall)     return f1   def get_raw_scores(examples, preds):     """     Computes the exact ...

[View in documentation](squad_metrics.py_docs.md)

### `get_tokens`

Occurrences: 3

Context: ...fix(remove_articles(remove_punc(lower(s))))   def get_tokens(s):     if not s:         return []     return no...

[View in documentation](squad_metrics.py_docs.md)

### `gold_answers`

Occurrences: 5

Context: ...examples:         qas_id = example.qas_id         gold_answers = [answer["text"] for answer in example.answers i...

[View in documentation](squad_metrics.py_docs.md)

### `gold_toks`

Occurrences: 5

Context: ...er(a_pred))   def compute_f1(a_gold, a_pred):     gold_toks = get_tokens(a_gold)     pred_toks = get_tokens(a...

[View in documentation](squad_metrics.py_docs.md)

### `has_ans_cnt`

Occurrences: 3

Context: ...  best_thresh = na_probs[qid]      has_ans_score, has_ans_cnt = 0, 0     for qid in qid_list:         if not qi...

[View in documentation](squad_metrics.py_docs.md)

### `has_ans_eval`

Occurrences: 2

Context: ...d, f1_threshold)      if has_answer_qids:         has_ans_eval = make_eval_dict(exact_threshold, f1_threshold, q...

[View in documentation](squad_metrics.py_docs.md)

### `has_ans_exact`

Occurrences: 3

Context: ...s, qid_to_has_ans):     best_exact, exact_thresh, has_ans_exact = find_best_thresh_v2(preds, exact_raw, na_probs,...

[View in documentation](squad_metrics.py_docs.md)

### `has_ans_score`

Occurrences: 3

Context: ...core             best_thresh = na_probs[qid]      has_ans_score, has_ans_cnt = 0, 0     for qid in qid_list:     ...

[View in documentation](squad_metrics.py_docs.md)

### `has_answer`

Occurrences: 4

Context: ...amples}     has_answer_qids = [qas_id for qas_id, has_answer in qas_id_to_has_answer.items() if has_answer]   ...

[View in documentation](squad_metrics.py_docs.md)

### `has_answer_qids`

Occurrences: 3

Context: ...ool(example.answers) for example in examples}     has_answer_qids = [qas_id for qas_id, has_answer in qas_id_to_has...

[View in documentation](squad_metrics.py_docs.md)

### `index_and_score`

Occurrences: 3

Context: ...     """Get the n-best logits from a list."""     index_and_score = sorted(enumerate(logits), key=lambda x: x[1], r...

[View in documentation](squad_metrics.py_docs.md)

### `j_index`

Occurrences: 3

Context: ... = result.start_top_index[i]                      j_index = i * end_n_top + j                      end_log_...

[View in documentation](squad_metrics.py_docs.md)

### `json`

Occurrences: 10

Context: ... precision-recall curves if an additional na_prob.json file is provided. This file is expected to map qu...

[View in documentation](squad_metrics.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s.bert import BasicTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   def nor...

[View in documentation](squad_metrics.py_docs.md)

### `lower`

Occurrences: 4

Context: ...(ch for ch in text if ch not in exclude)      def lower(text):         return text.lower()      return wh...

[View in documentation](squad_metrics.py_docs.md)

### `main_eval`

Occurrences: 14

Context: ... total),             ]         )   def merge_eval(main_eval, new_eval, prefix):     for k in new_eval:       ...

[View in documentation](squad_metrics.py_docs.md)

### `make_eval_dict`

Occurrences: 4

Context: ...  new_scores[qid] = s     return new_scores   def make_eval_dict(exact_scores, f1_scores, qid_list=None):     if n...

[View in documentation](squad_metrics.py_docs.md)

### `math`

Occurrences: 2

Context: ...rable. """  import collections import json import math import re import string  from ...models.bert impo...

[View in documentation](squad_metrics.py_docs.md)

### `max_answer_length`

Occurrences: 4

Context: ...l_features,     all_results,     n_best_size,     max_answer_length,     do_lower_case,     output_prediction_file,  ...

[View in documentation](squad_metrics.py_docs.md)

### `max_score`

Occurrences: 5

Context: ...its."""     if not scores:         return []      max_score = None     for score in scores:         if max_sc...

[View in documentation](squad_metrics.py_docs.md)

### `merge_eval`

Occurrences: 3

Context: ...  ("total", total),             ]         )   def merge_eval(main_eval, new_eval, prefix):     for k in new_ev...

[View in documentation](squad_metrics.py_docs.md)

### `min_null_feature_index`

Occurrences: 3

Context: ...core_null = 1000000  # large and positive         min_null_feature_index = 0  # the paragraph slice with min null score   ...

[View in documentation](squad_metrics.py_docs.md)

### `n_best_size`

Occurrences: 8

Context: ...eturn output_text   def _get_best_indexes(logits, n_best_size):     """Get the n-best logits from a list."""   ...

[View in documentation](squad_metrics.py_docs.md)

### `na_prob`

Occurrences: 1

Context: ...and plot precision-recall curves if an additional na_prob.json file is provided. This file is expected to m...

[View in documentation](squad_metrics.py_docs.md)

### `na_prob_thresh`

Occurrences: 2

Context: ...o_ans_threshold(scores, na_probs, qid_to_has_ans, na_prob_thresh):     new_scores = {}     for qid, s in scores.it...

[View in documentation](squad_metrics.py_docs.md)

### `na_probs`

Occurrences: 16

Context: ...s, f1_scores   def apply_no_ans_threshold(scores, na_probs, qid_to_has_ans, na_prob_thresh):     new_scores ...

[View in documentation](squad_metrics.py_docs.md)

### `nbest_json`

Occurrences: 9

Context: ...  probs = _compute_softmax(total_scores)          nbest_json = []         for i, entry in enumerate(nbest):   ...

[View in documentation](squad_metrics.py_docs.md)

### `new_eval`

Occurrences: 3

Context: ...          ]         )   def merge_eval(main_eval, new_eval, prefix):     for k in new_eval:         main_eva...

[View in documentation](squad_metrics.py_docs.md)

### `new_scores`

Occurrences: 4

Context: ...s, na_probs, qid_to_has_ans, na_prob_thresh):     new_scores = {}     for qid, s in scores.items():         pr...

[View in documentation](squad_metrics.py_docs.md)

### `no_ans_eval`

Occurrences: 2

Context: ...s_eval, "HasAns")      if no_answer_qids:         no_ans_eval = make_eval_dict(exact_threshold, f1_threshold, q...

[View in documentation](squad_metrics.py_docs.md)

### `no_answer_probability_threshold`

Occurrences: 3

Context: ...d_evaluate(examples, preds, no_answer_probs=None, no_answer_probability_threshold=1.0):     qas_id_to_has_answer = {example.qas_id:...

[View in documentation](squad_metrics.py_docs.md)

### `no_answer_probs`

Occurrences: 7

Context: ...= f1_thresh   def squad_evaluate(examples, preds, no_answer_probs=None, no_answer_probability_threshold=1.0):     q...

[View in documentation](squad_metrics.py_docs.md)

### `no_answer_qids`

Occurrences: 3

Context: ...n qas_id_to_has_answer.items() if has_answer]     no_answer_qids = [qas_id for qas_id, has_answer in qas_id_to_has...

[View in documentation](squad_metrics.py_docs.md)

### `normalize_answer`

Occurrences: 5

Context: ...ing   logger = logging.get_logger(__name__)   def normalize_answer(s):     """Lower text and remove punctuation, art...

[View in documentation](squad_metrics.py_docs.md)

### `ns_chars`

Occurrences: 4

Context: ...orig_text`.      def _strip_spaces(text):         ns_chars = []         ns_to_s_map = collections.OrderedDic...

[View in documentation](squad_metrics.py_docs.md)

### `ns_end_position`

Occurrences: 3

Context: ...e     if end_position in tok_s_to_ns_map:         ns_end_position = tok_s_to_ns_map[end_position]         if ns_end...

[View in documentation](squad_metrics.py_docs.md)

### `ns_start_position`

Occurrences: 3

Context: ...    if start_position in tok_s_to_ns_map:         ns_start_position = tok_s_to_ns_map[start_position]         if ns_s...

[View in documentation](squad_metrics.py_docs.md)

### `ns_text`

Occurrences: 2

Context: ...hars)] = i             ns_chars.append(c)         ns_text = "".join(ns_chars)         return (ns_text, ns_t...

[View in documentation](squad_metrics.py_docs.md)

### `ns_to_s_map`

Occurrences: 3

Context: ...strip_spaces(text):         ns_chars = []         ns_to_s_map = collections.OrderedDict()         for i, c in e...

[View in documentation](squad_metrics.py_docs.md)

### `null_end_logit`

Occurrences: 4

Context: ...rt logit at the slice with min null score         null_end_logit = 0  # the end logit at the slice with min null s...

[View in documentation](squad_metrics.py_docs.md)

### `null_log_odds`

Occurrences: 1

Context: ...on_2_with_negative:         logger.info(f"Writing null_log_odds to: {output_null_log_odds_file}")      example_in...

[View in documentation](squad_metrics.py_docs.md)

### `null_score_diff_threshold`

Occurrences: 2

Context: ...verbose_logging,     version_2_with_negative,     null_score_diff_threshold,     tokenizer, ):     """Write final predictions...

[View in documentation](squad_metrics.py_docs.md)

### `null_start_logit`

Occurrences: 4

Context: ...# the paragraph slice with min null score         null_start_logit = 0  # the start logit at the slice with min null...

[View in documentation](squad_metrics.py_docs.md)

### `num_no_ans`

Occurrences: 4

Context: ..._v2(preds, scores, na_probs, qid_to_has_ans):     num_no_ans = sum(1 for k in qid_to_has_ans if not qid_to_has...

[View in documentation](squad_metrics.py_docs.md)

### `num_same`

Occurrences: 4

Context: ...r(gold_toks) & collections.Counter(pred_toks)     num_same = sum(common.values())     if len(gold_toks) == 0...

[View in documentation](squad_metrics.py_docs.md)

### `orig_doc_end`

Occurrences: 4

Context: ...ken_to_orig_map[pred.start_index]                 orig_doc_end = feature.token_to_orig_map[pred.end_index]      ...

[View in documentation](squad_metrics.py_docs.md)

### `orig_doc_start`

Occurrences: 4

Context: ...art_index : (pred.end_index + 1)]                 orig_doc_start = feature.token_to_orig_map[pred.start_index]    ...

[View in documentation](squad_metrics.py_docs.md)

### `orig_end_position`

Occurrences: 4

Context: ...ap start position")         return orig_text      orig_end_position = None     if end_position in tok_s_to_ns_map:   ...

[View in documentation](squad_metrics.py_docs.md)

### `orig_ns_text`

Occurrences: 3

Context: ...ition = start_position + len(pred_text) - 1      (orig_ns_text, orig_ns_to_s_map) = _strip_spaces(orig_text)    ...

[View in documentation](squad_metrics.py_docs.md)

### `orig_ns_to_s_map`

Occurrences: 5

Context: ...position + len(pred_text) - 1      (orig_ns_text, orig_ns_to_s_map) = _strip_spaces(orig_text)     (tok_ns_text, tok...

[View in documentation](squad_metrics.py_docs.md)

### `orig_start_position`

Occurrences: 4

Context: ...ms():         tok_s_to_ns_map[tok_index] = i      orig_start_position = None     if start_position in tok_s_to_ns_map: ...

[View in documentation](squad_metrics.py_docs.md)

### `orig_text`

Occurrences: 21

Context: ...return evaluation   def get_final_text(pred_text, orig_text, do_lower_case, verbose_logging=False):     """Pr...

[View in documentation](squad_metrics.py_docs.md)

### `orig_tokens`

Occurrences: 4

Context: ...token_to_orig_map[pred.end_index]                 orig_tokens = example.doc_tokens[orig_doc_start : (orig_doc_e...

[View in documentation](squad_metrics.py_docs.md)

### `output_nbest_file`

Occurrences: 7

Context: ...   do_lower_case,     output_prediction_file,     output_nbest_file,     output_null_log_odds_file,     verbose_loggi...

[View in documentation](squad_metrics.py_docs.md)

### `output_null_log_odds_file`

Occurrences: 7

Context: ...utput_prediction_file,     output_nbest_file,     output_null_log_odds_file,     verbose_logging,     version_2_with_negative...

[View in documentation](squad_metrics.py_docs.md)

### `output_prediction_file`

Occurrences: 8

Context: ...ze,     max_answer_length,     do_lower_case,     output_prediction_file,     output_nbest_file,     output_null_log_odds_...

[View in documentation](squad_metrics.py_docs.md)

### `output_text`

Occurrences: 2

Context: ... map end position")         return orig_text      output_text = orig_text[orig_start_position : (orig_end_posit...

[View in documentation](squad_metrics.py_docs.md)

### `paragraph_len`

Occurrences: 2

Context: ...ns.                     if start_index >= feature.paragraph_len - 1:                         continue            ...

[View in documentation](squad_metrics.py_docs.md)

### `paragraph_text`

Occurrences: 3

Context: ...k_end_to_orig_index[pred.end_index]             # paragraph_text = example.paragraph_text             # final_text...

[View in documentation](squad_metrics.py_docs.md)

### `pred_na`

Occurrences: 2

Context: ...es = {}     for qid, s in scores.items():         pred_na = na_probs[qid] > na_prob_thresh         if pred_...

[View in documentation](squad_metrics.py_docs.md)

### `pred_text`

Occurrences: 9

Context: ...swer)      return evaluation   def get_final_text(pred_text, orig_text, do_lower_case, verbose_logging=False)...

[View in documentation](squad_metrics.py_docs.md)

### `pred_toks`

Occurrences: 5

Context: ..., a_pred):     gold_toks = get_tokens(a_gold)     pred_toks = get_tokens(a_pred)     common = collections.Cou...

[View in documentation](squad_metrics.py_docs.md)

### `prelim_predictions`

Occurrences: 11

Context: ...example_index_to_features[example_index]          prelim_predictions = []         # keep track of the minimum score of...

[View in documentation](squad_metrics.py_docs.md)

### `qas_id`

Occurrences: 20

Context: ...scores = {}      for example in examples:         qas_id = example.qas_id         gold_answers = [answer["...

[View in documentation](squad_metrics.py_docs.md)

### `qas_id_to_has_answer`

Occurrences: 6

Context: ...s=None, no_answer_probability_threshold=1.0):     qas_id_to_has_answer = {example.qas_id: bool(example.answers) for exam...

[View in documentation](squad_metrics.py_docs.md)

### `qid_list`

Occurrences: 12

Context: ...res   def make_eval_dict(exact_scores, f1_scores, qid_list=None):     if not qid_list:         total = len(e...

[View in documentation](squad_metrics.py_docs.md)

### `qid_to_has_ans`

Occurrences: 17

Context: ...es   def apply_no_ans_threshold(scores, na_probs, qid_to_has_ans, na_prob_thresh):     new_scores = {}     for qid...

[View in documentation](squad_metrics.py_docs.md)

### `remove_articles`

Occurrences: 2

Context: ...ation, articles and extra whitespace."""      def remove_articles(text):         regex = re.compile(r"\b(a|an|the)\...

[View in documentation](squad_metrics.py_docs.md)

### `remove_punc`

Occurrences: 2

Context: ...):         return " ".join(text.split())      def remove_punc(text):         exclude = set(string.punctuation) ...

[View in documentation](squad_metrics.py_docs.md)

### `score_diff`

Occurrences: 5

Context: ...he score of best non-null > threshold             score_diff = score_null - best_non_null_entry.start_logit - ...

[View in documentation](squad_metrics.py_docs.md)

### `score_null`

Occurrences: 8

Context: ...mum score of null start+end of position 0         score_null = 1000000  # large and positive         min_null_...

[View in documentation](squad_metrics.py_docs.md)

### `scores_diff_json`

Occurrences: 6

Context: ...   all_nbest_json = collections.OrderedDict()     scores_diff_json = collections.OrderedDict()      for example_inde...

[View in documentation](squad_metrics.py_docs.md)

### `seen_predictions`

Occurrences: 8

Context: ...", "start_logit", "end_logit"]         )          seen_predictions = {}         nbest = []         for pred in preli...

[View in documentation](squad_metrics.py_docs.md)

### `squad_evaluate`

Occurrences: 1

Context: ...    main_eval["best_f1_thresh"] = f1_thresh   def squad_evaluate(examples, preds, no_answer_probs=None, no_answer_...

[View in documentation](squad_metrics.py_docs.md)

### `start_index`

Occurrences: 25

Context: ...me         "PrelimPrediction", ["feature_index", "start_index", "end_index", "start_logit", "end_logit"]     ) ...

[View in documentation](squad_metrics.py_docs.md)

### `start_indexes`

Occurrences: 2

Context: ...nique_id_to_result[feature.unique_id]             start_indexes = _get_best_indexes(result.start_logits, n_best_s...

[View in documentation](squad_metrics.py_docs.md)

### `start_log_prob`

Occurrences: 12

Context: ...", ["feature_index", "start_index", "end_index", "start_log_prob", "end_log_prob"]     )      _NbestPrediction = c...

[View in documentation](squad_metrics.py_docs.md)

### `start_logit`

Occurrences: 14

Context: ...", ["feature_index", "start_index", "end_index", "start_logit", "end_logit"]     )      all_predictions = colle...

[View in documentation](squad_metrics.py_docs.md)

### `start_logits`

Occurrences: 5

Context: ...         start_indexes = _get_best_indexes(result.start_logits, n_best_size)             end_indexes = _get_best...

[View in documentation](squad_metrics.py_docs.md)

### `start_n_top`

Occurrences: 2

Context: ...ut_nbest_file,     output_null_log_odds_file,     start_n_top,     end_n_top,     version_2_with_negative,     ...

[View in documentation](squad_metrics.py_docs.md)

### `start_orig_pos`

Occurrences: 2

Context: ...dex = feature.tok_end_to_orig_index             # start_orig_pos = tok_start_to_orig_index[pred.start_index]      ...

[View in documentation](squad_metrics.py_docs.md)

### `start_position`

Occurrences: 5

Context: ...xt = " ".join(tokenizer.tokenize(orig_text))      start_position = tok_text.find(pred_text)     if start_position ...

[View in documentation](squad_metrics.py_docs.md)

### `start_top_index`

Occurrences: 1

Context: ...ogits[i]                     start_index = result.start_top_index[i]                      j_index = i * end_n_top +...

[View in documentation](squad_metrics.py_docs.md)

### `string`

Occurrences: 3

Context: ...lections import json import math import re import string  from ...models.bert import BasicTokenizer from ....

[View in documentation](squad_metrics.py_docs.md)

### `tok_end_to_orig_index`

Occurrences: 3

Context: ...x = feature.tok_start_to_orig_index             # tok_end_to_orig_index = feature.tok_end_to_orig_index             # sta...

[View in documentation](squad_metrics.py_docs.md)

### `tok_index`

Occurrences: 2

Context: ...er alignment.     tok_s_to_ns_map = {}     for i, tok_index in tok_ns_to_s_map.items():         tok_s_to_ns_m...

[View in documentation](squad_metrics.py_docs.md)

### `tok_ns_text`

Occurrences: 3

Context: ...orig_ns_to_s_map) = _strip_spaces(orig_text)     (tok_ns_text, tok_ns_to_s_map) = _strip_spaces(tok_text)      ...

[View in documentation](squad_metrics.py_docs.md)

### `tok_ns_to_s_map`

Occurrences: 2

Context: ...map) = _strip_spaces(orig_text)     (tok_ns_text, tok_ns_to_s_map) = _strip_spaces(tok_text)      if len(orig_ns_te...

[View in documentation](squad_metrics.py_docs.md)

### `tok_s_to_ns_map`

Occurrences: 6

Context: ...g     # the character-to-character alignment.     tok_s_to_ns_map = {}     for i, tok_index in tok_ns_to_s_map.item...

[View in documentation](squad_metrics.py_docs.md)

### `tok_start_to_orig_index`

Occurrences: 3

Context: ... need all this later.             #             # tok_start_to_orig_index = feature.tok_start_to_orig_index             # t...

[View in documentation](squad_metrics.py_docs.md)

### `tok_text`

Occurrences: 20

Context: ... BasicTokenizer(do_lower_case=do_lower_case)      tok_text = " ".join(tokenizer.tokenize(orig_text))      st...

[View in documentation](squad_metrics.py_docs.md)

### `tok_tokens`

Occurrences: 5

Context: ...  # this is a non-null prediction                 tok_tokens = feature.tokens[pred.start_index : (pred.end_ind...

[View in documentation](squad_metrics.py_docs.md)

### `token_is_max_context`

Occurrences: 2

Context: ...      continue                     if not feature.token_is_max_context.get(start_index, False):                         ...

[View in documentation](squad_metrics.py_docs.md)

### `token_to_orig_map`

Occurrences: 6

Context: ...                    if start_index not in feature.token_to_orig_map:                         continue                ...

[View in documentation](squad_metrics.py_docs.md)

### `total_scores`

Occurrences: 6

Context: ...raise ValueError("No valid predictions")          total_scores = []         best_non_null_entry = None         f...

[View in documentation](squad_metrics.py_docs.md)

### `total_sum`

Occurrences: 3

Context: ...       max_score = score      exp_scores = []     total_sum = 0.0     for score in scores:         x = math.e...

[View in documentation](squad_metrics.py_docs.md)

### `unique_id`

Occurrences: 4

Context: ...n all_results:         unique_id_to_result[result.unique_id] = result      _PrelimPrediction = collections.na...

[View in documentation](squad_metrics.py_docs.md)

### `unique_id_to_result`

Occurrences: 6

Context: ...tures[feature.example_index].append(feature)      unique_id_to_result = {}     for result in all_results:         uniqu...

[View in documentation](squad_metrics.py_docs.md)

### `utils_squad_evaluate`

Occurrences: 1

Context: ...and log-odds of     null if needed.      Requires utils_squad_evaluate.py     """     _PrelimPrediction = collections.na...

[View in documentation](squad_metrics.py_docs.md)

### `verbose_logging`

Occurrences: 9

Context: ...t_final_text(pred_text, orig_text, do_lower_case, verbose_logging=False):     """Project the tokenized prediction b...

[View in documentation](squad_metrics.py_docs.md)

### `white_space_fix`

Occurrences: 2

Context: ...         return re.sub(regex, " ", text)      def white_space_fix(text):         return " ".join(text.split())     ...

[View in documentation](squad_metrics.py_docs.md)

