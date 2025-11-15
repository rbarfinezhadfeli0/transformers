# Keywords: tokenization_luke.py

**File**: `src/transformers/models/luke/tokenization_luke.py`
**Keywords extracted**: 243

---

## Keyword Index

### `AddedToken`

Occurrences: 10

Context: ...ls_base import (     ENCODE_KWARGS_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     Padding...

[View in documentation](tokenization_luke.py_docs.md)

### `BatchEncoding`

Occurrences: 21

Context: ...     ENCODE_KWARGS_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PaddingStrategy,     Tenso...

[View in documentation](tokenization_luke.py_docs.md)

### `EncodedInput`

Occurrences: 5

Context: ...DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PaddingStrategy,     TensorType,     TextInp...

[View in documentation](tokenization_luke.py_docs.md)

### `EntityInput`

Occurrences: 13

Context: ...] EntitySpanInput = list[EntitySpan] Entity = str EntityInput = list[Entity]  VOCAB_FILES_NAMES = {     "vocab_...

[View in documentation](tokenization_luke.py_docs.md)

### `EntitySpan`

Occurrences: 2

Context: ... logging   logger = logging.get_logger(__name__)  EntitySpan = tuple[int, int] EntitySpanInput = list[EntitySp...

[View in documentation](tokenization_luke.py_docs.md)

### `EntitySpanInput`

Occurrences: 13

Context: ...et_logger(__name__)  EntitySpan = tuple[int, int] EntitySpanInput = list[EntitySpan] Entity = str EntityInput = lis...

[View in documentation](tokenization_luke.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Studio-Ouisa and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_luke.py_docs.md)

### `LukeTokenizer`

Occurrences: 4

Context: ...        prev_char = char     return pairs   class LukeTokenizer(PreTrainedTokenizer):     """     Constructs a LU...

[View in documentation](tokenization_luke.py_docs.md)

### `Mapping`

Occurrences: 2

Context: ...import json import os from collections.abc import Mapping from functools import lru_cache from typing impor...

[View in documentation](tokenization_luke.py_docs.md)

### `NotImplementedError`

Occurrences: 5

Context: ...      Python's tokenizer, this method will raise `NotImplementedError`.             return_length  (`bool`, *optional*,...

[View in documentation](tokenization_luke.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...turn encoded_inputs          # If we have PyTorch/NumPy tensors/arrays as inputs, we cast them as python ...

[View in documentation](tokenization_luke.py_docs.md)

### `Optional`

Occurrences: 85

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np import regex as re  fr...

[View in documentation](tokenization_luke.py_docs.md)

### `PaddingStrategy`

Occurrences: 24

Context: ...edToken,     BatchEncoding,     EncodedInput,     PaddingStrategy,     TensorType,     TextInput,     TextInputPair...

[View in documentation](tokenization_luke.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...rt regex as re  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import (     ENCO...

[View in documentation](tokenization_luke.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...ly available on fast tokenizers inheriting from [`PreTrainedTokenizerFast`], if using                 Python's tokenizer, t...

[View in documentation](tokenization_luke.py_docs.md)

### `PyTorch`

Occurrences: 8

Context: ... passed         are dictionary of numpy arrays or PyTorch tensors  the result will use the same type unless...

[View in documentation](tokenization_luke.py_docs.md)

### `RobertaTokenizer`

Occurrences: 11

Context: ... transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size with Roberta->Luke, RoBERTa->LUKE     ...

[View in documentation](tokenization_luke.py_docs.md)

### `TensorType`

Occurrences: 7

Context: ...oding,     EncodedInput,     PaddingStrategy,     TensorType,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_luke.py_docs.md)

### `TextInput`

Occurrences: 10

Context: ...edInput,     PaddingStrategy,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy,     t...

[View in documentation](tokenization_luke.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...ddingStrategy,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy,     to_py_obj, ) from .....

[View in documentation](tokenization_luke.py_docs.md)

### `TruncationStrategy`

Occurrences: 12

Context: ...TensorType,     TextInput,     TextInputPair,     TruncationStrategy,     to_py_obj, ) from ...utils import add_end_do...

[View in documentation](tokenization_luke.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...isinstance(entity_spans, list):             raise TypeError("entity_spans should be given as a list")        ...

[View in documentation](tokenization_luke.py_docs.md)

### `ValueError`

Occurrences: 19

Context: ...n not in self.entity_vocab:                 raise ValueError(                     f"Specified entity special t...

[View in documentation](tokenization_luke.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, lis...

[View in documentation](tokenization_luke.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_luke.py_docs.md)

### `_batch_encode_plus`

Occurrences: 1

Context: ...,             verbose=verbose,         )      def _batch_encode_plus(         self,         batch_text_or_text_pairs: ...

[View in documentation](tokenization_luke.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...ntity_token_spans))          batch_outputs = self._batch_prepare_for_model(             input_ids,             batch_entity_...

[View in documentation](tokenization_luke.py_docs.md)

### `_check_entity_input_format`

Occurrences: 3

Context: ...     return BatchEncoding(batch_outputs)      def _check_entity_input_format(self, entities: Optional[EntityInput], entity_spa...

[View in documentation](tokenization_luke.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token with Roberta->Luke, RoBERTa->LUKE     def _conver...

[View in documentation](tokenization_luke.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id with Roberta->Luke, RoBERTa->LUKE     def _conver...

[View in documentation](tokenization_luke.py_docs.md)

### `_create_input_sequence`

Occurrences: 3

Context: ...      second_entity_token_spans,         ) = self._create_input_sequence(             text=text,             text_pair=tex...

[View in documentation](tokenization_luke.py_docs.md)

### `_encode_plus`

Occurrences: 1

Context: ...                 **kwargs,             )      def _encode_plus(         self,         text: Union[TextInput],   ...

[View in documentation](tokenization_luke.py_docs.md)

### `_pad`

Occurrences: 3

Context: ...(list, tuple)):             encoded_inputs = self._pad(                 encoded_inputs,                 ...

[View in documentation](tokenization_luke.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._tokenize with Roberta->Luke, RoBERTa->LUKE     def _tokeni...

[View in documentation](tokenization_luke.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...onStrategy,     to_py_obj, ) from ...utils import add_end_docstrings, is_torch_tensor, logging   logger = logging.get_...

[View in documentation](tokenization_luke.py_docs.md)

### `add_prefix_space`

Occurrences: 11

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer or when y...

[View in documentation](tokenization_luke.py_docs.md)

### `add_special_tokens`

Occurrences: 22

Context: ...ying               regular sequence tokens (when `add_special_tokens=True` and `return_special_tokens_mask=True`).    ...

[View in documentation](tokenization_luke.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...ct(self.encoder).copy()         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_luke.py_docs.md)

### `additional_special_tokens`

Occurrences: 3

Context: ...    else entity_token_2         )         kwargs["additional_special_tokens"] = kwargs.get("additional_special_tokens", [])  ...

[View in documentation](tokenization_luke.py_docs.md)

### `additional_special_tokens_ids`

Occurrences: 4

Context: ...             first_ids[:entity_token_end] + [self.additional_special_tokens_ids[0]] + first_ids[entity_token_end:]             ) ...

[View in documentation](tokenization_luke.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_luke.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...Ds?](../glossary#token-type-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_luke.py_docs.md)

### `attribute`

Occurrences: 5

Context: ...enizer's default, defined by the `return_outputs` attribute.                  [What are token type IDs?](../g...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ..._spans                 )              return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_entities_or_entities_pairs`

Occurrences: 7

Context: ...             if entities is None:                 batch_entities_or_entities_pairs = None             else:                 batch_en...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_entity_ids_pairs`

Occurrences: 4

Context: ...are_for_model(             input_ids,             batch_entity_ids_pairs=entity_ids,             batch_entity_token_spans_...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_entity_spans_or_entity_spans_pairs`

Occurrences: 7

Context: ...         if entity_spans is None:                 batch_entity_spans_or_entity_spans_pairs = None             else:                 batch_en...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_entity_token_spans_pairs`

Occurrences: 4

Context: ...   batch_entity_ids_pairs=entity_ids,             batch_entity_token_spans_pairs=entity_token_spans,             add_special_token...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_ids_pairs`

Occurrences: 3

Context: ...f _batch_prepare_for_model(         self,         batch_ids_pairs: list[tuple[list[int], None]],         batch_enti...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_outputs`

Occurrences: 18

Context: ...token_spans, second_entity_token_spans))          batch_outputs = self._batch_prepare_for_model(             inpu...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...oded_inputs, tensor_type=return_tensors)          batch_size = len(required_input)         if any(len(v) != ba...

[View in documentation](tokenization_luke.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 5

Context: ...ist, tuple)))          if is_batched:             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_luke.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_luke.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_luke.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_luke.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_luke.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_luke.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 3

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.build_inputs_with_special_tokens with Roberta->Luke, RoBERTa->LUKE     def build_i...

[View in documentation](tokenization_luke.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_luke.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_luke.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ... transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_luke.py_docs.md)

### `char_end`

Occurrences: 3

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_luke.py_docs.md)

### `char_start`

Occurrences: 3

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_luke.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_luke.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_luke.py_docs.md)

### `collate_fn`

Occurrences: 1

Context: ...     # We do this to allow using this method as a collate_fn function in PyTorch Dataloader         if isinsta...

[View in documentation](tokenization_luke.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...."""  import itertools import json import os from collections.abc import Mapping from functools import lru_cache fr...

[View in documentation](tokenization_luke.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ....tokenize(text, **kwargs)             return self.convert_tokens_to_ids(tokens)          def get_input_ids_and_entity_tok...

[View in documentation](tokenization_luke.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string with Roberta->Luke, RoBERTa->LUKE     def convert...

[View in documentation](tokenization_luke.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 3

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences with Roberta->Luke, RoBERTa->LUKE     def create_...

[View in documentation](tokenization_luke.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_luke.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_luke.py_docs.md)

### `encoded_inputs`

Occurrences: 104

Context: ...ttention_mask" in self.model_input_names          encoded_inputs = {}          # Compute the total size of the ret...

[View in documentation](tokenization_luke.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_luke.py_docs.md)

### `ent_id`

Occurrences: 4

Context: ...alid_entities = 0             valid_entity_ids = [ent_id for ent_id, span in zip(entity_ids, entity_token_...

[View in documentation](tokenization_luke.py_docs.md)

### `entities_or_entities_pairs`

Occurrences: 5

Context: ...es_or_entities_pairs is not None:                 entities_or_entities_pairs = batch_entities_or_entities_pairs[index]        ...

[View in documentation](tokenization_luke.py_docs.md)

### `entities_pair`

Occurrences: 20

Context: ...[EntityInput, list[EntityInput]]] = None,         entities_pair: Optional[Union[EntityInput, list[EntityInput]]] ...

[View in documentation](tokenization_luke.py_docs.md)

### `entities_provided`

Occurrences: 12

Context: ...ault: set to model specifics)         """         entities_provided = bool("entity_ids" in encoded_inputs)          #...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_attention_mask`

Occurrences: 9

Context: ...Ds?](../glossary#token-type-ids)              - **entity_attention_mask** -- List of indices specifying which entities sh...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_classification`

Occurrences: 6

Context: ...for which you want to prepare sequences. One of `"entity_classification"`,             `"entity_pair_classification"`, or...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_difference`

Occurrences: 13

Context: ...            if entities_provided:                 entity_difference = max_entity_length - len(encoded_inputs["entity_...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_end_positions`

Occurrences: 9

Context: ...k="entity_span_classification"`).             - **entity_end_positions** -- List of the end positions of entities in the...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_ids`

Occurrences: 29

Context: ...ks?](../glossary#attention-mask)              - **entity_ids** -- List of entity ids to be fed to a model.    ...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_mask_token`

Occurrences: 5

Context: ...[UNK]",         entity_pad_token="[PAD]",         entity_mask_token="[MASK]",         entity_mask2_token="[MASK2]",  ...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_mask_token_id`

Occurrences: 6

Context: ... self.entity_vocab[entity_pad_token]         self.entity_mask_token_id = self.entity_vocab[entity_mask_token]         se...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_pad_token`

Occurrences: 5

Context: ...ent2>",         entity_unk_token="[UNK]",         entity_pad_token="[PAD]",         entity_mask_token="[MASK]",     ...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_pad_token_id`

Occurrences: 3

Context: ... self.entity_vocab[entity_unk_token]         self.entity_pad_token_id = self.entity_vocab[entity_pad_token]         sel...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_pair_classification`

Occurrences: 7

Context: .... One of `"entity_classification"`,             `"entity_pair_classification"`, or `"entity_span_classification"`. If you spec...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_position_ids`

Occurrences: 10

Context: ...put IDs?](../glossary#input-ids)              - **entity_position_ids** -- List of entity positions in the input sequen...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_span_classification`

Occurrences: 9

Context: ...he word token sequence (when               `task="entity_span_classification"`).             - **entity_end_positions** -- Lis...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_spans`

Occurrences: 50

Context: ...nion[TextInput, list[TextInput]]] = None,         entity_spans: Optional[Union[EntitySpanInput, list[EntitySpanI...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_spans_or_entity_spans_pairs`

Occurrences: 5

Context: ...r_entity_spans_pairs is not None:                 entity_spans_or_entity_spans_pairs = batch_entity_spans_or_entity_spans_pairs[index]...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_spans_pair`

Occurrences: 21

Context: ...panInput, list[EntitySpanInput]]] = None,         entity_spans_pair: Optional[Union[EntitySpanInput, list[EntitySpanI...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_special_token`

Occurrences: 3

Context: ...ocab = json.load(entity_vocab_handle)         for entity_special_token in [entity_unk_token, entity_pad_token, entity_ma...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_start_positions`

Occurrences: 9

Context: ...ks?](../glossary#attention-mask)              - **entity_start_positions** -- List of the start positions of entities in t...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_token_end`

Occurrences: 7

Context: ...kens to input ids             entity_token_start, entity_token_end = first_entity_token_spans[0]             first_i...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_token_offset`

Occurrences: 3

Context: ...ype_ids_from_sequences(ids, pair_ids)             entity_token_offset = 1  # 1 * <s> token             pair_entity_toke...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_token_span_pairs`

Occurrences: 2

Context: ...h_outputs = {}         for input_ids, entity_ids, entity_token_span_pairs in zip(             batch_ids_pairs, batch_entity...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_token_spans`

Occurrences: 12

Context: ...   pair_entity_ids=second_entity_ids,             entity_token_spans=first_entity_token_spans,             pair_entity...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_token_start`

Occurrences: 7

Context: ...    # add special tokens to input ids             entity_token_start, entity_token_end = first_entity_token_spans[0]  ...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_token_type_ids`

Occurrences: 8

Context: ...t sequence to be fed to a model.              - **entity_token_type_ids** -- List of entity token type ids to be fed to a...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_unk_token`

Occurrences: 5

Context: ..."<ent>",         entity_token_2="<ent2>",         entity_unk_token="[UNK]",         entity_pad_token="[PAD]",       ...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_unk_token_id`

Occurrences: 3

Context: ...tity_vocab_file}."                 )         self.entity_unk_token_id = self.entity_vocab[entity_unk_token]         sel...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_vocab`

Occurrences: 11

Context: ...es_file": "merges.txt",     "entity_vocab_file": "entity_vocab.json", }   ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRIN...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_vocab_file`

Occurrences: 9

Context: ...ocab.json",     "merges_file": "merges.txt",     "entity_vocab_file": "entity_vocab.json", }   ENCODE_PLUS_ADDITIONAL...

[View in documentation](tokenization_luke.py_docs.md)

### `entity_vocab_handle`

Occurrences: 2

Context: ...with open(entity_vocab_file, encoding="utf-8") as entity_vocab_handle:             self.entity_vocab = json.load(entity...

[View in documentation](tokenization_luke.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_luke.py_docs.md)

### `filename_prefix`

Occurrences: 7

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_luke.py_docs.md)

### `final_entity_ids`

Occurrences: 2

Context: ...total_entity_len - max_entity_length              final_entity_ids = valid_entity_ids + valid_pair_entity_ids if val...

[View in documentation](tokenization_luke.py_docs.md)

### `first_element`

Occurrences: 10

Context: ... device the tensor may be on for PyTorch          first_element = required_input[0]         if isinstance(first_e...

[View in documentation](tokenization_luke.py_docs.md)

### `first_entity_ids`

Occurrences: 13

Context: ...   first_ids,             second_ids,             first_entity_ids,             second_entity_ids,             first...

[View in documentation](tokenization_luke.py_docs.md)

### `first_entity_token_spans`

Occurrences: 19

Context: ...y_ids,             second_entity_ids,             first_entity_token_spans,             second_entity_token_spans,         )...

[View in documentation](tokenization_luke.py_docs.md)

### `first_ids`

Occurrences: 25

Context: ...orted in this tokenizer.")          (             first_ids,             second_ids,             first_entity...

[View in documentation](tokenization_luke.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... LukeTokenizer      >>> tokenizer = LukeTokenizer.from_pretrained("studio-ousia/luke-base")     >>> tokenizer("Hell...

[View in documentation](tokenization_luke.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport os from collections.abc import Mapping from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_luke.py_docs.md)

### `get_input_ids`

Occurrences: 6

Context: ...[list, list, list, list, list, list]:         def get_input_ids(text):             tokens = self.tokenize(text, *...

[View in documentation](tokenization_luke.py_docs.md)

### `get_input_ids_and_entity_token_spans`

Occurrences: 6

Context: ...n self.convert_tokens_to_ids(tokens)          def get_input_ids_and_entity_token_spans(text, entity_spans):             if entity_spans ...

[View in documentation](tokenization_luke.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ings, is_torch_tensor, logging   logger = logging.get_logger(__name__)  EntitySpan = tuple[int, int] EntitySpa...

[View in documentation](tokenization_luke.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ... transformers.models.roberta.tokenization_roberta.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_luke.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 4

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask with Roberta->Luke, RoBERTa->LUKE     def get_spe...

[View in documentation](tokenization_luke.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.get_vocab with Roberta->Luke, RoBERTa->LUKE     def get_voc...

[View in documentation](tokenization_luke.py_docs.md)

### `head_span`

Occurrences: 1

Context: ...ices of an entity"                 )              head_span, tail_span = entity_spans             first_entit...

[View in documentation](tokenization_luke.py_docs.md)

### `head_token_span`

Occurrences: 7

Context: ...tity_token_spans(text, entity_spans)              head_token_span, tail_token_span = first_entity_token_spans      ...

[View in documentation](tokenization_luke.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_luke.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...ingle example) or `list[str]` (batch).")          is_batched = bool(isinstance(text, (list, tuple)))          ...

[View in documentation](tokenization_luke.py_docs.md)

### `is_split_into_words`

Occurrences: 14

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer will add a space before eac...

[View in documentation](tokenization_luke.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...y_obj, ) from ...utils import add_end_docstrings, is_torch_tensor, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_luke.py_docs.md)

### `is_valid_batch_text`

Occurrences: 2

Context: ...valid_single_text = isinstance(text, str)         is_valid_batch_text = isinstance(text, (list, tuple)) and (len(text) ...

[View in documentation](tokenization_luke.py_docs.md)

### `is_valid_batch_text_pair`

Occurrences: 2

Context: ...le_text_pair = isinstance(text_pair, str)         is_valid_batch_text_pair = isinstance(text_pair, (list, tuple)) and (     ...

[View in documentation](tokenization_luke.py_docs.md)

### `is_valid_single_text`

Occurrences: 2

Context: ...  # Input type checking for clearer error         is_valid_single_text = isinstance(text, str)         is_valid_batch_te...

[View in documentation](tokenization_luke.py_docs.md)

### `is_valid_single_text_pair`

Occurrences: 2

Context: ...ingle example) or `list[str]` (batch).")          is_valid_single_text_pair = isinstance(text_pair, str)         is_valid_bat...

[View in documentation](tokenization_luke.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...nse. """Tokenization classes for LUKE."""  import itertools import json import os from collections.abc import...

[View in documentation](tokenization_luke.py_docs.md)

### `json`

Occurrences: 7

Context: ...ion classes for LUKE."""  import itertools import json import os from collections.abc import Mapping fro...

[View in documentation](tokenization_luke.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_luke.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0          if return...

[View in documentation](tokenization_luke.py_docs.md)

### `longest_first`

Occurrences: 4

Context: ...of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised instead           ...

[View in documentation](tokenization_luke.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...lections.abc import Mapping from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](tokenization_luke.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_luke.py_docs.md)

### `max_entity_length`

Occurrences: 54

Context: ...reated based on the given entity span(s).         max_entity_length (`int`, *optional*, defaults to 32):             ...

[View in documentation](tokenization_luke.py_docs.md)

### `max_length`

Occurrences: 51

Context: ... -- List of overflowing tokens sequences (when a `max_length` is specified and               `return_overflowi...

[View in documentation](tokenization_luke.py_docs.md)

### `max_mention_length`

Occurrences: 9

Context: ...      The maximum length of `entity_ids`.         max_mention_length (`int`, *optional*, defaults to 30):             ...

[View in documentation](tokenization_luke.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_luke.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt",     "entity_vocab_file": "entity_...

[View in documentation](tokenization_luke.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_luke.py_docs.md)

### `model`

Occurrences: 24

Context: ...**input_ids** -- List of token ids to be fed to a model.                [What are input IDs?](../glossary...

[View in documentation](tokenization_luke.py_docs.md)

### `model_input_names`

Occurrences: 12

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_luke.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_luke.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_luke.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_luke.py_docs.md)

### `num_invalid_entities`

Occurrences: 5

Context: ...one:             total_entity_len = 0             num_invalid_entities = 0             valid_entity_ids = [ent_id for en...

[View in documentation](tokenization_luke.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_luke.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 2

Context: ...               pair_ids=pair_ids,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_luke.py_docs.md)

### `num_truncated_entities`

Occurrences: 1

Context: ...rflowing_entities                 encoded_inputs["num_truncated_entities"] = total_entity_len - max_entity_length         ...

[View in documentation](tokenization_luke.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_luke.py_docs.md)

### `numpy`

Occurrences: 4

Context: ..._cache from typing import Optional, Union  import numpy as np import regex as re  from ...tokenization_ut...

[View in documentation](tokenization_luke.py_docs.md)

### `only_first`

Occurrences: 1

Context: ..."                 "for instance `only_second` or `only_first`."             )          # Load from model defau...

[View in documentation](tokenization_luke.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...`longest_first`, "                 "for instance `only_second` or `only_first`."             )          # Load ...

[View in documentation](tokenization_luke.py_docs.md)

### `orig_split_char_position`

Occurrences: 2

Context: ...position in split_char_positions:                 orig_split_char_position = split_char_position                 if (       ...

[View in documentation](tokenization_luke.py_docs.md)

### `overflowing_entities`

Occurrences: 3

Context: ...         valid_entity_ids, valid_pair_entity_ids, overflowing_entities = self.truncate_sequences(                     va...

[View in documentation](tokenization_luke.py_docs.md)

### `overflowing_tokens`

Occurrences: 5

Context: ...k="entity_span_classification"`).             - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_luke.py_docs.md)

### `pad_to_max_length`

Occurrences: 1

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_luke.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 36

Context: ...split_into_words: Optional[bool] = False,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_luke.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_luke.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...er level (with         `self.padding_side`, `self.pad_token_id` and `self.pad_token_type_id`) .. note:: If the `...

[View in documentation](tokenization_luke.py_docs.md)

### `pad_token_type_id`

Occurrences: 1

Context: ...self.padding_side`, `self.pad_token_id` and `self.pad_token_type_id`) .. note:: If the `encoded_inputs` passed       ...

[View in documentation](tokenization_luke.py_docs.md)

### `padding_side`

Occurrences: 35

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_luke.py_docs.md)

### `padding_strategy`

Occurrences: 22

Context: ...         add_special_tokens: bool = True,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_luke.py_docs.md)

### `pair_entity_ids`

Occurrences: 7

Context: ...         entity_ids=first_entity_ids,             pair_entity_ids=second_entity_ids,             entity_token_spans...

[View in documentation](tokenization_luke.py_docs.md)

### `pair_entity_token_offset`

Occurrences: 3

Context: ...ity_token_offset = 1  # 1 * <s> token             pair_entity_token_offset = len(ids) + 3  # 1 * <s> token & 2 * <sep> token...

[View in documentation](tokenization_luke.py_docs.md)

### `pair_entity_token_spans`

Occurrences: 6

Context: ...token_spans=first_entity_token_spans,             pair_entity_token_spans=second_entity_token_spans,             add_specia...

[View in documentation](tokenization_luke.py_docs.md)

### `pair_ids`

Occurrences: 18

Context: ...are_for_model(             first_ids,             pair_ids=second_ids,             entity_ids=first_entity_i...

[View in documentation](tokenization_luke.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...            end += offset                         position_ids = list(range(start, end))[: self.max_mention_leng...

[View in documentation](tokenization_luke.py_docs.md)

### `prepare_for_model`

Occurrences: 5

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_luke.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.prepare_for_tokenization with Roberta->Luke, RoBERTa->LUKE     def prepare...

[View in documentation](tokenization_luke.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...       return_tensors=return_tensors,             prepend_batch_axis=True,             return_attention_mask=return_at...

[View in documentation](tokenization_luke.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_luke.py_docs.md)

### `regex`

Occurrences: 1

Context: ...import Optional, Union  import numpy as np import regex as re  from ...tokenization_utils import PreTrain...

[View in documentation](tokenization_luke.py_docs.md)

### `required_input`

Occurrences: 11

Context: ...t(encoded_inputs.keys())}"             )          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_attention_mask`

Occurrences: 39

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_length`

Occurrences: 18

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_offsets_mapping`

Occurrences: 11

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_outputs`

Occurrences: 3

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_luke.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 21

Context: ...n masks?](../glossary#attention-mask)             return_overflowing_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 18

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_tensors`

Occurrences: 28

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_luke.py_docs.md)

### `return_token_type_ids`

Occurrences: 24

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_luke.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...urn encoded_inputs      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_luke.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ng_side))          return encoded_inputs      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_luke.py_docs.md)

### `second_entity_ids`

Occurrences: 10

Context: ...nd_ids,             first_entity_ids,             second_entity_ids,             first_entity_token_spans,           ...

[View in documentation](tokenization_luke.py_docs.md)

### `second_entity_token_spans`

Occurrences: 9

Context: ...            first_entity_token_spans,             second_entity_token_spans,         ) = self._create_input_sequence(        ...

[View in documentation](tokenization_luke.py_docs.md)

### `second_ids`

Occurrences: 10

Context: ....")          (             first_ids,             second_ids,             first_entity_ids,             second...

[View in documentation](tokenization_luke.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_luke.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_luke.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_luke.py_docs.md)

### `special_token_id`

Occurrences: 3

Context: ...      for (entity_token_start, entity_token_end), special_token_id in token_span_with_special_token_ids:            ...

[View in documentation](tokenization_luke.py_docs.md)

### `special_tokens_mask`

Occurrences: 9

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_luke.py_docs.md)

