# Keywords: tokenization_transfo_xl.py

**File**: `src/transformers/models/deprecated/transfo_xl/tokenization_transfo_xl.py`
**Keywords extracted**: 147

---

## Keyword Index

### `AdaptiveEmbedding`

Occurrences: 1

Context: ...ing         layer other than the last one in the `AdaptiveEmbedding` in order to move the token in the tokenizer from...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `Counter`

Occurrences: 2

Context: ...s import pickle import re from collections import Counter, OrderedDict from typing import Optional  import ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ..._torch_available():                         raise ImportError(                             "Not trying to load ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `LMMultiFileIterator`

Occurrences: 2

Context: ...tor(sent_stream):             yield batch   class LMMultiFileIterator(LMShuffledIterator):     def __init__(self, paths...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `LMOrderedIterator`

Occurrences: 3

Context: ...         else:             return symbols   class LMOrderedIterator:     def __init__(self, data, bsz, bptt, device="...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `LMShuffledIterator`

Occurrences: 3

Context: ...f):         return self.get_fixlen_iter()   class LMShuffledIterator:     def __init__(self, data, bsz, bptt, device="...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...rt_to_tensor(self, symbols):         return torch.LongTensor(self.convert_tokens_to_ids(symbols))      @proper...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `LongTensors`

Occurrences: 1

Context: ...- list[LongTensor] -- there is no order among the LongTensors         """         self.data = data          sel...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `MosesDetokenizer`

Occurrences: 1

Context: ...zer(language)         self.moses_detokenizer = sm.MosesDetokenizer(language)         self.idx2sym = []         self....

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `MosesPunctNormalizer`

Occurrences: 2

Context: ...language         self.moses_punct_normalizer = sm.MosesPunctNormalizer(language)         self.moses_tokenizer = sm.Moses...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `MosesTokenizer`

Occurrences: 3

Context: ...lizer(language)         self.moses_tokenizer = sm.MosesTokenizer(language)         self.moses_detokenizer = sm.Mos...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ns import Counter, OrderedDict from typing import Optional  import numpy as np  from ....tokenization_utils ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `OrderedDict`

Occurrences: 4

Context: ...pickle import re from collections import Counter, OrderedDict from typing import Optional  import numpy as np  ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...t numpy as np  from ....tokenization_utils import PreTrainedTokenizer from ....utils import (     cached_file,     chec...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...                    "Not trying to load dict with PyTorch as you need to install pytorch to load "         ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...         n_filled += n_new                 except StopIteration:                     valid_batch = False         ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `TransfoXLCorpus`

Occurrences: 3

Context: ...sent_stream):                 yield batch   class TransfoXLCorpus:     @classmethod     @torch_only_method     def ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `TransfoXLTokenizer`

Occurrences: 6

Context: ... = re.sub(reg, sub, text)     return text   class TransfoXLTokenizer(PreTrainedTokenizer):     """     Construct a Tra...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...EMOTE_CODE", "False")):                     raise ValueError(                         "This part uses `pickle....

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `Vocab`

Occurrences: 1

Context: ...Construct a Transformer-XL tokenizer adapted from Vocab class in [the original     code](https://github.c...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ES     model_input_names = ["input_ids"]      def __init__(         self,         special=None,         min_...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `__iter__`

Occurrences: 3

Context: ....data.size(0) - 2:                 break      def __iter__(self):         return self.get_fixlen_iter()   cl...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `_build_from_file`

Occurrences: 2

Context: ...            self.counter.update(symbols)      def _build_from_file(self, vocab_file):         self.idx2sym = []     ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `_compile_space_around_punctuation_pattern`

Occurrences: 2

Context: ...self.punctuation_with_space_around_pattern = self._compile_space_around_punctuation_pattern()         self.language = language         self.m...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...kenize_numbers(text)         return text      def _convert_id_to_token(self, idx):         """Converts an id in a token ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ... range"         return self.idx2sym[idx]      def _convert_token_to_id(self, sym):         """Converts a token (str) in ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, line, add_eos=False, add_double_eos=False):...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `add_double_eos`

Occurrences: 8

Context: ...path, ordered=False, verbose=False, add_eos=True, add_double_eos=False):         if verbose:             logger.in...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `add_eos`

Occurrences: 11

Context: ...e)      def count_file(self, path, verbose=False, add_eos=False):         if verbose:             logger.in...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `add_special`

Occurrences: 2

Context: ...    for sym in self.special:                 self.add_special(sym)              for sym, cnt in self.counter.mo...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `add_symbol`

Occurrences: 3

Context: ...mb = line.strip().split()[0]                 self.add_symbol(symb)         if "<UNK>" in self.sym2idx:        ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `added_tokens`

Occurrences: 1

Context: ...x[current_sym] = idx          # Delete token from added_tokens         old_index = self._added_tokens_encoder.po...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...oved to.         """         assert token in self.added_tokens_encoder, "Token which should be moved has to be an added ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...):             The end of sequence token.         additional_special_tokens (`list[str]`, *optional*, defaults to `['<formula...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `aggressive_dash_splits`

Occurrences: 2

Context: ... self.moses_tokenizer.tokenize(             text, aggressive_dash_splits=True, return_str=False, escape=False, protected_p...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...ver_split is None:             never_split = self.all_special_tokens         self.never_split = never_split      @prop...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `beg_idx`

Occurrences: 2

Context: ...) - 1 - i)          end_idx = i + seq_len         beg_idx = max(0, i - self.ext_len)          data = self.d...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `build_corpus`

Occurrences: 1

Context: ...lf.valid = None         self.test = None      def build_corpus(self, path, dataset):         self.dataset = data...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `build_vocab`

Occurrences: 5

Context: ...elif vocab_file is not None:                 self.build_vocab()          except Exception as e:             rai...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `cache`

Occurrences: 4

Context: ...ned_model_name_or_path)         # redirect to the cache, if necessary         try:             resolved_c...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...om_pretrained(cls, pretrained_model_name_or_path, cache_dir=None, *inputs, **kwargs):         """         Ins...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...t PreTrainedTokenizer from ....utils import (     cached_file,     check_torch_load_is_safe,     is_sacremoses_...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 4

Context: ...izer from ....utils import (     cached_file,     check_torch_load_is_safe,     is_sacremoses_available,     is_torch_availa...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `collections`

Occurrences: 1

Context: ...mport glob import os import pickle import re from collections import Counter, OrderedDict from typing import Op...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `convert_to_tensor`

Occurrences: 3

Context: ...d_double_eos)                 encoded.append(self.convert_to_tensor(symbols))          if ordered:             encode...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...f, symbols):         return torch.LongTensor(self.convert_tokens_to_ids(symbols))      @property     def vocab_size(self)...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...> token in vocabulary for replacement.")      def convert_tokens_to_string(self, tokens):         """         Converts a seq...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `corpus_dict`

Occurrences: 2

Context: ...wargs)         check_torch_load_is_safe()         corpus_dict = torch.load(resolved_corpus_file, weights_only=T...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `count_file`

Occurrences: 5

Context: ... + look_ahead_to_match_all_except_space)      def count_file(self, path, verbose=False, add_eos=False):       ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `count_sents`

