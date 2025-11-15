# Keywords: tokenization_mistral_common.py

**File**: `src/transformers/tokenization_mistral_common.py`
**Keywords extracted**: 235

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 1

Context: ....from_pretrained`.")          # Handle kwargs and AutoTokenizer case         ignore_subset = {"_from_auto", "trus...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `BatchEncoding`

Occurrences: 23

Context: ... (     LARGE_INTEGER,     VERY_LARGE_INTEGER,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Pre...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...hutil import warnings from collections.abc import Callable, Mapping, Sized from enum import Enum from pathli...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `ChatCompletionRequest`

Occurrences: 2

Context: ...m mistral_common.protocol.instruct.request import ChatCompletionRequest     from mistral_common.protocol.instruct.validat...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `EncodedInput`

Occurrences: 10

Context: ...R,     VERY_LARGE_INTEGER,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     PreTrainedTokenizerBa...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `Enum`

Occurrences: 3

Context: ... import Callable, Mapping, Sized from enum import Enum from pathlib import Path from typing import Any, ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `GitHub`

Occurrences: 2

Context: ...lass, please open an issue on the [mistral-common GitHub repository](https://github.com/mistralai/mistral-...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Mistral AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...ch_available():                             raise ImportError(                                 "Unable to conve...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...en_token2id_nospecial[piece_bytes]         except KeyError:             piece_str = piece_bytes.decode("utf-...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `MistralCommonTokenizer`

Occurrences: 55

Context: ..."   @requires(backends=("mistral-common",)) class MistralCommonTokenizer(PushToHubMixin):     """     Class to wrap `mistr...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `MistralTokenizer`

Occurrences: 7

Context: ...m mistral_common.tokens.tokenizers.mistral import MistralTokenizer     from mistral_common.tokens.tokenizers.tekken ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `MistralTokenizerType`

Occurrences: 9

Context: ...he inputs (when `return_length=True`) """   class MistralTokenizerType(str, Enum):     """Enum for the different type of...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `MultiModalVersion`

Occurrences: 2

Context: ...rom mistral_common.tokens.tokenizers.image import MultiModalVersion     from mistral_common.tokens.tokenizers.mistral...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...ensors is not None:                         raise NotImplementedError(                             "When passing audio ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...turn encoded_inputs          # If we have PyTorch/NumPy tensors/arrays as inputs, we cast them as python ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PaddingStrategy`

Occurrences: 38

Context: ...ncationStrategy, ) from transformers.utils import PaddingStrategy, TensorType, add_end_docstrings, logging, to_py_o...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `Path`

Occurrences: 10

Context: ..., Sized from enum import Enum from pathlib import Path from typing import Any, Optional, Union, overload...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PathLike`

Occurrences: 8

Context: ...      self,         tokenizer_path: Union[str, os.PathLike, Path],         mode: ValidationMode = Validation...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PreTokenizedInput`

Occurrences: 2

Context: ...INTEGER,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     PreTrainedTokenizerBase,     TextInput,     ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 12

Context: ...ing,     EncodedInput,     PreTokenizedInput,     PreTrainedTokenizerBase,     TextInput,     TruncationStrategy, ) from tr...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PretrainedTokenizerBase`

Occurrences: 1

Context: ...es. This will use the underlying                 `PretrainedTokenizerBase.build_inputs_with_special_tokens` function, which...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PushToHubMixin`

Occurrences: 2

Context: ...s_torch_tensor from transformers.utils.hub import PushToHubMixin from transformers.utils.import_utils import is_mi...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `PyTorch`