### `split_char_position`

Occurrences: 8

Context: ...         char_pos2token_pos = {}              for split_char_position in split_char_positions:                 orig_spl...

[View in documentation](tokenization_luke.py_docs.md)

### `split_char_positions`

Occurrences: 2

Context: ...n_spans = [None] * len(entity_spans)              split_char_positions = sorted(frozenset(itertools.chain(*entity_spans)...

[View in documentation](tokenization_luke.py_docs.md)

### `tail_span`

Occurrences: 1

Context: ...entity"                 )              head_span, tail_span = entity_spans             first_entity_ids = [se...

[View in documentation](tokenization_luke.py_docs.md)

### `tail_token_span`

Occurrences: 7

Context: ...text, entity_spans)              head_token_span, tail_token_span = first_entity_token_spans             token_span...

[View in documentation](tokenization_luke.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_luke.py_docs.md)

### `text_or_text_pair`

Occurrences: 4

Context: ...       entity_token_spans = []         for index, text_or_text_pair in enumerate(batch_text_or_text_pairs):          ...

[View in documentation](tokenization_luke.py_docs.md)

### `text_pair`

Occurrences: 23

Context: ... text: Union[TextInput, list[TextInput]],         text_pair: Optional[Union[TextInput, list[TextInput]]] = No...

[View in documentation](tokenization_luke.py_docs.md)

### `to_py_obj`

Occurrences: 2

Context: ...t,     TextInputPair,     TruncationStrategy,     to_py_obj, ) from ...utils import add_end_docstrings, is_to...

