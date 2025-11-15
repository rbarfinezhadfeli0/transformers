# Keywords: tokenization_led_fast.py

**File**: `src/transformers/models/led/tokenization_led_fast.py`
**Keywords extracted**: 86

---

## Keyword Index

### `.tokenization_led`

Occurrences: 1

Context: ...) * [0]      # Copied from transformers.models.led.tokenization_led.LEDTokenizer._pad     def _pad(         self,    ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `AddedToken`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_base import AddedToken, BatchEncoding, EncodedInput from ...tokenization...

[View in documentation](tokenization_led_fast.py_docs.md)

### `BartTokenizerFast`

Occurrences: 7

Context: ...m transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.__init__     def __init__(         self,         ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 4

Context: ...rom ...tokenization_utils_base import AddedToken, BatchEncoding, EncodedInput from ...tokenization_utils_fast imp...

[View in documentation](tokenization_led_fast.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...tion_utils_base import AddedToken, BatchEncoding, EncodedInput from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_led_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...z Beltagy, Matthew E. Peters, Arman Cohan and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_led_fast.py_docs.md)

### `LEDTokenizer`

Occurrences: 3

Context: ...ngStrategy, logging from .tokenization_led import LEDTokenizer   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_led_fast.py_docs.md)

### `LEDTokenizerFast`