Occurrences: 1

Context: ...ts.append(symbols)          return sents      def count_sents(self, sents, verbose=False):         """         ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `current_sym`

Occurrences: 2

Context: ...e(target_idx + 1, len(self.idx2sym)):             current_sym = self.idx2sym[idx]             self.sym2idx[curr...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `data_iter`

Occurrences: 6

Context: ...t2", "wt103", "enwik8", "text8"]:                 data_iter = LMOrderedIterator(self.train, *args, **kwargs) ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `data_out`

Occurrences: 4

Context: ...get = self.data[i + 1 : i + 1 + seq_len]          data_out = data.transpose(0, 1).contiguous().to(self.devic...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `detokenize_numbers`

Occurrences: 3

Context: ...ized.extend(replaced)      return tokenized   def detokenize_numbers(text: str) -> str:     """     Inverts the operat...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ....never_split = never_split      @property     def do_lower_case(self):         return self.lower_case      def _c...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `encode_file`

Occurrences: 10

Context: ...} unique tokens")      @torch_only_method     def encode_file(self, path, ordered=False, verbose=False, add_eos...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `encode_sents`

Occurrences: 1

Context: ...   return encoded      @torch_only_method     def encode_sents(self, sents, ordered=False, verbose=False):      ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...n = min(bptt, self.data.size(0) - 1 - i)          end_idx = i + seq_len         beg_idx = max(0, i - self.e...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...set to be this             token instead.         eos_token (`str`, *optional*, defaults to `"<eos>"`):      ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `epoch_indices`

Occurrences: 2

Context: ...nt_stream(self):         # index iterator         epoch_indices = np.random.permutation(len(self.data)) if self.s...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `ext_len`

Occurrences: 14

Context: ...def __init__(self, data, bsz, bptt, device="cpu", ext_len=None):         """         data -- LongTensor -- ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `file`

Occurrences: 10

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `fn_pickle`

Occurrences: 2

Context: ...):     fn = os.path.join(datadir, "cache.pt")     fn_pickle = os.path.join(datadir, "cache.pkl")     if os.pa...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...python         >>> tokenizer = TransfoXLTokenizer.from_pretrained("transfo-xl/transfo-xl-wt103")         >>> tokeni...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_batch`

Occurrences: 3

Context: ...elf.n_step + self.bptt - 1) // self.bptt      def get_batch(self, i, bptt=None):         if bptt is None:    ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_fixlen_iter`

Occurrences: 2

Context: ...    return data_out, target_out, seq_len      def get_fixlen_iter(self, start=0):         for i in range(start, sel...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_iterator`

Occurrences: 1

Context: ...t"), ordered=False, add_double_eos=True)      def get_iterator(self, split, *args, **kwargs):         if split =...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_lm_corpus`

Occurrences: 1

Context: ...        return data_iter   @torch_only_method def get_lm_corpus(datadir, dataset):     fn = os.path.join(datadir,...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "pretrained_...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_sent_stream`

Occurrences: 4

Context: ... = device         self.shuffle = shuffle      def get_sent_stream(self):         # index iterator         epoch_ind...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_varlen_iter`

Occurrences: 1

Context: ...tt):             yield self.get_batch(i)      def get_varlen_iter(self, start=0, std=5, min_len=5, max_deviation=3)...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.idx2sym)      def get_vocab(self):         vocab = self.sym2idx.copy()       ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `glob`

Occurrences: 3

Context: .../github.com/kimiyoung/transformer-xl. """  import glob import os import pickle import re from collection...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `https`

Occurrences: 4

Context: ...on classes for Transformer XL model. Adapted from https://github.com/kimiyoung/transformer-xl. """  impor...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids"]      def __init__(         self,         specia...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `is_local`

Occurrences: 2

Context: ...ed_model_name_or_path, *inputs, **kwargs)         is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `is_sacremoses_available`

