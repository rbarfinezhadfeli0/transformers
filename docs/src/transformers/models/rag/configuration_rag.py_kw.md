# Keywords: configuration_rag.py

**File**: `src/transformers/models/rag/configuration_rag.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...")          from ..auto.configuration_auto import AutoConfig          self.question_encoder = AutoConfig.for_m...

[View in documentation](configuration_rag.py_docs.md)

### `EncoderDecoderConfig`

Occurrences: 2

Context: ...ainedConfig:         r"""         Instantiate a [`EncoderDecoderConfig`] (or a derived class) from a pre-trained encoder...

[View in documentation](configuration_rag.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...g=utf-8 # Copyright 2020, The RAG Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_rag.py_docs.md)

### `LegacyIndex`

Occurrences: 1

Context: ... if using             [`~models.rag.retrieval_rag.LegacyIndex`]         use_dummy_dataset (`bool`, *optional*, ...

[View in documentation](configuration_rag.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import add_start_docstrings   RAG_C...

[View in documentation](configuration_rag.py_docs.md)

### `RagConfig`

Occurrences: 3

Context: ...dd_start_docstrings   RAG_CONFIG_DOC = r"""     [`RagConfig`] stores the configuration of a *RagModel*. Confi...

[View in documentation](configuration_rag.py_docs.md)

### `RagModel`

Occurrences: 1

Context: ...     [`RagConfig`] stores the configuration of a *RagModel*. Configuration objects inherit from [`PreTrained...

[View in documentation](configuration_rag.py_docs.md)

### `RagRetriever`

Occurrences: 5

