# Keywords: data_collator.py

**File**: `src/transformers/data/data_collator.py`
**Keywords extracted**: 177

---

## Keyword Index

### `BatchEncoding`

Occurrences: 1

Context: ...dataset having items that are dictionaries or     BatchEncoding, with the `"special_tokens_mask"` key, as returne...

[View in documentation](data_collator.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...ole_word_mask:             masked_indices = torch.BoolTensor(self._whole_word_mask(word_ids, masked_indices)) ...

[View in documentation](data_collator.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...as mp import warnings from collections.abc import Callable, Mapping from dataclasses import dataclass from r...

[View in documentation](data_collator.py_docs.md)

### `DataCollator`

Occurrences: 2

Context: ...ort PaddingStrategy   InputDataClass = Any  """ A DataCollator is a function that takes a list of samples from a...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorForLanguageModeling`

Occurrences: 5

Context: ...nput_ids          return batch   @dataclass class DataCollatorForLanguageModeling(DataCollatorMixin):     """     Data collator use...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorForMultipleChoice`

Occurrences: 1

Context: ...:] = example     return result   @dataclass class DataCollatorForMultipleChoice(DataCollatorMixin):     """     Data collator tha...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorForPermutationLanguageModeling`

Occurrences: 1

Context: ...inputs, labels, attention_mask   @dataclass class DataCollatorForPermutationLanguageModeling(DataCollatorMixin):     """     Data collator use...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorForTokenClassification`

Occurrences: 1

Context: ...bel_ids"]         return batch   @dataclass class DataCollatorForTokenClassification(DataCollatorMixin):     """     Data collator tha...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorForWholeWordMask`

Occurrences: 2

Context: ...rd & mask[:, None, :], axis=2)   @dataclass class DataCollatorForWholeWordMask(DataCollatorForLanguageModeling):     """     Dat...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorMixin`

Occurrences: 6

Context: ...e[[list[InputDataClass]], dict[str, Any]]   class DataCollatorMixin:     def __call__(self, features, return_tensors:...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...pping, labels.astype(np.int64)   @dataclass class DataCollatorWithFlattening(DefaultDataCollator):     """     Data collator u...

[View in documentation](data_collator.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 1

Context: ...n features])      return batch   @dataclass class DataCollatorWithPadding:     """     Data collator that will dynamically ...

[View in documentation](data_collator.py_docs.md)

### `DataLoader`

Occurrences: 4

Context: ...-process-data-loading)             # Only PyTorch DataLoader allows us to access the worker ID, and so we chec...

[View in documentation](data_collator.py_docs.md)

### `DefaultDataCollator`

Occurrences: 2

Context: ...efault_data_collator(features)   @dataclass class DefaultDataCollator(DataCollatorMixin):     """     Very simple data ...

[View in documentation](data_collator.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...     - optionally returns the kwargs contained in FlashAttentionKwargs     - optionally returns seq_idx indicating which...

[View in documentation](data_collator.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ... with whole_word_mask=True instead.",             FutureWarning,         )         super().__init__(*args, **kwar...

[View in documentation](data_collator.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](data_collator.py_docs.md)

### `InputDataClass`

Occurrences: 5

Context: ...kenizerBase from ..utils import PaddingStrategy   InputDataClass = Any  """ A DataCollator is a function that take...

[View in documentation](data_collator.py_docs.md)

### `MainProcess`

Occurrences: 1

Context: ...g(self):         if mp.current_process().name == "MainProcess":             # If we are in the main process, we...

[View in documentation](data_collator.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...to a batch, as a dictionary of PyTorch tensors or NumPy arrays. """ DataCollator = Callable[[list[InputDa...

[View in documentation](data_collator.py_docs.md)

### `PaddingStrategy`

Occurrences: 11

Context: ...mport PreTrainedTokenizerBase from ..utils import PaddingStrategy   InputDataClass = Any  """ A DataCollator is a f...

[View in documentation](data_collator.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ...izer used for encoding the data.         model ([`PreTrainedModel`], *optional*):             The model that is bei...

[View in documentation](data_collator.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ... inputs received.      Args:         tokenizer ([`PreTrainedTokenizer`] or [`PreTrainedTokenizerFast`]):             Th...

[View in documentation](data_collator.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 7

Context: ...umpy as np  from ..tokenization_utils_base import PreTrainedTokenizerBase from ..utils import PaddingStrategy   InputDataCl...

[View in documentation](data_collator.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 6

Context: ...:         tokenizer ([`PreTrainedTokenizer`] or [`PreTrainedTokenizerFast`]):             The tokenizer used for encoding t...

[View in documentation](data_collator.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...and collate them into a batch, as a dictionary of PyTorch tensors or NumPy arrays. """ DataCollator = Calla...

[View in documentation](data_collator.py_docs.md)

### `Step`

Occurrences: 2

Context: ...           sequence to be processed), repeat from Step 1.         """         import torch          if s...

[View in documentation](data_collator.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...lable with fast tokenizers.",                     UserWarning,                 )              if self.mask_repl...

[View in documentation](data_collator.py_docs.md)

### `ValueError`

Occurrences: 16

Context: ...py_call(features)         else:             raise ValueError(f"Framework '{return_tensors}' not recognized!") ...

[View in documentation](data_collator.py_docs.md)

### `__call__`

Occurrences: 6

Context: ...ict[str, Any]]   class DataCollatorMixin:     def __call__(self, features, return_tensors: Optional[str] = N...

[View in documentation](data_collator.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...hes for masked language modeling     """      def __init__(self, *args, **kwargs):         warnings.warn(   ...

[View in documentation](data_collator.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...tr = "pt"     seed: Optional[int] = None      def __post_init__(self):         if self.mlm:             if self.t...

[View in documentation](data_collator.py_docs.md)

### `_calc_word_ids_and_prob_mask`

Occurrences: 3

Context: ...d_mask:             word_ids, no_mask_mask = self._calc_word_ids_and_prob_mask(                 to_numpy(offset_mapping), to_num...

[View in documentation](data_collator.py_docs.md)

### `_numpy_collate_batch`

Occurrences: 3

Context: ...ple.shape[0] :] = example     return result   def _numpy_collate_batch(examples, tokenizer, pad_to_multiple_of: Optional...

[View in documentation](data_collator.py_docs.md)

### `_torch_collate_batch`

Occurrences: 4

Context: ...k, v in batch.items()}         return batch   def _torch_collate_batch(examples, tokenizer, pad_to_multiple_of: Optional...

[View in documentation](data_collator.py_docs.md)

### `_whole_word_mask`

Occurrences: 3

Context: ...           masked_indices = torch.BoolTensor(self._whole_word_mask(word_ids, masked_indices))          labels[~maske...

[View in documentation](data_collator.py_docs.md)

### `already_has_special_tokens`

Occurrences: 5

Context: ...      self.tokenizer.get_special_tokens_mask(val, already_has_special_tokens=True) for val in labels.tolist()             ]   ...

[View in documentation](data_collator.py_docs.md)

### `are_tensors_same_length`

Occurrences: 4

Context: ...ize(0)      # Check if padding is necessary.      are_tensors_same_length = all(x.size(0) == length_of_first for x in examp...

[View in documentation](data_collator.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...t_ids, self.tokenizer)         input_ids, labels, attention_mask = self.mask_tokens(input_ids)          token_type...

[View in documentation](data_collator.py_docs.md)

### `attention_padding_mask`

Occurrences: 2

Context: ...self.tokenizer.pad_token is not None:             attention_padding_mask = labels.eq(self.tokenizer.pad_token_id)         ...

[View in documentation](data_collator.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...    token_type_ids = pad_sequence(token_type_ids, batch_first=True, padding_value=self.tokenizer.pad_token_id) ...

[View in documentation](data_collator.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...pop(label_name) for example in examples]          batch_size = len(examples)         num_choices = len(example...

[View in documentation](data_collator.py_docs.md)

### `class`

Occurrences: 11

Context: ...allable[[list[InputDataClass]], dict[str, Any]]   class DataCollatorMixin:     def __call__(self, feature...

[View in documentation](data_collator.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...import multiprocessing as mp import warnings from collections.abc import Callable, Mapping from dataclasses import ...

[View in documentation](data_collator.py_docs.md)

### `context_length`

Occurrences: 18

Context: ...sked)             2. Reserve a context of length `context_length = span_length / plm_probability` to surround span...

[View in documentation](data_collator.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...        inputs[indices_replaced] = self.tokenizer.convert_tokens_to_ids(self.tokenizer.mask_token)          if self.mask_...

[View in documentation](data_collator.py_docs.md)

### `count_nonzero`

Occurrences: 2

Context: ...         low=0, high=len(self.tokenizer), size=np.count_nonzero(indices_random), dtype=np.int64             )    ...

[View in documentation](data_collator.py_docs.md)

### `create_rng`

Occurrences: 3

Context: ...      return np.random.default_rng(seed)      def create_rng(self):         if mp.current_process().name == "M...

[View in documentation](data_collator.py_docs.md)

### `cu_seq_lens`

Occurrences: 4

Context: ...    if self.return_flash_attn_kwargs:             cu_seq_lens = [0]             max_length = 0         for seq_...

[View in documentation](data_collator.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...args:             batch["cu_seq_lens_q"] = batch["cu_seq_lens_k"] = cu_seq_lens             batch["max_length_q"]...

[View in documentation](data_collator.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...self.return_flash_attn_kwargs:             batch["cu_seq_lens_q"] = batch["cu_seq_lens_k"] = cu_seq_lens         ...

[View in documentation](data_collator.py_docs.md)

### `cur_len`

Occurrences: 30

Context: ...rt from the beginning of the sequence by setting `cur_len = 0` (number of tokens processed so far).        ...

[View in documentation](data_collator.py_docs.md)

### `current_process`

Occurrences: 1

Context: ...ng(seed)      def create_rng(self):         if mp.current_process().name == "MainProcess":             # If we are ...

[View in documentation](data_collator.py_docs.md)

### `data_cls`

Occurrences: 3

Context: ...rs == "pt":             import torch              data_cls = torch.tensor             dtype_64 = torch.int64...

[View in documentation](data_collator.py_docs.md)

### `dataclass`

Occurrences: 11

Context: ... import Callable, Mapping from dataclasses import dataclass from random import randint from typing import Any...

[View in documentation](data_collator.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rom collections.abc import Callable, Mapping from dataclasses import dataclass from random import randint from ...

[View in documentation](data_collator.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ..._from_labels*, use it to             prepare the *decoder_input_ids*              This is useful when using *label_sm...

[View in documentation](data_collator.py_docs.md)

### `default_data_collator`

Occurrences: 3

Context: ...enizer"] = warning_state      return padded   def default_data_collator(features: list[InputDataClass], return_tensors="p...

[View in documentation](data_collator.py_docs.md)

### `default_rng`

Occurrences: 1

Context: ...(seed)         else:             return np.random.default_rng(seed)      def create_rng(self):         if mp.cu...

[View in documentation](data_collator.py_docs.md)

### `deprecation_warnings`

Occurrences: 4

Context: ...Feature extractors     if not hasattr(tokenizer, "deprecation_warnings"):         return tokenizer.pad(*pad_args, **pad_...

[View in documentation](data_collator.py_docs.md)

### `do_not_pad`

Occurrences: 4

Context: ...ument is not provided.             - `False` or `'do_not_pad'`: No padding (i.e., can output a batch with sequ...

[View in documentation](data_collator.py_docs.md)

### `error_string`

Occurrences: 2

Context: ...          if worker_info is None:                 error_string = (                     "Worker process informati...

[View in documentation](data_collator.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...sult = np.full(shape=(len(examples), max_length), fill_value=tokenizer.pad_token_id, dtype=examples[0].dtype) ...

[View in documentation](data_collator.py_docs.md)

### `flat_examples`

Occurrences: 2

Context: ...}] + [{input_ids: [3]}, {input_ids: [4]}]         flat_examples = sum(             ([{k: v[i] for k, v in example...

[View in documentation](data_collator.py_docs.md)

### `from`

Occurrences: 29

Context: ...se.  import multiprocessing as mp import warnings from collections.abc import Callable, Mapping from dat...

[View in documentation](data_collator.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...(v, np.ndarray):                 batch[k] = torch.from_numpy(np.stack([f[k] for f in features]))             e...

[View in documentation](data_collator.py_docs.md)

### `get_generator`

Occurrences: 3

Context: ..._prob = 0          self.generator = None      def get_generator(self, seed):         if self.return_tensors == "p...

[View in documentation](data_collator.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 5

Context: ...al_tokens_mask = [                 self.tokenizer.get_special_tokens_mask(val, already_has_special_tokens=True) for val in ...

[View in documentation](data_collator.py_docs.md)

### `get_worker_info`

Occurrences: 1

Context: ...torch              worker_info = torch.utils.data.get_worker_info()             if worker_info is None:            ...

[View in documentation](data_collator.py_docs.md)

### `indices_random`

Occurrences: 11

Context: ...lace masked input tokens with random word         indices_random = (             torch.bernoulli(torch.full(labels...

[View in documentation](data_collator.py_docs.md)

### `indices_replaced`

Occurrences: 11

Context: ...tokens with tokenizer.mask_token ([MASK])         indices_replaced = (             torch.bernoulli(torch.full(labels...

[View in documentation](data_collator.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...   return batch          sequence_length = batch["input_ids"].shape[1]         padding_side = self.tokenizer....

[View in documentation](data_collator.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...hole_word_mask:             if not self.tokenizer.is_fast:                 warnings.warn(                  ...

[View in documentation](data_collator.py_docs.md)

### `is_labels_provided`

Occurrences: 2

Context: ...         separator_id = self.separator_id         is_labels_provided = "labels" in features[0]         batch = {"input...

[View in documentation](data_collator.py_docs.md)

### `is_new_word`

Occurrences: 3

Context: ...s_mask = special_tokens_mask.astype(bool)         is_new_word = (~special_tokens_mask) & ((token_starts != prev...

[View in documentation](data_collator.py_docs.md)

### `label_ids`

Occurrences: 19

Context: ...single value (int or float) per object         - `label_ids`: handles a list of values per object      Does n...

[View in documentation](data_collator.py_docs.md)

### `label_name`

Occurrences: 19

Context: ...ll(self, features):         import torch          label_name = "label" if "label" in features[0] else "labels"...

[View in documentation](data_collator.py_docs.md)

### `label_pad_token_id`

Occurrences: 12

Context: ...te capability >=             7.0 (Volta).         label_pad_token_id (`int`, *optional*, defaults to -100):           ...

[View in documentation](data_collator.py_docs.md)

### `label_smoothing`

Occurrences: 1

Context: ...nput_ids*              This is useful when using *label_smoothing* to avoid calculating loss twice.         padding...

[View in documentation](data_collator.py_docs.md)

### `length_of_first`

Occurrences: 6

Context: ...nsor(e, dtype=torch.long) for e in examples]      length_of_first = examples[0].size(0)      # Check if padding is ...

[View in documentation](data_collator.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...mport torch              return torch.Generator().manual_seed(seed)         else:             return np.random....

[View in documentation](data_collator.py_docs.md)

### `mask_replace_prob`

Occurrences: 30

Context: ...n the input, when `mlm` is set to `True`.         mask_replace_prob (`float`, *optional*, defaults to 0.8):          ...

[View in documentation](data_collator.py_docs.md)

### `mask_token`

Occurrences: 9

Context: ...       if self.mlm:             if self.tokenizer.mask_token is None:                 raise ValueError(       ...

[View in documentation](data_collator.py_docs.md)

### `mask_token_id`

Occurrences: 3

Context: ...        inputs[indices_replaced] = self.tokenizer.mask_token_id          if self.mask_replace_prob == 1 or self.r...

[View in documentation](data_collator.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ...         input_ids, labels, attention_mask = self.mask_tokens(input_ids)          token_type_ids = [example["to...

[View in documentation](data_collator.py_docs.md)

### `masked_fill_`

Occurrences: 7

Context: ...h.bool)             )          probability_matrix.masked_fill_(no_mask_mask, value=0.0)         masked_indices =...

[View in documentation](data_collator.py_docs.md)

### `masked_indices`

Occurrences: 36

Context: ...rix.masked_fill_(no_mask_mask, value=0.0)         masked_indices = torch.bernoulli(probability_matrix, generator=s...

[View in documentation](data_collator.py_docs.md)

### `max_label_length`

Occurrences: 7

Context: ...H and self.max_length is not None                 max_label_length = max(len(l) for l in labels) if not max_padding ...

[View in documentation](data_collator.py_docs.md)

### `max_len`

Occurrences: 6

Context: ...ur_len = cur_len + context_length`. If `cur_len < max_len` (i.e. there are tokens remaining in the         ...

[View in documentation](data_collator.py_docs.md)

### `max_len_`

Occurrences: 1

Context: ...            v = [v]             # Flash attention max_len_{q,k} are python ints             if k not in self...

[View in documentation](data_collator.py_docs.md)

### `max_length`

Occurrences: 42

Context: ...           sequence is provided).             - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](data_collator.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ...x"}         self._py_int_keys = {"max_length_q", "max_length_k"}      def __call__(self, features, return_tensor...

[View in documentation](data_collator.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...ut_ids", "seq_idx"}         self._py_int_keys = {"max_length_q", "max_length_k"}      def __call__(self, feature...

[View in documentation](data_collator.py_docs.md)

### `max_padding`

Occurrences: 2

Context: ...abel in labels]             else:                 max_padding = self.padding == PaddingStrategy.MAX_LENGTH and ...

[View in documentation](data_collator.py_docs.md)

### `max_span_length`

Occurrences: 7

Context: ...enizerBase     plm_probability: float = 1 / 6     max_span_length: int = 5  # maximum length of a span of masked to...

[View in documentation](data_collator.py_docs.md)

### `mlm_probability`

Occurrences: 14

Context: ...whole words instead of individual tokens.         mlm_probability (`float`, *optional*, defaults to 0.15):         ...

[View in documentation](data_collator.py_docs.md)

### `multiprocessing`

Occurrences: 4

Context: ...ions and # limitations under the License.  import multiprocessing as mp import warnings from collections.abc import...

[View in documentation](data_collator.py_docs.md)

### `new_full`

Occurrences: 1

Context: ... 1) * pad_to_multiple_of     result = examples[0].new_full([len(examples), max_length], tokenizer.pad_token_...

[View in documentation](data_collator.py_docs.md)

### `no_labels_features`

Occurrences: 2

Context: ...] if label_name in features[0] else None          no_labels_features = [{k: v for k, v in feature.items() if k != labe...

[View in documentation](data_collator.py_docs.md)

### `no_mask_mask`

Occurrences: 8

Context: ...   if self.whole_word_mask:             word_ids, no_mask_mask = self._calc_word_ids_and_prob_mask(             ...

[View in documentation](data_collator.py_docs.md)

### `no_padding`

Occurrences: 2

Context: ...o be of the same length to return tensors         no_padding = self.padding is False or self.padding == Paddin...

[View in documentation](data_collator.py_docs.md)

### `non_func_mask`

Occurrences: 4

Context: ...al tokens are [SEP], [CLS], padding, etc.         non_func_mask = ~(padding_mask | special_tokens_mask)          ...

[View in documentation](data_collator.py_docs.md)

### `non_labels_features`

Occurrences: 2

Context: ...bel in labels):             labels = None         non_labels_features = [{k: v for k, v in feature.items() if k != labe...

[View in documentation](data_collator.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ples]          batch_size = len(examples)         num_choices = len(examples[0]["input_ids"])          # Go fro...

[View in documentation](data_collator.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...t from typing import Any, Optional, Union  import numpy as np  from ..tokenization_utils_base import PreT...

[View in documentation](data_collator.py_docs.md)

### `numpy_call`

Occurrences: 4

Context: ...f return_tensors == "np":             return self.numpy_call(features)         else:             raise ValueEr...

[View in documentation](data_collator.py_docs.md)

### `numpy_default_data_collator`

Occurrences: 2

Context: ...)     elif return_tensors == "np":         return numpy_default_data_collator(features)   @dataclass class DefaultDataCollator(...

[View in documentation](data_collator.py_docs.md)

### `numpy_mask_tokens`

Occurrences: 4

Context: ...       batch["input_ids"], batch["labels"] = self.numpy_mask_tokens(                 batch["input_ids"], special_toke...

[View in documentation](data_collator.py_docs.md)

### `offset_mapping`

Occurrences: 12

Context: ... = batch.pop("special_tokens_mask", None)         offset_mapping = batch.pop("offset_mapping", None)         if se...

[View in documentation](data_collator.py_docs.md)

### `pad_args`

Occurrences: 3

Context: ...ef pad_without_fast_tokenizer_warning(tokenizer, *pad_args, **pad_kwargs):     """     Pads without triggeri...

[View in documentation](data_collator.py_docs.md)

### `pad_kwargs`

Occurrences: 3

Context: ...ut_fast_tokenizer_warning(tokenizer, *pad_args, **pad_kwargs):     """     Pads without triggering the warning...

[View in documentation](data_collator.py_docs.md)

### `pad_sequence`

Occurrences: 2

Context: ...port torch         from torch.nn.utils.rnn import pad_sequence          input_ids = [example["input_ids"] for ex...

[View in documentation](data_collator.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 46

Context: ...nd optionally padding length (see above).         pad_to_multiple_of (`int`, *optional*):             If set will pad ...

[View in documentation](data_collator.py_docs.md)

### `pad_token`

Occurrences: 11

Context: ...amples, dim=0)      # If yes, check if we have a `pad_token`.     if tokenizer.pad_token is None:         rai...

[View in documentation](data_collator.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...].new_full([len(examples), max_length], tokenizer.pad_token_id)     for i, example in enumerate(examples):      ...

[View in documentation](data_collator.py_docs.md)

### `pad_without_fast_tokenizer_warning`

Occurrences: 7

Context: ...mework '{return_tensors}' not recognized!")   def pad_without_fast_tokenizer_warning(tokenizer, *pad_args, **pad_kwargs):     """     ...

[View in documentation](data_collator.py_docs.md)

### `padding_mask`

Occurrences: 8

Context: ...self.tokenizer.pad_token is not None:             padding_mask = labels.eq(self.tokenizer.pad_token_id)         ...

[View in documentation](data_collator.py_docs.md)

### `padding_side`

Occurrences: 12

Context: ...ence_length = batch["input_ids"].shape[1]         padding_side = self.tokenizer.padding_side          def to_lis...

[View in documentation](data_collator.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ... = pad_sequence(token_type_ids, batch_first=True, padding_value=self.tokenizer.pad_token_id)          sop_label_l...

[View in documentation](data_collator.py_docs.md)

### `perm_index`

Occurrences: 27

Context: ...# Create a linear factorisation order             perm_index = torch.arange(labels.size(1))             # Spli...

[View in documentation](data_collator.py_docs.md)

### `perm_mask`

Occurrences: 16

Context: ...e_batch(examples, self.tokenizer)         inputs, perm_mask, target_mapping, labels = self.torch_mask_tokens(...

[View in documentation](data_collator.py_docs.md)

### `plm_probability`

Occurrences: 7

Context: ...  """      tokenizer: PreTrainedTokenizerBase     plm_probability: float = 1 / 6     max_span_length: int = 5  # ma...

[View in documentation](data_collator.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...will be added, returns `input_ids`, `labels` and `position_ids` by default     - optionally returns the kwargs c...

[View in documentation](data_collator.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 3

Context: ... model that is being trained. If set and has the *prepare_decoder_input_ids_from_labels*, use it to             prepare the *decoder_inpu...

[View in documentation](data_collator.py_docs.md)

### `prev_token_ends`

Occurrences: 3

Context: ...0]         token_ends = offsets[:, :, 1]          prev_token_ends = np.roll(token_ends, 1, axis=1)         prev_tok...

[View in documentation](data_collator.py_docs.md)

### `prev_token_special`

Occurrences: 3

Context: ... -1  # First token has no previous token          prev_token_special = np.roll(special_tokens_mask, 1, axis=1)        ...

[View in documentation](data_collator.py_docs.md)

### `previous`

Occurrences: 3

Context: ... prev_token_ends[:, 0] = -1  # First token has no previous token          prev_token_special = np.roll(speci...

[View in documentation](data_collator.py_docs.md)

### `prob_mask`

Occurrences: 2

Context: ...      word_ids[special_tokens_mask] = -1          prob_mask = ~is_new_word          return word_ids, prob_mas...

[View in documentation](data_collator.py_docs.md)

### `probability_matrix`

Occurrences: 13

Context: ...(with probability `self.mlm_probability`)         probability_matrix = torch.full(labels.shape, self.mlm_probability) ...

[View in documentation](data_collator.py_docs.md)

### `randint`

Occurrences: 8

Context: ...m dataclasses import dataclass from random import randint from typing import Any, Optional, Union  import n...

[View in documentation](data_collator.py_docs.md)

### `random`

Occurrences: 20

Context: ...e, Mapping from dataclasses import dataclass from random import randint from typing import Any, Optional, ...

[View in documentation](data_collator.py_docs.md)

### `random_replace_prob`

Occurrences: 26

Context: ...  Only works when `mlm` is set to `True`.         random_replace_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](data_collator.py_docs.md)

### `random_replace_prob_scaled`

Occurrences: 7

Context: ...0.8 and random_replace_prob = 0.1,         # then random_replace_prob_scaled = 0.1 / 0.2 = 0.5         random_replace_prob_sca...

[View in documentation](data_collator.py_docs.md)

### `random_words`

Occurrences: 7

Context: ...            & ~indices_replaced         )         random_words = torch.randint(len(self.tokenizer), labels.shape...

[View in documentation](data_collator.py_docs.md)

### `remaining_prob`

Occurrences: 4

Context: ... == 0:             return inputs, labels          remaining_prob = 1 - self.mask_replace_prob         # scaling th...

[View in documentation](data_collator.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 6

Context: ...tion_ids=True,         separator_id=-100,         return_flash_attn_kwargs=False,         return_seq_idx=False,         **kw...

[View in documentation](data_collator.py_docs.md)

### `return_position_ids`

Occurrences: 5

Context: ...ef __init__(         self,         *args,         return_position_ids=True,         separator_id=-100,         return_f...

[View in documentation](data_collator.py_docs.md)

### `return_seq_idx`

Occurrences: 5

Context: ...,         return_flash_attn_kwargs=False,         return_seq_idx=False,         **kwargs,     ):         super()._...

[View in documentation](data_collator.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...   [`PreTrainedTokenizerFast`] with the argument `return_special_tokens_mask=True`.      <Example Options and Expectations>   ...

[View in documentation](data_collator.py_docs.md)

### `return_tensors`

Occurrences: 53

Context: ...taCollatorMixin:     def __call__(self, features, return_tensors: Optional[str] = None):         if return_tensors...

[View in documentation](data_collator.py_docs.md)

### `same_word`

Occurrences: 2

Context: ... if token_i and token_j are the same word         same_word = (word_ids[:, :, None] == word_ids[:, None, :]) ...

[View in documentation](data_collator.py_docs.md)

### `segment_ids`

Occurrences: 1

Context: ..._ids"] for example in examples]         # size of segment_ids varied because randomness, padding zero to the en...

[View in documentation](data_collator.py_docs.md)

### `sentence_order_label`

Occurrences: 4

Context: ...pad_token_id)          sop_label_list = [example["sentence_order_label"] for example in examples]         sentence_order...

[View in documentation](data_collator.py_docs.md)

### `separator_id`

Occurrences: 10

Context: ...g sequence of shape [1, total_tokens]     - uses `separator_id` to separate sequences within the concatenated `l...

[View in documentation](data_collator.py_docs.md)

### `seq_idx`

Occurrences: 7

Context: ... in FlashAttentionKwargs     - optionally returns seq_idx indicating which sequence each token belongs to  ...

[View in documentation](data_collator.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...labels is None:             return batch          sequence_length = batch["input_ids"].shape[1]         padding_sid...

[View in documentation](data_collator.py_docs.md)

### `sop_label_list`

Occurrences: 2

Context: ...dding_value=self.tokenizer.pad_token_id)          sop_label_list = [example["sentence_order_label"] for example in...

[View in documentation](data_collator.py_docs.md)

### `span_length`

Occurrences: 24

Context: ...okens processed so far).             1. Sample a `span_length` from the interval `[1, max_span_length]` (length...

[View in documentation](data_collator.py_docs.md)

### `special_tokens_mask`

Occurrences: 37

Context: ...are dictionaries or     BatchEncoding, with the `"special_tokens_mask"` key, as returned by a [`PreTrainedTokenizer`] o...

[View in documentation](data_collator.py_docs.md)

### `start_index`

Occurrences: 18

Context: ...   masked             3. Sample a starting point `start_index` from the interval `[cur_len, cur_len + context_l...

[View in documentation](data_collator.py_docs.md)

### `target_mapping`

Occurrences: 14

Context: ...mples, self.tokenizer)         inputs, perm_mask, target_mapping, labels = self.torch_mask_tokens(batch)         r...

[View in documentation](data_collator.py_docs.md)

### `tensor_or_iterable`

Occurrences: 4

Context: ... self.tokenizer.padding_side          def to_list(tensor_or_iterable):             if isinstance(tensor_or_iterable, t...

[View in documentation](data_collator.py_docs.md)

### `to_list`

Occurrences: 3

Context: ...g_side = self.tokenizer.padding_side          def to_list(tensor_or_iterable):             if isinstance(te...

[View in documentation](data_collator.py_docs.md)

### `to_numpy`

Occurrences: 6

Context: ...elf._calc_word_ids_and_prob_mask(                 to_numpy(offset_mapping), to_numpy(special_tokens_mask)   ...

[View in documentation](data_collator.py_docs.md)

### `token_ends`

Occurrences: 2

Context: ...          token_starts = offsets[:, :, 0]         token_ends = offsets[:, :, 1]          prev_token_ends = np....

[View in documentation](data_collator.py_docs.md)

### `token_i`

Occurrences: 2

Context: ...ids != -1          # Create 3D mask where [batch, token_i, token_j] is True if token_i and token_j are the ...

[View in documentation](data_collator.py_docs.md)

### `token_j`

Occurrences: 2

Context: ...          # Create 3D mask where [batch, token_i, token_j] is True if token_i and token_j are the same word...

[View in documentation](data_collator.py_docs.md)

### `token_starts`

Occurrences: 2

Context: ...he first token of each word.         """          token_starts = offsets[:, :, 0]         token_ends = offsets[:...

[View in documentation](data_collator.py_docs.md)

### `token_type_ids`

Occurrences: 6

Context: ...ntion_mask = self.mask_tokens(input_ids)          token_type_ids = [example["token_type_ids"] for example in examp...

[View in documentation](data_collator.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... Any, Optional, Union  import numpy as np  from ..tokenization_utils_base import PreTrainedTokenizerBase from ..utils impor...

[View in documentation](data_collator.py_docs.md)

### `tolist`

Occurrences: 8

Context: ...ensor):                 return tensor_or_iterable.tolist()             return list(tensor_or_iterable)    ...

[View in documentation](data_collator.py_docs.md)

### `torch`

Occurrences: 81

Context: ...st[InputDataClass]) -> dict[str, Any]:     import torch      if not isinstance(features[0], Mapping):    ...

[View in documentation](data_collator.py_docs.md)

### `torch.nn.utils.rnn`

Occurrences: 1

Context: ...dict[str, Any]:         import torch         from torch.nn.utils.rnn import pad_sequence          input_ids = [example...

[View in documentation](data_collator.py_docs.md)

### `torch_call`

Occurrences: 5

Context: ...f return_tensors == "pt":             return self.torch_call(features)         elif return_tensors == "np":   ...

[View in documentation](data_collator.py_docs.md)

### `torch_default_data_collator`

Occurrences: 2

Context: ...h.      if return_tensors == "pt":         return torch_default_data_collator(features)     elif return_tensors == "np":       ...

[View in documentation](data_collator.py_docs.md)

### `torch_mask_tokens`

Occurrences: 4

Context: ...       batch["input_ids"], batch["labels"] = self.torch_mask_tokens(                 batch["input_ids"], special_toke...

[View in documentation](data_collator.py_docs.md)

### `total_tokens`

Occurrences: 1

Context: ...mini batch into single long sequence of shape [1, total_tokens]     - uses `separator_id` to separate sequences ...

[View in documentation](data_collator.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import dataclass from random import randint from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](data_collator.py_docs.md)

### `valid_ids`

Occurrences: 3

Context: ...       """         mask = to_numpy(mask)          valid_ids = word_ids != -1          # Create 3D mask where ...

[View in documentation](data_collator.py_docs.md)

### `warning_state`

Occurrences: 2

Context: ...ave the state of the warning, then disable it     warning_state = tokenizer.deprecation_warnings.get("Asking-to-p...

[View in documentation](data_collator.py_docs.md)

### `warnings`

Occurrences: 5

Context: ...the License.  import multiprocessing as mp import warnings from collections.abc import Callable, Mapping fro...

[View in documentation](data_collator.py_docs.md)

### `whole_word_mask`

Occurrences: 10

Context: ...he value to predict for the masked token.         whole_word_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](data_collator.py_docs.md)

### `word_ids`

Occurrences: 11

Context: ...  ]          if self.whole_word_mask:             word_ids, no_mask_mask = self._calc_word_ids_and_prob_mask...

[View in documentation](data_collator.py_docs.md)

### `worker_info`

Occurrences: 3

Context: ...k for this.             import torch              worker_info = torch.utils.data.get_worker_info()             ...

[View in documentation](data_collator.py_docs.md)

