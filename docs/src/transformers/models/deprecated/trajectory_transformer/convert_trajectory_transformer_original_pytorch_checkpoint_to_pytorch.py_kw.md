# Keywords: convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/deprecated/trajectory_transformer/convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 22

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...The Trajectory Transformers paper authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..., device):     """Converting Sequential blocks to ModuleList"""      gpt, gpt_epoch = utils.load_model(logbase...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Parser`

Occurrences: 3

Context: ...formers import TrajectoryTransformerModel   class Parser(utils.Parser):     dataset: str = "halfcheetah-me...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TrajectoryTransformer`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """TrajectoryTransformer pytorch checkpoint conversion"""  import torch im...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TrajectoryTransformerModel`

Occurrences: 2

Context: ...ajectory.utils as utils  from transformers import TrajectoryTransformerModel   class Parser(utils.Parser):     dataset: str = ...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch`

Occurrences: 3

Context: ...pert-v2"     config: str = "config.offline"   def convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch(logbase, dataset, loadpath, epoch, device):     "...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataset_name`

Occurrences: 1

Context: ...ginal_pytorch_checkpoint_to_pytorch.py --dataset <dataset_name>     ...     --gpt_loadpath <path_to_original_pyt...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `gpt_epoch`

Occurrences: 2

Context: ...ting Sequential blocks to ModuleList"""      gpt, gpt_epoch = utils.load_model(logbase, dataset, loadpath, ep...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `gpt_loadpath`

Occurrences: 2

Context: ...pytorch.py --dataset <dataset_name>     ...     --gpt_loadpath <path_to_original_pytorch_checkpoint>     ```    ...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...gpt.drop.state_dict())     trajectory_transformer.ln_f.load_state_dict(gpt.ln_f.state_dict())     trajec...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model`

Occurrences: 1

Context: ...ocks to ModuleList"""      gpt, gpt_epoch = utils.load_model(logbase, dataset, loadpath, epoch=epoch, device=d...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 11

Context: ...l(gpt.config)      trajectory_transformer.tok_emb.load_state_dict(gpt.tok_emb.state_dict())     trajectory_transfor...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ..._checkpoint>     ```     """      args = Parser().parse_args("plan")     convert_trajectory_transformer_origin...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `path_to_original_pytorch_checkpoint`

Occurrences: 1

Context: ...ataset <dataset_name>     ...     --gpt_loadpath <path_to_original_pytorch_checkpoint>     ```     """      args = Parser().parse_args(...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_emb`

Occurrences: 2

Context: ....tok_emb.state_dict())     trajectory_transformer.pos_emb = gpt.pos_emb     trajectory_transformer.drop.loa...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ... torch.save(trajectory_transformer.state_dict(), "pytorch_model.bin")   if __name__ == "__main__":     """     To...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 12

Context: ...y_transformer.tok_emb.load_state_dict(gpt.tok_emb.state_dict())     trajectory_transformer.pos_emb = gpt.pos_e...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tok_emb`

Occurrences: 2

Context: ...rmerModel(gpt.config)      trajectory_transformer.tok_emb.load_state_dict(gpt.tok_emb.state_dict())     tra...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...nsformer pytorch checkpoint conversion"""  import torch import trajectory.utils as utils  from transforme...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `trajectory.utils`

Occurrences: 1

Context: ...rch checkpoint conversion"""  import torch import trajectory.utils as utils  from transformers import TrajectoryTran...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `trajectory_transformer`

Occurrences: 14

Context: ...ataset, loadpath, epoch=epoch, device=device)     trajectory_transformer = TrajectoryTransformerModel(gpt.config)      tra...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...port torch import trajectory.utils as utils  from transformers import TrajectoryTransformerModel   class Parser(...

[View in documentation](convert_trajectory_transformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

