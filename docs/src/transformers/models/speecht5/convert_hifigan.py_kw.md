# Keywords: convert_hifigan.py

**File**: `src/transformers/models/speecht5/convert_hifigan.py`
**Keywords extracted**: 39

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_hifigan.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...imitations under the License. """Convert SpeechT5 HiFi-GAN checkpoint."""  import argparse  import numpy...

[View in documentation](convert_hifigan.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_hifigan.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_hifigan.py_docs.md)

### `SpeechT5HifiGan`

Occurrences: 2

Context: ...umpy as np import torch  from transformers import SpeechT5HifiGan, SpeechT5HifiGanConfig, logging   logging.set_ver...

[View in documentation](convert_hifigan.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_hifigan.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...ights(checkpoint, hf_model, config):     hf_model.apply_weight_norm()      hf_model.conv_pre.weight_g.data = checkpoi...

[View in documentation](convert_hifigan.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..."Convert SpeechT5 HiFi-GAN checkpoint."""  import argparse  import numpy as np import torch  from transforme...

[View in documentation](convert_hifigan.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rch.no_grad() def convert_hifigan_checkpoint(     checkpoint_path,     stats_path,     pytorch_dump_folder_path,   ...

[View in documentation](convert_hifigan.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...    stats_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     if config_path is ...

[View in documentation](convert_hifigan.py_docs.md)

### `conv_post`

Occurrences: 3

Context: ...nt[f"blocks.{i}.convs2.{j}.1.bias"]      hf_model.conv_post.weight_g.data = checkpoint["output_conv.1.weight_...

[View in documentation](convert_hifigan.py_docs.md)

### `conv_pre`

Occurrences: 3

Context: ...):     hf_model.apply_weight_norm()      hf_model.conv_pre.weight_g.data = checkpoint["input_conv.weight_g"]...

[View in documentation](convert_hifigan.py_docs.md)

### `convert_hifigan_checkpoint`

Occurrences: 2

Context: ...model.remove_weight_norm()   @torch.no_grad() def convert_hifigan_checkpoint(     checkpoint_path,     stats_path,     pytorch...

[View in documentation](convert_hifigan.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...ale = stats[1].reshape(-1)     model.mean = torch.from_numpy(mean).float()     model.scale = torch.from_numpy(...

[View in documentation](convert_hifigan.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... not None:         config = SpeechT5HifiGanConfig.from_pretrained(config_path)     else:         config = SpeechT5H...

[View in documentation](convert_hifigan.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.speecht5")   def load_weight...

[View in documentation](convert_hifigan.py_docs.md)

### `hf_model`

Occurrences: 18

Context: ....models.speecht5")   def load_weights(checkpoint, hf_model, config):     hf_model.apply_weight_norm()      h...

[View in documentation](convert_hifigan.py_docs.md)

### `input_conv`

Occurrences: 3

Context: ...    hf_model.conv_pre.weight_g.data = checkpoint["input_conv.weight_g"]     hf_model.conv_pre.weight_v.data = ...

[View in documentation](convert_hifigan.py_docs.md)

### `load_weights`

Occurrences: 2

Context: ....get_logger("transformers.models.speecht5")   def load_weights(checkpoint, hf_model, config):     hf_model.apply...

[View in documentation](convert_hifigan.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ias"]      hf_model.remove_weight_norm()   @torch.no_grad() def convert_hifigan_checkpoint(     checkpoint_...

[View in documentation](convert_hifigan.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... HiFi-GAN checkpoint."""  import argparse  import numpy as np import torch  from transformers import Spee...

[View in documentation](convert_hifigan.py_docs.md)

### `orig_checkpoint`

Occurrences: 2

Context: ...onfig()      model = SpeechT5HifiGan(config)      orig_checkpoint = torch.load(checkpoint_path, weights_only=True) ...

[View in documentation](convert_hifigan.py_docs.md)

### `output_conv`

Occurrences: 3

Context: ...   hf_model.conv_post.weight_g.data = checkpoint["output_conv.1.weight_g"]     hf_model.conv_post.weight_v.data...

[View in documentation](convert_hifigan.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_hifigan_checkpoint(         args.ch...

[View in documentation](convert_hifigan.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...     print("Pushing to the hub...")         model.push_to_hub(repo_id)   if __name__ == "__main__":     parser ...

[View in documentation](convert_hifigan.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...ckpoint(     checkpoint_path,     stats_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     i...

[View in documentation](convert_hifigan.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ... = checkpoint["output_conv.1.bias"]      hf_model.remove_weight_norm()   @torch.no_grad() def convert_hifigan_checkpoi...

[View in documentation](convert_hifigan.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...torch_dump_folder_path,     config_path=None,     repo_id=None, ):     if config_path is not None:         ...

[View in documentation](convert_hifigan.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 1

Context: ...kernel_sizes)):         for j in range(len(config.resblock_dilation_sizes)):             hf_model.resblocks[i].convs1[j].we...

[View in documentation](convert_hifigan.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 1

Context: ... in range(len(config.upsample_rates) * len(config.resblock_kernel_sizes)):         for j in range(len(config.resblock_dil...

[View in documentation](convert_hifigan.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...cale = torch.from_numpy(scale).float()      model.save_pretrained(pytorch_dump_folder_path)      if repo_id:       ...

[View in documentation](convert_hifigan.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...HifiGan, SpeechT5HifiGanConfig, logging   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_hifigan.py_docs.md)

### `stats_path`

Occurrences: 4

Context: ...vert_hifigan_checkpoint(     checkpoint_path,     stats_path,     pytorch_dump_folder_path,     config_path=No...

[View in documentation](convert_hifigan.py_docs.md)

### `torch`

Occurrences: 5

Context: ...t."""  import argparse  import numpy as np import torch  from transformers import SpeechT5HifiGan, Speech...

[View in documentation](convert_hifigan.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...t argparse  import numpy as np import torch  from transformers import SpeechT5HifiGan, SpeechT5HifiGanConfig, lo...

[View in documentation](convert_hifigan.py_docs.md)

### `upsample_rates`

Occurrences: 2

Context: ..."input_conv.bias"]      for i in range(len(config.upsample_rates)):         hf_model.upsampler[i].weight_g.data = ...

[View in documentation](convert_hifigan.py_docs.md)

### `weight_g`

Occurrences: 10

Context: ..._model.apply_weight_norm()      hf_model.conv_pre.weight_g.data = checkpoint["input_conv.weight_g"]     hf_m...

[View in documentation](convert_hifigan.py_docs.md)

### `weight_v`

Occurrences: 10

Context: ...oint["input_conv.weight_g"]     hf_model.conv_pre.weight_v.data = checkpoint["input_conv.weight_v"]     hf_m...

[View in documentation](convert_hifigan.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...    orig_checkpoint = torch.load(checkpoint_path, weights_only=True)     load_weights(orig_checkpoint["model"]["...

[View in documentation](convert_hifigan.py_docs.md)