Occurrences: 2

Context: ...   cached_file,     check_torch_load_is_safe,     is_sacremoses_available,     is_torch_available,     logging,     require...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ch_load_is_safe,     is_sacremoses_available,     is_torch_available,     logging,     requires_backends,     strtoboo...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `last`

Occurrences: 2

Context: ...esizing an embedding         layer other than the last one in the `AdaptiveEmbedding` in order to move t...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `look_ahead_for_special_token`

Occurrences: 2

Context: ...e_space_around_punctuation_pattern(self):         look_ahead_for_special_token = f"(?=[{self.punctuation_symbols}])"         loo...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `look_ahead_to_match_all_except_space`

Occurrences: 2

Context: ...ken = f"(?=[{self.punctuation_symbols}])"         look_ahead_to_match_all_except_space = r"(?=[^\s])"         return re.compile(r"" + lo...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `lower_case`

Occurrences: 11

Context: ... tokens according to the `min_freq` rule.         lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `max_deviation`

Occurrences: 2

Context: ... get_varlen_iter(self, start=0, std=5, min_len=5, max_deviation=3):         max_len = self.bptt + max_deviation *...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...rt=0, std=5, min_len=5, max_deviation=3):         max_len = self.bptt + max_deviation * std         i = sta...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `max_size`

Occurrences: 9

Context: ...          will be mapped to `unk_token`).         max_size (`int`, *optional*):             The maximum size...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `min_freq`

Occurrences: 10

Context: ...iginal implementation of this tokenizer).         min_freq (`int`, *optional*, defaults to 0):             T...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `min_len`

Occurrences: 2

