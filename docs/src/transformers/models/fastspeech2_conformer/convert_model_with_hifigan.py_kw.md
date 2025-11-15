# Keywords: convert_model_with_hifigan.py

**File**: `src/transformers/models/fastspeech2_conformer/convert_model_with_hifigan.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...p="Path to the output `FastSpeech2ConformerModel` PyTorch model.",     )     parser.add_argument(         "...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nvert FastSpeech2Conformer checkpoint."""  import argparse  import torch  from transformers import (     Fas...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...t_FastSpeech2ConformerWithHifiGan_checkpoint(     checkpoint_path,     yaml_config_path,     pytorch_dump_folder_pa...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `config_kwargs`

Occurrences: 2

Context: ...atible_state_dict)      # Prepare the vocoder     config_kwargs = remap_hifigan_yaml_config(yaml_config_path)    ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `convert_FastSpeech2ConformerWithHifiGan_checkpoint`

Occurrences: 2

Context: ..."transformers.models.FastSpeech2Conformer")   def convert_FastSpeech2ConformerWithHifiGan_checkpoint(     checkpoint_path,     yaml_config_path,     p...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `convert_espnet_state_dict_to_hf`

Occurrences: 2

Context: ...iginal_pytorch_checkpoint_to_pytorch import (     convert_espnet_state_dict_to_hf,     remap_model_yaml_config, ) from .convert_hif...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `convert_hifigan`

Occurrences: 1

Context: ..._dict_to_hf,     remap_model_yaml_config, ) from .convert_hifigan import load_weights, remap_hifigan_yaml_config   ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `espnet_checkpoint`

Occurrences: 3

Context: ...el = FastSpeech2ConformerModel(model_config)      espnet_checkpoint = torch.load(checkpoint_path, weights_only=True) ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.FastSpeech2Conformer")   def...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `hf_compatible_state_dict`

Occurrences: 2

Context: ...orch.load(checkpoint_path, weights_only=True)     hf_compatible_state_dict = convert_espnet_state_dict_to_hf(espnet_checkpoi...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...net_state_dict_to_hf(espnet_checkpoint)     model.load_state_dict(hf_compatible_state_dict)      # Prepare the voco...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `load_weights`

Occurrences: 2

Context: ...model_yaml_config, ) from .convert_hifigan import load_weights, remap_hifigan_yaml_config   logging.set_verbosit...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `model_config`

Occurrences: 3

Context: ..._ = remap_model_yaml_config(yaml_config_path)     model_config = FastSpeech2ConformerConfig(**model_params)     ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `model_params`

Occurrences: 2

Context: ...     repo_id=None, ):     # Prepare the model     model_params, *_ = remap_model_yaml_config(yaml_config_path)  ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()      convert_FastSpeech2ConformerWithHifiGan_ch...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...ushing to the hub...")         with_hifigan_model.push_to_hub(repo_id)   if __name__ == "__main__":     parser ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...t(     checkpoint_path,     yaml_config_path,     pytorch_dump_folder_path,     repo_id=None, ):     # Prepare the model    ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `remap_hifigan_yaml_config`

Occurrences: 2

Context: ...fig, ) from .convert_hifigan import load_weights, remap_hifigan_yaml_config   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `remap_model_yaml_config`

Occurrences: 2

Context: ...import (     convert_espnet_state_dict_to_hf,     remap_model_yaml_config, ) from .convert_hifigan import load_weights, rem...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...ml_config_path,     pytorch_dump_folder_path,     repo_id=None, ):     # Prepare the model     model_params...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...n_model.vocoder = vocoder      with_hifigan_model.save_pretrained(pytorch_dump_folder_path)      if repo_id:       ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...load_weights, remap_hifigan_yaml_config   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `torch`

Occurrences: 2

Context: ...Conformer checkpoint."""  import argparse  import torch  from transformers import (     FastSpeech2Confor...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...eckpoint."""  import argparse  import torch  from transformers import (     FastSpeech2ConformerConfig,     Fast...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `vocoder_config`

Occurrences: 4

Context: ...= remap_hifigan_yaml_config(yaml_config_path)     vocoder_config = FastSpeech2ConformerHifiGanConfig(**config_kwar...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...  espnet_checkpoint = torch.load(checkpoint_path, weights_only=True)     hf_compatible_state_dict = convert_espn...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `with_hifigan_model`

Occurrences: 5

Context: ...thHifiGanConfig(model_config, vocoder_config)     with_hifigan_model = FastSpeech2ConformerWithHifiGan(config)     wit...

[View in documentation](convert_model_with_hifigan.py_docs.md)

### `yaml_config_path`

Occurrences: 5

Context: ...rWithHifiGan_checkpoint(     checkpoint_path,     yaml_config_path,     pytorch_dump_folder_path,     repo_id=None, ...

[View in documentation](convert_model_with_hifigan.py_docs.md)

