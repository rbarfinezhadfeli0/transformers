# Keywords: convert_dia_to_hf.py

**File**: `src/transformers/models/dia/convert_dia_to_hf.py`
**Keywords extracted**: 66

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # # Required parameters     parser.add_argu...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `DacModel`

Occurrences: 2

Context: ... import load_file  from transformers import (     DacModel,     DiaConfig,     DiaFeatureExtractor,     DiaF...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `DiaConfig`

Occurrences: 3

Context: ...ile  from transformers import (     DacModel,     DiaConfig,     DiaFeatureExtractor,     DiaForConditionalGe...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `DiaFeatureExtractor`

Occurrences: 2

Context: ...formers import (     DacModel,     DiaConfig,     DiaFeatureExtractor,     DiaForConditionalGeneration,     DiaProcesso...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `DiaForConditionalGeneration`

Occurrences: 2

Context: ...odel,     DiaConfig,     DiaFeatureExtractor,     DiaForConditionalGeneration,     DiaProcessor,     DiaTokenizer,     Generati...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `DiaProcessor`

Occurrences: 2

Context: ...reExtractor,     DiaForConditionalGeneration,     DiaProcessor,     DiaTokenizer,     GenerationConfig, ) from t...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `DiaTokenizer`

Occurrences: 2

Context: ...iaForConditionalGeneration,     DiaProcessor,     DiaTokenizer,     GenerationConfig, ) from transformers.utils....

[View in documentation](convert_dia_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...neration,     DiaProcessor,     DiaTokenizer,     GenerationConfig, ) from transformers.utils.import_utils import _i...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `Hugging`

Occurrences: 3

Context: ...e. """Converts a Dia model in Nari Labs format to Hugging Face format."""  import argparse import os import...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The Nari Labs and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...kage_available("tiktoken"):                 raise ModuleNotFoundError(                     """`tiktoken` is not install...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...onV/Dia-1.6B", type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `_is_package_available`

Occurrences: 2

Context: ...ig, ) from transformers.utils.import_utils import _is_package_available   # Provide just the list of layer keys you want ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...ntParser()     # # Required parameters     parser.add_argument(         "--checkpoint_path", type=str, default="...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...path = snapshot_download(repo_id=checkpoint_path, allow_patterns=["*.pth", "*.safetensors"])     print(f"Downloade...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ri Labs format to Hugging Face format."""  import argparse import os import re  import torch from huggingfac...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 12

Context: ...l_generation_config   def convert_dia_model_to_hf(checkpoint_path, verbose=False):     """     Converts a Dia model...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `convert_dia_model_to_hf`

Occurrences: 2

Context: ... length      return model_generation_config   def convert_dia_model_to_hf(checkpoint_path, verbose=False):     """     Conv...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `convert_preprocessor`

Occurrences: 2

Context: ...model."     )     parser.add_argument(         "--convert_preprocessor",         type=bool,         default=True,       ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 4

Context: ...nt_path, "cpu")      # Conversion starts here     converted_state_dict = {}     embeddings = {}     for key, tensor in n...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `cross_attention`

Occurrences: 4

Context: ...f_attention.o_proj.weight",     "decoder.layers.*.cross_attention.q_proj.weight",     "decoder.layers.*.cross_atten...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ..._model_config = False     model_generation_config.do_sample = True     model_generation_config.top_k = 45    ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...p.gate_up_proj.weight",     "encoder.layers.*.mlp.down_proj.weight",     "encoder.layers.*.self_attention.q_p...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `embeddings_key`

Occurrences: 4

Context: ...annel         if "embeddings" in key:             embeddings_key = key.rsplit(".", 2)[0] + ".embed.weight"        ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...):     model_generation_config = GenerationConfig.from_model_config(config)     model_generation_config._from_model_c...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...         DiaTokenizer(),                 DacModel.from_pretrained("descript/dac_44khz"),             )             ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `gate_up_proj`

Occurrences: 3

Context: ... fix shape_mappings = [     "encoder.layers.*.mlp.gate_up_proj.weight",     "encoder.layers.*.mlp.down_proj.weig...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...)      # Overwrite generation config     hf_model.generation_config = get_generation_config(DiaConfig())      return ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `get_generation_config`

Occurrences: 2

Context: ...,     "mlp.wi_fused": "mlp.gate_up_proj", }   def get_generation_config(config):     model_generation_config = Generation...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `guidance_scale`

Occurrences: 1

Context: ...fig.temperature = 1.2     model_generation_config.guidance_scale = 3.0     model_generation_config.max_length = 30...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `hf_model`

Occurrences: 5

Context: ...1.6B model     with torch.device("meta"):         hf_model = DiaForConditionalGeneration(config=DiaConfig())...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `hf_model_dict`

Occurrences: 3

Context: ...aForConditionalGeneration(config=DiaConfig())     hf_model_dict = hf_model.state_dict()     hf_model_keys = hf_mo...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `hf_model_keys`