Context: ...i)      def get_varlen_iter(self, start=0, std=5, min_len=5, max_deviation=3):         max_len = self.bptt ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...huggingface/transformers/blob/main/docs/source/en/model_doc/transfo-xl.md`."         )          requires_back...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids"]      def __init__(         self, ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `moses_detokenizer`

Occurrences: 2

Context: ...enizer = sm.MosesTokenizer(language)         self.moses_detokenizer = sm.MosesDetokenizer(language)         self.idx2...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `moses_pipeline`

Occurrences: 3

Context: ...cted_patterns=self.never_split         )      def moses_pipeline(self, text: str) -> list[str]:         """       ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `moses_punct_norm`

Occurrences: 2

Context: ...elf._added_tokens_decoder.pop(old_index)      def moses_punct_norm(self, text):         return self.moses_punct_norm...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `moses_punct_normalizer`

Occurrences: 2

Context: ...n()         self.language = language         self.moses_punct_normalizer = sm.MosesPunctNormalizer(language)         self....

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `moses_tokenize`

Occurrences: 2

Context: ...f.moses_punct_normalizer.normalize(text)      def moses_tokenize(self, text):         return self.moses_tokenizer....

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `moses_tokenizer`

Occurrences: 2

Context: ... = sm.MosesPunctNormalizer(language)         self.moses_tokenizer = sm.MosesTokenizer(language)         self.moses_...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `most_common`

Occurrences: 1

Context: ...al(sym)              for sym, cnt in self.counter.most_common(self.max_size):                 if cnt < self.min...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `move_added_token`

Occurrences: 1

Context: ...elf.sym2idx[sym] = len(self.idx2sym) - 1      def move_added_token(self, token: str, target_idx: int):         """  ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `n_batch`

Occurrences: 1

Context: ...e)          # Number of mini-batches         self.n_batch = (self.n_step + self.bptt - 1) // self.bptt     ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `n_filled`

Occurrences: 8

Context: ...        for i in range(self.bsz):                 n_filled = 0                 try:                     whil...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `n_new`

Occurrences: 7

Context: ... of new tokens to fill in                         n_new = min(len(streams[i]) - 1, self.bptt - n_filled) ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `n_retain`

Occurrences: 11

Context: ... = torch.LongTensor(self.bptt, self.bsz)          n_retain = 0          while True:             # data   : [...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `n_step`

Occurrences: 3

Context: ...n divide the dataset into bsz parts.         self.n_step = data.size(0) // bsz          # Trim off any ext...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `never_split`

Occurrences: 9

Context: ...aved with the `save_pretrained()` method.         never_split (`list[str]`, *optional*):             List of to...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ..., OrderedDict from typing import Optional  import numpy as np  from ....tokenization_utils import PreTrai...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `old_index`

Occurrences: 2

Context: ...         # Delete token from added_tokens         old_index = self._added_tokens_encoder.pop(token)         s...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...     into it's original form.         """         out_string = self.moses_detokenizer.detokenize(tokens)      ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `pickle`

Occurrences: 12

Context: ...transformer-xl. """  import glob import os import pickle import re from collections import Counter, Ordere...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 6

Context: ...  @torch_only_method     def from_pretrained(cls, pretrained_model_name_or_path, cache_dir=None, *inputs, **kwargs):         """ ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `pretrained_vocab_file`

Occurrences: 10

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "pretrained_vocab_file": "vocab.pkl",     "pretrained_vocab_file_torch":...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `pretrained_vocab_file_torch`

Occurrences: 1

Context: ... {     "pretrained_vocab_file": "vocab.pkl",     "pretrained_vocab_file_torch": "vocab.bin",     "vocab_file": "vocab.txt", }  ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `protected_patterns`

Occurrences: 1

Context: ...dash_splits=True, return_str=False, escape=False, protected_patterns=self.never_split         )      def moses_pipelin...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `punction_without_space_before_pattern`

Occurrences: 1

Context: ...'!"#$%&()*+,-./\\:;<=>?@[\\]^_`{|}~'         self.punction_without_space_before_pattern = re.compile(rf"[^\s][{self.punctuation_symbols}]...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `punctuation_symbols`

Occurrences: 3

