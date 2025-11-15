# Keywords: stopping_criteria.py

**File**: `src/transformers/generation/stopping_criteria.py`
**Keywords extracted**: 117

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import AutoModelForCausalLM, AutoTokenizer      >>> tokenizer = AutoTokenizer...

[View in documentation](stopping_criteria.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](stopping_criteria.py_docs.md)

### `BoolTensor`

Occurrences: 8

Context: ...eria specific kwargs.      Return:         `torch.BoolTensor`. (`torch.BoolTensor` of shape `(batch_size, 1)`)...

[View in documentation](stopping_criteria.py_docs.md)

### `ConfidenceCriteria`

Occurrences: 1

Context: ...self.eos_token_id)         return is_done   class ConfidenceCriteria(StoppingCriteria):     """     This class can be ...

[View in documentation](stopping_criteria.py_docs.md)

### `EosTokenCriteria`

Occurrences: 1

Context: ... return torch.any(string_matches, dim=-1)   class EosTokenCriteria(StoppingCriteria):     """     This class can be ...

[View in documentation](stopping_criteria.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...s?](../glossary#input-ids)         scores (`torch.FloatTensor` of shape `(batch_size, config.vocab_size)`):    ...

[View in documentation](stopping_criteria.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...STRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](stopping_criteria.py_docs.md)

### `MaxLengthCriteria`

Occurrences: 3

Context: ...StoppingCriteria needs to be subclassed")   class MaxLengthCriteria(StoppingCriteria):     """     This class can be ...

[View in documentation](stopping_criteria.py_docs.md)

### `MaxTimeCriteria`

Occurrences: 1

Context: ...evice=input_ids.device, dtype=torch.bool)   class MaxTimeCriteria(StoppingCriteria):     """     This class can be ...

[View in documentation](stopping_criteria.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...sor, **kwargs) -> torch.BoolTensor:         raise NotImplementedError("StoppingCriteria needs to be subclassed")   clas...

[View in documentation](stopping_criteria.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...Dict from copy import deepcopy from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](stopping_criteria.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...nings from abc import ABC from collections import OrderedDict from copy import deepcopy from typing import Opti...

[View in documentation](stopping_criteria.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](stopping_criteria.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...ps_friendly from ..tokenization_utils_base import PreTrainedTokenizerBase from ..utils import add_start_docstrings, logging...

[View in documentation](stopping_criteria.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...se can be scores for each vocabulary token before SoftMax             or scores for each vocabulary token a...

[View in documentation](stopping_criteria.py_docs.md)

### `StopStringCriteria`

Occurrences: 5

Context: ...evice=input_ids.device, dtype=torch.bool)   class StopStringCriteria(StoppingCriteria):     """     This class can be ...

[View in documentation](stopping_criteria.py_docs.md)

### `StoppingCriteria`

Occurrences: 7

Context: ...False` indicates we should continue.  """   class StoppingCriteria(ABC):     """Abstract base class for all stopping...

[View in documentation](stopping_criteria.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 3

Context: ...         return True         return False   class StoppingCriteriaList(list):     @add_start_docstrings(STOPPING_CRITERI...

[View in documentation](stopping_criteria.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...or stopping criteria and `max_length` parameter", UserWarning)     elif stopping_max_length is None:         ne...

[View in documentation](stopping_criteria.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         if not valid_end_lens:             raise ValueError(                 "Stop string preprocessing was u...

[View in documentation](stopping_criteria.py_docs.md)

### `__call__`

Occurrences: 8

Context: ...er.encode`] and             [`PreTrainedTokenizer.__call__`] for details.              [What are input IDs?]...

[View in documentation](stopping_criteria.py_docs.md)

### `__init__`

Occurrences: 5

