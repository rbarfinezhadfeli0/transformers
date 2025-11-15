# Keywords: retrieval_rag.py

**File**: `src/transformers/models/rag/retrieval_rag.py`
**Keywords extracted**: 167

---

## Keyword Index

### `BatchEncoding`

Occurrences: 6

Context: ...dTokenizer from ...tokenization_utils_base import BatchEncoding from ...utils import cached_file, is_datasets_ava...

[View in documentation](retrieval_rag.py_docs.md)

### `CanonicalHFIndex`

Occurrences: 2

Context: ...size, n_docs) and (batch_size, n_docs, d)   class CanonicalHFIndex(HFIndexBase):     """     A wrapper around an ins...

[View in documentation](retrieval_rag.py_docs.md)

### `CustomHFIndex`

Occurrences: 4

Context: ...e)         self._index_initialized = True   class CustomHFIndex(HFIndexBase):     """     A wrapper around an ins...

[View in documentation](retrieval_rag.py_docs.md)

### `Dataset`

Occurrences: 6

Context: ...is_datasets_available():     from datasets import Dataset, load_dataset, load_from_disk  if is_faiss_availa...

[View in documentation](retrieval_rag.py_docs.md)

### `HFIndexBase`

Occurrences: 3

Context: ...  return np.array(ids), np.array(vectors)   class HFIndexBase(Index):     def __init__(self, vector_size, datas...

[View in documentation](retrieval_rag.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...g=utf-8 # Copyright 2020, The RAG Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](retrieval_rag.py_docs.md)

### `Index`

Occurrences: 5

Context: ...s.com/huggingface-nlp/datasets/wiki_dpr/"   class Index:     """     A base class for the Indices encapsu...

[View in documentation](retrieval_rag.py_docs.md)

### `Iterable`

Occurrences: 3

Context: ...rt pickle import time from collections.abc import Iterable from typing import Optional  import numpy as np  ...

[View in documentation](retrieval_rag.py_docs.md)

### `LegacyIndex`

Occurrences: 3

Context: ...    """         raise NotImplementedError   class LegacyIndex(Index):     """     An index which can be deseria...

[View in documentation](retrieval_rag.py_docs.md)

### `NotImplementedError`

Occurrences: 5

Context: ...or of document indices.         """         raise NotImplementedError      def get_top_docs(self, question_hidden_state...

[View in documentation](retrieval_rag.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ollections.abc import Iterable from typing import Optional  import numpy as np  from ...tokenization_utils i...

[View in documentation](retrieval_rag.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...rt numpy as np  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_utils_base import BatchEncod...

[View in documentation](retrieval_rag.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](retrieval_rag.py_docs.md)

### `RagConfig`

Occurrences: 3

Context: ...ackends, strtobool from .configuration_rag import RagConfig from .tokenization_rag import RagTokenizer   if i...

[View in documentation](retrieval_rag.py_docs.md)

### `RagModel`

Occurrences: 2

Context: ...  contents, and it formats them to be used with a RagModel.      Args:         config ([`RagConfig`]):      ...

[View in documentation](retrieval_rag.py_docs.md)

### `RagRetriever`

Occurrences: 11

Context: ... base class for the Indices encapsulated by the [`RagRetriever`].     """      def get_doc_dicts(self, doc_ids: ...

[View in documentation](retrieval_rag.py_docs.md)

### `RagTokenizer`

Occurrences: 3

Context: ...ag import RagConfig from .tokenization_rag import RagTokenizer   if is_datasets_available():     from datasets i...

[View in documentation](retrieval_rag.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ry.             return_tensors (`str` or [`~utils.TensorType`], *optional*, defaults to "pt"):                ...

[View in documentation](retrieval_rag.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...nstance(self.dataset, Dataset):             raise TypeError(f"Dataset should be a datasets.Dataset object, bu...

[View in documentation](retrieval_rag.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ..."TRUST_REMOTE_CODE", "False")):             raise ValueError(                 "This part uses `pickle.load` wh...

[View in documentation](retrieval_rag.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...       self.return_tokenized_docs = True      def __call__(         self,         question_input_ids: list[l...

[View in documentation](retrieval_rag.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...  PASSAGE_FILENAME = "psgs_w100.tsv.pkl"      def __init__(self, vector_size, index_path):         requires_...

[View in documentation](retrieval_rag.py_docs.md)

### `_build_index`

Occurrences: 3

Context: ...r().__init__()         self.index = index or self._build_index(config)         self.generator_tokenizer = genera...

[View in documentation](retrieval_rag.py_docs.md)

### `_check_dataset_format`

Occurrences: 2

Context: ...ndex_initialized = index_initialized         self._check_dataset_format(with_index=index_initialized)         dataset.set...

[View in documentation](retrieval_rag.py_docs.md)

### `_chunk_tensor`

Occurrences: 2

Context: ... contextualized_inputs["attention_mask"]      def _chunk_tensor(self, t: Iterable, chunk_size: int) -> list[Itera...

[View in documentation](retrieval_rag.py_docs.md)

### `_deserialize_index`

Occurrences: 2

Context: ...d(passages_file)         return passages      def _deserialize_index(self):         logger.info(f"Loading index from {...

[View in documentation](retrieval_rag.py_docs.md)

### `_load_passages`

Occurrences: 2

Context: ...ex_path = index_path         self.passages = self._load_passages()         self.vector_size = vector_size         ...

[View in documentation](retrieval_rag.py_docs.md)

### `_main_retrieve`

Occurrences: 2

Context: ...] for i in range(0, len(t), chunk_size)]      def _main_retrieve(self, question_hidden_states: np.ndarray, n_docs:...

[View in documentation](retrieval_rag.py_docs.md)

### `_resolve_path`

Occurrences: 4

Context: ...         self._index_initialized = False      def _resolve_path(self, index_path, filename):         is_local = o...

[View in documentation](retrieval_rag.py_docs.md)

### `add_faiss_index`

Occurrences: 1

Context: ...dex in the dataset. Make sure you called `dataset.add_faiss_index` to compute it "                 "or `dataset.loa...

[View in documentation](retrieval_rag.py_docs.md)

### `arrow_dataset`

Occurrences: 1

Context: ...computed     index available with the [`~datasets.arrow_dataset.Dataset`], otherwise, we load the index from the ...

[View in documentation](retrieval_rag.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...ualized `input_ids` and a compatible             `attention_mask`.         """          def cat_input_and_doc(doc_...

[View in documentation](retrieval_rag.py_docs.md)

### `aux_dim`

Occurrences: 2

Context: ...docs=5) -> tuple[np.ndarray, np.ndarray]:         aux_dim = np.zeros(len(question_hidden_states), dtype="fl...

[View in documentation](retrieval_rag.py_docs.md)

### `b_idx`

Occurrences: 3

Context: ...        retrieved_doc_title = []              for b_idx in range(len(docs)):                 for doc_idx ...

[View in documentation](retrieval_rag.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...  input_strings = self.question_encoder_tokenizer.batch_decode(question_input_ids, skip_special_tokens=True)    ...

[View in documentation](retrieval_rag.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ... contextualized_inputs = self.generator_tokenizer.batch_encode_plus(             rag_input_strings,             max_l...

[View in documentation](retrieval_rag.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...rgs:             doc_ids (`np.ndarray` of shape `(batch_size, n_docs)`):                 A tensor of document ...

[View in documentation](retrieval_rag.py_docs.md)

### `c_index`

Occurrences: 1

Context: ..._FILENAME = "hf_bert_base.hnswSQ8_correct_phi_128.c_index"     PASSAGE_FILENAME = "psgs_w100.tsv.pkl"      ...

[View in documentation](retrieval_rag.py_docs.md)

### `cache`

Occurrences: 2

Context: ...path)         try:             # Load from URL or cache if already cached             resolved_archive_fi...

[View in documentation](retrieval_rag.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...ls_base import BatchEncoding from ...utils import cached_file, is_datasets_available, is_faiss_available, loggi...

[View in documentation](retrieval_rag.py_docs.md)

### `cat_input_and_doc`

Occurrences: 2

Context: ...       `attention_mask`.         """          def cat_input_and_doc(doc_title, doc_text, input_string, prefix):      ...

[View in documentation](retrieval_rag.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ..._mask"]      def _chunk_tensor(self, t: Iterable, chunk_size: int) -> list[Iterable]:         return [t[i : i ...

[View in documentation](retrieval_rag.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ion."""  import os import pickle import time from collections.abc import Iterable from typing import Optional  impo...

[View in documentation](retrieval_rag.py_docs.md)

### `column_names`

Occurrences: 2

Context: ..."title", "text", "embeddings"} - set(self.dataset.column_names)) > 0:             raise ValueError(             ...

[View in documentation](retrieval_rag.py_docs.md)

### `configuration_rag`

Occurrences: 1

Context: ...able, logging, requires_backends, strtobool from .configuration_rag import RagConfig from .tokenization_rag import Ra...

[View in documentation](retrieval_rag.py_docs.md)

### `context_attention_mask`

Occurrences: 6

Context: ...put IDs?](../glossary#input-ids)              - **context_attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](retrieval_rag.py_docs.md)

### `context_input_ids`

Occurrences: 6

Context: ...ing`] with the following fields:              - **context_input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](retrieval_rag.py_docs.md)

### `contextualized_inputs`

Occurrences: 3

Context: ...        for j in range(n_docs)         ]          contextualized_inputs = self.generator_tokenizer.batch_encode_plus(    ...

[View in documentation](retrieval_rag.py_docs.md)

### `ctx_encoder`

Occurrences: 4

Context: ...riever.from_pretrained(     ...     "facebook/dpr-ctx_encoder-single-nq-base", dataset="wiki_dpr", index_name="...

[View in documentation](retrieval_rag.py_docs.md)

### `ctx_encoder_tokenizer`

Occurrences: 5

Context: ...:             self.init_retrieval()          self.ctx_encoder_tokenizer = None         self.return_tokenized_docs = False...

[View in documentation](retrieval_rag.py_docs.md)

### `dataset_name`

Occurrences: 9

Context: ...the passages embeddings used by the index         dataset_name (`str`, optional, defaults to `wiki_dpr`):       ...

[View in documentation](retrieval_rag.py_docs.md)

### `dataset_path`

Occurrences: 10

Context: ...the passages embeddings used by the index         dataset_path (`str`):             The path to the serialized d...

[View in documentation](retrieval_rag.py_docs.md)

### `dataset_revision`

Occurrences: 7

Context: ... = None,         use_dummy_dataset=False,         dataset_revision=None,     ):         requires_backends(self, ["fa...

[View in documentation](retrieval_rag.py_docs.md)

### `dataset_split`

Occurrences: 8

Context: ...        with `datasets.list_datasets()`).         dataset_split (`str`, optional, defaults to `train`)           ...

[View in documentation](retrieval_rag.py_docs.md)

### `datasets`

Occurrences: 15

Context: ...gTokenizer   if is_datasets_available():     from datasets import Dataset, load_dataset, load_from_disk  if ...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_dict`

Occurrences: 4

Context: ...ts = []         for docs in doc_list:             doc_dict = {}             doc_dict["title"] = [doc[1] for ...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_dicts`

Occurrences: 4

Context: ...in ids]             doc_list.append(docs)         doc_dicts = []         for docs in doc_list:             do...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_id`

Occurrences: 8

Context: ... doc_ids_i in doc_ids:             ids = [str(int(doc_id)) for doc_id in doc_ids_i]             docs = [se...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_ids`

Occurrences: 21

Context: ...Retriever`].     """      def get_doc_dicts(self, doc_ids: np.ndarray) -> list[dict]:         """         R...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_ids_i`

Occurrences: 2

Context: ...s: np.ndarray):         doc_list = []         for doc_ids_i in doc_ids:             ids = [str(int(doc_id)) f...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_idx`

Occurrences: 3

Context: ...or b_idx in range(len(docs)):                 for doc_idx in range(n_docs):                     retrieved_d...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_list`

Occurrences: 3

Context: ...get_doc_dicts(self, doc_ids: np.ndarray):         doc_list = []         for doc_ids_i in doc_ids:           ...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_sep`

Occurrences: 1

Context: ... + self.config.title_sep + doc_text + self.config.doc_sep + input_string).replace(                 "  ", " ...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_text`

Occurrences: 2

Context: ...    """          def cat_input_and_doc(doc_title, doc_text, input_string, prefix):             # TODO(Patric...

[View in documentation](retrieval_rag.py_docs.md)

### `doc_title`

Occurrences: 4

Context: ...mask`.         """          def cat_input_and_doc(doc_title, doc_text, input_string, prefix):             # T...

[View in documentation](retrieval_rag.py_docs.md)

### `docs_ids`

Occurrences: 3

Context: ...ack((question_hidden_states, aux_dim))         _, docs_ids = self.index.search(query_nhsw_vectors, n_docs)  ...

[View in documentation](retrieval_rag.py_docs.md)

### `faiss`

Occurrences: 13

Context: ...ad_from_disk  if is_faiss_available():     import faiss   logger = logging.get_logger(__name__)   LEGACY_...

[View in documentation](retrieval_rag.py_docs.md)

### `faiss_index`

Occurrences: 2

Context: ...ve_to_disk with indexes right now                 faiss_index = self.index.dataset._indexes.pop("embeddings")  ...

[View in documentation](retrieval_rag.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...rt RagRetriever      >>> retriever = RagRetriever.from_pretrained(     ...     "facebook/dpr-ctx_encoder-single-nq-...

[View in documentation](retrieval_rag.py_docs.md)

### `generator_tokenizer`

Occurrences: 10

Context: ... decode the question and then use the             generator_tokenizer.         generator_tokenizer ([`PreTrainedTokeniz...

[View in documentation](retrieval_rag.py_docs.md)

### `get_doc_dicts`

Occurrences: 4

Context: ...sulated by the [`RagRetriever`].     """      def get_doc_dicts(self, doc_ids: np.ndarray) -> list[dict]:        ...

[View in documentation](retrieval_rag.py_docs.md)

### `get_index`

Occurrences: 3

Context: ...sk(dataset_path)` "                 "and `dataset.get_index('embeddings').save(index_path)`."             )  ...

[View in documentation](retrieval_rag.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import faiss   logger = logging.get_logger(__name__)   LEGACY_INDEX_PATH = "https://storage....

[View in documentation](retrieval_rag.py_docs.md)

### `get_top_docs`

Occurrences: 4

Context: ...   """         raise NotImplementedError      def get_top_docs(self, question_hidden_states: np.ndarray, n_docs=...

[View in documentation](retrieval_rag.py_docs.md)

### `hf_bert_base`

Occurrences: 1

Context: ..._rag.LegacyIndex`]     """      INDEX_FILENAME = "hf_bert_base.hnswSQ8_correct_phi_128.c_index"     PASSAGE_FILE...

[View in documentation](retrieval_rag.py_docs.md)

### `hf_dataset`

Occurrences: 1

Context: ...    passages_path = os.path.join(save_directory, "hf_dataset")                 # datasets don't support save_t...

[View in documentation](retrieval_rag.py_docs.md)

### `hf_dataset_index`

Occurrences: 1

Context: ...       index_path = os.path.join(save_directory, "hf_dataset_index.faiss")                 self.index.dataset.get_in...

[View in documentation](retrieval_rag.py_docs.md)

### `ids_batched`

Occurrences: 3

Context: ...(question_hidden_states, self.batch_size)         ids_batched = []         vectors_batched = []         for que...

[View in documentation](retrieval_rag.py_docs.md)

### `index_id_to_db_id`

Occurrences: 5

Context: ...  requires_backends(self, ["faiss"])         self.index_id_to_db_id = []         self.index_path = index_path        ...

[View in documentation](retrieval_rag.py_docs.md)

### `index_initialized`

Occurrences: 5

Context: ...ex):     def __init__(self, vector_size, dataset, index_initialized=False):         requires_backends(self, ["faiss"]...

[View in documentation](retrieval_rag.py_docs.md)

### `index_meta`

Occurrences: 1

Context: ...lve_path(self.index_path, self.INDEX_FILENAME + ".index_meta.dpr")         if not strtobool(os.environ.get("TR...

[View in documentation](retrieval_rag.py_docs.md)

### `index_name`

Occurrences: 20

Context: ...    Which split of the `dataset` to load.         index_name (`str`, optional, defaults to `train`)           ...

[View in documentation](retrieval_rag.py_docs.md)

### `index_path`

Occurrences: 51

Context: ...        The dimension of indexed vectors.         index_path (`str`):             A path to a *directory* cont...

[View in documentation](retrieval_rag.py_docs.md)

### `indexed_dataset`

Occurrences: 4

Context: ...rained("facebook/dpr-ctx_encoder-single-nq-base", indexed_dataset=dataset)      >>> # To load your own indexed data...

[View in documentation](retrieval_rag.py_docs.md)

### `init_index`

Occurrences: 6

Context: ...   """         raise NotImplementedError      def init_index(self):         """         A function responsible...

[View in documentation](retrieval_rag.py_docs.md)

### `init_retrieval`

Occurrences: 4

Context: ...coder_tokenizer, generator_tokenizer, index=None, init_retrieval=True):         self._init_retrieval = init_retrie...

[View in documentation](retrieval_rag.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...tuple consisting of two elements: contextualized `input_ids` and a compatible             `attention_mask`.  ...

[View in documentation](retrieval_rag.py_docs.md)

### `input_string`

Occurrences: 2

Context: ...       def cat_input_and_doc(doc_title, doc_text, input_string, prefix):             # TODO(Patrick): if we trai...

[View in documentation](retrieval_rag.py_docs.md)

### `input_strings`

Occurrences: 6

Context: ...nit_index()      def postprocess_docs(self, docs, input_strings, prefix, n_docs, return_tensors=None):         r"...

[View in documentation](retrieval_rag.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...t BatchEncoding from ...utils import cached_file, is_datasets_available, is_faiss_available, logging, requires_backends, ...

[View in documentation](retrieval_rag.py_docs.md)

### `is_faiss_available`

Occurrences: 2

Context: ....utils import cached_file, is_datasets_available, is_faiss_available, logging, requires_backends, strtobool from .conf...

[View in documentation](retrieval_rag.py_docs.md)

### `is_initialized`

Occurrences: 4

Context: ...   """         raise NotImplementedError      def is_initialized(self):         """         Returns `True` if inde...

[View in documentation](retrieval_rag.py_docs.md)

### `is_local`

Occurrences: 2

Context: ...resolve_path(self, index_path, filename):         is_local = os.path.isdir(index_path)         try:         ...

[View in documentation](retrieval_rag.py_docs.md)

### `list_datasets`

Occurrences: 1

Context: ...lable datasets and ids             with `datasets.list_datasets()`).         dataset_split (`str`, optional, defa...

[View in documentation](retrieval_rag.py_docs.md)

### `list_indexes`

Occurrences: 1

Context: ...f with_index and "embeddings" not in self.dataset.list_indexes():             raise ValueError(                 ...

[View in documentation](retrieval_rag.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ts_available():     from datasets import Dataset, load_dataset, load_from_disk  if is_faiss_available():     imp...

[View in documentation](retrieval_rag.py_docs.md)

### `load_faiss_index`

Occurrences: 3

Context: ...dex` to compute it "                 "or `dataset.load_faiss_index` to load one from the disk."             )      d...

[View in documentation](retrieval_rag.py_docs.md)

### `load_from_disk`

Occurrences: 4

Context: ...:     from datasets import Dataset, load_dataset, load_from_disk  if is_faiss_available():     import faiss   logg...

[View in documentation](retrieval_rag.py_docs.md)

### `max_combined_length`

Occurrences: 1

Context: ...input_strings,             max_length=self.config.max_combined_length,             return_tensors=return_tensors,      ...

[View in documentation](retrieval_rag.py_docs.md)

### `max_length`

Occurrences: 2

Context: ..._plus(             rag_input_strings,             max_length=self.config.max_combined_length,             retu...

[View in documentation](retrieval_rag.py_docs.md)

### `metadata_file`

Occurrences: 2

Context: ... )         with open(resolved_meta_path, "rb") as metadata_file:             self.index_id_to_db_id = pickle.load...

[View in documentation](retrieval_rag.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names`).                [What are attention masks?](../...

[View in documentation](retrieval_rag.py_docs.md)

### `n_docs`

Occurrences: 35

Context: ...     doc_ids (`np.ndarray` of shape `(batch_size, n_docs)`):                 A tensor of document indices....

[View in documentation](retrieval_rag.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...port Iterable from typing import Optional  import numpy as np  from ...tokenization_utils import PreTrain...

[View in documentation](retrieval_rag.py_docs.md)

### `output_all_columns`

Occurrences: 2

Context: ...taset.set_format("numpy", columns=["embeddings"], output_all_columns=True, dtype="float32")      def _check_dataset_fo...

[View in documentation](retrieval_rag.py_docs.md)

### `passages_file`

Occurrences: 2

Context: ...      )         with open(passages_path, "rb") as passages_file:             passages = pickle.load(passages_file...

[View in documentation](retrieval_rag.py_docs.md)

### `passages_path`

Occurrences: 9

Context: ...Loading passages from {self.index_path}")         passages_path = self._resolve_path(self.index_path, self.PASSAG...

[View in documentation](retrieval_rag.py_docs.md)

### `pickle`

Occurrences: 7

Context: ...riever model implementation."""  import os import pickle import time from collections.abc import Iterable ...

[View in documentation](retrieval_rag.py_docs.md)

### `postprocess_docs`

Occurrences: 2

Context: ...rieval")         self.index.init_index()      def postprocess_docs(self, docs, input_strings, prefix, n_docs, return...

[View in documentation](retrieval_rag.py_docs.md)

### `preprocess_query`

Occurrences: 1

Context: ...`str`):                 Input strings decoded by `preprocess_query`.             prefix (`str`):                 Pre...

[View in documentation](retrieval_rag.py_docs.md)

### `query_nhsw_vectors`

Occurrences: 2

Context: ..._states), dtype="float32").reshape(-1, 1)         query_nhsw_vectors = np.hstack((question_hidden_states, aux_dim))   ...

[View in documentation](retrieval_rag.py_docs.md)

### `question_encoder`

Occurrences: 2

Context: ...       question_encoder_tokenizer = rag_tokenizer.question_encoder         generator_tokenizer = rag_tokenizer.gener...

[View in documentation](retrieval_rag.py_docs.md)

### `question_encoder_tokenizer`

Occurrences: 9

Context: ...onfig.index_name="wiki_dpr"` for example.         question_encoder_tokenizer ([`PreTrainedTokenizer`]):             The tokeni...

[View in documentation](retrieval_rag.py_docs.md)

### `question_hidden_states`

Occurrences: 20

Context: ...e NotImplementedError      def get_top_docs(self, question_hidden_states: np.ndarray, n_docs=5) -> tuple[np.ndarray, np.nd...

[View in documentation](retrieval_rag.py_docs.md)

### `question_hidden_states_batched`

Occurrences: 2

Context: ...s: int) -> tuple[np.ndarray, np.ndarray]:         question_hidden_states_batched = self._chunk_tensor(question_hidden_states, self...

[View in documentation](retrieval_rag.py_docs.md)

### `question_input_ids`

Occurrences: 3

Context: ...s = True      def __call__(         self,         question_input_ids: list[list[int]],         question_hidden_states:...

[View in documentation](retrieval_rag.py_docs.md)

### `rag_input_strings`

Occurrences: 2

Context: ..." "             )             return out          rag_input_strings = [             cat_input_and_doc(               ...

[View in documentation](retrieval_rag.py_docs.md)

### `rag_tokenizer`

Occurrences: 5

Context: ...trained(retriever_name_or_path, **kwargs)         rag_tokenizer = RagTokenizer.from_pretrained(retriever_name_or_...

[View in documentation](retrieval_rag.py_docs.md)

### `read_index`

Occurrences: 1

Context: ...LENAME + ".index.dpr")         self.index = faiss.read_index(resolved_index_path)         resolved_meta_path =...

[View in documentation](retrieval_rag.py_docs.md)

### `requires_backends`

Occurrences: 7

Context: ..._datasets_available, is_faiss_available, logging, requires_backends, strtobool from .configuration_rag import RagConf...

[View in documentation](retrieval_rag.py_docs.md)

### `resolved_archive_file`

Occurrences: 4

Context: ...d from URL or cache if already cached             resolved_archive_file = cached_file(index_path, filename)         excep...

[View in documentation](retrieval_rag.py_docs.md)

### `resolved_index_path`

Occurrences: 2

Context: ...(f"Loading index from {self.index_path}")         resolved_index_path = self._resolve_path(self.index_path, self.INDEX_...

[View in documentation](retrieval_rag.py_docs.md)

### `resolved_meta_path`

Occurrences: 2

Context: ...x = faiss.read_index(resolved_index_path)         resolved_meta_path = self._resolve_path(self.index_path, self.INDEX_...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieval_batch_size`

Occurrences: 1

Context: ... = config.n_docs         self.batch_size = config.retrieval_batch_size          self.config = config         if self._in...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieval_rag`

Occurrences: 2

Context: ...taining index files compatible with [`~models.rag.retrieval_rag.LegacyIndex`]     """      INDEX_FILENAME = "hf_b...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieval_vector_size`

Occurrences: 4

Context: ...       return LegacyIndex(                 config.retrieval_vector_size,                 config.index_path or LEGACY_INDE...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieve`

Occurrences: 4

Context: ...ize, n_docs) and (batch_size, n_docs, d)      def retrieve(self, question_hidden_states: np.ndarray, n_docs:...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieved_doc_embeds`

Occurrences: 10

Context: ...uple with the following objects:              - **retrieved_doc_embeds** (`np.ndarray` of shape `(batch_size, n_docs, di...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieved_doc_text`

Occurrences: 3

Context: ...       if self.return_tokenized_docs:             retrieved_doc_text = []             retrieved_doc_title = []        ...

[View in documentation](retrieval_rag.py_docs.md)

### `retrieved_doc_title`

Occurrences: 3

Context: ...:             retrieved_doc_text = []             retrieved_doc_title = []              for b_idx in range(len(docs)): ...

[View in documentation](retrieval_rag.py_docs.md)

### `retriever_name_or_path`

Occurrences: 3

Context: ... )      @classmethod     def from_pretrained(cls, retriever_name_or_path, indexed_dataset=None, **kwargs):         require...

[View in documentation](retrieval_rag.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ld be attended to by the model             (when `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](retrieval_rag.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...s_docs(self, docs, input_strings, prefix, n_docs, return_tensors=None):         r"""         Postprocessing retrie...

[View in documentation](retrieval_rag.py_docs.md)

### `return_tokenized_docs`

Occurrences: 3

Context: ...   self.ctx_encoder_tokenizer = None         self.return_tokenized_docs = False      @staticmethod     def _build_index(c...

[View in documentation](retrieval_rag.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...x=index,         )      def save_pretrained(self, save_directory):         if isinstance(self.index, CustomHFIndex...

[View in documentation](retrieval_rag.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...izer,             index=index,         )      def save_pretrained(self, save_directory):         if isinstance(self...

[View in documentation](retrieval_rag.py_docs.md)

### `save_to_disk`

Occurrences: 4

Context: ...set_path` and `index_path` after calling `dataset.save_to_disk(dataset_path)` "                 "and `dataset.ge...

[View in documentation](retrieval_rag.py_docs.md)

### `search_batch`

Occurrences: 1

Context: ...array, np.ndarray]:         _, ids = self.dataset.search_batch("embeddings", question_hidden_states, n_docs)    ...

[View in documentation](retrieval_rag.py_docs.md)

### `set_ctx_encoder_tokenizer`

Occurrences: 1

Context: ...c_ids, self.index.get_doc_dicts(doc_ids)      def set_ctx_encoder_tokenizer(self, ctx_encoder_tokenizer: PreTrainedTokenizer)...

[View in documentation](retrieval_rag.py_docs.md)

### `set_format`

Occurrences: 2

Context: ...mat(with_index=index_initialized)         dataset.set_format("numpy", columns=["embeddings"], output_all_colum...

[View in documentation](retrieval_rag.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ncoder_tokenizer.batch_decode(question_input_ids, skip_special_tokens=True)         context_input_ids, context_attentio...

[View in documentation](retrieval_rag.py_docs.md)

### `start_time`

Occurrences: 2

Context: ...es in question_hidden_states_batched:             start_time = time.time()             ids, vectors = self.ind...

[View in documentation](retrieval_rag.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...ention_mask"],                 },                 tensor_type=return_tensors,             )          else:     ...

[View in documentation](retrieval_rag.py_docs.md)

### `time`

Occurrences: 6

Context: ...mplementation."""  import os import pickle import time from collections.abc import Iterable from typing ...

[View in documentation](retrieval_rag.py_docs.md)

### `title_sep`

Occurrences: 1

Context: ...          out = (prefix + doc_title + self.config.title_sep + doc_text + self.config.doc_sep + input_string)....

[View in documentation](retrieval_rag.py_docs.md)

### `tokenization_rag`

Occurrences: 1

Context: ...ol from .configuration_rag import RagConfig from .tokenization_rag import RagTokenizer   if is_datasets_available():...

[View in documentation](retrieval_rag.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import numpy as np  from ...tokenization_utils import PreTrainedTokenizer from ...tokenization_u...

[View in documentation](retrieval_rag.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...nization_utils import PreTrainedTokenizer from ...tokenization_utils_base import BatchEncoding from ...utils import cached_...

[View in documentation](retrieval_rag.py_docs.md)

### `tokenized_doc_attention_mask`

Occurrences: 1

Context: ...tokenized_docs["input_ids"],                     "tokenized_doc_attention_mask": tokenized_docs["attention_mask"],              ...

[View in documentation](retrieval_rag.py_docs.md)

### `tokenized_doc_ids`

Occurrences: 1

Context: ...         "doc_ids": doc_ids,                     "tokenized_doc_ids": tokenized_docs["input_ids"],                   ...

[View in documentation](retrieval_rag.py_docs.md)

### `tokenized_docs`

Occurrences: 3

Context: ...ppend(docs[b_idx]["title"][doc_idx])              tokenized_docs = self.ctx_encoder_tokenizer(                 ret...

[View in documentation](retrieval_rag.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...dex name is 'compressed' or 'exact')     >>> from transformers import RagRetriever      >>> retriever = RagRetri...

[View in documentation](retrieval_rag.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt time from collections.abc import Iterable from typing import Optional  import numpy as np  from ...toke...

[View in documentation](retrieval_rag.py_docs.md)

### `use_dummy_dataset`

Occurrences: 8

Context: ...th to the serialized faiss index on disk.         use_dummy_dataset (`bool`, optional, defaults to `False`):         ...

[View in documentation](retrieval_rag.py_docs.md)

### `use_own_knowledge_dataset`

Occurrences: 2

Context: ... how to build the indexed dataset in examples/rag/use_own_knowledge_dataset.py     >>> from transformers import RagRetriever ...

[View in documentation](retrieval_rag.py_docs.md)

### `vector`

Occurrences: 2

Context: ...   shape `(batch_size, vector_size)`: A tensor of vector representations of retrieved documents.         "...

[View in documentation](retrieval_rag.py_docs.md)

### `vector_size`

Occurrences: 26

Context: ...idden_states (`np.ndarray` of shape `(batch_size, vector_size)`):                 An array of query vectors.   ...

[View in documentation](retrieval_rag.py_docs.md)

### `vectors_batched`

Occurrences: 3

Context: ...self.batch_size)         ids_batched = []         vectors_batched = []         for question_hidden_states in questi...

[View in documentation](retrieval_rag.py_docs.md)

### `wiki_dpr`

Occurrences: 6

Context: ...//storage.googleapis.com/huggingface-nlp/datasets/wiki_dpr/"   class Index:     """     A base class for the...

[View in documentation](retrieval_rag.py_docs.md)

### `wikipedia`

Occurrences: 1

Context: ...default "wiki_dpr" dataset with 21M passages from wikipedia (index name is 'compressed' or 'exact')     >>> f...

[View in documentation](retrieval_rag.py_docs.md)

### `with_embeddings`

Occurrences: 1

Context: ...               self.dataset_name,                 with_embeddings=True,                 with_index=True,           ...

[View in documentation](retrieval_rag.py_docs.md)

### `with_index`

Occurrences: 5

Context: ...ex_initialized         self._check_dataset_format(with_index=index_initialized)         dataset.set_format("nu...

[View in documentation](retrieval_rag.py_docs.md)