Context: ...        self.vocab_file = vocab_file         self.punctuation_symbols = '!"#$%&()*+,-./\\:;<=>?@[\\]^_`{|}~'         se...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `punctuation_with_space_around_pattern`

Occurrences: 1

Context: ..."[^\s][{self.punctuation_symbols}]")         self.punctuation_with_space_around_pattern = self._compile_space_around_punctuation_pattern(...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ailable,     is_torch_available,     logging,     requires_backends,     strtobool,     torch_only_method, )   if is_...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `resolved_corpus_file`

Occurrences: 4

Context: ... the cache, if necessary         try:             resolved_corpus_file = cached_file(pretrained_model_name_or_path, CORP...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `return_str`

Occurrences: 1

Context: ...e(             text, aggressive_dash_splits=True, return_str=False, escape=False, protected_patterns=self.neve...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `sacremoses`

Occurrences: 5

Context: ...hod, )   if is_sacremoses_available():     import sacremoses as sm   if is_torch_available():     import torch...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...for replacement.")      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...File containing the vocabulary as saved with the `save_pretrained()` method.         never_split (`list[str]`, *opt...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...> token in vocabulary for replacement.")      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `sent_stream`

Occurrences: 10

Context: ... @torch_only_method     def stream_iterator(self, sent_stream):         # streams for each data in the batch   ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...ptt is None:             bptt = self.bptt         seq_len = min(bptt, self.data.size(0) - 1 - i)          e...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `stream_iterator`

Occurrences: 3

Context: ...ld self.data[idx]      @torch_only_method     def stream_iterator(self, sent_stream):         # streams for each da...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `target_idx`

Occurrences: 5

Context: ...) - 1      def move_added_token(self, token: str, target_idx: int):         """         Moves an added token t...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `target_out`

Occurrences: 4

Context: ...nspose(0, 1).contiguous().to(self.device)         target_out = target.transpose(0, 1).contiguous().to(self.dev...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `text_array`

Occurrences: 4

Context: ... r","), (r" @\.@ ", r".")]   def tokenize_numbers(text_array: list[str]) -> list[str]:     """     Splits larg...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ing import Optional  import numpy as np  from ....tokenization_utils import PreTrainedTokenizer from ....utils import ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `tokenize_numbers`

Occurrences: 4

Context: ...RS = [(r" @\,@ ", r","), (r" @\.@ ", r".")]   def tokenize_numbers(text_array: list[str]) -> list[str]:     """     ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `torch`

Occurrences: 19

Context: ...moses as sm   if is_torch_available():     import torch   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `torch_only_method`

Occurrences: 7

Context: ...ogging,     requires_backends,     strtobool,     torch_only_method, )   if is_sacremoses_available():     import sac...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `train_path_pattern`

Occurrences: 2

Context: ...         elif self.dataset == "lm1b":             train_path_pattern = os.path.join(                 path,            ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `train_paths`

Occurrences: 2

Context: ...           "news.en-*",             )             train_paths = glob.glob(train_path_pattern)             # the...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections import Counter, OrderedDict from typing import Optional  import numpy as np  from ....tok...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `unk_idx`

Occurrences: 4

Context: ...     if "<UNK>" in self.sym2idx:             self.unk_idx = self.sym2idx["<UNK>"]         elif "<unk>" in s...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `unk_token`

Occurrences: 5

Context: ...lary (otherwise it             will be mapped to `unk_token`).         max_size (`int`, *optional*):         ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `valid_batch`

Occurrences: 3

Context: ...ll_(-1)             target.fill_(-1)              valid_batch = True              for i in range(self.bsz):    ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `vocab_dict`

Occurrences: 6

Context: ...brary like ours, at all.         try:             vocab_dict = None             if pretrained_vocab_file is no...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `vocab_file`

Occurrences: 19

Context: ... "pretrained_vocab_file_torch": "vocab.bin",     "vocab_file": "vocab.txt", }   PRETRAINED_CORPUS_ARCHIVE_MAP ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...nizer (used for mose preprocessing).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...rt_tokens_to_ids(symbols))      @property     def vocab_size(self):         return len(self.idx2sym)      def ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ...   vocab_dict = torch.load(pretrained_vocab_file, weights_only=True)              if vocab_dict is not None:    ...

[View in documentation](tokenization_transfo_xl.py_docs.md)

