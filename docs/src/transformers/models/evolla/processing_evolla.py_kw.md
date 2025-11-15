# Keywords: processing_evolla.py

**File**: `src/transformers/models/evolla/processing_evolla.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BatchFeature`

Occurrences: 2

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...processing_utils import (     ProcessorMi...

[View in documentation](processing_evolla.py_docs.md)

### `EsmTokenizer`

Occurrences: 4

Context: ...ich wraps a LLama tokenizer and SaProt tokenizer (EsmTokenizer) into a single processor.      [`EvollaProcessor`...

[View in documentation](processing_evolla.py_docs.md)

### `EvollaProcessor`

Occurrences: 5

Context: ...ALID_KEYS = ["aa_seq", "foldseek", "msa"]   class EvollaProcessor(ProcessorMixin):     r"""     Constructs a EVOLLA...

[View in documentation](processing_evolla.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_evolla.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 3

Context: ...all the functionalities of [`EsmTokenizer`] and [`LlamaTokenizerFast`]. See the     docstring of [`~EvollaProcessor.__...

[View in documentation](processing_evolla.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ocessor class for EVOLLA. """  from typing import Optional, Union  from ...feature_extraction_utils import B...

[View in documentation](processing_evolla.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...atchFeature from ...processing_utils import (     ProcessorMixin, )   PROTEIN_VALID_KEYS = ["aa_seq", "foldseek", ...

[View in documentation](processing_evolla.py_docs.md)

### `SaProt`

Occurrences: 1

Context: ...VOLLA processor which wraps a LLama tokenizer and SaProt tokenizer (EsmTokenizer) into a single processor....

[View in documentation](processing_evolla.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ssages, (list, tuple)):                     raise TypeError(f"Each messages in messages_list should be a list...

[View in documentation](processing_evolla.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...  if protein_tokenizer is None:             raise ValueError("You need to specify an `protein_tokenizer`.")   ...

[View in documentation](processing_evolla.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...st`]. See the     docstring of [`~EvollaProcessor.__call__`] and [`~EvollaProcessor.decode`] for more inform...

[View in documentation](processing_evolla.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gth of the text to be generated.     """      def __init__(self, protein_tokenizer, tokenizer=None, protein_...

[View in documentation](processing_evolla.py_docs.md)

### `aa_seq`

Occurrences: 5

Context: ... (     ProcessorMixin, )   PROTEIN_VALID_KEYS = ["aa_seq", "foldseek", "msa"]   class EvollaProcessor(Proc...

[View in documentation](processing_evolla.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...,                 tokenize=False,                 add_generation_prompt=True,             )             prompts.append(pr...

[View in documentation](processing_evolla.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... self.tokenizer(             prompts,             add_special_tokens=False,             return_tensors="pt",          ...

[View in documentation](processing_evolla.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...ges in texts:             prompt = self.tokenizer.apply_chat_template(                 messages,                 tokeni...

[View in documentation](processing_evolla.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...             "protein_attention_mask": sa_tokens["attention_mask"],                 "input_ids": text_tokens["inpu...

[View in documentation](processing_evolla.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...ttention_mask"],             }         )      def batch_decode(self, *args, **kwargs):         return self.token...

[View in documentation](processing_evolla.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...ence)          sa_tokens = self.protein_tokenizer.batch_encode_plus(             sa_sequences, return_tensors="pt", t...

[View in documentation](processing_evolla.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... - `protein_input_ids` (`torch.Tensor` of shape `(batch_size, sequence_length)`) -- The input IDs for the prot...

[View in documentation](processing_evolla.py_docs.md)

### `decode`

Occurrences: 4

Context: ...EvollaProcessor.__call__`] and [`~EvollaProcessor.decode`] for more information.      Args:         protei...

[View in documentation](processing_evolla.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_evolla.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...{                 "protein_input_ids": sa_tokens["input_ids"],                 "protein_attention_mask": sa_t...

[View in documentation](processing_evolla.py_docs.md)

### `max_length`

Occurrences: 2

Context: ..._sequences, return_tensors="pt", truncation=True, max_length=protein_max_length, padding=True         )       ...

[View in documentation](processing_evolla.py_docs.md)

### `messages_list`

Occurrences: 20

Context: ...Optional[Union[list[dict], dict]] = None,         messages_list: Optional[Union[list[list[dict]], list[dict]]] = ...

[View in documentation](processing_evolla.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ein_tokenizer, tokenizer)          self.tokenizer.pad_token = "<|reserved_special_token_0|>"         self.pro...

[View in documentation](processing_evolla.py_docs.md)

### `process_proteins`

Occurrences: 2

Context: ...  self.text_max_length = text_max_length      def process_proteins(self, proteins, protein_max_length=1024):        ...

[View in documentation](processing_evolla.py_docs.md)

### `process_text`

Occurrences: 2

Context: ...=True         )         return sa_tokens      def process_text(         self,         texts,         text_max_le...

[View in documentation](processing_evolla.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import (     ProcessorMixin, )   PROTEIN_VALID_KE...

[View in documentation](processing_evolla.py_docs.md)

### `prompt_inputs`

Occurrences: 2

Context: ...    )             prompts.append(prompt)          prompt_inputs = self.tokenizer(             prompts,           ...

[View in documentation](processing_evolla.py_docs.md)

### `protein_attention_mask`

Occurrences: 2

Context: ... IDs for the protein sequence.                 - `protein_attention_mask` (`torch.Tensor` of shape `(batch_size, sequence_...

[View in documentation](processing_evolla.py_docs.md)

### `protein_batch_decode`

Occurrences: 1

Context: ...n self.tokenizer.decode(*args, **kwargs)      def protein_batch_decode(self, *args, **kwargs):         return self.prote...

[View in documentation](processing_evolla.py_docs.md)

### `protein_decode`

Occurrences: 1

Context: ..._tokenizer.batch_decode(*args, **kwargs)      def protein_decode(self, *args, **kwargs):         return self.prote...

[View in documentation](processing_evolla.py_docs.md)

### `protein_input_ids`

Occurrences: 2

Context: ...   a dict with following keys:                 - `protein_input_ids` (`torch.Tensor` of shape `(batch_size, sequence_...

[View in documentation](processing_evolla.py_docs.md)

### `protein_max_length`

Occurrences: 13

Context: ...ast`]. The tokenizer is a required input.         protein_max_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](processing_evolla.py_docs.md)

### `protein_tokenizer`

Occurrences: 8

Context: ...decode`] for more information.      Args:         protein_tokenizer (`EsmTokenizer`):             An instance of [`Es...

[View in documentation](processing_evolla.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...izer.batch_encode_plus(             sa_sequences, return_tensors="pt", truncation=True, max_length=protein_max_len...

[View in documentation](processing_evolla.py_docs.md)

### `sa_sequence`

Occurrences: 2

Context: ...   foldseek = protein.get("foldseek")             sa_sequence = "".join([s.upper() + f.lower() for s, f in zip(...

[View in documentation](processing_evolla.py_docs.md)

### `sa_sequences`

Occurrences: 3

Context: ...self, proteins, protein_max_length=1024):         sa_sequences = []         for protein in proteins:            ...

[View in documentation](processing_evolla.py_docs.md)

### `sa_tokens`

Occurrences: 5

Context: ...        sa_sequences.append(sa_sequence)          sa_tokens = self.protein_tokenizer.batch_encode_plus(      ...

[View in documentation](processing_evolla.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...input_ids` (`torch.Tensor` of shape `(batch_size, sequence_length)`) -- The input IDs for the protein sequence.    ...

[View in documentation](processing_evolla.py_docs.md)

### `text_attention_mask`

Occurrences: 1

Context: ...put IDs for the text sequence.                 - `text_attention_mask` (`torch.Tensor` of shape `(batch_size, sequence_...

[View in documentation](processing_evolla.py_docs.md)

### `text_input_ids`

Occurrences: 1

Context: ...mask for the protein sequence.                 - `text_input_ids` (`torch.Tensor` of shape `(batch_size, sequence_...

[View in documentation](processing_evolla.py_docs.md)

### `text_max_length`

Occurrences: 13

Context: ...m length of the sequence to be generated.         text_max_length (`int`, *optional*, defaults to 512):            ...

[View in documentation](processing_evolla.py_docs.md)

### `text_tokens`

Occurrences: 3

Context: ...s_proteins(proteins, protein_max_length)          text_tokens = self.process_text(messages_list, text_max_lengt...

[View in documentation](processing_evolla.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """ Processor class for EVOLLA. """  from typing import Optional, Union  from ...feature_extractio...

[View in documentation](processing_evolla.py_docs.md)

