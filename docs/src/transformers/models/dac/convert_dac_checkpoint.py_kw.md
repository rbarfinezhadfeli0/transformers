# Keywords: convert_dac_checkpoint.py

**File**: `src/transformers/models/dac/convert_dac_checkpoint.py`
**Keywords extracted**: 72

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model",    ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `DacConfig`

Occurrences: 2

Context: ...rt torch.nn as nn  from transformers import (     DacConfig,     DacFeatureExtractor,     DacModel,     loggi...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `DacFeatureExtractor`

Occurrences: 3

Context: ...nn  from transformers import (     DacConfig,     DacFeatureExtractor,     DacModel,     logging, )   # checkpoints dow...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `DacModel`

Occurrences: 2

Context: ...ort (     DacConfig,     DacFeatureExtractor,     DacModel,     logging, )   # checkpoints downloaded using:...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Descript and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model",         default="dac_44khz", ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `apply_weight_norm`

Occurrences: 2

Context: ...arning(f"Unused weights: {unused_weights}")   def apply_weight_norm(model):     weight_norm = nn.utils.weight_norm   ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import fnmatch import re  import numpy as np impo...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rad() def convert_checkpoint(     model_name,     checkpoint_path,     pytorch_dump_folder_path,     sample_rate=16...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `codebook_dim`

Occurrences: 2

Context: ....n_codebooks = metadata["n_codebooks"]     config.codebook_dim = metadata["codebook_dim"]     config.decoder_hid...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `codebook_size`

Occurrences: 2

Context: ...ing_ratios = metadata["encoder_rates"]     config.codebook_size = metadata["codebook_size"]     config.n_codebook...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `convert_checkpoint`

Occurrences: 2

Context: ...orm(layer.res_unit3.conv2)   @torch.no_grad() def convert_checkpoint(     model_name,     checkpoint_path,     pytorch...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `decoder_dim`

Occurrences: 1

Context: ..._dim"]     config.decoder_hidden_size = metadata["decoder_dim"]     config.upsampling_ratios = metadata["decode...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...odebook_dim = metadata["codebook_dim"]     config.decoder_hidden_size = metadata["decoder_dim"]     config.upsampling_r...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `decoder_rates`

Occurrences: 1

Context: ...er_dim"]     config.upsampling_ratios = metadata["decoder_rates"]     config.quantizer_dropout = float(metadata["...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `downsampling_ratios`

Occurrences: 2

Context: ..._hidden_size = metadata["encoder_dim"]     config.downsampling_ratios = metadata["encoder_rates"]     config.codebook_s...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `encoder_dim`

Occurrences: 1

Context: ...args"]     config.encoder_hidden_size = metadata["encoder_dim"]     config.downsampling_ratios = metadata["enco...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `encoder_hidden_size`

Occurrences: 1

Context: ...ata = model_dict["metadata"]["kwargs"]     config.encoder_hidden_size = metadata["encoder_dim"]     config.downsampling...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `encoder_rates`

Occurrences: 1

Context: ..._dim"]     config.downsampling_ratios = metadata["encoder_rates"]     config.codebook_size = metadata["codebook_s...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...mpling_ratios))      model = DacModel(config)     feature_extractor = DacFeatureExtractor()     feature_extractor.sam...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `fnmatch`

Occurrences: 3

Context: ...tations under the License. import argparse import fnmatch import re  import numpy as np import torch import...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `full_name`

Occurrences: 3

Context: ..., }   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...in  logging.set_verbosity_info() logger = logging.get_logger("transformers.models.dac")   def match_pattern(st...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `hf_model`

Occurrences: 2

Context: ...n False   def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weights = []      if mod...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...R,     **MAPPING_DECODER, }   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...    config.sampling_rate = sample_rate     config.hop_length = int(np.prod(config.downsampling_ratios))      m...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...zed from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:         if key.ends...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...l.quantizer.quantizers:         weight_norm(layer.in_proj)         weight_norm(layer.out_proj)      weight_...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `is_used`

Occurrences: 3

Context: ...    for name, value in orig_dict.items():         is_used = False         for key, mapped_key in MAPPING.it...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `mapped_key`

Occurrences: 21

Context: ...items():         is_used = False         for key, mapped_key in MAPPING.items():             regex = re.compil...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `match_pattern`

Occurrences: 1

Context: ...gging.get_logger("transformers.models.dac")   def match_pattern(string, pattern):     # Split the pattern into pa...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `model_dict`

Occurrences: 3

