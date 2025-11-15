# Keywords: squad.py

**File**: `src/transformers/data/processors/squad.py`
**Keywords extracted**: 176

---

## Keyword Index

### `.utils`

Occurrences: 1

Context: ...torch_available():     import torch     from torch.utils.data import TensorDataset   logger = logging.get_...

[View in documentation](squad.py_docs.md)

### `BartTokenizer`

Occurrences: 1

Context: ...,             "LongformerTokenizer",             "BartTokenizer",             "RobertaTokenizerFast",            ...

[View in documentation](squad.py_docs.md)

### `BartTokenizerFast`

Occurrences: 1

Context: ...          "LongformerTokenizerFast",             "BartTokenizerFast",         ]:             sub_tokens = tokenizer.t...

[View in documentation](squad.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...e_tokenize from ...tokenization_utils_base import BatchEncoding, PreTrainedTokenizerBase, TruncationStrategy from...

[View in documentation](squad.py_docs.md)

### `DataProcessor`

Occurrences: 2

Context: ...s_torch_hpu_available, logging from .utils import DataProcessor   # Store the tokenizers which insert 2 separator...

[View in documentation](squad.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](squad.py_docs.md)

### `LongformerTokenizer`

Occurrences: 1

Context: ...in [             "RobertaTokenizer",             "LongformerTokenizer",             "BartTokenizer",             "Rober...

[View in documentation](squad.py_docs.md)

### `LongformerTokenizerFast`

Occurrences: 1

Context: ...             "RobertaTokenizerFast",             "LongformerTokenizerFast",             "BartTokenizerFast",         ]:    ...

[View in documentation](squad.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...cessing.pool import ThreadPool from typing import Optional  import numpy as np from tqdm import tqdm  from ....

[View in documentation](squad.py_docs.md)

### `Pool`

Occurrences: 2

Context: ...ctools import partial from multiprocessing import Pool, cpu_count from multiprocessing.pool import Threa...

[View in documentation](squad.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...`]         tokenizer: an instance of a child of [`PreTrainedTokenizer`]         max_seq_length: The maximum sequence le...

[View in documentation](squad.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ... ...tokenization_utils_base import BatchEncoding, PreTrainedTokenizerBase, TruncationStrategy from ...utils import is_torch...

[View in documentation](squad.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...orch_available():             raise RuntimeError("PyTorch must be installed to return a PyTorch dataset.") ...

[View in documentation](squad.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...if tokenizer.__class__.__name__ in [             "RobertaTokenizer",             "LongformerTokenizer",             ...

[View in documentation](squad.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 1

Context: ...nizer",             "BartTokenizer",             "RobertaTokenizerFast",             "LongformerTokenizerFast",         ...

[View in documentation](squad.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...   if not is_torch_available():             raise RuntimeError("PyTorch must be installed to return a PyTorch da...

[View in documentation](squad.py_docs.md)

### `SquadExample`

Occurrences: 7

Context: ...       examples: list of [`~data.processors.squad.SquadExample`]         tokenizer: an instance of a child of [`...

[View in documentation](squad.py_docs.md)

### `SquadFeatures`

Occurrences: 3

Context: ...+ doc_offset         features.append(             SquadFeatures(                 span["input_ids"],              ...

[View in documentation](squad.py_docs.md)

### `SquadProcessor`

Occurrences: 5

Context: ...dataset     else:         return features   class SquadProcessor(DataProcessor):     """     Processor for the SQu...

[View in documentation](squad.py_docs.md)

### `SquadResult`

Occurrences: 2

Context: ... qas_id          self.encoding = encoding   class SquadResult:     """     Constructs a SquadResult which can b...

[View in documentation](squad.py_docs.md)

### `SquadV1Processor`

Occurrences: 4

Context: ...  Processor for the SQuAD data set. overridden by SquadV1Processor and SquadV2Processor, used by the version 1.1 and...

[View in documentation](squad.py_docs.md)

### `SquadV2Processor`

Occurrences: 5

Context: ...es`]      Example:      ```python     processor = SquadV2Processor()     examples = processor.get_dev_examples(data_...

[View in documentation](squad.py_docs.md)

### `TensorDataset`

Occurrences: 4

Context: ...    import torch     from torch.utils.data import TensorDataset   logger = logging.get_logger(__name__)   def _im...

[View in documentation](squad.py_docs.md)

### `ThreadPool`

Occurrences: 2

Context: ... Pool, cpu_count from multiprocessing.pool import ThreadPool from typing import Optional  import numpy as np f...

[View in documentation](squad.py_docs.md)

### `TruncationStrategy`

Occurrences: 3

Context: ...se import BatchEncoding, PreTrainedTokenizerBase, TruncationStrategy from ...utils import is_torch_available, is_torch...

[View in documentation](squad.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...    if self.train_file is None:             raise ValueError("SquadProcessor should be instantiated via SquadV...

[View in documentation](squad.py_docs.md)

### `__init__`

Occurrences: 3

Context: ... example has no possible answer.     """      def __init__(         self,         qas_id,         question_t...

[View in documentation](squad.py_docs.md)

### `_check_is_max_context`

Occurrences: 1

Context: ...w_end)      return (input_start, input_end)   def _check_is_max_context(doc_spans, cur_span_index, position):     """Chec...

[View in documentation](squad.py_docs.md)

### `_create_examples`

Occurrences: 3

Context: ...a = json.load(reader)["data"]         return self._create_examples(input_data, "train")      def get_dev_examples(se...

[View in documentation](squad.py_docs.md)

### `_get_example_from_tensor_dict`

Occurrences: 2

Context: ...   train_file = None     dev_file = None      def _get_example_from_tensor_dict(self, tensor_dict, evaluate=False):         if no...

[View in documentation](squad.py_docs.md)

### `_improve_answer_span`

Occurrences: 2

Context: ...set   logger = logging.get_logger(__name__)   def _improve_answer_span(doc_tokens, input_start, input_end, tokenizer, or...

[View in documentation](squad.py_docs.md)

### `_is_whitespace`

Occurrences: 2

Context: ...   return cur_span_index == best_span_index   def _is_whitespace(c):     if c == " " or c == "\t" or c == "\r" or ...

[View in documentation](squad.py_docs.md)

### `_new_check_is_max_context`

Occurrences: 2

Context: ...   return cur_span_index == best_span_index   def _new_check_is_max_context(doc_spans, cur_span_index, position):     """Chec...

[View in documentation](squad.py_docs.md)

### `actual_text`

Occurrences: 3

Context: ...ound in the text, then skip this example.         actual_text = " ".join(example.doc_tokens[start_position : (e...

[View in documentation](squad.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...           sub_tokens = tokenizer.tokenize(token, add_prefix_space=True)         else:             sub_tokens = toke...

[View in documentation](squad.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... tokenizer.encode(         example.question_text, add_special_tokens=False, truncation=True, max_length=max_query_leng...

[View in documentation](squad.py_docs.md)

### `all_attention_masks`

Occurrences: 3

Context: ...ids for f in features], dtype=torch.long)         all_attention_masks = torch.tensor([f.attention_mask for f in feature...

[View in documentation](squad.py_docs.md)

### `all_cls_index`

Occurrences: 3

Context: ...ids for f in features], dtype=torch.long)         all_cls_index = torch.tensor([f.cls_index for f in features], d...

[View in documentation](squad.py_docs.md)

### `all_doc_tokens`

Occurrences: 8

Context: ...to_orig_index = []     orig_to_tok_index = []     all_doc_tokens = []     for i, token in enumerate(example.doc_to...

[View in documentation](squad.py_docs.md)

### `all_end_positions`

Occurrences: 2

Context: ...for f in features], dtype=torch.long)             all_end_positions = torch.tensor([f.end_position for f in features]...

[View in documentation](squad.py_docs.md)

### `all_feature_index`

Occurrences: 2

Context: ...h.float)          if not is_training:             all_feature_index = torch.arange(all_input_ids.size(0), dtype=torch...

[View in documentation](squad.py_docs.md)

### `all_input_ids`

Occurrences: 4

Context: ...   # Convert to Tensors and build dataset         all_input_ids = torch.tensor([f.input_ids for f in features], d...

[View in documentation](squad.py_docs.md)

### `all_is_impossible`

Occurrences: 2

Context: ...sk for f in features], dtype=torch.float)         all_is_impossible = torch.tensor([f.is_impossible for f in features...

[View in documentation](squad.py_docs.md)

### `all_p_mask`

Occurrences: 3

Context: ...dex for f in features], dtype=torch.long)         all_p_mask = torch.tensor([f.p_mask for f in features], dtyp...

[View in documentation](squad.py_docs.md)

### `all_start_positions`

Occurrences: 2

Context: ...ll_p_mask             )         else:             all_start_positions = torch.tensor([f.start_position for f in feature...

[View in documentation](squad.py_docs.md)

### `all_token_type_ids`

Occurrences: 3

Context: ...ask for f in features], dtype=torch.long)         all_token_type_ids = torch.tensor([f.token_type_ids for f in feature...

[View in documentation](squad.py_docs.md)

### `already_has_special_tokens`

Occurrences: 1

Context: ...enizer.get_special_tokens_mask(span["input_ids"], already_has_special_tokens=True)         ).nonzero()          p_mask[pad_tok...

[View in documentation](squad.py_docs.md)

### `answer_start`

Occurrences: 7

Context: ..."]["text"][0].numpy().decode("utf-8")             answer_start = tensor_dict["answers"]["answer_start"][0].numpy...

[View in documentation](squad.py_docs.md)

### `answer_text`

Occurrences: 12

Context: ...nswer_text = " ".join(whitespace_tokenize(example.answer_text))         if actual_text.find(cleaned_answer_text...

[View in documentation](squad.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...         span["input_ids"],                 span["attention_mask"],                 span["token_type_ids"],       ...

[View in documentation](squad.py_docs.md)

### `best_score`

Occurrences: 8

Context: ... the 'max context' doc span for the token."""     best_score = None     best_span_index = None     for span_in...

[View in documentation](squad.py_docs.md)

### `best_span_index`

Occurrences: 6

Context: ... span for the token."""     best_score = None     best_span_index = None     for span_index, doc_span in enumerate(...

[View in documentation](squad.py_docs.md)

### `char_to_word_offset`

Occurrences: 7

Context: ..._position = 0, 0          doc_tokens = []         char_to_word_offset = []         prev_is_whitespace = True          #...

[View in documentation](squad.py_docs.md)

### `cleaned_answer_text`

Occurrences: 3

Context: ...ens[start_position : (end_position + 1)])         cleaned_answer_text = " ".join(whitespace_tokenize(example.answer_tex...

[View in documentation](squad.py_docs.md)

### `cls_index`

Occurrences: 10

Context: ... # Identify the position of the CLS token         cls_index = span["input_ids"].index(tokenizer.cls_token_id)...

[View in documentation](squad.py_docs.md)

### `cls_logits`

Occurrences: 3

Context: ...logits, start_top_index=None, end_top_index=None, cls_logits=None):         self.start_logits = start_logits  ...

[View in documentation](squad.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    cls_index = span["input_ids"].index(tokenizer.cls_token_id)          # p_mask: mask with 1 for token than ca...

[View in documentation](squad.py_docs.md)

### `context_text`

Occurrences: 9

Context: ...["question"].numpy().decode("utf-8"),             context_text=tensor_dict["context"].numpy().decode("utf-8"),  ...

[View in documentation](squad.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ded_dict["input_ids"]          tokens = tokenizer.convert_ids_to_tokens(non_padded_ids)          token_to_orig_map = {}  ...

[View in documentation](squad.py_docs.md)

### `cpu_count`

Occurrences: 2

Context: ... import partial from multiprocessing import Pool, cpu_count from multiprocessing.pool import ThreadPool from ...

[View in documentation](squad.py_docs.md)

### `cur_span_index`

Occurrences: 4

Context: ...input_end)   def _check_is_max_context(doc_spans, cur_span_index, position):     """Check if this is the 'max cont...

[View in documentation](squad.py_docs.md)

### `data_dir`

Occurrences: 11

Context: ...essor()     examples = processor.get_dev_examples(data_dir)      features = squad_convert_examples_to_featur...

[View in documentation](squad.py_docs.md)

### `dev_file`

Occurrences: 5

Context: ... respectively.     """      train_file = None     dev_file = None      def _get_example_from_tensor_dict(sel...

[View in documentation](squad.py_docs.md)

### `doc_end`

Occurrences: 2

Context: ...            doc_start = span["start"]             doc_end = span["start"] + span["length"] - 1             ...

[View in documentation](squad.py_docs.md)

### `doc_offset`

Occurrences: 4

Context: ...nizer.padding_side == "left":                     doc_offset = 0                 else:                     doc...

[View in documentation](squad.py_docs.md)

### `doc_span`

Occurrences: 12

Context: ...ne     best_span_index = None     for span_index, doc_span in enumerate(doc_spans):         end = doc_span.s...

[View in documentation](squad.py_docs.md)

### `doc_span_index`

Occurrences: 6

Context: ...ens = encoded_dict["overflowing_tokens"]      for doc_span_index in range(len(spans)):         for j in range(span...

[View in documentation](squad.py_docs.md)

### `doc_spans`

Occurrences: 5

Context: ...put_start, input_end)   def _check_is_max_context(doc_spans, cur_span_index, position):     """Check if this ...

[View in documentation](squad.py_docs.md)

### `doc_start`

Occurrences: 4

Context: ...t, since there is nothing to predict.             doc_start = span["start"]             doc_end = span["start...

[View in documentation](squad.py_docs.md)

### `doc_stride`

Occurrences: 13

Context: ...example_to_features(     example, max_seq_length, doc_stride, max_query_length, padding_strategy, is_training ...

[View in documentation](squad.py_docs.md)

### `doc_tokens`

Occurrences: 11

Context: ...g.get_logger(__name__)   def _improve_answer_span(doc_tokens, input_start, input_end, tokenizer, orig_answer_t...

[View in documentation](squad.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...NLY_FIRST.value          encoded_dict = tokenizer.encode_plus(  # TODO(thom) update this logic             text...

[View in documentation](squad.py_docs.md)

### `encoded_dict`

Occurrences: 20

Context: ...on = TruncationStrategy.ONLY_FIRST.value          encoded_dict = tokenizer.encode_plus(  # TODO(thom) update thi...

[View in documentation](squad.py_docs.md)

### `end_logits`

Occurrences: 4

Context: ... corresponding to the start of the answer         end_logits: The logits corresponding to the end of the answe...

[View in documentation](squad.py_docs.md)

### `end_position`

Occurrences: 17

Context: ...  start_position = example.start_position         end_position = example.end_position          # If the answer c...

[View in documentation](squad.py_docs.md)

### `end_top_index`

Occurrences: 3

Context: ..., start_logits, end_logits, start_top_index=None, end_top_index=None, cls_logits=None):         self.start_logits...

[View in documentation](squad.py_docs.md)

### `evaluation_examples`

Occurrences: 1

Context: ...from_dataset(dataset, evaluate=False)         >>> evaluation_examples = get_examples_from_dataset(dataset, evaluate=Tru...

[View in documentation](squad.py_docs.md)

### `example_feature`

Occurrences: 4

Context: ...xample_features:             continue         for example_feature in example_features:             example_feature....

[View in documentation](squad.py_docs.md)

### `example_features`

Occurrences: 3

Context: ...que_id = 1000000000     example_index = 0     for example_features in tqdm(         features, total=len(features), d...

[View in documentation](squad.py_docs.md)

### `example_index`

Occurrences: 10

Context: ...                 p_mask.tolist(),                 example_index=0,  # Can not set unique_id and example_index her...

[View in documentation](squad.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ns under the License.  import json import os from functools import partial from multiprocessing import Pool, ...

[View in documentation](squad.py_docs.md)

### `get_dev_examples`

Occurrences: 2

Context: ...sor = SquadV2Processor()     examples = processor.get_dev_examples(data_dir)      features = squad_convert_examples_...

[View in documentation](squad.py_docs.md)

### `get_examples_from_dataset`

Occurrences: 3

Context: ...,             answers=answers,         )      def get_examples_from_dataset(self, dataset, evaluate=False):         """      ...

[View in documentation](squad.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tils.data import TensorDataset   logger = logging.get_logger(__name__)   def _improve_answer_span(doc_tokens, ...

[View in documentation](squad.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ...token_indices = np.asarray(             tokenizer.get_special_tokens_mask(span["input_ids"], already_has_special_tokens=Tru...

[View in documentation](squad.py_docs.md)

### `get_train_examples`

Occurrences: 1

Context: ...uate=evaluate))          return examples      def get_train_examples(self, data_dir, filename=None):         """      ...

[View in documentation](squad.py_docs.md)

### `input_data`

Occurrences: 6

Context: ...encoding="utf-8"         ) as reader:             input_data = json.load(reader)["data"]         return self._...

[View in documentation](squad.py_docs.md)

### `input_end`

Occurrences: 4

Context: ...def _improve_answer_span(doc_tokens, input_start, input_end, tokenizer, orig_answer_text):     """Returns tok...

[View in documentation](squad.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...       if tokenizer.pad_token_id in encoded_dict["input_ids"]:             if tokenizer.padding_side == "righ...

[View in documentation](squad.py_docs.md)

### `input_start`

Occurrences: 3

Context: ...(__name__)   def _improve_answer_span(doc_tokens, input_start, input_end, tokenizer, orig_answer_text):     """...

[View in documentation](squad.py_docs.md)

### `is_impossible`

Occurrences: 18

Context: ... features = []     if is_training and not example.is_impossible:         # Get start and end position         sta...

[View in documentation](squad.py_docs.md)

### `is_max_context`

Occurrences: 2

Context: ...ns[doc_span_index]["paragraph_len"]):             is_max_context = _new_check_is_max_context(spans, doc_span_index...

[View in documentation](squad.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...izerBase, TruncationStrategy from ...utils import is_torch_available, is_torch_hpu_available, logging from .utils impo...

[View in documentation](squad.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 2

Context: ...Strategy from ...utils import is_torch_available, is_torch_hpu_available, logging from .utils import DataProcessor   # Sto...

[View in documentation](squad.py_docs.md)

### `is_training`

Occurrences: 12

Context: ..., doc_stride, max_query_length, padding_strategy, is_training ):     features = []     if is_training and not e...

[View in documentation](squad.py_docs.md)

### `json`

Occurrences: 11

Context: ...ions and # limitations under the License.  import json import os from functools import partial from mult...

[View in documentation](squad.py_docs.md)

### `last_padding_id_position`

Occurrences: 2

Context: ....pad_token_id)]             else:                 last_padding_id_position = (                     len(encoded_dict["input_i...

[View in documentation](squad.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 1

Context: ...d_tokens = tokenizer.model_max_length - tokenizer.max_len_sentences_pair      span_doc_tokens = all_doc_tokens     while l...

[View in documentation](squad.py_docs.md)

### `max_len_single_sentence`

Occurrences: 2

Context: ... (         tokenizer.model_max_length - tokenizer.max_len_single_sentence + 1         if tokenizer_type in MULTI_SEP_TOKENS...

[View in documentation](squad.py_docs.md)

### `max_length`

Occurrences: 4

Context: ..._text, add_special_tokens=False, truncation=True, max_length=max_query_length     )      # Tokenizers who inse...

[View in documentation](squad.py_docs.md)

### `max_query_length`

Occurrences: 8

Context: ...eatures(     example, max_seq_length, doc_stride, max_query_length, padding_strategy, is_training ):     features = ...

[View in documentation](squad.py_docs.md)

### `max_seq_length`

Occurrences: 10

Context: ...f squad_convert_example_to_features(     example, max_seq_length, doc_stride, max_query_length, padding_strategy, ...

[View in documentation](squad.py_docs.md)

### `model_max_length`

Occurrences: 3

Context: ...)     sequence_added_tokens = (         tokenizer.model_max_length - tokenizer.max_len_single_sentence + 1         i...

[View in documentation](squad.py_docs.md)

### `multiprocessing`

Occurrences: 2

Context: ...json import os from functools import partial from multiprocessing import Pool, cpu_count from multiprocessing.pool ...

[View in documentation](squad.py_docs.md)

### `multiprocessing.pool`

Occurrences: 1

Context: ... from multiprocessing import Pool, cpu_count from multiprocessing.pool import ThreadPool from typing import Optional  im...

[View in documentation](squad.py_docs.md)

### `new_end`

Occurrences: 3

Context: ...in range(input_start, input_end + 1):         for new_end in range(input_end, new_start - 1, -1):          ...

[View in documentation](squad.py_docs.md)

### `new_features`

Occurrences: 4

Context: ...le=not tqdm_enabled,             )         )      new_features = []     unique_id = 1000000000     example_index...

[View in documentation](squad.py_docs.md)

### `new_start`

Occurrences: 4

Context: ...in(tokenizer.tokenize(orig_answer_text))      for new_start in range(input_start, input_end + 1):         for...

[View in documentation](squad.py_docs.md)

### `non_padded_ids`

Occurrences: 4

Context: ...okenizer.padding_side == "right":                 non_padded_ids = encoded_dict["input_ids"][: encoded_dict["input...

[View in documentation](squad.py_docs.md)

### `num_left_context`

Occurrences: 4

Context: ...  if position > end:             continue         num_left_context = position - doc_span.start         num_right_con...

[View in documentation](squad.py_docs.md)

### `num_right_context`

Occurrences: 4

Context: ..._left_context = position - doc_span.start         num_right_context = end - position         score = min(num_left_con...

[View in documentation](squad.py_docs.md)

### `numpy`

Occurrences: 9

Context: ...rt ThreadPool from typing import Optional  import numpy as np from tqdm import tqdm  from ...models.bert....

[View in documentation](squad.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...en which can be in an answer)         p_mask = np.ones_like(span["token_type_ids"])         if tokenizer.padd...

[View in documentation](squad.py_docs.md)

### `orig_answer_text`

Occurrences: 2

Context: ...an(doc_tokens, input_start, input_end, tokenizer, orig_answer_text):     """Returns tokenized answer spans that bett...

[View in documentation](squad.py_docs.md)

### `orig_to_tok_index`

Occurrences: 4

Context: ...        return []      tok_to_orig_index = []     orig_to_tok_index = []     all_doc_tokens = []     for i, token in ...

[View in documentation](squad.py_docs.md)

### `out_of_span`

Occurrences: 3

Context: ... = span["start"] + span["length"] - 1             out_of_span = False              if not (tok_start_position >...

[View in documentation](squad.py_docs.md)

### `overflowing_tokens`

Occurrences: 4

Context: ...          spans.append(encoded_dict)          if "overflowing_tokens" not in encoded_dict or (             "overflowin...

[View in documentation](squad.py_docs.md)

### `p_mask`

Occurrences: 13

Context: ...ut_ids"].index(tokenizer.cls_token_id)          # p_mask: mask with 1 for token than cannot be in the answ...

[View in documentation](squad.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...air_added_tokens,         )          if tokenizer.pad_token_id in encoded_dict["input_ids"]:             if toke...

[View in documentation](squad.py_docs.md)

### `pad_token_indices`

Occurrences: 2

Context: ...ted_query) + sequence_added_tokens)] = 0          pad_token_indices = np.where(np.atleast_1d(span["input_ids"] == tok...

[View in documentation](squad.py_docs.md)

### `padding_side`

Occurrences: 6

Context: ...ad and the text/pair sorting         if tokenizer.padding_side == "right":             texts = truncated_query  ...

[View in documentation](squad.py_docs.md)

### `padding_strategy`

Occurrences: 6

Context: ...le, max_seq_length, doc_stride, max_query_length, padding_strategy, is_training ):     features = []     if is_train...

[View in documentation](squad.py_docs.md)

### `paragraph_len`

Occurrences: 12

Context: ...   return_token_type_ids=True,         )          paragraph_len = min(             len(all_doc_tokens) - len(span...

[View in documentation](squad.py_docs.md)

### `partial`

Occurrences: 2

Context: ...nse.  import json import os from functools import partial from multiprocessing import Pool, cpu_count from ...

[View in documentation](squad.py_docs.md)

### `pool_cls`

Occurrences: 2

Context: ...`"""      threads = min(threads, cpu_count())     pool_cls = ThreadPool if is_torch_hpu_available() else Poo...

[View in documentation](squad.py_docs.md)

### `prev_is_whitespace`

Occurrences: 4

Context: ...ens = []         char_to_word_offset = []         prev_is_whitespace = True          # Split on whitespace so that dif...

[View in documentation](squad.py_docs.md)

### `qas_id`

Occurrences: 13

Context: ...is_impossible=span_is_impossible,                 qas_id=example.qas_id,             )         )     retur...

[View in documentation](squad.py_docs.md)

### `question_text`

Occurrences: 9

Context: ...uncated_query = tokenizer.encode(         example.question_text, add_special_tokens=False, truncation=True, max_l...

[View in documentation](squad.py_docs.md)

### `return_dataset`

Occurrences: 3

Context: ..._training,     padding_strategy="max_length",     return_dataset=False,     threads=1,     tqdm_enabled=True, ):  ...

[View in documentation](squad.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...           max_length=max_seq_length,             return_overflowing_tokens=True,             stride=max_seq_length - doc_str...

[View in documentation](squad.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ..._query) - sequence_pair_added_tokens,             return_token_type_ids=True,         )          paragraph_len = min(    ...

[View in documentation](squad.py_docs.md)

### `sequence_added_tokens`

Occurrences: 6

Context: ...er).__name__.replace("Tokenizer", "").lower()     sequence_added_tokens = (         tokenizer.model_max_length - tokenize...

[View in documentation](squad.py_docs.md)

### `sequence_pair_added_tokens`

Occurrences: 3

Context: ...gth - tokenizer.max_len_single_sentence     )     sequence_pair_added_tokens = tokenizer.model_max_length - tokenizer.max_len_...

[View in documentation](squad.py_docs.md)

### `set_type`

Occurrences: 2

Context: ...dev")      def _create_examples(self, input_data, set_type):         is_training = set_type == "train"      ...

[View in documentation](squad.py_docs.md)

### `span_doc_tokens`

Occurrences: 4

Context: ...ax_length - tokenizer.max_len_sentences_pair      span_doc_tokens = all_doc_tokens     while len(spans) * doc_strid...

[View in documentation](squad.py_docs.md)

### `span_index`

Occurrences: 4

Context: ...t_score = None     best_span_index = None     for span_index, doc_span in enumerate(doc_spans):         end = ...

[View in documentation](squad.py_docs.md)

### `span_is_impossible`

Occurrences: 4

Context: ...le answers         p_mask[cls_index] = 0          span_is_impossible = example.is_impossible         start_position = ...

[View in documentation](squad.py_docs.md)

### `special_token_indices`

Occurrences: 2

Context: ...["input_ids"] == tokenizer.pad_token_id))         special_token_indices = np.asarray(             tokenizer.get_special_t...

[View in documentation](squad.py_docs.md)

### `squad_convert_example_to_features`

Occurrences: 2

Context: ...x202F:         return True     return False   def squad_convert_example_to_features(     example, max_seq_length, doc_stride, max_que...

[View in documentation](squad.py_docs.md)

### `squad_convert_example_to_features_init`

Occurrences: 2

Context: ...            )         )     return features   def squad_convert_example_to_features_init(tokenizer_for_convert: PreTrainedTokenizerBase): ...

[View in documentation](squad.py_docs.md)

### `squad_convert_examples_to_features`

Occurrences: 3

Context: ...nizer     tokenizer = tokenizer_for_convert   def squad_convert_examples_to_features(     examples,     tokenizer,     max_seq_length,...

[View in documentation](squad.py_docs.md)

### `start_logits`

Occurrences: 4

Context: ...identifier corresponding to that example.         start_logits: The logits corresponding to the start of the ans...

[View in documentation](squad.py_docs.md)

### `start_position`

Occurrences: 16

Context: ...ble:         # Get start and end position         start_position = example.start_position         end_position = e...

[View in documentation](squad.py_docs.md)

### `start_position_character`

Occurrences: 10

Context: ...-8"),             answer_text=answer,             start_position_character=answer_start,             title=tensor_dict["titl...

[View in documentation](squad.py_docs.md)

### `start_top_index`

Occurrences: 4

Context: ...init__(self, unique_id, start_logits, end_logits, start_top_index=None, end_top_index=None, cls_logits=None):      ...

[View in documentation](squad.py_docs.md)

### `sub_token`

Occurrences: 2

Context: ...ub_tokens = tokenizer.tokenize(token)         for sub_token in sub_tokens:             tok_to_orig_index.appe...

[View in documentation](squad.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ...      "BartTokenizerFast",         ]:             sub_tokens = tokenizer.tokenize(token, add_prefix_space=True...

[View in documentation](squad.py_docs.md)

### `tensor_dict`

Occurrences: 11

Context: ...None      def _get_example_from_tensor_dict(self, tensor_dict, evaluate=False):         if not evaluate:       ...

[View in documentation](squad.py_docs.md)

### `tensorflow_datasets`

Occurrences: 2

Context: ...           dataset: The tfds dataset loaded from *tensorflow_datasets.load("squad")*             evaluate: Boolean spec...

[View in documentation](squad.py_docs.md)

### `text_span`

Occurrences: 2

Context: ... range(input_end, new_start - 1, -1):             text_span = " ".join(doc_tokens[new_start : (new_end + 1)])...

[View in documentation](squad.py_docs.md)

### `tok_answer_text`

Occurrences: 2

Context: ...ns that better match the annotated answer."""     tok_answer_text = " ".join(tokenizer.tokenize(orig_answer_text)) ...

[View in documentation](squad.py_docs.md)

### `tok_end_position`

Occurrences: 6

Context: ...sition < len(example.doc_tokens) - 1:             tok_end_position = orig_to_tok_index[example.end_position + 1] - 1...

[View in documentation](squad.py_docs.md)

### `tok_start_position`

Occurrences: 5

Context: ...s_training and not example.is_impossible:         tok_start_position = orig_to_tok_index[example.start_position]      ...

[View in documentation](squad.py_docs.md)

### `tok_to_orig_index`

Occurrences: 3

Context: ...leaned_answer_text}'")             return []      tok_to_orig_index = []     orig_to_tok_index = []     all_doc_token...

[View in documentation](squad.py_docs.md)

### `token_is_max_context`

Occurrences: 8

Context: ...ry) + sequence_added_tokens         encoded_dict["token_is_max_context"] = {}         encoded_dict["start"] = len(spans)...

[View in documentation](squad.py_docs.md)

### `token_to_orig_map`

Occurrences: 10

Context: ...er.convert_ids_to_tokens(non_padded_ids)          token_to_orig_map = {}         for i in range(paragraph_len):      ...

[View in documentation](squad.py_docs.md)

### `token_type_ids`

Occurrences: 7

Context: ...in an answer)         p_mask = np.ones_like(span["token_type_ids"])         if tokenizer.padding_side == "right": ...

[View in documentation](squad.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ... as np from tqdm import tqdm  from ...models.bert.tokenization_bert import whitespace_tokenize from ...tokenization_u...

[View in documentation](squad.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...enization_bert import whitespace_tokenize from ...tokenization_utils_base import BatchEncoding, PreTrainedTokenizerBase, Tr...

[View in documentation](squad.py_docs.md)

### `tokenizer_for_convert`

Occurrences: 2

Context: ...ures   def squad_convert_example_to_features_init(tokenizer_for_convert: PreTrainedTokenizerBase):     global tokenizer  ...

[View in documentation](squad.py_docs.md)

### `tokenizer_type`

Occurrences: 2

Context: ...in the way they compute mask of added tokens.     tokenizer_type = type(tokenizer).__name__.replace("Tokenizer", "...

[View in documentation](squad.py_docs.md)

### `torch`

Occurrences: 21

Context: ...", "mpnet"}   if is_torch_available():     import torch     from torch.utils.data import TensorDataset   ...

[View in documentation](squad.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from torch.utils.data import TensorDataset   logger = logging.get_logge...

[View in documentation](squad.py_docs.md)

### `tqdm`

Occurrences: 6

Context: ...m typing import Optional  import numpy as np from tqdm import tqdm  from ...models.bert.tokenization_ber...

[View in documentation](squad.py_docs.md)

### `tqdm_enabled`

Occurrences: 3

Context: ...th",     return_dataset=False,     threads=1,     tqdm_enabled=True, ):     """     Converts a list of examples ...

[View in documentation](squad.py_docs.md)

### `train_file`

Occurrences: 5

Context: ... version 2.0 of SQuAD, respectively.     """      train_file = None     dev_file = None      def _get_example_...

[View in documentation](squad.py_docs.md)

### `training_examples`

Occurrences: 1

Context: ...    >>> dataset = tfds.load("squad")          >>> training_examples = get_examples_from_dataset(dataset, evaluate=Fal...

[View in documentation](squad.py_docs.md)

### `truncated_query`

Occurrences: 10

Context: ...xample.answer_text         )      spans = []      truncated_query = tokenizer.encode(         example.question_text...

[View in documentation](squad.py_docs.md)

### `truncated_query_with_special_tokens_length`

Occurrences: 2

Context: ...g_map"] = token_to_orig_map         encoded_dict["truncated_query_with_special_tokens_length"] = len(truncated_query) + sequence_added_tokens ...

[View in documentation](squad.py_docs.md)

### `typing`

Occurrences: 1

Context: ... from multiprocessing.pool import ThreadPool from typing import Optional  import numpy as np from tqdm imp...

[View in documentation](squad.py_docs.md)

### `unique_id`

Occurrences: 14

Context: ...,                 example_index=0,  # Can not set unique_id and example_index here. They will be set after mu...

[View in documentation](squad.py_docs.md)

### `whitespace_tokenize`

Occurrences: 2

Context: ...qdm  from ...models.bert.tokenization_bert import whitespace_tokenize from ...tokenization_utils_base import BatchEncod...

[View in documentation](squad.py_docs.md)