Occurrences: 12

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects. """  ENCODE_PLUS_ADDITION...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `SpecialTokenPolicy`

Occurrences: 3

Context: ...from mistral_common.tokens.tokenizers.base import SpecialTokenPolicy, TokenizerVersion     from mistral_common.tokens....

[View in documentation](tokenization_mistral_common.py_docs.md)

### `Tekkenizer`

Occurrences: 4

Context: ...om mistral_common.tokens.tokenizers.tekken import Tekkenizer     from mistral_common.tokens.tokenizers.utils i...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `TensorType`

Occurrences: 11

Context: ...) from transformers.utils import PaddingStrategy, TensorType, add_end_docstrings, logging, to_py_obj from tran...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `TextInput`

Occurrences: 8

Context: ...eTokenizedInput,     PreTrainedTokenizerBase,     TextInput,     TruncationStrategy, ) from transformers.util...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `TokenizerVersion`

Occurrences: 2

Context: ...tokens.tokenizers.base import SpecialTokenPolicy, TokenizerVersion     from mistral_common.tokens.tokenizers.image i...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `TruncationStrategy`

Occurrences: 32

Context: ...,     PreTrainedTokenizerBase,     TextInput,     TruncationStrategy, ) from transformers.utils import PaddingStrategy...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...t isinstance(truncation, bool):             raise TypeError("`truncation` must be a boolean for `apply_chat_t...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `ValidationMode`

Occurrences: 9

Context: ...mistral_common.protocol.instruct.validator import ValidationMode     from mistral_common.tokens.tokenizers.base im...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `ValueError`

Occurrences: 39

Context: ...         """         if kwargs:             raise ValueError(f"Kwargs {list(kwargs.keys())} are not supported ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `__call__`

Occurrences: 8

Context: ...list of messages.     - [`~MistralCommonTokenizer.__call__`]: Tokenize a string or a list of strings.     - ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...left"     truncation_side: str = "right"      def __init__(         self,         tokenizer_path: Union[str,...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...  )         return self._cache_get_vocab      def __len__(self):         """         Size of the full vocab...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_all_special_ids`

Occurrences: 2

Context: ...     return BatchEncoding(batch_outputs)      def _all_special_ids(self) -> set[int]:         if self._tokenizer_typ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...,             verbose=verbose,         )      def _batch_encode_plus(         self,         batch_text: Union[        ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...get_input_ids(ids))          batch_outputs = self._batch_prepare_for_model(             input_ids,             add_special_t...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...verbose,         )          encoded_inputs = self._encode_plus(             text,             add_special_tokens...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_get_padding_truncation_strategies`

Occurrences: 5

Context: ...rategy, truncation_strategy, max_length, _ = self._get_padding_truncation_strategies(             padding=padding,             truncat...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_is_control_token`

Occurrences: 2

Context: ...          for seq in sequences         ]      def _is_control_token(self, token_id: int) -> bool:         if self._to...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...tralCommonTokenizer`."             )          def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_maybe_adapt_message`

Occurrences: 2

Context: ...age` instead."                     )          def _maybe_adapt_message(message: dict[str, Any]) -> None:             """...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_pad`

Occurrences: 3

Context: ... truncation_strategy, max_length, kwargs      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_piece_to_id`

Occurrences: 3

Context: ...             self._cache_get_vocab = {token: self._piece_to_id(token, False) for token in vocab}             # O...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_tekken_piece_to_id`

Occurrences: 2

Context: ...  return tokens[0]         return tokens      def _tekken_piece_to_id(self, piece: str, warn: bool) -> int:         tek...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `_text_to_ids`

Occurrences: 4

Context: ...        return ids[0]         return ids      def _text_to_ids(self, text: TextInput, add_special_tokens: bool) ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...formers.utils import PaddingStrategy, TensorType, add_end_docstrings, logging, to_py_obj from transformers.utils.gener...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `add_generation_prompt`

Occurrences: 6

Context: ...onal[list[Union[dict, Callable]]] = None,         add_generation_prompt: bool = False,         continue_final_message: bo...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `add_special_tokens`

Occurrences: 29

Context: ...e__)   ENCODE_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `all_special_ids`

Occurrences: 2

Context: ...r` and should be `False`."             )          all_special_ids = self._all_special_ids()  # cache the ids       ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...elf, token_ids_0: list, token_ids_1: None = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `apply_chat_template`

Occurrences: 7

Context: ... the same length.     - [`~MistralCommonTokenizer.apply_chat_template`]: Apply a chat template to a list of messages.  ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `as_uri`

Occurrences: 1

Context: ...          maybe_path = Path(maybe_path).resolve().as_uri()                         image_content = maybe_p...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...put IDs?](../glossary#input-ids)              - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `attribute`

Occurrences: 11

Context: ...           Default value is picked from the class attribute of the same name.             return_tensors (`st...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `audio_array`

Occurrences: 1

Context: ...zed_request.images)             audios.extend([el.audio_array for el in tokenized_request.audios])          if ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `audio_data`