Occurrences: 2

Context: ...())     hf_model_dict = hf_model.state_dict()     hf_model_keys = hf_model_dict.keys()      # Iterate through dir...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...         DiaFeatureExtractor(sampling_rate=44100, hop_length=512),                 DiaTokenizer(),            ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t argparse import os import re  import torch from huggingface_hub import snapshot_download from safetensors.torch i...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...,     GenerationConfig, ) from transformers.utils.import_utils import _is_package_available   # Provide just the...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...roj.weight",     "encoder.layers.*.self_attention.k_proj.weight",     "encoder.layers.*.self_attention.v_p...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...t snapshot_download from safetensors.torch import load_file  from transformers import (     DacModel,     Dia...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `load_function`

Occurrences: 3

Context: ...    if file.endswith(".safetensors"):             load_function = load_file         elif file.endswith(".pth"):  ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...Load converted weights into HF model     hf_model.load_state_dict(converted_state_dict, assign=True)      # Overwri...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `logits_dense`

Occurrences: 4

Context: ...rs.*.cross_attention.o_proj.weight",     "decoder.logits_dense.weight", ]  # Provide renamings here rename_mappi...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `max_length`

Occurrences: 1

Context: ....guidance_scale = 3.0     model_generation_config.max_length = 3072  # Decoder max length      return model_ge...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `model_generation_config`

Occurrences: 9

Context: ...proj", }   def get_generation_config(config):     model_generation_config = GenerationConfig.from_model_config(config)     ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `nari_state_dict`

Occurrences: 2

Context: ...ath = os.path.join(checkpoint_path, files[0])     nari_state_dict = load_function(checkpoint_path, "cpu")      # Co...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...roj.weight",     "encoder.layers.*.self_attention.o_proj.weight",     "decoder.layers.*.mlp.gate_up_proj.w...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...tion during conversion.",     )     args = parser.parse_args()      model = convert_dia_model_to_hf(args.check...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...points"     )     parser.add_argument(         "--pytorch_dump_folder_path", default="AntonV/Dia-1.6B", type=str, help="Path...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...roj.weight",     "encoder.layers.*.self_attention.q_proj.weight",     "encoder.layers.*.self_attention.k_p...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `rename_mapping`

Occurrences: 2

Context: ...logits_dense.weight", ]  # Provide renamings here rename_mapping = {     "mlp.wo": "mlp.down_proj",     "mlp.wi_fu...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...h is None     checkpoint_path = snapshot_download(repo_id=checkpoint_path, allow_patterns=["*.pth", "*.safe...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...rom huggingface_hub import snapshot_download from safetensors.torch import load_file  from transformers import (     ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...DiaProcessor(                 DiaFeatureExtractor(sampling_rate=44100, hop_length=512),                 DiaTokeni...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: .../dac_44khz"),             )             processor.save_pretrained(args.pytorch_dump_folder_path)      model.save_pr...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `self_attention`

Occurrences: 8

Context: ...rs.*.mlp.down_proj.weight",     "encoder.layers.*.self_attention.q_proj.weight",     "encoder.layers.*.self_attent...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `shape_mappings`

Occurrences: 2

Context: ...ovide just the list of layer keys you want to fix shape_mappings = [     "encoder.layers.*.mlp.gate_up_proj.weight...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...port re  import torch from huggingface_hub import snapshot_download from safetensors.torch import load_file  from tra...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...(config=DiaConfig())     hf_model_dict = hf_model.state_dict()     hf_model_keys = hf_model_dict.keys()      #...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `target_shape`

Occurrences: 4

Context: ...      tensor_shape = tensor.shape                 target_shape = hf_model_dict[key].shape                 try:  ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `tensor_shape`

Occurrences: 2

Context: ...         if key in hf_model_keys:                 tensor_shape = tensor.shape                 target_shape = hf_...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...nfig.do_sample = True     model_generation_config.top_k = 45     model_generation_config.top_p = 0.95    ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ion_config.top_k = 45     model_generation_config.top_p = 0.95     model_generation_config.temperature = ...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...."""  import argparse import os import re  import torch from huggingface_hub import snapshot_download fro...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...oad from safetensors.torch import load_file  from transformers import (     DacModel,     DiaConfig,     DiaFeat...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...r,     DiaTokenizer,     GenerationConfig, ) from transformers.utils.import_utils import _is_package_available   # Provide just the...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...roj.weight",     "encoder.layers.*.self_attention.v_proj.weight",     "encoder.layers.*.self_attention.o_p...

[View in documentation](convert_dia_to_hf.py_docs.md)

### `wi_fused`

Occurrences: 1

Context: ...pping = {     "mlp.wo": "mlp.down_proj",     "mlp.wi_fused": "mlp.gate_up_proj", }   def get_generation_conf...

[View in documentation](convert_dia_to_hf.py_docs.md)