Context: ...,     sample_rate=16000,     repo_id=None, ):     model_dict = torch.load(checkpoint_path, "cpu", weights_only...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weights = []      if model_name not ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...default 44kHz variant # python3 -m dac download --model_type 44khz # downloads the 44kHz variant # python3 -m ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `n_codebooks`

Occurrences: 2

Context: ...ebook_size = metadata["codebook_size"]     config.n_codebooks = metadata["n_codebooks"]     config.codebook_dim...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...      weight_norm(layer.res_unit3.conv2)   @torch.no_grad() def convert_checkpoint(     model_name,     che...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... import argparse import fnmatch import re  import numpy as np import torch import torch.nn as nn  from tr...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `orig_dict`

Occurrences: 2

Context: ...e     return False   def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weights = []  ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `original_checkpoint`

Occurrences: 2

Context: ...eature_extractor.sampling_rate = sample_rate      original_checkpoint = model_dict["state_dict"]      apply_weight_norm...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...ght_norm(layer.in_proj)         weight_norm(layer.out_proj)      weight_norm(model.encoder.conv1)     weight...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e used by DacFeatureExtractor")     args = parser.parse_args()      convert_checkpoint(         args.model, ar...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `pattern_block_count`

Occurrences: 3

Context: ...it(".")     string_parts = string.split(".")      pattern_block_count = string_block_count = 0      for part in pattern...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `pattern_parts`

Occurrences: 2

Context: ... pattern):     # Split the pattern into parts     pattern_parts = pattern.split(".")     string_parts = string.sp...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...Pushing to the hub...")         feature_extractor.push_to_hub(repo_id)         model.push_to_hub(repo_id)   if ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...ckpoint(     model_name,     checkpoint_path,     pytorch_dump_folder_path,     sample_rate=16000,     repo_id=None, ):     ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `quantizer_dropout`

Occurrences: 2

Context: ...ing_ratios = metadata["decoder_rates"]     config.quantizer_dropout = float(metadata["quantizer_dropout"])     config...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...e:             return True     return False   def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weig...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ...original_checkpoint, model, model_name)     model.remove_weight_norm()      model.save_pretrained(pytorch_dump_folder_...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...orch_dump_folder_path,     sample_rate=16000,     repo_id=None, ):     model_dict = torch.load(checkpoint_p...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `res_unit`

Occurrences: 8

Context: ...block.0".replace("*", r"\d+"): ["encoder.block", "res_unit", "snake1"],     "encoder.block.*.block.*.block.1...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `sample_rate`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     sample_rate=16000,     repo_id=None, ):     model_dict = torc...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...= float(metadata["quantizer_dropout"])     config.sampling_rate = sample_rate     config.hop_length = int(np.prod...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...l_name)     model.remove_weight_norm()      model.save_pretrained(pytorch_dump_folder_path)      if repo_id:       ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...MAPPING_QUANTIZER,     **MAPPING_DECODER, }   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...scriptinc/descript-audio-codec/tree/main  logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `should_ignore`

Occurrences: 1

Context: ...se '')} was initialized from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:  ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...ample_rate      original_checkpoint = model_dict["state_dict"]      apply_weight_norm(model)     recursively_l...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `string_block_count`

Occurrences: 3

Context: ...ts = string.split(".")      pattern_block_count = string_block_count = 0      for part in pattern_parts:         if pa...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `string_parts`

Occurrences: 2

Context: ... parts     pattern_parts = pattern.split(".")     string_parts = string.split(".")      pattern_block_count = st...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `torch`

Occurrences: 4

Context: ...port fnmatch import re  import numpy as np import torch import torch.nn as nn  from transformers import (...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...import re  import numpy as np import torch import torch.nn as nn  from transformers import (     DacConfig, ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...py as np import torch import torch.nn as nn  from transformers import (     DacConfig,     DacFeatureExtractor, ...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `unused_weights`

Occurrences: 4

Context: ...oad_weights(orig_dict, hf_model, model_name):     unused_weights = []      if model_name not in ["dac_16khz", "dac...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `upsampling_ratios`

Occurrences: 1

Context: ..._hidden_size = metadata["decoder_dim"]     config.upsampling_ratios = metadata["decoder_rates"]     config.quantizer_...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `weight_norm`

Occurrences: 22

Context: ...ed_weights}")   def apply_weight_norm(model):     weight_norm = nn.utils.weight_norm      for layer in model.qu...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `weight_type`

Occurrences: 18

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_dac_checkpoint.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...  model_dict = torch.load(checkpoint_path, "cpu", weights_only=True)      config = DacConfig()      metadata = m...

[View in documentation](convert_dac_checkpoint.py_docs.md)

