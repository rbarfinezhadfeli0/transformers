# Keywords: retrieval_realm.py

**File**: `src/transformers/models/deprecated/realm/retrieval_realm.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import AutoTokenizer  from ....utils import logging, strtobool   _REAL...

[View in documentation](retrieval_realm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2022 The REALM authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](retrieval_realm.py_docs.md)

### `Optional`

Occurrences: 2

Context: ... implementation."""  import os from typing import Optional, Union  import numpy as np from huggingface_hub i...

[View in documentation](retrieval_realm.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...rained_model_name_or_path: Optional[Union[str, os.PathLike]], *init_inputs, **kwargs):         if os.path.is...

[View in documentation](retrieval_realm.py_docs.md)

### `RealmRetriever`

Occurrences: 2

Context: ...eturn retrieved_block_ids.astype("int64")   class RealmRetriever:     """The retriever of REALM outputting the ret...

[View in documentation](retrieval_realm.py_docs.md)

### `RealmTokenizer`

Occurrences: 1

Context: ...contains evidence texts.             tokenizer ([`RealmTokenizer`]):                 The tokenizer to encode retri...

[View in documentation](retrieval_realm.py_docs.md)

### `ScaNNSearcher`

Occurrences: 2

Context: ..."   logger = logging.get_logger(__name__)   class ScaNNSearcher:     """Note that ScaNNSearcher cannot currently ...

[View in documentation](retrieval_realm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..."TRUST_REMOTE_CODE", "False")):             raise ValueError(                 "This part uses `pickle.load` wh...

[View in documentation](retrieval_realm.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...cords         self.tokenizer = tokenizer      def __call__(self, retrieved_block_ids, question_input_ids, an...

[View in documentation](retrieval_realm.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...rsions, it might however be included."""      def __init__(         self,         db,         num_neighbors,...

[View in documentation](retrieval_realm.py_docs.md)

### `allow_pickle`

Occurrences: 1

Context: ...      block_records = np.load(block_records_path, allow_pickle=True)          tokenizer = AutoTokenizer.from_pre...

[View in documentation](retrieval_realm.py_docs.md)

### `answer_ids`

Occurrences: 5

Context: ...__(self, retrieved_block_ids, question_input_ids, answer_ids, max_length=None, return_tensors="pt"):         r...

[View in documentation](retrieval_realm.py_docs.md)

### `block_has_answer`

Occurrences: 2

Context: ...f answer_ids is not None:             return self.block_has_answer(concat_inputs, answer_ids) + (concat_inputs_tenso...

[View in documentation](retrieval_realm.py_docs.md)

### `block_records`

Occurrences: 9

Context: ...ing, strtobool   _REALM_BLOCK_RECORDS_FILENAME = "block_records.npy"   logger = logging.get_logger(__name__)   cl...

[View in documentation](retrieval_realm.py_docs.md)

### `block_records_path`

Occurrences: 3

Context: ...isdir(pretrained_model_name_or_path):             block_records_path = os.path.join(pretrained_model_name_or_path, _RE...

[View in documentation](retrieval_realm.py_docs.md)

### `builder`

Occurrences: 7

Context: ...  from scann.scann_ops.py.scann_ops_pybind import builder as Builder          builder = Builder(db=db, num_...

[View in documentation](retrieval_realm.py_docs.md)

### `concat_inputs`

Occurrences: 5

Context: ...xt_pair.append(retrieved_block.decode())          concat_inputs = self.tokenizer(             text, text_pair, pa...

[View in documentation](retrieval_realm.py_docs.md)

### `concat_inputs_tensors`

Occurrences: 3

Context: ...ask=True, max_length=max_length         )         concat_inputs_tensors = concat_inputs.convert_to_tensors(return_tensors...

[View in documentation](retrieval_realm.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...  )         concat_inputs_tensors = concat_inputs.convert_to_tensors(return_tensors)          if answer_ids is not Non...

[View in documentation](retrieval_realm.py_docs.md)

### `dimensions_per_block`

Occurrences: 3

Context: ... self,         db,         num_neighbors,         dimensions_per_block=2,         num_leaves=1000,         num_leaves_to...

[View in documentation](retrieval_realm.py_docs.md)

### `distance_measure`

Occurrences: 1

Context: ...der = Builder(db=db, num_neighbors=num_neighbors, distance_measure="dot_product")         builder = builder.tree(   ...

[View in documentation](retrieval_realm.py_docs.md)

### `dot_product`

Occurrences: 1

Context: ...b, num_neighbors=num_neighbors, distance_measure="dot_product")         builder = builder.tree(             num...

[View in documentation](retrieval_realm.py_docs.md)

### `end_pos`

Occurrences: 5

Context: ...  has_answers = []         start_pos = []         end_pos = []         max_answers = 0          for input_i...

[View in documentation](retrieval_realm.py_docs.md)

### `end_pos_`

Occurrences: 2

Context: ...  # Pad -1 to max_answers         for start_pos_, end_pos_ in zip(start_pos, end_pos):             if len(st...

[View in documentation](retrieval_realm.py_docs.md)

### `first_sep_idx`

Occurrences: 4

Context: ...heck answers between two [SEP] tokens             first_sep_idx = input_id_list.index(self.tokenizer.sep_token_id...

[View in documentation](retrieval_realm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... concat_inputs_tensors)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path: Optional[Unio...

[View in documentation](retrieval_realm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...FILENAME = "block_records.npy"   logger = logging.get_logger(__name__)   class ScaNNSearcher:     """Note that...

[View in documentation](retrieval_realm.py_docs.md)

### `has_answers`

Occurrences: 4

Context: ...check if retrieved_blocks has answers."""         has_answers = []         start_pos = []         end_pos = [] ...

[View in documentation](retrieval_realm.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...n  import numpy as np from huggingface_hub import hf_hub_download  from transformers import AutoTokenizer  from ......

[View in documentation](retrieval_realm.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...g import Optional, Union  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](retrieval_realm.py_docs.md)

### `init_inputs`

Occurrences: 2

Context: ...name_or_path: Optional[Union[str, os.PathLike]], *init_inputs, **kwargs):         if os.path.isdir(pretrained_m...

[View in documentation](retrieval_realm.py_docs.md)

### `input_id`

Occurrences: 2

Context: ...end_pos = []         max_answers = 0          for input_id in concat_inputs.input_ids:             input_id_...

[View in documentation](retrieval_realm.py_docs.md)

### `input_id_list`

Occurrences: 5

Context: ... input_id in concat_inputs.input_ids:             input_id_list = input_id.tolist()             # Check answers b...

[View in documentation](retrieval_realm.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...nswers = 0          for input_id in concat_inputs.input_ids:             input_id_list = input_id.tolist()   ...

[View in documentation](retrieval_realm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...rmers import AutoTokenizer  from ....utils import logging, strtobool   _REALM_BLOCK_RECORDS_FILENAME = "blo...

[View in documentation](retrieval_realm.py_docs.md)

### `max_answers`

Occurrences: 6

Context: ...      start_pos = []         end_pos = []         max_answers = 0          for input_id in concat_inputs.input_...

[View in documentation](retrieval_realm.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...rieved_block_ids, question_input_ids, answer_ids, max_length=None, return_tensors="pt"):         retrieved_blo...

[View in documentation](retrieval_realm.py_docs.md)

### `num_leaves`

Occurrences: 3

Context: ...eighbors,         dimensions_per_block=2,         num_leaves=1000,         num_leaves_to_search=100,         t...

[View in documentation](retrieval_realm.py_docs.md)

### `num_leaves_to_search`

Occurrences: 3

Context: ...ons_per_block=2,         num_leaves=1000,         num_leaves_to_search=100,         training_sample_size=100000,     ): ...

[View in documentation](retrieval_realm.py_docs.md)

### `num_neighbors`

Occurrences: 3

Context: ...  def __init__(         self,         db,         num_neighbors,         dimensions_per_block=2,         num_leav...

[View in documentation](retrieval_realm.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ort os from typing import Optional, Union  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](retrieval_realm.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 5

Context: ...s)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path: Optional[Union[str, os.PathLike]], *init_inputs,...

[View in documentation](retrieval_realm.py_docs.md)

### `question_input_ids`

Occurrences: 2

Context: ...izer      def __call__(self, retrieved_block_ids, question_input_ids, answer_ids, max_length=None, return_tensors="pt"...

[View in documentation](retrieval_realm.py_docs.md)

### `question_projection`

Occurrences: 2

Context: ...r = builder.build()      def search_batched(self, question_projection):         retrieved_block_ids, _ = self.searcher....

[View in documentation](retrieval_realm.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...k_records_path = hf_hub_download(                 repo_id=pretrained_model_name_or_path, filename=_REALM_BL...

[View in documentation](retrieval_realm.py_docs.md)

### `retrieved_block`

Occurrences: 2

Context: ...     text = []         text_pair = []         for retrieved_block in retrieved_blocks:             text.append(ques...

[View in documentation](retrieval_realm.py_docs.md)

### `retrieved_block_ids`

Occurrences: 4

Context: ...earch_batched(self, question_projection):         retrieved_block_ids, _ = self.searcher.search_batched(question_projec...

[View in documentation](retrieval_realm.py_docs.md)

### `retrieved_blocks`

Occurrences: 3

Context: ...s, max_length=None, return_tensors="pt"):         retrieved_blocks = np.take(self.block_records, indices=retrieved_b...

[View in documentation](retrieval_realm.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...  text, text_pair, padding=True, truncation=True, return_special_tokens_mask=True, max_length=max_length         )         con...

[View in documentation](retrieval_realm.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... question_input_ids, answer_ids, max_length=None, return_tensors="pt"):         retrieved_blocks = np.take(self.bl...

[View in documentation](retrieval_realm.py_docs.md)

### `save_directory`

Occurrences: 3

Context: ...ecords, tokenizer)      def save_pretrained(self, save_directory):         # save block records         np.save(os...

[View in documentation](retrieval_realm.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...    return cls(block_records, tokenizer)      def save_pretrained(self, save_directory):         # save block recor...

[View in documentation](retrieval_realm.py_docs.md)

### `scann.scann_ops.py.scann_ops_pybind`

Occurrences: 1

Context: ...        """Build scann searcher."""          from scann.scann_ops.py.scann_ops_pybind import builder as Builder          builder = Buil...

[View in documentation](retrieval_realm.py_docs.md)

### `scann_ops`

Occurrences: 1

Context: ...  """Build scann searcher."""          from scann.scann_ops.py.scann_ops_pybind import builder as Builder    ...

[View in documentation](retrieval_realm.py_docs.md)

### `scann_ops_pybind`

Occurrences: 1

Context: ...ann searcher."""          from scann.scann_ops.py.scann_ops_pybind import builder as Builder          builder = Buil...

[View in documentation](retrieval_realm.py_docs.md)

### `score_ah`

Occurrences: 1

Context: ...g_sample_size         )         builder = builder.score_ah(dimensions_per_block=dimensions_per_block)       ...

[View in documentation](retrieval_realm.py_docs.md)

### `search_batched`

Occurrences: 2

Context: ...         self.searcher = builder.build()      def search_batched(self, question_projection):         retrieved_blo...

[View in documentation](retrieval_realm.py_docs.md)

### `second_sep_idx`

Occurrences: 2

Context: ...st.index(self.tokenizer.sep_token_id)             second_sep_idx = first_sep_idx + 1 + input_id_list[first_sep_idx...

[View in documentation](retrieval_realm.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...irst_sep_idx = input_id_list.index(self.tokenizer.sep_token_id)             second_sep_idx = first_sep_idx + 1 +...

[View in documentation](retrieval_realm.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...on = self.tokenizer.decode(question_input_ids[0], skip_special_tokens=True)          text = []         text_pair = []  ...

[View in documentation](retrieval_realm.py_docs.md)

### `start_pos`

Occurrences: 8

Context: ... has answers."""         has_answers = []         start_pos = []         end_pos = []         max_answers = 0...

[View in documentation](retrieval_realm.py_docs.md)

### `start_pos_`

Occurrences: 4

Context: ...-1])          # Pad -1 to max_answers         for start_pos_, end_pos_ in zip(start_pos, end_pos):            ...

[View in documentation](retrieval_realm.py_docs.md)

### `text_pair`

Occurrences: 3

Context: ...p_special_tokens=True)          text = []         text_pair = []         for retrieved_block in retrieved_blo...

[View in documentation](retrieval_realm.py_docs.md)

### `training_sample_size`

Occurrences: 3

Context: ...s=1000,         num_leaves_to_search=100,         training_sample_size=100000,     ):         """Build scann searcher.""...

[View in documentation](retrieval_realm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import AutoTokenizer  from ....utils import loggi...

[View in documentation](retrieval_realm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...etriever model implementation."""  import os from typing import Optional, Union  import numpy as np from h...

[View in documentation](retrieval_realm.py_docs.md)