Context: ...the text of the retrieved document when calling [`RagRetriever`].         doc_sep (`str`, *optional*, defaults t...

[View in documentation](configuration_rag.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s or "generator" not in kwargs:             raise ValueError(                 f"A configuration of type {self....

[View in documentation](configuration_rag.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."rag"     has_no_defaults_at_init = True      def __init__(         self,         vocab_size=None,         i...

[View in documentation](configuration_rag.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import add_start_docstrings   RAG_CONFIG_DOC = r"""     [`RagConfig`] stores ...

[View in documentation](configuration_rag.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...ncoder_decoder=True,         prefix=None,         bos_token_id=None,         pad_token_id=None,         eos_toke...

[View in documentation](configuration_rag.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...der_config.pop("model_type")          from ..auto.configuration_auto import AutoConfig          self.question_encoder ...

[View in documentation](configuration_rag.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """RAG model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import add_...

[View in documentation](configuration_rag.py_docs.md)

### `context_attention_mask`

Occurrences: 1

Context: ...ed_doc_ids`, `context_input_ids` and             `context_attention_mask` are returned. See returned tensors for more deta...

[View in documentation](configuration_rag.py_docs.md)

### `context_input_ids`

Occurrences: 1

Context: ...e`, `retrieved_doc_embeds`, `retrieved_doc_ids`, `context_input_ids` and             `context_attention_mask` are ret...

[View in documentation](configuration_rag.py_docs.md)

### `dataset_revision`

Occurrences: 3

Context: ...e=True,         forced_eos_token_id=None,         dataset_revision=None,         **kwargs,     ):         super().__...

[View in documentation](configuration_rag.py_docs.md)

### `dataset_split`

Occurrences: 4

Context: ...       using `datasets.list_datasets()`).         dataset_split (`str`, *optional*, defaults to `"train"`)       ...

[View in documentation](configuration_rag.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...question_encoder_config.pop("model_type")         decoder_config = kwargs.pop("generator")         decoder_model_t...

[View in documentation](configuration_rag.py_docs.md)

### `decoder_model_type`

Occurrences: 2

Context: ... decoder_config = kwargs.pop("generator")         decoder_model_type = decoder_config.pop("model_type")          from ...

[View in documentation](configuration_rag.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...token_id=None,         eos_token_id=None,         decoder_start_token_id=None,         title_sep=" / ",         doc_sep=" ...

[View in documentation](configuration_rag.py_docs.md)

### `different`

Occurrences: 1

Context: ...hether or not to deduplicate the generations from different context documents for a given input. Has to be   ...

[View in documentation](configuration_rag.py_docs.md)

### `do_deduplication`

Occurrences: 4

Context: ...s using the `torch.Tensor.sum` operation.         do_deduplication (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rag.py_docs.md)

### `do_marginalize`

Occurrences: 4

Context: ...et to 0, no label smoothing is performed.         do_marginalize (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rag.py_docs.md)

### `doc_sep`

Occurrences: 4

Context: ...d document when calling [`RagRetriever`].         doc_sep (`str`, *optional*, defaults to  `" // "`):      ...

[View in documentation](configuration_rag.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...x_length` is reached. Usually set to             `eos_token_id`. """   @add_start_docstrings(RAG_CONFIG_DOC) cla...

[View in documentation](configuration_rag.py_docs.md)

### `exclude_bos_score`

Occurrences: 4

Context: ... while training with distributed backend.         exclude_bos_score (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rag.py_docs.md)

### `for_model`

Occurrences: 2

Context: ...onfig          self.question_encoder = AutoConfig.for_model(question_encoder_model_type, **question_encoder_c...

[View in documentation](configuration_rag.py_docs.md)

### `forced_eos_token_id`

Occurrences: 7

Context: ...lues attentions (not used by all models).         forced_eos_token_id (`int`, *optional*):             The id of the to...

[View in documentation](configuration_rag.py_docs.md)

### `from_question_encoder_generator_configs`

Occurrences: 1

Context: ...ed_eos_token_id", None)      @classmethod     def from_question_encoder_generator_configs(         cls, question_encoder_config: PreTrained...

[View in documentation](configuration_rag.py_docs.md)

### `generator_config`

Occurrences: 2

Context: ...  cls, question_encoder_config: PreTrainedConfig, generator_config: PreTrainedConfig, **kwargs     ) -> PreTrainedCo...

[View in documentation](configuration_rag.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 1

Context: ...fig(PreTrainedConfig):     model_type = "rag"     has_no_defaults_at_init = True      def __init__(         self,         v...

[View in documentation](configuration_rag.py_docs.md)

### `index_name`

Occurrences: 4

Context: ...    Which split of the `dataset` to load.         index_name (`str`, *optional*, defaults to `"compressed"`)  ...

[View in documentation](configuration_rag.py_docs.md)

### `index_path`

Occurrences: 4

Context: ...`"exact"` and             `"compressed"`.         index_path (`str`, *optional*)             The path to the s...

[View in documentation](configuration_rag.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ..._(         self,         vocab_size=None,         is_encoder_decoder=True,         prefix=None,         bos_token_id=N...

[View in documentation](configuration_rag.py_docs.md)

### `label_smoothing`

Occurrences: 4

Context: ...nt of the dataset specified by `dataset`.         label_smoothing (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_rag.py_docs.md)

### `list_datasets`

Occurrences: 1

Context: ...able datasets and ids             using `datasets.list_datasets()`).         dataset_split (`str`, *optional*, de...

[View in documentation](configuration_rag.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...by making use of             `torch.nn.functional.log_softmax`.         reduce_loss (`bool`, *optional*, defaul...

[View in documentation](configuration_rag.py_docs.md)

### `max_combined_length`

Occurrences: 4

Context: ...         Number of documents to retrieve.         max_combined_length (`int`, *optional*, defaults to 300):            ...

[View in documentation](configuration_rag.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... token to force as the last generated token when `max_length` is reached. Usually set to             `eos_toke...

[View in documentation](configuration_rag.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...ONFIG_DOC) class RagConfig(PreTrainedConfig):     model_type = "rag"     has_no_defaults_at_init = True      d...

[View in documentation](configuration_rag.py_docs.md)

### `n_docs`

Occurrences: 4

Context: ...hen calling             [`RagRetriever`].         n_docs (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_rag.py_docs.md)

### `output_retrieved`

Occurrences: 4

Context: ...rd the BOS token when computing the loss.         output_retrieved(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_rag.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...  prefix=None,         bos_token_id=None,         pad_token_id=None,         eos_token_id=None,         decoder_...

[View in documentation](configuration_rag.py_docs.md)

### `passages_path`

Occurrences: 4

Context: ...th to the serialized faiss index on disk.         passages_path (`str`, *optional*):             A path to text p...

[View in documentation](configuration_rag.py_docs.md)

### `question_encoder`

Occurrences: 5

Context: ...size,             **kwargs,         )         if "question_encoder" not in kwargs or "generator" not in kwargs:     ...

[View in documentation](configuration_rag.py_docs.md)

### `question_encoder_config`

Occurrences: 5

Context: ... not passed, only {kwargs}"             )         question_encoder_config = kwargs.pop("question_encoder")         question...

[View in documentation](configuration_rag.py_docs.md)

### `question_encoder_model_type`

Occurrences: 2

Context: ...r_config = kwargs.pop("question_encoder")         question_encoder_model_type = question_encoder_config.pop("model_type")      ...

[View in documentation](configuration_rag.py_docs.md)

### `reduce_loss`

Occurrences: 4

Context: ...       `torch.nn.functional.log_softmax`.         reduce_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_rag.py_docs.md)

### `retrieval_batch_size`

Occurrences: 4

Context: ...t embeddings indexed by [`RagRetriever`].         retrieval_batch_size (`int`, *optional*, defaults to 8):             R...

[View in documentation](configuration_rag.py_docs.md)

### `retrieval_rag`

Occurrences: 1

Context: ...ndex. Required if using             [`~models.rag.retrieval_rag.LegacyIndex`]         use_dummy_dataset (`bool`, ...

[View in documentation](configuration_rag.py_docs.md)

### `retrieval_vector_size`

Occurrences: 4

Context: ...t returned by [`~RagRetriever.__call__`].         retrieval_vector_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_rag.py_docs.md)

### `retrieved_doc_embeds`

Occurrences: 1

Context: ...aults to `False`):             If set to `True`, `retrieved_doc_embeds`, `retrieved_doc_ids`, `context_input_ids` and   ...

[View in documentation](configuration_rag.py_docs.md)

### `retrieved_doc_ids`

Occurrences: 1

Context: ...       If set to `True`, `retrieved_doc_embeds`, `retrieved_doc_ids`, `context_input_ids` and             `context_at...

[View in documentation](configuration_rag.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ..., defaults to 0.0):             Only relevant if `return_loss` is set to `True`. Controls the `epsilon` paramet...

[View in documentation](configuration_rag.py_docs.md)

### `title_sep`

Occurrences: 4

Context: ...Config`] for more information.      Args:         title_sep (`str`, *optional*, defaults to  `" / "`):       ...

[View in documentation](configuration_rag.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...turn cls(question_encoder=question_encoder_config.to_dict(), generator=generator_config.to_dict(), **kwargs...

[View in documentation](configuration_rag.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ed. See returned tensors for more detail.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_rag.py_docs.md)

### `use_dummy_dataset`

Occurrences: 4

Context: ...[`~models.rag.retrieval_rag.LegacyIndex`]         use_dummy_dataset (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](configuration_rag.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...t = True      def __init__(         self,         vocab_size=None,         is_encoder_decoder=True,         pr...

[View in documentation](configuration_rag.py_docs.md)

### `wiki_dpr`

Occurrences: 2

Context: ...        dataset (`str`, *optional*, defaults to `"wiki_dpr"`):             A dataset identifier of the index...

[View in documentation](configuration_rag.py_docs.md)

