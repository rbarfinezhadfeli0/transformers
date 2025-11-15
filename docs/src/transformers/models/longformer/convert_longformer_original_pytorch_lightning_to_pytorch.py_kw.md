# Keywords: convert_longformer_original_pytorch_lightning_to_pytorch.py

**File**: `src/transformers/models/longformer/convert_longformer_original_pytorch_lightning_to_pytorch.py`
**Keywords extracted**: 31

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `LightningModel`

Occurrences: 2

Context: ...rmerForQuestionAnswering, LongformerModel   class LightningModel(pl.LightningModule):     def __init__(self, model...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `LightningModule`

Occurrences: 1

Context: ...wering, LongformerModel   class LightningModel(pl.LightningModule):     def __init__(self, model):         super()....

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `LongformerForQuestionAnswering`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import LongformerForQuestionAnswering, LongformerModel   class LightningModel(pl.Lightn...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `LongformerModel`

Occurrences: 2

Context: ...ansformers import LongformerForQuestionAnswering, LongformerModel   class LightningModel(pl.LightningModule):     d...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...   required=True,         help="Path the official PyTorch Lightning Checkpoint.",     )     parser.add_argu...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class LightningModel(pl.LightningModule):     def __init__(self, model):         super().__init__()         ...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--longformer_model",         default=No...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert RoBERTa checkpoint."""  import argparse  import pytorch_lightning as pl import torch from...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `convert_longformer_qa_checkpoint_to_pytorch`

Occurrences: 2

Context: ...o do so     def forward(self):         pass   def convert_longformer_qa_checkpoint_to_pytorch(     longformer_model: str, longformer_question_a...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `forward`

Occurrences: 1

Context: ... only because lightning requires to do so     def forward(self):         pass   def convert_longformer_qa_c...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...model identifier     longformer = LongformerModel.from_pretrained(longformer_model)     lightning_model = Lightning...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...    self.qa_outputs = nn.Linear(self.model.config.hidden_size, self.num_labels)      # implement only because l...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `lightning_model`

Occurrences: 4

Context: ...formerModel.from_pretrained(longformer_model)     lightning_model = LightningModel(longformer)      ckpt = torch.lo...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...ce("cpu"), weights_only=True)     lightning_model.load_state_dict(ckpt["state_dict"])      # init longformer questi...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `longformer_for_qa`

Occurrences: 5

Context: ...   # init longformer question answering model     longformer_for_qa = LongformerForQuestionAnswering.from_pretrained(...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `longformer_model`

Occurrences: 5

Context: ... convert_longformer_qa_checkpoint_to_pytorch(     longformer_model: str, longformer_question_answering_ckpt_path: st...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `longformer_question_answering_ckpt_path`

Occurrences: 4

Context: ...checkpoint_to_pytorch(     longformer_model: str, longformer_question_answering_ckpt_path: str, pytorch_dump_folder_path: str ):     # load...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...rch.load(longformer_question_answering_ckpt_path, map_location=torch.device("cpu"), weights_only=True)     light...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `model`

Occurrences: 11

Context: ...Model(pl.LightningModule):     def __init__(self, model):         super().__init__()         self.model =...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ..._init__()         self.model = model         self.num_labels = 2         self.qa_outputs = nn.Linear(self.mode...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_longformer_qa_checkpoint_to_pytorch...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...tr, longformer_question_answering_ckpt_path: str, pytorch_dump_folder_path: str ):     # load longformer model from model id...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `pytorch_lightning`

Occurrences: 1

Context: ...t RoBERTa checkpoint."""  import argparse  import pytorch_lightning as pl import torch from torch import nn  from tra...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `qa_outputs`

Occurrences: 3

Context: ... = model         self.num_labels = 2         self.qa_outputs = nn.Linear(self.model.config.hidden_size, self.n...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...qa.eval()      # save model     longformer_for_qa.save_pretrained(pytorch_dump_folder_path)      print(f"Conversion...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...y=True)     lightning_model.load_state_dict(ckpt["state_dict"])      # init longformer question answering mode...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...t argparse  import pytorch_lightning as pl import torch from torch import nn  from transformers import Lo...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ing as pl import torch from torch import nn  from transformers import LongformerForQuestionAnswering, Longformer...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...ring_ckpt_path, map_location=torch.device("cpu"), weights_only=True)     lightning_model.load_state_dict(ckpt["s...

[View in documentation](convert_longformer_original_pytorch_lightning_to_pytorch.py_docs.md)