Occurrences: 4

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class LEDTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...asses for LED."""  import json from typing import Optional, Union  from tokenizers import processors  from ....

[View in documentation](tokenization_led_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...port PreTrainedTokenizerFast from ...utils import PaddingStrategy, logging from .tokenization_led import LEDTokeniz...

[View in documentation](tokenization_led_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...codedInput from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import PaddingStrategy, logging fro...

[View in documentation](tokenization_led_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... and not self.add_prefix_space:             raise ValueError(                 f"You need to instantiate {self....

[View in documentation](tokenization_led_fast.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...els.bart.tokenization_bart_fast.BartTokenizerFast.__init__     def __init__(         self,         vocab_fil...

[View in documentation](tokenization_led_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 3

Context: ...els.bart.tokenization_bart_fast.BartTokenizerFast._batch_encode_plus     def _batch_encode_plus(self, *args, **kwargs)...

[View in documentation](tokenization_led_fast.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...els.bart.tokenization_bart_fast.BartTokenizerFast._encode_plus     def _encode_plus(self, *args, **kwargs) -> Ba...

[View in documentation](tokenization_led_fast.py_docs.md)

### `_pad`

Occurrences: 3

Context: ...sformers.models.led.tokenization_led.LEDTokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_led_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 15

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer or when y...

[View in documentation](tokenization_led_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... it will reset the normalized flag to `False` in `add_special_tokens`         mask_token = (             AddedToken(ma...

[View in documentation](tokenization_led_fast.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...DTokenizer     model_input_names = ["input_ids", "attention_mask"]      # Copied from transformers.models.bart.tok...

[View in documentation](tokenization_led_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...      tokenizer_component_instance = getattr(self.backend_tokenizer, tokenizer_component, None)         if tokenizer_...

[View in documentation](tokenization_led_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._ids_0, token_ids_1=None):         output = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if t...

[View in documentation](tokenization_led_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...els.bart.tokenization_bart_fast.BartTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_led_fast.py_docs.md)

### `changes_to_apply`

Occurrences: 4

Context: ...  state["cls"] = tuple(state["cls"])              changes_to_apply = False              if state.get("add_prefix_spa...

[View in documentation](tokenization_led_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_led_fast.py_docs.md)

### `component_class`

Occurrences: 2

Context: ...             if changes_to_apply:                 component_class = getattr(processors, state.pop("type"))         ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...els.bart.tokenization_bart_fast.BartTokenizerFast.create_token_type_ids_from_sequences with BART->LED     def create_token_type_ids_from...

[View in documentation](tokenization_led_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 13

Context: ...okenizer._pad     def _pad(         self,         encoded_inputs: Union[dict[str, EncodedInput], BatchEncoding],  ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...utput = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_led_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_led_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...kenizerFast      >>> tokenizer = LEDTokenizerFast.from_pretrained("allenai/led-base-16384")     >>> tokenizer("Hell...

[View in documentation](tokenization_led_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...zation_led import LEDTokenizer   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "v...

[View in documentation](tokenization_led_fast.py_docs.md)

### `global_attention_mask`

Occurrences: 9

Context: ...nput_names          if return_attention_mask and "global_attention_mask" in encoded_inputs:             required_input = ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ed-base-16384")     >>> tokenizer("Hello world")["input_ids"]     [0, 31414, 232, 2]      >>> tokenizer(" Hel...

[View in documentation](tokenization_led_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_led_fast.py_docs.md)

### `json`

Occurrences: 4

Context: ...ense. """Tokenization classes for LED."""  import json from typing import Optional, Union  from tokenize...

[View in documentation](tokenization_led_fast.py_docs.md)

### `mask_token`

Occurrences: 13

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...[dict[str, EncodedInput], BatchEncoding],         max_length: Optional[int] = None,         padding_strategy: ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_led_fast.py_docs.md)

### `model`

Occurrences: 6

Context: ... when you     call it on some text, but since the model was not pretrained this way, it might yield a dec...

[View in documentation](tokenization_led_fast.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...NAMES     slow_tokenizer_class = LEDTokenizer     model_input_names = ["input_ids", "attention_mask"]      # Copied f...

[View in documentation](tokenization_led_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_led_fast.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ... length as other (sequential) inputs.             needs_to_be_padded = len(encoded_inputs["global_attention_mask"]) !=...

[View in documentation](tokenization_led_fast.py_docs.md)

### `new_value`

Occurrences: 2

Context: ...tr(processors, state.pop("type"))                 new_value = component_class(**state)                 setatt...

[View in documentation](tokenization_led_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...ingStrategy = PaddingStrategy.DO_NOT_PAD,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_led_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `padding_side`

Occurrences: 6

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_attention_m...

[View in documentation](tokenization_led_fast.py_docs.md)

### `padding_strategy`

Occurrences: 3

Context: ...        max_length: Optional[int] = None,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...zerFast `__init__`         tokenizer_component = "post_processor"         tokenizer_component_instance = getattr(s...

[View in documentation](tokenization_led_fast.py_docs.md)

### `post_processor_class`

Occurrences: 1

Context: ...and 'cls' must be cased in tuples for the object `post_processor_class`             if "sep" in state:                 s...

[View in documentation](tokenization_led_fast.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ...s,             **kwargs,         )          # the pre_tokenizer is already updated in the GPT2TokenizerFast `__in...

[View in documentation](tokenization_led_fast.py_docs.md)

### `processors`

Occurrences: 2

Context: ...ng import Optional, Union  from tokenizers import processors  from ...tokenization_utils_base import AddedToke...

[View in documentation](tokenization_led_fast.py_docs.md)

### `required_input`

Occurrences: 3

Context: ...al_attention_mask" in encoded_inputs:             required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `return_attention_mask`

Occurrences: 6

Context: ...      padding_side: Optional[str] = None,         return_attention_mask: Optional[bool] = None,     ) -> dict:         en...

[View in documentation](tokenization_led_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_led_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.bart.tokenization_bart_fast.BartTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_led_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...`: List of zeros.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_led_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = LEDTokenizer     model_input_names = ["input_id...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenization_bart_fast`

Occurrences: 7

Context: ...ask"]      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.__init__     def __init__(     ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenization_led`

Occurrences: 2

Context: ...om ...utils import PaddingStrategy, logging from .tokenization_led import LEDTokenizer   logger = logging.get_logger...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Union  from tokenizers import processors  from ...tokenization_utils_base import AddedToken, BatchEncoding, EncodedInput fr...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...t AddedToken, BatchEncoding, EncodedInput from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenizer_component`

Occurrences: 3

Context: ...dated in the GPT2TokenizerFast `__init__`         tokenizer_component = "post_processor"         tokenizer_component_in...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenizer_component_instance`

Occurrences: 3

Context: ...   tokenizer_component = "post_processor"         tokenizer_component_instance = getattr(self.backend_tokenizer, tokenizer_compo...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class LEDTokenizerFast(PreT...

[View in documentation](tokenization_led_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...ort json from typing import Optional, Union  from tokenizers import processors  from ...tokenization_utils_bas...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...ithout space) or not:      ```python     >>> from transformers import LEDTokenizerFast      >>> tokenizer = LEDT...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.__init__`

Occurrences: 1

Context: ..."input_ids", "attention_mask"]      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.__init__     def __init__(         self,         vocab_fil...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast._batch_encode_plus`

Occurrences: 1

Context: ...      self._mask_token = value      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast._batch_encode_plus     def _batch_encode_plus(self, *args, **kwargs)...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast._encode_plus`

Occurrences: 1

Context: ...h_encode_plus(*args, **kwargs)      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast._encode_plus     def _encode_plus(self, *args, **kwargs) -> Ba...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...x)         return tuple(files)      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...en_ids_1 + [self.eos_token_id]      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.create_token_type_ids_from_sequences with BART->LED     def create_token_type_ids_from...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.mask_token`

Occurrences: 1

Context: ...nent, new_value)      @property     # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.mask_token with BART->LED     def mask_token(self) -> str:  ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...._encode_plus(*args, **kwargs)      # Copied from transformers.models.bart.tokenization_bart_fast.BartTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_led_fast.py_docs.md)

### `transformers.models.led.tokenization_led.LEDTokenizer._pad`

Occurrences: 1

Context: ...sep + token_ids_1 + sep) * [0]      # Copied from transformers.models.led.tokenization_led.LEDTokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_led_fast.py_docs.md)

### `trim_offsets`

Occurrences: 9

Context: ...ginning of words by the preceding space).         trim_offsets (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...okenization classes for LED."""  import json from typing import Optional, Union  from tokenizers import pr...

[View in documentation](tokenization_led_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_led_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_led_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sets to avoid including whitespaces.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = LE...

[View in documentation](tokenization_led_fast.py_docs.md)