Context: ..._position_embeddings` attribute.     """      def __init__(self, max_length: int, max_position_embeddings: O...

[View in documentation](stopping_criteria.py_docs.md)

### `_stop_string_create_embedding_vec`

Occurrences: 2

Context: ...c, max_valid_positions, max_valid_end_lens = self._stop_string_create_embedding_vec(                 clean_token_list, clean_token_in...

[View in documentation](stopping_criteria.py_docs.md)

### `_stop_string_get_matching_positions`

Occurrences: 2

Context: ...e(clean_token_indices)      @staticmethod     def _stop_string_get_matching_positions(         token_list, token_indices, stop_strings ...

[View in documentation](stopping_criteria.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...         sentence_base = tokenizer(static_prefix, add_special_tokens=False)["input_ids"]         tokens_base = [tokeni...

[View in documentation](stopping_criteria.py_docs.md)

### `add_start_docstrings`

Occurrences: 7

Context: ...mport PreTrainedTokenizerBase from ..utils import add_start_docstrings, logging   logger = logging.get_logger(__name__) ...

[View in documentation](stopping_criteria.py_docs.md)

### `all_valid_positions`

Occurrences: 3

Context: ...st, token_indices, stop_strings         )         all_valid_positions = [len(val) for positions in token_valid_position...

[View in documentation](stopping_criteria.py_docs.md)

### `assistant_confidence_threshold`

Occurrences: 6

Context: ...an the threshold         `model.generation_config.assistant_confidence_threshold` even if the number of speculative tokens (define...

[View in documentation](stopping_criteria.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... model.generate(**inputs)     >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])     The bi...

[View in documentation](stopping_criteria.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input...

[View in documentation](stopping_criteria.py_docs.md)

### `clean_and_embed_tokens_with_cache`

Occurrences: 2

Context: ...x_valid_positions, self.max_valid_end_lens = self.clean_and_embed_tokens_with_cache(             token_list, token_indices, tokenizer...

[View in documentation](stopping_criteria.py_docs.md)

### `clean_token_indices`

Occurrences: 5

Context: ...ngs))         else:             clean_token_list, clean_token_indices = self.clean_tokenizer_vocab(tokenizer)          ...

[View in documentation](stopping_criteria.py_docs.md)

### `clean_token_list`

Occurrences: 5

Context: ...es, self.stop_strings))         else:             clean_token_list, clean_token_indices = self.clean_tokenizer_vocab...

[View in documentation](stopping_criteria.py_docs.md)

### `clean_tokenizer_vocab`

Occurrences: 2

Context: ...     clean_token_list, clean_token_indices = self.clean_tokenizer_vocab(tokenizer)             embedding_vec, max_valid_p...

[View in documentation](stopping_criteria.py_docs.md)

### `collections`

Occurrences: 1

Context: ...ort time import warnings from abc import ABC from collections import OrderedDict from copy import deepcopy from...

[View in documentation](stopping_criteria.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 3

Context: ...kier than it looks - the method         tokenizer.convert_tokens_to_string() does not always return the correct string becau...

[View in documentation](stopping_criteria.py_docs.md)

### `copy`

Occurrences: 1

Context: ...port ABC from collections import OrderedDict from copy import deepcopy from typing import Optional, Unio...

[View in documentation](stopping_criteria.py_docs.md)

### `cur_len`

Occurrences: 3

Context: ...oatTensor, **kwargs) -> torch.BoolTensor:         cur_len = input_ids.shape[1]         is_done = cur_len >=...

[View in documentation](stopping_criteria.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...m collections import OrderedDict from copy import deepcopy from typing import Optional, Union  import numpy ...

[View in documentation](stopping_criteria.py_docs.md)

### `embedding_vec`

Occurrences: 9

Context: ...vocab.keys()), tuple(vocab.values())         self.embedding_vec, self.max_valid_positions, self.max_valid_end_len...

[View in documentation](stopping_criteria.py_docs.md)

### `end_len`

Occurrences: 1

Context: ...      # There should always be at least one valid end_len, however, so no fallback needed here         vali...

[View in documentation](stopping_criteria.py_docs.md)

### `end_length`

Occurrences: 1

Context: ...ually tracking one cumsum() for for each possible end_length         later_match = torch.any(cumsum[:, :-1, :,...

[View in documentation](stopping_criteria.py_docs.md)

### `end_lengths`

Occurrences: 9

Context: ...# The embedding vec contains the valid positions, end_lengths and total lengths for each token         embedded...

[View in documentation](stopping_criteria.py_docs.md)

### `end_lens`

Occurrences: 2

Context: ... = token_valid_positions[stop_string]             end_lens = token_end_overlaps[stop_string]              # ...

[View in documentation](stopping_criteria.py_docs.md)

### `eos_token_id`

Occurrences: 14

Context: ... By default, it uses the `model.generation_config.eos_token_id`.      Args:         eos_token_id (`Union[int, li...

[View in documentation](stopping_criteria.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...ax(token_indices) + 2, vec_size), dtype=np.int32, fill_value=-1)          for i, stop_string in enumerate(stop...

[View in documentation](stopping_criteria.py_docs.md)

### `flipped_ids`

Occurrences: 4

Context: ...ings at the end of the generated sequence         flipped_ids = torch.flip(input_ids, (1,))          # Clip out...

[View in documentation](stopping_criteria.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... AutoTokenizer      >>> tokenizer = AutoTokenizer.from_pretrained("microsoft/phi-2")     >>> model = AutoModelForCa...

[View in documentation](stopping_criteria.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ort numpy as np import torch from torch.nn import functional as F  from ..pytorch_utils import isin_mps_friend...

[View in documentation](stopping_criteria.py_docs.md)

### `gather_vec`

Occurrences: 7

Context: ...o not contribute to stop string matching.         gather_vec = np.full((max(token_indices) + 2, vec_size), dty...

[View in documentation](stopping_criteria.py_docs.md)

### `gen_out`

Occurrences: 4

Context: ...USA by land area:", return_tensors="pt")      >>> gen_out = model.generate(**inputs)     >>> print(tokenize...

[View in documentation](stopping_criteria.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ... is generated.     By default, it uses the `model.generation_config.eos_token_id`.      Args:         eos_token_id (`...

[View in documentation](stopping_criteria.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... add_start_docstrings, logging   logger = logging.get_logger(__name__) # We maintain a module-level cache of t...

[View in documentation](stopping_criteria.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...] = tuple(stop_strings)         vocab = tokenizer.get_vocab()         token_list, token_indices = tuple(vocab...

[View in documentation](stopping_criteria.py_docs.md)

### `initial_match`

Occurrences: 2

Context: ... positive value in the end_lengths vector         initial_match = end_lengths > 0          # Tokens continue the ...

[View in documentation](stopping_criteria.py_docs.md)

### `initial_time`

Occurrences: 2

Context: ...unction. You can override this by passing an     `initial_time`.      Args:         max_time (`float`):         ...

[View in documentation](stopping_criteria.py_docs.md)

### `initial_timestamp`

Occurrences: 5

Context: ...     """      def __init__(self, max_time: float, initial_timestamp: Optional[float] = None):         self.max_time =...

[View in documentation](stopping_criteria.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...RITERIA_INPUTS_DOCSTRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](stopping_criteria.py_docs.md)

### `is_done`

Occurrences: 11

Context: ...sor:         cur_len = input_ids.shape[1]         is_done = cur_len >= self.max_length         if self.max_...

[View in documentation](stopping_criteria.py_docs.md)

### `isin_mps_friendly`

Occurrences: 2

Context: ...port functional as F  from ..pytorch_utils import isin_mps_friendly from ..tokenization_utils_base import PreTrainedT...

[View in documentation](stopping_criteria.py_docs.md)

### `later_match`

Occurrences: 2

Context: ...cumsum() for for each possible end_length         later_match = torch.any(cumsum[:, :-1, :, None] == valid_posi...

[View in documentation](stopping_criteria.py_docs.md)

### `lengths_with_ends`

Occurrences: 2

Context: ...engths.shape[-2], end_lengths.shape[-1]))         lengths_with_ends = torch.cat([end_lengths, lengths], dim=1)       ...

[View in documentation](stopping_criteria.py_docs.md)

### `matching_positions`

Occurrences: 4

Context: ...     reversed_token = token[::-1]                 matching_positions = []                 possible_end_lengths = []   ...

[View in documentation](stopping_criteria.py_docs.md)

### `max_length`

Occurrences: 15

Context: ...ever the full generated number of tokens exceeds `max_length`. Keep     in mind for decoder-only type of trans...

[View in documentation](stopping_criteria.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ...ut sequence can have in number of tokens.         max_position_embeddings (`int`, *optional*):             The maximum mode...

[View in documentation](stopping_criteria.py_docs.md)

### `max_time`

Occurrences: 5

Context: ...passing an     `initial_time`.      Args:         max_time (`float`):             The maximum allowed time i...

[View in documentation](stopping_criteria.py_docs.md)

### `max_valid_end_lens`

Occurrences: 11

Context: ...elf.embedding_vec, self.max_valid_positions, self.max_valid_end_lens = self.clean_and_embed_tokens_with_cache(        ...

[View in documentation](stopping_criteria.py_docs.md)

### `max_valid_positions`

Occurrences: 16

Context: ...(vocab.values())         self.embedding_vec, self.max_valid_positions, self.max_valid_end_lens = self.clean_and_embed_t...

[View in documentation](stopping_criteria.py_docs.md)

### `maximum_token_len`

Occurrences: 3

Context: ... token_indices, tokenizer         )          self.maximum_token_len = max(len(stop_string) for stop_string in self.st...

[View in documentation](stopping_criteria.py_docs.md)

### `move_to_end`

Occurrences: 1

Context: ...        ]             STOP_STRING_EMBEDDING_CACHE.move_to_end((token_list, token_indices, self.stop_strings))  ...

[View in documentation](stopping_criteria.py_docs.md)

### `new_stopping_criteria`

Occurrences: 3

Context: ...ing_max_length = stopping_criteria.max_length     new_stopping_criteria = deepcopy(stopping_criteria)     if stopping_max...

[View in documentation](stopping_criteria.py_docs.md)

### `num_assistant_tokens`

Occurrences: 1

Context: ... if the number of speculative tokens (defined by `num_assistant_tokens`) is not yet reached.      Args:         assistan...

[View in documentation](stopping_criteria.py_docs.md)

### `num_stop_strings`

Occurrences: 6

Context: ...or stop_string in self.stop_strings)         self.num_stop_strings = len(self.stop_strings)         self.target_lens...

[View in documentation](stopping_criteria.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...epcopy from typing import Optional, Union  import numpy as np import torch from torch.nn import functiona...

[View in documentation](stopping_criteria.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ...make sure you pass `return_dict_in_generate=True, output_scores=True` to `generate`.         kwargs (`dict[str, A...

[View in documentation](stopping_criteria.py_docs.md)

### `possible_end_lengths`

Occurrences: 4

Context: ...          matching_positions = []                 possible_end_lengths = []                 for i in range(1 - len(token...

[View in documentation](stopping_criteria.py_docs.md)

### `possible_end_lens`

Occurrences: 3

Context: ...ions                 )             for token_idx, possible_end_lens in end_lens.items():                 gather_vec[ ...

[View in documentation](stopping_criteria.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...orch from torch.nn import functional as F  from ..pytorch_utils import isin_mps_friendly from ..tokenization_util...

[View in documentation](stopping_criteria.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...e `scores` input,             make sure you pass `return_dict_in_generate=True, output_scores=True` to `generate`.         ...

[View in documentation](stopping_criteria.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...er("The biggest states in the USA by land area:", return_tensors="pt")      >>> gen_out = model.generate(**inputs)...

[View in documentation](stopping_criteria.py_docs.md)

### `reversed_stop_string`

Occurrences: 2

Context: ...     for stop_string in stop_strings:             reversed_stop_string = stop_string[::-1]             token_valid_posit...

[View in documentation](stopping_criteria.py_docs.md)

### `reversed_token`

Occurrences: 3

Context: ...n zip(token_list, token_indices):                 reversed_token = token[::-1]                 matching_positions ...

[View in documentation](stopping_criteria.py_docs.md)

### `sentence_base`

Occurrences: 2

Context: ...ist = []         clean_token_indices = []         sentence_base = tokenizer(static_prefix, add_special_tokens=Fal...

[View in documentation](stopping_criteria.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](stopping_criteria.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ts)     >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])     The biggest states in the USA by la...

[View in documentation](stopping_criteria.py_docs.md)

### `static_prefix`

Occurrences: 4

Context: ...icmethod     def clean_tokenizer_vocab(tokenizer, static_prefix="abcdef"):         """         This method turns ...

[View in documentation](stopping_criteria.py_docs.md)

### `stop_string`

Occurrences: 16

Context: ...e start of     the final token and the end of the stop_string, or to put it another way, stop_string[-i:] == to...

[View in documentation](stopping_criteria.py_docs.md)

### `stop_strings`

Occurrences: 25

Context: ...b and tokenize the termination sequences)         stop_strings (`Union[str, list[str]]`):             A list of ...

[View in documentation](stopping_criteria.py_docs.md)

### `stopping_criteria`

Occurrences: 3

Context: ...     return None   def validate_stopping_criteria(stopping_criteria: StoppingCriteriaList, max_length: int) -> Stoppi...

[View in documentation](stopping_criteria.py_docs.md)

### `stopping_criterium`

Occurrences: 3

Context: ...ef max_length(self) -> Optional[int]:         for stopping_criterium in self:             if isinstance(stopping_crite...

[View in documentation](stopping_criteria.py_docs.md)

### `stopping_max_length`

Occurrences: 4

Context: ...st, max_length: int) -> StoppingCriteriaList:     stopping_max_length = stopping_criteria.max_length     new_stopping_c...

[View in documentation](stopping_criteria.py_docs.md)

### `string_matches`

Occurrences: 2

Context: ... string         # before hitting the mask         string_matches = torch.amax(cumsum * mask, dim=(1, -1)) >= self....

[View in documentation](stopping_criteria.py_docs.md)

### `target_lens`

Occurrences: 4

Context: ...top_strings = len(self.stop_strings)         self.target_lens = torch.tensor([len(stop_string) for stop_string ...

[View in documentation](stopping_criteria.py_docs.md)

### `time`

Occurrences: 12

Context: ...import time import warnings from abc import ABC from collecti...

[View in documentation](stopping_criteria.py_docs.md)

### `tok_idx`

Occurrences: 3

Context: ...overlaps[stop_string] = {}             for token, tok_idx in zip(token_list, token_indices):               ...

[View in documentation](stopping_criteria.py_docs.md)

### `token_end_overlaps`

Occurrences: 7

Context: ...r!"""          token_valid_positions = {}         token_end_overlaps = {}         for stop_string in stop_strings:    ...

[View in documentation](stopping_criteria.py_docs.md)

### `token_idx`

Occurrences: 8

Context: ...tok) for tok in sentence_base]         for token, token_idx in vocab.items():             token_string = toke...

[View in documentation](stopping_criteria.py_docs.md)

### `token_indices`

Occurrences: 13

Context: ...vocab = tokenizer.get_vocab()         token_list, token_indices = tuple(vocab.keys()), tuple(vocab.values())     ...

[View in documentation](stopping_criteria.py_docs.md)

### `token_list`

Occurrences: 12

Context: ...gs)         vocab = tokenizer.get_vocab()         token_list, token_indices = tuple(vocab.keys()), tuple(vocab...

[View in documentation](stopping_criteria.py_docs.md)

### `token_string`

Occurrences: 5

Context: ...or token, token_idx in vocab.items():             token_string = tokenizer.convert_tokens_to_string(tokens_base ...

[View in documentation](stopping_criteria.py_docs.md)

### `token_valid_positions`

Occurrences: 7

Context: ...anation of what these values are for!"""          token_valid_positions = {}         token_end_overlaps = {}         for ...

[View in documentation](stopping_criteria.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...m ..pytorch_utils import isin_mps_friendly from ..tokenization_utils_base import PreTrainedTokenizerBase from ..utils impor...

[View in documentation](stopping_criteria.py_docs.md)

### `tokens_base`

Occurrences: 2

Context: ...x, add_special_tokens=False)["input_ids"]         tokens_base = [tokenizer._convert_id_to_token(tok) for tok in...

[View in documentation](stopping_criteria.py_docs.md)

### `torch`

Occurrences: 52

Context: ...import Optional, Union  import numpy as np import torch from torch.nn import functional as F  from ..pyto...

[View in documentation](stopping_criteria.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torch.nn import functional as F  from ..pytorch_utils impo...

[View in documentation](stopping_criteria.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ength`. Keep     in mind for decoder-only type of transformers, this will include the initial prompted tokens.  ...

[View in documentation](stopping_criteria.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import OrderedDict from copy import deepcopy from typing import Optional, Union  import numpy as np import...

[View in documentation](stopping_criteria.py_docs.md)

### `valid_end_lens`

Occurrences: 3

Context: ..._len, however, so no fallback needed here         valid_end_lens = [len(val) for positions in token_end_overlaps.v...

[View in documentation](stopping_criteria.py_docs.md)

### `valid_positions`

Occurrences: 6

Context: ...rt to torch at the end             for token_idx, valid_positions in positions.items():                 gather_vec[...

[View in documentation](stopping_criteria.py_docs.md)

### `validate_stopping_criteria`

Occurrences: 1

Context: ...ng_criterium.max_length         return None   def validate_stopping_criteria(stopping_criteria: StoppingCriteriaList, max_leng...

[View in documentation](stopping_criteria.py_docs.md)

### `vec_size`

Occurrences: 2

Context: ... max_valid_end_lens = max(valid_end_lens)         vec_size = len(stop_strings) * (max_valid_positions + max_...

[View in documentation](stopping_criteria.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...`torch.FloatTensor` of shape `(batch_size, config.vocab_size)`):             Prediction scores of a language m...

[View in documentation](stopping_criteria.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... self.max_position_embeddings:             logger.warning_once(                 "This is a friendly reminder - t...

[View in documentation](stopping_criteria.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...import time import warnings from abc import ABC from collections import Order...

[View in documentation](stopping_criteria.py_docs.md)

