# Keywords: tokenization_mluke.py

**File**: `src/transformers/models/mluke/tokenization_mluke.py`
**Keywords extracted**: 254

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...ls_base import (     ENCODE_KWARGS_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     Padding...

[View in documentation](tokenization_mluke.py_docs.md)

### `BatchEncoding`

Occurrences: 21

Context: ...     ENCODE_KWARGS_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PaddingStrategy,     Tenso...

[View in documentation](tokenization_mluke.py_docs.md)

### `EncodedInput`

Occurrences: 5

Context: ...DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     PaddingStrategy,     TensorType,     TextInp...

[View in documentation](tokenization_mluke.py_docs.md)

### `EntityInput`

Occurrences: 13

Context: ...] EntitySpanInput = list[EntitySpan] Entity = str EntityInput = list[Entity]  SPIECE_UNDERLINE = "▁"  VOCAB_FIL...

[View in documentation](tokenization_mluke.py_docs.md)

### `EntitySpan`

Occurrences: 2

Context: ...requires   logger = logging.get_logger(__name__)  EntitySpan = tuple[int, int] EntitySpanInput = list[EntitySp...

[View in documentation](tokenization_mluke.py_docs.md)

### `EntitySpanInput`

Occurrences: 13

Context: ...et_logger(__name__)  EntitySpan = tuple[int, int] EntitySpanInput = list[EntitySpan] Entity = str EntityInput = lis...

[View in documentation](tokenization_mluke.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2021 Studio Ousia and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_mluke.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...ids_to_tokens[index]         return self.sp_model.IdToPiece(index - self.fairseq_offset)      def convert_tok...

[View in documentation](tokenization_mluke.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...sor(**self.sp_model_kwargs)         self.sp_model.LoadFromSerializedProto(self.sp_model_proto)      @add_end_docstrings(ENC...

[View in documentation](tokenization_mluke.py_docs.md)

### `LukeTokenizer`

Occurrences: 10

Context: ...""     Adapted from [`XLMRobertaTokenizer`] and [`LukeTokenizer`]. Based on     [SentencePiece](https://github.co...

[View in documentation](tokenization_mluke.py_docs.md)

### `MLukeTokenizer`

Occurrences: 2

Context: ...""   @requires(backends=("sentencepiece",)) class MLukeTokenizer(PreTrainedTokenizer):     """     Adapted from [`...

[View in documentation](tokenization_mluke.py_docs.md)

### `Mapping`

Occurrences: 2

Context: ...import json import os from collections.abc import Mapping from shutil import copyfile from typing import An...

[View in documentation](tokenization_mluke.py_docs.md)

### `NotImplementedError`

Occurrences: 5

Context: ...      Python's tokenizer, this method will raise `NotImplementedError`.             return_length  (`bool`, *optional*,...

[View in documentation](tokenization_mluke.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...turn encoded_inputs          # If we have PyTorch/NumPy tensors/arrays as inputs, we cast them as python ...

[View in documentation](tokenization_mluke.py_docs.md)

### `PaddingStrategy`

Occurrences: 24

Context: ...edToken,     BatchEncoding,     EncodedInput,     PaddingStrategy,     TensorType,     TextInput,     TextInputPair...

[View in documentation](tokenization_mluke.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...kens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need to return unknown token if...

[View in documentation](tokenization_mluke.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...cepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import (     ENCO...

[View in documentation](tokenization_mluke.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...ly available on fast tokenizers inheriting from [`PreTrainedTokenizerFast`], if using                 Python's tokenizer, t...

[View in documentation](tokenization_mluke.py_docs.md)

### `PyTorch`

Occurrences: 8

Context: ... passed         are dictionary of numpy arrays or PyTorch tensors  the result will use the same type unless...

[View in documentation](tokenization_mluke.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...aTokenizer`] and [`LukeTokenizer`]. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_mluke.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `TensorType`

Occurrences: 7

Context: ...oding,     EncodedInput,     PaddingStrategy,     TensorType,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_mluke.py_docs.md)

### `TextInput`

Occurrences: 10

Context: ...edInput,     PaddingStrategy,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy,     t...

[View in documentation](tokenization_mluke.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...ddingStrategy,     TensorType,     TextInput,     TextInputPair,     TruncationStrategy,     to_py_obj, ) from .....

[View in documentation](tokenization_mluke.py_docs.md)

### `TruncationStrategy`

Occurrences: 12

Context: ...TensorType,     TextInput,     TextInputPair,     TruncationStrategy,     to_py_obj, ) from ...utils import add_end_do...

[View in documentation](tokenization_mluke.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...isinstance(entity_spans, list):             raise TypeError("entity_spans should be given as a list")        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `ValueError`

Occurrences: 18

Context: ...n not in self.entity_vocab:                 raise ValueError(                     f"Specified entity special t...

[View in documentation](tokenization_mluke.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...rmers.models.luke.tokenization_luke.LukeTokenizer.__call__     def __call__(         self,         text: Uni...

[View in documentation](tokenization_mluke.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_mluke.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_mluke.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...rmers.models.luke.tokenization_luke.LukeTokenizer._batch_encode_plus     def _batch_encode_plus(         self,        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 3

Context: ...ntity_token_spans))          batch_outputs = self._batch_prepare_for_model(             input_ids,             batch_entity_...

[View in documentation](tokenization_mluke.py_docs.md)

### `_check_entity_input_format`

Occurrences: 4

Context: ...rmers.models.luke.tokenization_luke.LukeTokenizer._check_entity_input_format     def _check_entity_input_format(self, entities...

[View in documentation](tokenization_mluke.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_mluke.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...erta.tokenization_xlm_roberta.XLMRobertaTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `_create_input_sequence`

Occurrences: 4

Context: ...      second_entity_token_spans,         ) = self._create_input_sequence(             text=text,             text_pair=tex...

[View in documentation](tokenization_mluke.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...rmers.models.luke.tokenization_luke.LukeTokenizer._encode_plus     def _encode_plus(         self,         text:...

[View in documentation](tokenization_mluke.py_docs.md)

### `_pad`

Occurrences: 4

Context: ...(list, tuple)):             encoded_inputs = self._pad(                 encoded_inputs,                 ...

[View in documentation](tokenization_mluke.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...erta.tokenization_xlm_roberta.XLMRobertaTokenizer._tokenize     def _tokenize(self, text: str) -> list[str]: ...

[View in documentation](tokenization_mluke.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...onStrategy,     to_py_obj, ) from ...utils import add_end_docstrings, is_torch_tensor, logging from ...utils.import_ut...

[View in documentation](tokenization_mluke.py_docs.md)

### `add_special_tokens`

Occurrences: 22

Context: ...ying               regular sequence tokens (when `add_special_tokens=True` and `return_special_tokens_mask=True`).    ...

[View in documentation](tokenization_mluke.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_mluke.py_docs.md)

### `additional_special_tokens`

Occurrences: 6

Context: ...is set to `"entity_pair_classification"`.         additional_special_tokens (`list[str]`, *optional*, defaults to `["<s>NOTUS...

[View in documentation](tokenization_mluke.py_docs.md)

### `additional_special_tokens_ids`

Occurrences: 4

Context: ...             first_ids[:entity_token_end] + [self.additional_special_tokens_ids[0]] + first_ids[entity_token_end:]             ) ...

[View in documentation](tokenization_mluke.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_mluke.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...Ds?](../glossary#token-type-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_mluke.py_docs.md)

### `attribute`

Occurrences: 5

Context: ...enizer's default, defined by the `return_outputs` attribute.                  [What are token type IDs?](../g...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ..._spans                 )              return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_entities_or_entities_pairs`

Occurrences: 7

Context: ...             if entities is None:                 batch_entities_or_entities_pairs = None             else:                 batch_en...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_entity_ids_pairs`

Occurrences: 4

Context: ...are_for_model(             input_ids,             batch_entity_ids_pairs=entity_ids,             batch_entity_token_spans_...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_entity_spans_or_entity_spans_pairs`

Occurrences: 7

Context: ...         if entity_spans is None:                 batch_entity_spans_or_entity_spans_pairs = None             else:                 batch_en...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_entity_token_spans_pairs`

Occurrences: 4

Context: ...   batch_entity_ids_pairs=entity_ids,             batch_entity_token_spans_pairs=entity_token_spans,             add_special_token...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_ids_pairs`

Occurrences: 3

Context: ...f _batch_prepare_for_model(         self,         batch_ids_pairs: list[tuple[list[int], None]],         batch_enti...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_outputs`

Occurrences: 18

Context: ...token_spans, second_entity_token_spans))          batch_outputs = self._batch_prepare_for_model(             inpu...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...oded_inputs, tensor_type=return_tensors)          batch_size = len(required_input)         if any(len(v) != ba...

[View in documentation](tokenization_mluke.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 5

Context: ...ist, tuple)))          if is_batched:             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_mluke.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...      Path to the entity vocabulary file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 3

Context: ...f add_special_tokens:             sequence = self.build_inputs_with_special_tokens(ids, pair_ids)             token_type_ids = self....

[View in documentation](tokenization_mluke.py_docs.md)

### `char_end`

Occurrences: 3

Context: ...           Whether or not to return `(char_start, char_end)` for each token.                  This is only a...

[View in documentation](tokenization_mluke.py_docs.md)

### `char_start`

Occurrences: 3

Context: ...lse`):                 Whether or not to return `(char_start, char_end)` for each token.                  This...

[View in documentation](tokenization_mluke.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_mluke.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_mluke.py_docs.md)

### `collate_fn`

Occurrences: 1

Context: ...     # We do this to allow using this method as a collate_fn function in PyTorch Dataloader         if isinsta...

[View in documentation](tokenization_mluke.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...."""  import itertools import json import os from collections.abc import Mapping from shutil import copyfile from t...

[View in documentation](tokenization_mluke.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_mluke.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab     def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_mluke.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ....tokenize(text, **kwargs)             return self.convert_tokens_to_ids(tokens)          def get_input_ids_and_entity_tok...

[View in documentation](tokenization_mluke.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...l.IdToPiece(index - self.fairseq_offset)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_mluke.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...collections.abc import Mapping from shutil import copyfile from typing import Any, Optional, Union  import n...

[View in documentation](tokenization_mluke.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 3

Context: ...(ids, pair_ids)             token_type_ids = self.create_token_type_ids_from_sequences(ids, pair_ids)             entity_token_offset = ...

[View in documentation](tokenization_mluke.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_mluke.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_mluke.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_mluke.py_docs.md)

### `encoded_inputs`

Occurrences: 104

Context: ...ttention_mask" in self.model_input_names          encoded_inputs = {}          # Compute the total size of the ret...

[View in documentation](tokenization_mluke.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...umps(self.entity_vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return out_vocab_file, en...

[View in documentation](tokenization_mluke.py_docs.md)

### `ent_id`

Occurrences: 4

Context: ...alid_entities = 0             valid_entity_ids = [ent_id for ent_id, span in zip(entity_ids, entity_token_...

[View in documentation](tokenization_mluke.py_docs.md)

### `entities_or_entities_pairs`

Occurrences: 5

Context: ...es_or_entities_pairs is not None:                 entities_or_entities_pairs = batch_entities_or_entities_pairs[index]        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entities_pair`

Occurrences: 20

Context: ...[EntityInput, list[EntityInput]]] = None,         entities_pair: Optional[Union[EntityInput, list[EntityInput]]] ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entities_provided`

Occurrences: 12

Context: ...ault: set to model specifics)         """         entities_provided = bool("entity_ids" in encoded_inputs)          #...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_attention_mask`

Occurrences: 8

Context: ...Ds?](../glossary#token-type-ids)              - **entity_attention_mask** -- List of indices specifying which entities sh...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_classification`

Occurrences: 6

Context: ...for which you want to prepare sequences. One of `"entity_classification"`,             `"entity_pair_classification"`, or...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_difference`

Occurrences: 13

Context: ...            if entities_provided:                 entity_difference = max_entity_length - len(encoded_inputs["entity_...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_end_positions`

Occurrences: 9

Context: ...k="entity_span_classification"`).             - **entity_end_positions** -- List of the end positions of entities in the...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_ids`

Occurrences: 28

Context: ...ks?](../glossary#attention-mask)              - **entity_ids** -- List of entity ids to be fed to a model.    ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_mask_token`

Occurrences: 5

Context: ...[UNK]",         entity_pad_token="[PAD]",         entity_mask_token="[MASK]",         entity_mask2_token="[MASK2]",  ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_mask_token_id`

Occurrences: 6

Context: ... self.entity_vocab[entity_pad_token]         self.entity_mask_token_id = self.entity_vocab[entity_mask_token]         se...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_pad_token`

Occurrences: 5

Context: ...ent2>",         entity_unk_token="[UNK]",         entity_pad_token="[PAD]",         entity_mask_token="[MASK]",     ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_pad_token_id`

Occurrences: 3

Context: ... self.entity_vocab[entity_unk_token]         self.entity_pad_token_id = self.entity_vocab[entity_pad_token]         sel...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_pair_classification`

Occurrences: 7

Context: .... One of `"entity_classification"`,             `"entity_pair_classification"`, or `"entity_span_classification"`. If you spec...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_position_ids`

Occurrences: 9

Context: ...put IDs?](../glossary#input-ids)              - **entity_position_ids** -- List of entity positions in the input sequen...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_span_classification`

Occurrences: 9

Context: ...he word token sequence (when               `task="entity_span_classification"`).             - **entity_end_positions** -- Lis...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_spans`

Occurrences: 50

Context: ...nion[TextInput, list[TextInput]]] = None,         entity_spans: Optional[Union[EntitySpanInput, list[EntitySpanI...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_spans_or_entity_spans_pairs`

Occurrences: 5

Context: ...r_entity_spans_pairs is not None:                 entity_spans_or_entity_spans_pairs = batch_entity_spans_or_entity_spans_pairs[index]...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_spans_pair`

Occurrences: 21

Context: ...panInput, list[EntitySpanInput]]] = None,         entity_spans_pair: Optional[Union[EntitySpanInput, list[EntitySpanI...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_special_token`

Occurrences: 3

Context: ...ocab = json.load(entity_vocab_handle)         for entity_special_token in [entity_unk_token, entity_pad_token, entity_ma...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_start_positions`

Occurrences: 9

Context: ...ks?](../glossary#attention-mask)              - **entity_start_positions** -- List of the start positions of entities in t...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_token_end`

Occurrences: 7

Context: ...kens to input ids             entity_token_start, entity_token_end = first_entity_token_spans[0]             first_i...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_token_offset`

Occurrences: 3

Context: ...ype_ids_from_sequences(ids, pair_ids)             entity_token_offset = 1  # 1 * <s> token             pair_entity_toke...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_token_span_pairs`

Occurrences: 2

Context: ...h_outputs = {}         for input_ids, entity_ids, entity_token_span_pairs in zip(             batch_ids_pairs, batch_entity...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_token_spans`

Occurrences: 12

Context: ...   pair_entity_ids=second_entity_ids,             entity_token_spans=first_entity_token_spans,             pair_entity...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_token_start`

Occurrences: 7

Context: ...    # add special tokens to input ids             entity_token_start, entity_token_end = first_entity_token_spans[0]  ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_token_type_ids`

Occurrences: 7

Context: ...t sequence to be fed to a model.              - **entity_token_type_ids** -- List of entity token type ids to be fed to a...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_unk_token`

Occurrences: 5

Context: ..."<ent>",         entity_token_2="<ent2>",         entity_unk_token="[UNK]",         entity_pad_token="[PAD]",       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_unk_token_id`

Occurrences: 3

Context: ...tity_vocab_file}."                 )         self.entity_unk_token_id = self.entity_vocab[entity_unk_token]         sel...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_vocab`

Occurrences: 11

Context: ... "sentencepiece.bpe.model", "entity_vocab_file": "entity_vocab.json"}   ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING ...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_vocab_file`

Occurrences: 9

Context: ...AMES = {"vocab_file": "sentencepiece.bpe.model", "entity_vocab_file": "entity_vocab.json"}   ENCODE_PLUS_ADDITIONAL_K...

[View in documentation](tokenization_mluke.py_docs.md)

### `entity_vocab_handle`

Occurrences: 2

Context: ...with open(entity_vocab_file, encoding="utf-8") as entity_vocab_handle:             self.entity_vocab = json.load(entity...

[View in documentation](tokenization_mluke.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `fairseq_ids_to_tokens`

Occurrences: 3

Context: ...self.sp_model) + self.fairseq_offset         self.fairseq_ids_to_tokens = {v: k for k, v in self.fairseq_tokens_to_ids.it...

[View in documentation](tokenization_mluke.py_docs.md)

### `fairseq_offset`

Occurrences: 5

Context: ...ocab and position 3 in the spm vocab         self.fairseq_offset = 1          self.fairseq_tokens_to_ids["<mask>"]...

[View in documentation](tokenization_mluke.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 5

Context: ...o-id alignment for the first 4 token         self.fairseq_tokens_to_ids = {"<s>": 0, "<pad>": 1, "</s>": 2, "<unk>": 3}  ...

[View in documentation](tokenization_mluke.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str, str]:       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `final_entity_ids`

Occurrences: 2

Context: ...total_entity_len - max_entity_length              final_entity_ids = valid_entity_ids + valid_pair_entity_ids if val...

[View in documentation](tokenization_mluke.py_docs.md)

### `first_element`

Occurrences: 10

Context: ... device the tensor may be on for PyTorch          first_element = required_input[0]         if isinstance(first_e...

[View in documentation](tokenization_mluke.py_docs.md)

### `first_entity_ids`

Occurrences: 13

Context: ...   first_ids,             second_ids,             first_entity_ids,             second_entity_ids,             first...

[View in documentation](tokenization_mluke.py_docs.md)

### `first_entity_token_spans`

Occurrences: 19

Context: ...y_ids,             second_entity_ids,             first_entity_token_spans,             second_entity_token_spans,         )...

[View in documentation](tokenization_mluke.py_docs.md)

### `first_ids`

Occurrences: 25

Context: ...orted in this tokenizer.")          (             first_ids,             second_ids,             first_entity...

[View in documentation](tokenization_mluke.py_docs.md)

### `get_input_ids`

Occurrences: 6

Context: ...[list, list, list, list, list, list]:         def get_input_ids(text):             tokens = self.tokenize(text, *...

[View in documentation](tokenization_mluke.py_docs.md)

### `get_input_ids_and_entity_token_spans`

Occurrences: 6

Context: ...n self.convert_tokens_to_ids(tokens)          def get_input_ids_and_entity_token_spans(text, entity_spans):             if entity_spans ...

[View in documentation](tokenization_mluke.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  EntitySpan = tuple[int, int] EntitySpa...

[View in documentation](tokenization_mluke.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 4

Context: ...     encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(ids, pair_ids)             else:                 ...

[View in documentation](tokenization_mluke.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...erta.tokenization_xlm_roberta.XLMRobertaTokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_mluke.py_docs.md)

### `head_span`

Occurrences: 1

Context: ...ices of an entity"                 )              head_span, tail_span = entity_spans             first_entit...

[View in documentation](tokenization_mluke.py_docs.md)

### `head_token_span`

Occurrences: 7

Context: ...tity_token_spans(text, entity_spans)              head_token_span, tail_token_span = first_entity_token_spans      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ocstrings, is_torch_tensor, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_mluke.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...ingle example) or `list[str]` (batch).")          is_batched = bool(isinstance(text, (list, tuple)))          ...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_split_into_words`

Occurrences: 11

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: Optional[bool] = False,         pad_to_multiple_...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...y_obj, ) from ...utils import add_end_docstrings, is_torch_tensor, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_valid_batch_text`

Occurrences: 2

Context: ...valid_single_text = isinstance(text, str)         is_valid_batch_text = isinstance(text, (list, tuple)) and (len(text) ...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_valid_batch_text_pair`

Occurrences: 2

Context: ...le_text_pair = isinstance(text_pair, str)         is_valid_batch_text_pair = isinstance(text_pair, (list, tuple)) and (     ...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_valid_single_text`

Occurrences: 2

Context: ...  # Input type checking for clearer error         is_valid_single_text = isinstance(text, str)         is_valid_batch_te...

[View in documentation](tokenization_mluke.py_docs.md)

### `is_valid_single_text_pair`

Occurrences: 2

Context: ...ingle example) or `list[str]` (batch).")          is_valid_single_text_pair = isinstance(text_pair, str)         is_valid_bat...

[View in documentation](tokenization_mluke.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...nse """Tokenization classes for mLUKE."""  import itertools import json import os from collections.abc import...

[View in documentation](tokenization_mluke.py_docs.md)

### `json`

Occurrences: 4

Context: ...on classes for mLUKE."""  import itertools import json import os from collections.abc import Mapping fro...

[View in documentation](tokenization_mluke.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_mluke.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0          if return...

[View in documentation](tokenization_mluke.py_docs.md)

### `longest_first`

Occurrences: 4

Context: ...of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised instead           ...

[View in documentation](tokenization_mluke.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_mluke.py_docs.md)

### `max_entity_length`

Occurrences: 55

Context: ...reated based on the given entity span(s).         max_entity_length (`int`, *optional*, defaults to 32):             ...

[View in documentation](tokenization_mluke.py_docs.md)

### `max_length`

Occurrences: 51

Context: ... -- List of overflowing tokens sequences (when a `max_length` is specified and               `return_overflowi...

[View in documentation](tokenization_mluke.py_docs.md)

### `max_mention_length`

Occurrences: 10

Context: ...      The maximum length of `entity_ids`.         max_mention_length (`int`, *optional*, defaults to 30):             ...

[View in documentation](tokenization_mluke.py_docs.md)

### `model`

Occurrences: 24

Context: ...B_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "entity_vocab_file": "entity_vocab.json"}   ENC...

[View in documentation](tokenization_mluke.py_docs.md)

### `model_input_names`

Occurrences: 12

Context: ...r               if *"token_type_ids"* is in `self.model_input_names`).                [What are token type IDs?](../g...

[View in documentation](tokenization_mluke.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_mluke.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_mluke.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_mluke.py_docs.md)

### `num_invalid_entities`

Occurrences: 5

Context: ...one:             total_entity_len = 0             num_invalid_entities = 0             valid_entity_ids = [ent_id for en...

[View in documentation](tokenization_mluke.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_mluke.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 2

Context: ...               pair_ids=pair_ids,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_mluke.py_docs.md)

### `num_truncated_entities`

Occurrences: 1

Context: ...rflowing_entities                 encoded_inputs["num_truncated_entities"] = total_entity_len - max_entity_length         ...

[View in documentation](tokenization_mluke.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_mluke.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...e from typing import Any, Optional, Union  import numpy as np import sentencepiece as spm  from ...tokeni...

[View in documentation](tokenization_mluke.py_docs.md)

### `only_first`

Occurrences: 1

Context: ..."                 "for instance `only_second` or `only_first`."             )          # Load from model defau...

[View in documentation](tokenization_mluke.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...`longest_first`, "                 "for instance `only_second` or `only_first`."             )          # Load ...

[View in documentation](tokenization_mluke.py_docs.md)

### `orig_split_char_position`

Occurrences: 2

Context: ...position in split_char_positions:                 orig_split_char_position = split_char_position                 if (       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_mluke.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...es here         return self.sp_model.encode(text, out_type=str)      # Copied from transformers.models.xlm_r...

[View in documentation](tokenization_mluke.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...ould be a directory")             return          out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_mluke.py_docs.md)

### `overflowing_entities`

Occurrences: 3

Context: ...         valid_entity_ids, valid_pair_entity_ids, overflowing_entities = self.truncate_sequences(                     va...

[View in documentation](tokenization_mluke.py_docs.md)

### `overflowing_tokens`

Occurrences: 5

Context: ...k="entity_span_classification"`).             - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_mluke.py_docs.md)

### `pad_to_max_length`

Occurrences: 1

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_mluke.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 36

Context: ...split_into_words: Optional[bool] = False,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_mluke.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...er level (with         `self.padding_side`, `self.pad_token_id` and `self.pad_token_type_id`) .. note:: If the `...

[View in documentation](tokenization_mluke.py_docs.md)

### `pad_token_type_id`

Occurrences: 1

Context: ...self.padding_side`, `self.pad_token_id` and `self.pad_token_type_id`) .. note:: If the `encoded_inputs` passed       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `padding_side`

Occurrences: 35

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_mluke.py_docs.md)

### `padding_strategy`

Occurrences: 22

Context: ...         add_special_tokens: bool = True,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_mluke.py_docs.md)

### `pair_entity_ids`

Occurrences: 7

Context: ...         entity_ids=first_entity_ids,             pair_entity_ids=second_entity_ids,             entity_token_spans...

[View in documentation](tokenization_mluke.py_docs.md)

### `pair_entity_token_offset`

Occurrences: 3

Context: ...ity_token_offset = 1  # 1 * <s> token             pair_entity_token_offset = len(ids) + 3  # 1 * <s> token & 2 * <sep> token...

[View in documentation](tokenization_mluke.py_docs.md)

### `pair_entity_token_spans`

Occurrences: 6

Context: ...token_spans=first_entity_token_spans,             pair_entity_token_spans=second_entity_token_spans,             add_specia...

[View in documentation](tokenization_mluke.py_docs.md)

### `pair_ids`

Occurrences: 18

Context: ...are_for_model(             first_ids,             pair_ids=second_ids,             entity_ids=first_entity_i...

[View in documentation](tokenization_mluke.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...            end += offset                         position_ids = list(range(start, end))[: self.max_mention_leng...

[View in documentation](tokenization_mluke.py_docs.md)

### `prepare_for_model`

Occurrences: 6

Context: ..._pair,             **kwargs,         )          # prepare_for_model will create the attention_mask and token_type_ids...

[View in documentation](tokenization_mluke.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...       return_tensors=return_tensors,             prepend_batch_axis=True,             return_attention_mask=return_at...

[View in documentation](tokenization_mluke.py_docs.md)

### `required_input`

Occurrences: 11

Context: ...t(encoded_inputs.keys())}"             )          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `requires`

Occurrences: 2

Context: ...tensor, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  EntitySp...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_attention_mask`

Occurrences: 39

Context: ...ype IDs?](../glossary#token-type-ids)             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_length`

Occurrences: 18

Context: ...hod will raise `NotImplementedError`.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_offsets_mapping`

Occurrences: 11

Context: ...turn special tokens mask information.             return_offsets_mapping (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_outputs`

Occurrences: 3

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are token type...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 21

Context: ...n masks?](../glossary#attention-mask)             return_overflowing_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 18

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_tensors`

Occurrences: 28

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `return_token_type_ids`

Occurrences: 24

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             return_token_type_ids (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_mluke.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...urn encoded_inputs      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_mluke.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ng_side))          return encoded_inputs      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_mluke.py_docs.md)

### `second_entity_ids`

Occurrences: 10

Context: ...nd_ids,             first_entity_ids,             second_entity_ids,             first_entity_token_spans,           ...

[View in documentation](tokenization_mluke.py_docs.md)

### `second_entity_token_spans`

Occurrences: 9

Context: ...            first_entity_token_spans,             second_entity_token_spans,         ) = self._create_input_sequence(        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `second_ids`

Occurrences: 10

Context: ....")          (             first_ids,             second_ids,             first_entity_ids,             second...

[View in documentation](tokenization_mluke.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...t Any, Optional, Union  import numpy as np import sentencepiece as spm  from ...tokenization_utils import PreTrai...

[View in documentation](tokenization_mluke.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_mluke.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_mluke.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      def __setstate__(self...

[View in documentation](tokenization_mluke.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...mport os from collections.abc import Mapping from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_mluke.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...  f.write(json.dumps(self.entity_vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return...

[View in documentation](tokenization_mluke.py_docs.md)

### `sp_model`

Occurrences: 13

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_mluke.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...nal special tokens used by the tokenizer.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_mluke.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `special_token_id`

Occurrences: 3

Context: ...      for (entity_token_start, entity_token_end), special_token_id in token_span_with_special_token_ids:            ...

[View in documentation](tokenization_mluke.py_docs.md)

### `special_tokens_mask`

Occurrences: 9

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_mluke.py_docs.md)

### `split_char_position`

Occurrences: 8

Context: ...         char_pos2token_pos = {}              for split_char_position in split_char_positions:                 orig_spl...

[View in documentation](tokenization_mluke.py_docs.md)

### `split_char_positions`

Occurrences: 2

Context: ...n_spans = [None] * len(entity_spans)              split_char_positions = sorted(frozenset(itertools.chain(*entity_spans)...

[View in documentation](tokenization_mluke.py_docs.md)

### `spm_id`

Occurrences: 3

Context: ... return self.fairseq_tokens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need ...

[View in documentation](tokenization_mluke.py_docs.md)

### `tail_span`

Occurrences: 1

Context: ...entity"                 )              head_span, tail_span = entity_spans             first_entity_ids = [se...

[View in documentation](tokenization_mluke.py_docs.md)

### `tail_token_span`

Occurrences: 7

Context: ...text, entity_spans)              head_token_span, tail_token_span = first_entity_token_spans             token_span...

[View in documentation](tokenization_mluke.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_mluke.py_docs.md)

### `text_or_text_pair`

Occurrences: 4

Context: ...       entity_token_spans = []         for index, text_or_text_pair in enumerate(batch_text_or_text_pairs):          ...

[View in documentation](tokenization_mluke.py_docs.md)

### `text_pair`

Occurrences: 23

Context: ... text: Union[TextInput, list[TextInput]],         text_pair: Optional[Union[TextInput, list[TextInput]]] = No...

[View in documentation](tokenization_mluke.py_docs.md)

### `to_py_obj`

Occurrences: 2

Context: ...t,     TextInputPair,     TruncationStrategy,     to_py_obj, ) from ...utils import add_end_docstrings, is_to...

[View in documentation](tokenization_mluke.py_docs.md)

### `token_span_with_special_token_ids`

Occurrences: 3

Context: ...token_span = first_entity_token_spans             token_span_with_special_token_ids = [                 (head_token_span, self.additi...

[View in documentation](tokenization_mluke.py_docs.md)

### `token_spans`

Occurrences: 3

Context: ...        entity_end_positions = []             for token_spans, offset in (                 (valid_entity_token_...

[View in documentation](tokenization_mluke.py_docs.md)

### `token_type_ids`

Occurrences: 15

Context: ...put IDs?](../glossary#input-ids)              - **token_type_ids** -- List of token type ids to be fed to a model ...

[View in documentation](tokenization_mluke.py_docs.md)

### `tokenization_luke`

Occurrences: 9

Context: ...TRING)     # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer.__call__     def __call__(         ...

[View in documentation](tokenization_mluke.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... numpy as np import sentencepiece as spm  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](tokenization_mluke.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     AddedTo...

[View in documentation](tokenization_mluke.py_docs.md)

### `tokenization_xlm_roberta`

Occurrences: 7

Context: ...    # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.vocab_size     def vocab_size...

[View in documentation](tokenization_mluke.py_docs.md)

### `total_entity_len`

Occurrences: 6

Context: ...h          if entity_ids is not None:             total_entity_len = 0             num_invalid_entities = 0         ...

[View in documentation](tokenization_mluke.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...total size of the returned word encodings         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer.__call__`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer.__call__     def __call__(         self,         text: Uni...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer._batch_encode_plus`

Occurrences: 1

Context: ...    verbose=verbose,         )      # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer._batch_encode_plus     def _batch_encode_plus(         self,        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer._batch_prepare_for_model`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer._batch_prepare_for_model     def _batch_prepare_for_model(         self,  ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer._check_entity_input_format`

Occurrences: 1

Context: ...n BatchEncoding(batch_outputs)      # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer._check_entity_input_format     def _check_entity_input_format(self, entities...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer._create_input_sequence`

Occurrences: 1

Context: ...pans must be the same length")      # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer._create_input_sequence     def _create_input_sequence(         self,    ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer._encode_plus`

Occurrences: 1

Context: ...       **kwargs,             )      # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer._encode_plus     def _encode_plus(         self,         text:...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer._pad`

Occurrences: 1

Context: ...s, tensor_type=return_tensors)      # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer.pad`

Occurrences: 1

Context: ...          return batch_outputs      # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer.pad     def pad(         self,         encoded_inputs...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.luke.tokenization_luke.LukeTokenizer.prepare_for_model`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.luke.tokenization_luke.LukeTokenizer.prepare_for_model     def prepare_for_model(         self,         ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer._convert_token_to_id`

Occurrences: 1

Context: ...del.encode(text, out_type=str)      # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer._tokenize`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer._tokenize     def _tokenize(self, text: str) -> list[str]: ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ..._vocab_file, entity_vocab_file      # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ... sep + sep + token_ids_1 + sep      # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.get_vocab`

Occurrences: 1

Context: ...et + 1  # Add the <mask> token      # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_mluke.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.vocab_size`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_mluke.py_docs.md)

### `truncate_sequences`

Occurrences: 2

Context: ...         ids, pair_ids, overflowing_tokens = self.truncate_sequences(                 ids,                 pair_ids=pa...

[View in documentation](tokenization_mluke.py_docs.md)

### `truncation_strategy`

Occurrences: 18

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_mluke.py_docs.md)

### `typing`

Occurrences: 1

Context: ...c import Mapping from shutil import copyfile from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](tokenization_mluke.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... spm_id + self.fairseq_offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `valid_entity_ids`

Occurrences: 8

Context: ...             num_invalid_entities = 0             valid_entity_ids = [ent_id for ent_id, span in zip(entity_ids, ent...

[View in documentation](tokenization_mluke.py_docs.md)

### `valid_entity_token_spans`

Occurrences: 4

Context: ..._token_spans) if span[1] <= len(ids)]             valid_entity_token_spans = [span for span in entity_token_spans if span[1]...

[View in documentation](tokenization_mluke.py_docs.md)

### `valid_pair_entity_ids`

Occurrences: 9

Context: ...(entity_ids) - len(valid_entity_ids)              valid_pair_entity_ids, valid_pair_entity_token_spans = None, None      ...

[View in documentation](tokenization_mluke.py_docs.md)

### `valid_pair_entity_token_spans`

Occurrences: 6

Context: ...d_entity_ids)              valid_pair_entity_ids, valid_pair_entity_token_spans = None, None             if pair_entity_ids is no...

[View in documentation](tokenization_mluke.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ...y]  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "entity_vocab_file":...

[View in documentation](tokenization_mluke.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_mluke.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...erta.tokenization_xlm_roberta.XLMRobertaTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_mluke.py_docs.md)

### `xlm_roberta`

Occurrences: 7

Context: ...  @property     # Copied from transformers.models.xlm_roberta.tokenization_xlm_roberta.XLMRobertaTokenizer.voca...

[View in documentation](tokenization_mluke.py_docs.md)