[View in documentation](tokenization_luke.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_luke.py_docs.md)

### `token_span_with_special_token_ids`

Occurrences: 3

Context: ...token_span = first_entity_token_spans             token_span_with_special_token_ids = [                 (head_token_span, self.additi...

[View in documentation](tokenization_luke.py_docs.md)

### `token_spans`

Occurrences: 3

Context: ...        entity_end_positions = []             for token_spans, offset in (                 (valid_entity_token_...

[View in documentation](tokenization_luke.py_docs.md)

### `token_type_ids`

Occurrences: 15

Context: ...put IDs?](../glossary#input-ids)              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_luke.py_docs.md)

### `tokenization_roberta`

Occurrences: 13

Context: ...u_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """ ...

[View in documentation](tokenization_luke.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...n  import numpy as np import regex as re  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_luke.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     AddedTo...

[View in documentation](tokenization_luke.py_docs.md)

### `total_entity_len`

Occurrences: 6

Context: ...h          if entity_ids is not None:             total_entity_len = 0             num_invalid_entities = 0         ...

[View in documentation](tokenization_luke.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...total size of the returned word encodings         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers`

Occurrences: 18

Context: ...urn_length=True`)  """   @lru_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unic...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...f.encoder.get(self.unk_token))      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token with Roberta->Luke, RoBERTa->LUKE     def _conver...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id`

Occurrences: 1

Context: ... "))         return bpe_tokens      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id with Roberta->Luke, RoBERTa->LUKE     def _conver...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._tokenize`

Occurrences: 1

Context: ...en] = word         return word      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._tokenize with Roberta->Luke, RoBERTa->LUKE     def _tokeni...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.bpe`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.bpe with Roberta->Luke, RoBERTa->LUKE     def bpe(sel...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...lf.errors)         return text      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.build_inputs_with_special_tokens with Roberta->Luke, RoBERTa->LUKE     def build_i...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...return self.decoder.get(index)      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string with Roberta->Luke, RoBERTa->LUKE     def convert...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences with Roberta->Luke, RoBERTa->LUKE     def create_...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ... sep + sep + token_ids_1 + sep      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask with Roberta->Luke, RoBERTa->LUKE     def get_spe...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_vocab`

Occurrences: 1

Context: ...      return len(self.encoder)      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_vocab with Roberta->Luke, RoBERTa->LUKE     def get_voc...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.prepare_for_tokenization`

Occurrences: 1

Context: ...sep + token_ids_1 + sep) * [0]      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.prepare_for_tokenization with Roberta->Luke, RoBERTa->LUKE     def prepare...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size with Roberta->Luke, RoBERTa->LUKE     def vocab_s...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.bytes_to_unicode`

Occurrences: 1

Context: ...urn_length=True`)  """   @lru_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_luke.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.get_pairs`

Occurrences: 1

Context: ... cs]     return dict(zip(bs, cs))   # Copied from transformers.models.roberta.tokenization_roberta.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_luke.py_docs.md)

### `truncate_sequences`

Occurrences: 2

Context: ...         ids, pair_ids, overflowing_tokens = self.truncate_sequences(                 ids,                 pair_ids=pa...

[View in documentation](tokenization_luke.py_docs.md)

### `truncation_strategy`

Occurrences: 18

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_luke.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port Mapping from functools import lru_cache from typing import Optional, Union  import numpy as np import...

[View in documentation](tokenization_luke.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_luke.py_docs.md)

### `valid_entity_ids`

Occurrences: 8

Context: ...             num_invalid_entities = 0             valid_entity_ids = [ent_id for ent_id, span in zip(entity_ids, ent...

[View in documentation](tokenization_luke.py_docs.md)

### `valid_entity_token_spans`

Occurrences: 4

Context: ..._token_spans) if span[1] <= len(ids)]             valid_entity_token_spans = [span for span in entity_token_spans if span[1]...

[View in documentation](tokenization_luke.py_docs.md)

### `valid_pair_entity_ids`

Occurrences: 9

Context: ...(entity_ids) - len(valid_entity_ids)              valid_pair_entity_ids, valid_pair_entity_token_spans = None, None      ...

[View in documentation](tokenization_luke.py_docs.md)

### `valid_pair_entity_token_spans`

Occurrences: 6

Context: ...d_entity_ids)              valid_pair_entity_ids, valid_pair_entity_token_spans = None, None             if pair_entity_ids is no...

[View in documentation](tokenization_luke.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...yInput = list[Entity]  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_luke.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_luke.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_luke.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.vocab_size with Roberta->Luke, RoBERTa->LUKE     def vocab_s...

[View in documentation](tokenization_luke.py_docs.md)

