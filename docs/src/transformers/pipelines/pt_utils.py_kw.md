# Keywords: pt_utils.py

**File**: `src/transformers/pipelines/pt_utils.py`
**Keywords extracted**: 36

---

## Keyword Index

### `BaseModelOutput`

Occurrences: 1

Context: ...  else:             # Batch data is assumed to be BaseModelOutput (or dict)             loader_batched = {}        ...

[View in documentation](pt_utils.py_docs.md)

### `ChunkIterator`

Occurrences: 1

Context: ... can start looking at the next item             # ChunkIterator will keep feeding until ALL elements of iterator ...

[View in documentation](pt_utils.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ts:                     loader (`torch.utils.data.DataLoader` or `Iterable`):                         The iter...

[View in documentation](pt_utils.py_docs.md)

### `Dataset`

Occurrences: 6

Context: ...y as np import torch from torch.utils.data import Dataset, IterableDataset  from ..utils.generic import Mod...

[View in documentation](pt_utils.py_docs.md)

### `IterableDataset`

Occurrences: 2

Context: ...mport torch from torch.utils.data import Dataset, IterableDataset  from ..utils.generic import ModelOutput   class ...

[View in documentation](pt_utils.py_docs.md)

### `KeyDataset`

Occurrences: 1

Context: ...r.append(item)         return accumulator   class KeyDataset(Dataset):     def __init__(self, dataset: Dataset...

[View in documentation](pt_utils.py_docs.md)

### `KeyPairDataset`

Occurrences: 1

Context: ...         return self.dataset[i][self.key]   class KeyPairDataset(Dataset):     def __init__(self, dataset: Dataset...

[View in documentation](pt_utils.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...set, IterableDataset  from ..utils.generic import ModelOutput   class PipelineDataset(Dataset):     def __init_...

[View in documentation](pt_utils.py_docs.md)

### `PipelineChunkIterator`

Occurrences: 2

Context: ...ling batches             return processed   class PipelineChunkIterator(PipelineIterator):     def __init__(self, loader,...

[View in documentation](pt_utils.py_docs.md)

### `PipelineDataset`

Occurrences: 1

Context: ...  from ..utils.generic import ModelOutput   class PipelineDataset(Dataset):     def __init__(self, dataset, process...

[View in documentation](pt_utils.py_docs.md)

### `PipelineIterator`

Occurrences: 4

Context: ..., **self.params)         return processed   class PipelineIterator(IterableDataset):     def __init__(self, loader, ...

[View in documentation](pt_utils.py_docs.md)

### `PipelinePackIterator`

Occurrences: 1

Context: ...elf.subiterator)         return processed   class PipelinePackIterator(PipelineIterator):     """     Roughly equivalent...

[View in documentation](pt_utils.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...processed = next(self.subiterator)         except StopIteration:             # When a preprocess iterator ends, w...

[View in documentation](pt_utils.py_docs.md)

### `__getitem__`

Occurrences: 3

Context: ...(self):         return len(self.dataset)      def __getitem__(self, i):         item = self.dataset[i]         ...

[View in documentation](pt_utils.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...lOutput   class PipelineDataset(Dataset):     def __init__(self, dataset, process, params):         self.dat...

[View in documentation](pt_utils.py_docs.md)

### `__iter__`

Occurrences: 3

Context: ..._(self):         return len(self.loader)      def __iter__(self):         self.iterator = iter(self.loader) ...

[View in documentation](pt_utils.py_docs.md)

### `__len__`

Occurrences: 4

Context: ...s = process         self.params = params      def __len__(self):         return len(self.dataset)      def ...

[View in documentation](pt_utils.py_docs.md)

### `__next__`

Occurrences: 3

Context: ...r_batch_index += 1         return result      def __next__(self):         if self._loader_batch_index is not...

[View in documentation](pt_utils.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ... Take correct batch data, but make it looked like batch_size=1                     # For compatibility with ot...

[View in documentation](pt_utils.py_docs.md)

### `expand_dims`

Occurrences: 3

Context: ...                     loader_batched[k] = tuple(np.expand_dims(el[self._loader_batch_index], 0) for el in elemen...

[View in documentation](pt_utils.py_docs.md)

### `first_tensor`

Occurrences: 11

Context: ...nstance(processed, torch.Tensor):                 first_tensor = processed             elif isinstance(processed...

[View in documentation](pt_utils.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...               continue                 if k in {"hidden_states", "attentions"} and isinstance(element, tuple):  ...

[View in documentation](pt_utils.py_docs.md)

### `is_last`

Occurrences: 14

Context: ...der:         packed.append(item)         if item["is_last"]:             yield packed             packed = ...

[View in documentation](pt_utils.py_docs.md)

### `loader_batch_data`

Occurrences: 1

Context: ...cated at `loader_batch_index` within the current `loader_batch_data`.         """         if isinstance(self._loader_...

[View in documentation](pt_utils.py_docs.md)

### `loader_batch_index`

Occurrences: 1

Context: ...elf):         """         Return item located at `loader_batch_index` within the current `loader_batch_data`.         ...

[View in documentation](pt_utils.py_docs.md)

### `loader_batch_item`

Occurrences: 5

Context: ... = iter(self.loader)         return self      def loader_batch_item(self):         """         Return item located at...

[View in documentation](pt_utils.py_docs.md)

### `loader_batch_size`

Occurrences: 20

Context: ...t):     def __init__(self, loader, infer, params, loader_batch_size=None):         """         Roughly equivalent to ...

[View in documentation](pt_utils.py_docs.md)

### `loader_batched`

Occurrences: 12

Context: ...f `loader` are supposed to come as batch, and are loader_batched here                         making it roughly be...

[View in documentation](pt_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import numpy as np import torch from torch.utils.data import D...

[View in documentation](pt_utils.py_docs.md)

### `observed_batch_size`

Occurrences: 8

Context: ...f isinstance(first_tensor, list):                 observed_batch_size = len(first_tensor)             else:            ...

[View in documentation](pt_utils.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...                continue                 if k == "past_key_values":                     continue                 if...

[View in documentation](pt_utils.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ...     return {"text": self.dataset[i][self.key1], "text_pair": self.dataset[i][self.key2]} ...

[View in documentation](pt_utils.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...tuple first                     element = element.to_tuple()                     if isinstance(element[0], t...

[View in documentation](pt_utils.py_docs.md)

### `torch`

Occurrences: 11

Context: ...import numpy as np import torch from torch.utils.data import Dataset, IterableDat...

[View in documentation](pt_utils.py_docs.md)

### `torch.utils.data`

Occurrences: 4

Context: ...import numpy as np import torch from torch.utils.data import Dataset, IterableDataset  from ..utils.gen...

[View in documentation](pt_utils.py_docs.md)