Occurrences: 2

Context: ... maybe_url or maybe_path:                         audio_data = load_audio_as(maybe_url or maybe_path, return_f...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `audio_url`

Occurrences: 2

Context: ...              normalized_content.append({"type": "audio_url", "audio_url": {"url": maybe_base64}})           ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ..., overload  import numpy as np  from transformers.audio_utils import load_audio_as from transformers.tokenizati...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...gers to a string.     - [`~MistralCommonTokenizer.batch_decode`]: Decode a batch of list of integers to a list o...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `batch_ids`

Occurrences: 3

Context: ...f _batch_prepare_for_model(         self,         batch_ids: list[Union[PreTokenizedInput, list[int]]],      ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `batch_outputs`

Occurrences: 18

Context: ...    input_ids.append(get_input_ids(ids))          batch_outputs = self._batch_prepare_for_model(             inpu...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...oded_inputs, tensor_type=return_tensors)          batch_size = len(required_input)         assert all(len(v) =...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `batch_text`

Occurrences: 3

Context: ...    def _batch_encode_plus(         self,         batch_text: Union[             list[TextInput],             ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `bos_id`

Occurrences: 1

Context: ...eturn self.tokenizer.instruct_tokenizer.tokenizer.bos_id      @property     def eos_token_id(self) -> int:...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...tokenizer.tokenizer.pad_id      @property     def bos_token(self) -> str:         """         String associat...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...nal[dict[str, int]] = None      @property     def bos_token_id(self) -> int:         """         Id of the begin...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...derlying                 `PretrainedTokenizerBase.build_inputs_with_special_tokens` function, which defines which tokens are        ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `cache_dir`

Occurrences: 4

Context: ...de: ValidationMode = ValidationMode.test,         cache_dir: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `chat_request`

Occurrences: 2

Context: ...            messages.append(message)              chat_request = ChatCompletionRequest.from_openai(             ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `chat_templating`

Occurrences: 1

Context: ...(https://huggingface.co/docs/transformers/main/en/chat_templating#automated-function-conversion-for-tool-use)      ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...         decoded_string = PreTrainedTokenizerBase.clean_up_tokenization(decoded_string)          # in the specific case o...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 18

Context: ..._input_names: Optional[list[str]] = None,         clean_up_tokenization_spaces: bool = False,         **kwargs,     ):         "...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `cleanup_tokenization_spaces`

Occurrences: 2

Context: ....model_max_length = model_max_length         self.cleanup_tokenization_spaces = clean_up_tokenization_spaces         self.depre...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `collate_fn`

Occurrences: 1

Context: ...     # We do this to allow using this method as a collate_fn function in PyTorch Dataloader         if isinsta...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...t os import re import shutil import warnings from collections.abc import Callable, Mapping, Sized from enum import ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...token: Optional[Union[str, bool]] = None,         commit_message: Optional[str] = None,         repo_id: Optional[...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `content_type`

Occurrences: 4

Context: ...or content in maybe_list_content:                 content_type = content.get("type", None)                 if no...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `continue_final_message`

Occurrences: 9

Context: ...     add_generation_prompt: bool = False,         continue_final_message: bool = False,         tokenize: bool = True,    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 9

Context: ...list of integers.     - [`~MistralCommonTokenizer.convert_ids_to_tokens`]: Convert a list of integers to a list of tokens...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ... list of strings.     - [`~MistralCommonTokenizer.convert_tokens_to_ids`]: Convert a list of tokens to a list of integers...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `decode`

Occurrences: 9

Context: ...list of integers.     - [`~MistralCommonTokenizer.decode`]: Decode a list of integers to a string.     - [...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `decoded_string`

Occurrences: 6

Context: ...cial_tokens else SpecialTokenPolicy.KEEP          decoded_string = self.tokenizer.decode(token_ids, special_token_...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `deprecation_warnings`

Occurrences: 7

Context: ...paces = clean_up_tokenization_spaces         self.deprecation_warnings = {}  # Use to store when we have already noticed...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `do_not_pad`

Occurrences: 3

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `do_not_truncate`

Occurrences: 3

Context: ...t is not provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `download_tokenizer_from_hf_hub`

Occurrences: 2

Context: ...rom mistral_common.tokens.tokenizers.utils import download_tokenizer_from_hf_hub   if is_torch_available():     import torch   log...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `encode`

Occurrences: 11

Context: ...o the same token.     - [`~MistralCommonTokenizer.encode`]: Encode a string to a list of integers.     - [...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `encode_chat_completion`

Occurrences: 1

Context: ...)              tokenized_request = self.tokenizer.encode_chat_completion(chat_request)             if tokenize:           ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...okens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `encoded_inputs`

Occurrences: 52

Context: ...,             verbose=verbose,         )          encoded_inputs = self._encode_plus(             text,           ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `enum`

Occurrences: 1

Context: ...lections.abc import Callable, Mapping, Sized from enum import Enum from pathlib import Path from typing ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `eos_id`

Occurrences: 1

Context: ...eturn self.tokenizer.instruct_tokenizer.tokenizer.eos_id      @property     def unk_token_id(self) -> int:...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ..._tokens(self.bos_token_id)      @property     def eos_token(self) -> str:         """         String associat...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...tokenizer.tokenizer.bos_id      @property     def eos_token_id(self) -> int:         """         Id of the end o...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `error_msg`

Occurrences: 2

Context: ... or 'right'.")              else:                 error_msg = (                     f"We need to remove {num_...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ctory)         save_directory.mkdir(parents=True, exist_ok=True)          shutil.copy(self._tokenizer_path, ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `file_name`

Occurrences: 3

Context: ...   pathlib_repo_file = Path(path)                 file_name = pathlib_repo_file.name                 suffix =...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ...ganization=organization             )             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `first_element`

Occurrences: 10

Context: ... device the tensor may be on for PyTorch          first_element = required_input[0]         if isinstance(first_e...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `force_download`

Occurrences: 4

Context: ...Optional[Union[str, os.PathLike]] = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `force_mono`

Occurrences: 1

Context: ...as(maybe_url or maybe_path, return_format="dict", force_mono=True)                         normalized_content....

[View in documentation](tokenization_mistral_common.py_docs.md)

### `from_file`

Occurrences: 1

Context: ...lf.tokenizer: MistralTokenizer = MistralTokenizer.from_file(str(self._tokenizer_path), mode=mode)         sel...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...  )                          pixel_values = torch.from_numpy(np.stack(images))                     elif return...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `from_openai`

Occurrences: 1

Context: ...             chat_request = ChatCompletionRequest.from_openai(                 messages=messages,              ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ... list of strings.     - [`~MistralCommonTokenizer.from_pretrained`]: Download and cache a pretrained tokenizer from...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `get_input_ids`

Occurrences: 4

Context: ... bool = True,     ) -> BatchEncoding:         def get_input_ids(text):             if isinstance(text, str):     ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   ENCODE_KWARGS_DOCSTRING = r"""       ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...okenize a string.     - [`~MistralCommonTokenizer.get_special_tokens_mask`]: Get the special tokens mask for a list of toke...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...izerBase` class:      - [`~MistralCommonTokenizer.get_vocab`]: Returns the vocabulary as a dictionary of toke...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `id_to_piece`

Occurrences: 1

Context: ...ppend(self.tokenizer.instruct_tokenizer.tokenizer.id_to_piece(token_id))          if one_token:             if ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `ignore_subset`

Occurrences: 3

Context: ...   # Handle kwargs and AutoTokenizer case         ignore_subset = {"_from_auto", "trust_remote_code"}         if ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `image_content`

Occurrences: 4

Context: ...            if maybe_url:                         image_content = maybe_url                     elif maybe_path: ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `image_url`

Occurrences: 2

Context: ...              normalized_content.append({"type": "image_url", "image_url": {"url": image_content}})          ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...hub import PushToHubMixin from transformers.utils.import_utils import is_mistral_common_available, is_torch_avai...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `init_inputs`

Occurrences: 3

Context: ...l_name_or_path: Union[str, os.PathLike],         *init_inputs,         mode: ValidationMode = ValidationMode.te...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `input_audio`

Occurrences: 2

Context: ...              normalized_content.append({"type": "input_audio", "input_audio": audio_data})                    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `instruct_tokenizer`

Occurrences: 15

Context: ...e.tekken             if isinstance(self.tokenizer.instruct_tokenizer.tokenizer, Tekkenizer)             else MistralTo...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `instruct_versions`

Occurrences: 2

Context: ...= []             tokenizer_file: str              instruct_versions = list(TokenizerVersion.__members__)             ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `is_batched`

Occurrences: 5

Context: ...         conversations = conversation             is_batched = True         else:             conversations = ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `is_mistral_common_available`

Occurrences: 2

Context: ...Mixin from transformers.utils.import_utils import is_mistral_common_available, is_torch_available, requires   if is_mistral_com...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...alues of pairs are returned as `None`.     - The `is_split_into_words` argument is not supported.     - The `return_tok...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ....import_utils import is_mistral_common_available, is_torch_available, requires   if is_mistral_common_available():    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ... to_py_obj from transformers.utils.generic import is_torch_tensor from transformers.utils.hub import PushToHubMixin...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `last_message`

Occurrences: 2

Context: ...or conversation in conversations:                 last_message = conversation[-1]                 if last_messag...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `len_ids`

Occurrences: 4

Context: ...,             verbose=verbose,         )          len_ids = len(ids)          # Load from model defaults   ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `load_audio_as`

Occurrences: 2

Context: ...numpy as np  from transformers.audio_utils import load_audio_as from transformers.tokenization_utils_base import ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `local_files_only`

Occurrences: 4

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: Optional[Union[str,...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `longest_first`

Occurrences: 7

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `max_length`

Occurrences: 93

Context: ...       sequence is provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ...        value stored for the associated model in `max_model_input_sizes` (see above). If no value is provided, will      ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `maybe_list_content`

Occurrences: 4

Context: ...essage, dict):                 return             maybe_list_content: Optional[Union[str, list[dict[str, Union[str, di...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `maybe_path`

Occurrences: 9

Context: ...nal[str] = content.get("url")                     maybe_path: Optional[str] = content.get("path")             ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `maybe_url`

Occurrences: 6

Context: ...elif content_type == "image":                     maybe_url: Optional[str] = content.get("url")              ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `method`

Occurrences: 13

Context: ...        **kwargs: passed to the `self.tokenize()` method          Return:             [`BatchEncoding`]: A...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common`

Occurrences: 8

Context: ...ires   if is_mistral_common_available():     from mistral_common.protocol.instruct.request import ChatCompletionRe...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.protocol.instruct.request`

Occurrences: 1

Context: ...ires   if is_mistral_common_available():     from mistral_common.protocol.instruct.request import ChatCompletionRequest     from mistral_com...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.protocol.instruct.validator`

Occurrences: 1

Context: ...uct.request import ChatCompletionRequest     from mistral_common.protocol.instruct.validator import ValidationMode     from mistral_common.tok...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.tokens.tokenizers.base`

Occurrences: 1

Context: ...instruct.validator import ValidationMode     from mistral_common.tokens.tokenizers.base import SpecialTokenPolicy, TokenizerVersion     f...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.tokens.tokenizers.image`

Occurrences: 1

Context: ...ort SpecialTokenPolicy, TokenizerVersion     from mistral_common.tokens.tokenizers.image import MultiModalVersion     from mistral_common....

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.tokens.tokenizers.mistral`

Occurrences: 2

Context: ...okenizers.image import MultiModalVersion     from mistral_common.tokens.tokenizers.mistral import MistralTokenizer     from mistral_common.t...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.tokens.tokenizers.tekken`

Occurrences: 1

Context: ...kenizers.mistral import MistralTokenizer     from mistral_common.tokens.tokenizers.tekken import Tekkenizer     from mistral_common.tokens....

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mistral_common.tokens.tokenizers.utils`

Occurrences: 1

Context: ...kens.tokenizers.tekken import Tekkenizer     from mistral_common.tokens.tokenizers.utils import download_tokenizer_from_hf_hub   if is_tor...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `mm_versions`

Occurrences: 2

Context: ... = list(TokenizerVersion.__members__)             mm_versions = list(MultiModalVersion.__members__) + [""]  # a...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `model`

Occurrences: 58

Context: ...                  acceptable input length for the model if that argument is not provided.                ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `model_input_names`

Occurrences: 26

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names`).                [What are attention masks?](../...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `model_max_length`

Occurrences: 11

Context: ...de: ValidationMode = ValidationMode.test,         model_max_length: int = VERY_LARGE_INTEGER,         padding_side: ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...e_pretrained`] method, e.g.,                   `./my_model_directory/`.             mode (`ValidationMode`, *optional*...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `n_words`

Occurrences: 1

Context: ...eturn self.tokenizer.instruct_tokenizer.tokenizer.n_words      def get_vocab(self) -> dict[str, int]:      ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `normalized_content`

Occurrences: 6

Context: ...ontent, str):                 return              normalized_content: list[dict[str, Union[str, dict[str, Any]]]] = []...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `num_special_tokens`

Occurrences: 2

Context: ..._id < self.tokenizer.instruct_tokenizer.tokenizer.num_special_tokens         else:             raise ValueError(f"Unkn...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 9

Context: ...e_sequences(                 ids,                 num_tokens_to_remove=len_ids - max_length,                 truncation_...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `num_truncated_tokens`

Occurrences: 2

Context: ...return_overflowing_tokens=True`).             - **num_truncated_tokens** -- Number of tokens truncated (when a `max_leng...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ing import Any, Optional, Union, overload  import numpy as np  from transformers.audio_utils import load_...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `one_token`

Occurrences: 6

Context: ..."""          if isinstance(ids, int):             one_token = True             ids = [ids]         else:     ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `only_first`

Occurrences: 1

Context: ...eError(                     "Truncation strategy `only_first` and `only_second` are not supported by `MistralC...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...           "Truncation strategy `only_first` and `only_second` are not supported by `MistralCommonTokenizer`." ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `overflowing_tokens`

Occurrences: 9

Context: ...ks?](../glossary#attention-mask)              - **overflowing_tokens** -- List of overflowing tokens sequences (when a...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pad_id`

Occurrences: 1

Context: ...eturn self.tokenizer.instruct_tokenizer.tokenizer.pad_id      @property     def bos_token(self) -> str:   ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 46

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pad_token`

Occurrences: 5

Context: ..._tokens(self.unk_token_id)      @property     def pad_token(self) -> str:         """         String associat...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...tokenizer.tokenizer.unk_id      @property     def pad_token_id(self) -> int:         """         Id of the paddi...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `padding_side`

Occurrences: 49

Context: ...ity                 `>= 7.5` (Volta).             padding_side (`str`, *optional*):                 The side on ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `padding_strategy`

Occurrences: 39

Context: ....encode` does not support `text_pair`.")          padding_strategy, truncation_strategy, max_length, _ = self._get_p...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pair_ids`

Occurrences: 8

Context: ...el(         self,         ids: list[int],         pair_ids: None = None,         add_special_tokens: bool = ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...llable, Mapping, Sized from enum import Enum from pathlib import Path from typing import Any, Optional, Uni...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pathlib_repo_file`

Occurrences: 3

Context: ...r(pretrained_model_name_or_path):                 pathlib_repo_file = Path(path)                 file_name = pathlib_...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `piece_bytes`

Occurrences: 4

Context: ...zer, Tekkenizer), type(tekken_tokenizer)          piece_bytes = piece.encode("utf-8")         shift = tekken_to...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `piece_str`

Occurrences: 3

Context: ...piece_bytes]         except KeyError:             piece_str = piece_bytes.decode("utf-8")             if piec...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ...elf.tokenizer.instruct_tokenizer.tokenizer._model.piece_to_id(piece)         elif self._tokenizer_type == Mistr...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ... image, its pixel values will be returned in the `pixel_values` key.             kwargs (additional keyword argu...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `prepare_for_model`

Occurrences: 6

Context: ...a list of tokens.     - [`~MistralCommonTokenizer.prepare_for_model`]: Prepare a list of inputs for the model.     - ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...       return_tensors=return_tensors,             prepend_batch_axis=True,             return_attention_mask=return_at...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 8

Context: ...hod     def from_pretrained(         cls,         pretrained_model_name_or_path: Union[str, os.PathLike],         *init_inputs,  ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...ed` class method.     - [`~MistralCommonTokenizer.push_to_hub`]: Upload tokenizer to the Hugging Face model hub...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `repo_id`

Occurrences: 9

Context: ...= download_tokenizer_from_hf_hub(                 repo_id=pretrained_model_name_or_path,                 ca...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `repo_url`

Occurrences: 4

Context: ...,         private: Optional[bool] = None,         repo_url: Optional[str] = None,         organization: Opti...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `required_input`

Occurrences: 18

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_attention_mask`

Occurrences: 38

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             return_attention_mask (`bool`, *optional*):                 Whether to ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ... Optional[Union[str, TensorType]] = None,         return_dict: bool = True,         **kwargs,     ) -> Union[st...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_format`

Occurrences: 1

Context: ...dio_data = load_audio_as(maybe_url or maybe_path, return_format="dict", force_mono=True)                         ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_length`

Occurrences: 19

Context: ...turn special tokens mask information.             return_length  (`bool`, *optional*, defaults to `False`):      ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_outputs`

Occurrences: 2

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are attention ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 21

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 19

Context: ...     of returning overflowing tokens.             return_special_tokens_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_tensors`

Occurrences: 43

Context: ...the class attribute of the same name.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...into_words` argument is not supported.     - The `return_token_type_ids` argument is not supported.     - It is not possi...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `save_directory`

Occurrences: 11

Context: ...)      def save_pretrained(         self,         save_directory: Union[str, os.PathLike, Path],         push_to_h...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ... local directory.     - [`~MistralCommonTokenizer.save_pretrained`]: Save a tokenizer to a directory, so it can be ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `sentencepiece_suffixes`

Occurrences: 2

Context: ...bers__) + [""]  # allow no mm version             sentencepiece_suffixes = [f".model.{v}{m}" for v in instruct_versions fo...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `set_kwargs`

Occurrences: 2

Context: ..., "trust_remote_code"}         if kwargs and not (set_kwargs := set(kwargs.keys())).issubset(ignore_subset):  ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ns under the License.  import os import re import shutil import warnings from collections.abc import Calla...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `skip_special_tokens`

Occurrences: 14

Context: ..., list[int], np.ndarray, "torch.Tensor"],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `special_token_policy`

Occurrences: 3

Context: ...        token_ids = to_py_obj(token_ids)          special_token_policy = SpecialTokenPolicy.IGNORE if skip_special_token...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `special_tokens_mask`

Occurrences: 11

Context: ...return_overflowing_tokens=True`).             - **special_tokens_mask** -- List of 0s and 1s, with 1 specifying added s...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tekken_tokenizer`

Occurrences: 8

Context: ..._id(self, piece: str, warn: bool) -> int:         tekken_tokenizer = self.tokenizer.instruct_tokenizer.tokenizer    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `text_pair`

Occurrences: 8

Context: ...    text: Union[TextInput, EncodedInput],         text_pair: None = None,         add_special_tokens: bool = ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `text_pair_target`

Occurrences: 4

Context: ...= None,         text_target: None = None,         text_pair_target: None = None,         add_special_tokens: bool = ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `text_target`

Occurrences: 4

Context: ...] = None,         text_pair: None = None,         text_target: None = None,         text_pair_target: None = No...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `to_py_obj`

Occurrences: 3

Context: ...trategy, TensorType, add_end_docstrings, logging, to_py_obj from transformers.utils.generic import is_torch_t...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `token_id`

Occurrences: 6

Context: ...uences         ]      def _is_control_token(self, token_id: int) -> bool:         if self._tokenizer_type ==...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ...nput_ids"]      def decode(         self,         token_ids: Union[int, list[int], np.ndarray, "torch.Tensor"...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...accepted by the forward pass of the model (like `"token_type_ids"` or                 `"attention_mask"`). Default...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokenization_mistral_common`

Occurrences: 2

Context: ...               using the [`MistralCommonTokenizer.tokenization_mistral_common.save_pretrained`] method, e.g.,                  ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokenization_utils_base`

Occurrences: 4

Context: ...udio_utils import load_audio_as from transformers.tokenization_utils_base import (     LARGE_INTEGER,     VERY_LARGE_INTEGE...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokenize`

Occurrences: 19

Context: ...rnings.             **kwargs: passed to the `self.tokenize()` method          Return:             [`BatchEnc...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokenized_request`

Occurrences: 5

Context: ...ontinue_final_message,             )              tokenized_request = self.tokenizer.encode_chat_completion(chat_requ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokenizer_file`

Occurrences: 6

Context: ...           valid_tokenizer_files = []             tokenizer_file: str              instruct_versions = list(Tokeni...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokenizer_path`

Occurrences: 7

Context: ... "right"      def __init__(         self,         tokenizer_path: Union[str, os.PathLike, Path],         mode: Val...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `tokens_ids`

Occurrences: 2

Context: ...ens ids, using the tokenizer.         """         tokens_ids = self.tokenizer.instruct_tokenizer.tokenizer.enc...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `torch`

Occurrences: 11

Context: ...from_hf_hub   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   ENCODE_...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `transformers.audio_utils`

Occurrences: 1

Context: ...tional, Union, overload  import numpy as np  from transformers.audio_utils import load_audio_as from transformers.tokenizati...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...ransformers.audio_utils import load_audio_as from transformers.tokenization_utils_base import (     LARGE_INTEGER,     VERY_LARGE_INTEGE...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...se,     TextInput,     TruncationStrategy, ) from transformers.utils import PaddingStrategy, TensorType, add_end_docst...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...Type, add_end_docstrings, logging, to_py_obj from transformers.utils.generic import is_torch_tensor from transformers.utils.hu...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `transformers.utils.hub`

Occurrences: 1

Context: ...formers.utils.generic import is_torch_tensor from transformers.utils.hub import PushToHubMixin from transformers.utils.imp...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...transformers.utils.hub import PushToHubMixin from transformers.utils.import_utils import is_mistral_common_available, is_torch_avai...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `truncate_sequences`

Occurrences: 6

Context: ... the same length.     - [`~MistralCommonTokenizer.truncate_sequences`]: Truncate a list of sequences to the same lengt...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `truncation_side`

Occurrences: 13

Context: ...tention_mask"]     padding_side: str = "left"     truncation_side: str = "right"      def __init__(         self,  ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `truncation_strategy`

Occurrences: 35

Context: ...batch                 of pairs) is provided with `truncation_strategy = longest_first` or `True`, an error is raised in...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...izer case         ignore_subset = {"_from_auto", "trust_remote_code"}         if kwargs and not (set_kwargs := set(kw...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om enum import Enum from pathlib import Path from typing import Any, Optional, Union, overload  import num...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `unk_id`

Occurrences: 2

Context: ...eturn self.tokenizer.instruct_tokenizer.tokenizer.unk_id      @property     def pad_token_id(self) -> int:...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ..._tokens(self.eos_token_id)      @property     def unk_token(self) -> str:         """         String associat...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `unk_token_id`

Occurrences: 2

Context: ...tokenizer.tokenizer.eos_id      @property     def unk_token_id(self) -> int:         """         Id of the unkno...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `valid_tokenizer_files`

Occurrences: 7

Context: ...les_only,             )         else:             valid_tokenizer_files = []             tokenizer_file: str             ...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ..._tokens(self.pad_token_id)      @property     def vocab_size(self) -> int:         """         Returns the siz...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...icense.  import os import re import shutil import warnings from collections.abc import Callable, Mapping, Si...

[View in documentation](tokenization_mistral_common.py_docs.md)

### `window_len`

Occurrences: 3

Context: ... len(ids) > num_tokens_to_remove:                 window_len = min(len(ids), stride + num_tokens_to_remove)   ...

[View in documentation](tokenization_mistral_common.py_docs.md)

