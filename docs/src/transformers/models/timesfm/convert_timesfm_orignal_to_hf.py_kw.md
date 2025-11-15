# Keywords: convert_timesfm_orignal_to_hf.py

**File**: `src/transformers/models/timesfm/convert_timesfm_orignal_to_hf.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...conv.shape}")   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--output_dir"...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ....copy_(old_attr.data)  # Copy data         except AttributeError:             print(f"Skipping {old_key} (not foun...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `TimesFm`

Occurrences: 2

Context: ...tmp_model_path, exist_ok=True)      tfm = timesfm.TimesFm(         hparams=timesfm.TimesFmHparams(         ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `TimesFmCheckpoint`

Occurrences: 2

Context: ...t_len=2048,         ),         checkpoint=timesfm.TimesFmCheckpoint(huggingface_repo_id=huggingface_repo_id),     )  ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `TimesFmConfig`

Occurrences: 2

Context: ...rt timesfm import torch  from transformers import TimesFmConfig, TimesFmModelForPrediction   """ Sample usage:  `...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `TimesFmHparams`

Occurrences: 2

Context: ...   tfm = timesfm.TimesFm(         hparams=timesfm.TimesFmHparams(             backend="cuda" if torch.cuda.is_avai...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `TimesFmModelForPrediction`

Occurrences: 3

Context: ...rt torch  from transformers import TimesFmConfig, TimesFmModelForPrediction   """ Sample usage:  ``` python src/transformers/...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...quantile_diff > QUANTILE_THRESHOLD:         raise ValueError(             f"Output mismatch detected!\n"      ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--output_dir",         required=True,  ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import os import re import shutil  import numpy a...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...model_path,         dtype=torch.bfloat16,         attn_implementation="sdpa",     ).to("cuda" if torch.cuda.is_availabl...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `attr_name`

Occurrences: 2

Context: ...ng like `layers[0]`         if match:             attr_name, index = match.groups()             obj = getattr...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `check_outputs`

Occurrences: 2

Context: ...lization)     shutil.rmtree(tmp_model_path)   def check_outputs(model_path, huggingface_repo_id):     """Compares...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `context_len`

Occurrences: 3

Context: ...      use_positional_embedding=False,             context_len=2048,         ),         checkpoint=timesfm.Times...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `context_length`

Occurrences: 1

Context: ...patch_length=tfm.hparams.input_patch_len,         context_length=tfm.hparams.context_len,         horizon_length=t...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `convert_timesfm_orignal_to_hf`

Occurrences: 1

Context: ...sage:  ``` python src/transformers/models/timesfm/convert_timesfm_orignal_to_hf.py \     --output_dir /output/path ``` """   def ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `converted`

Occurrences: 3

Context: ...id):     """Compares outputs between original and converted models."""     print("\nChecking model outputs......

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `converted_model`

Occurrences: 3

Context: ...e_repo_id),     )      # Load converted model     converted_model = TimesFmModelForPrediction.from_pretrained(     ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...as",         "stacked_transformer.layers[{i}].mlp.down_proj.weight": "decoder.layers[{i}].mlp.down_proj.weigh...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...m-2.0-500m-pytorch"):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_pat...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `forecast_input`

Occurrences: 3

Context: ... to evaluation mode      # Create test inputs     forecast_input = [         np.sin(np.linspace(0, 20, 100)),     ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `forecast_input_tensor`

Occurrences: 2

Context: ...      # Convert inputs to sequence of tensors     forecast_input_tensor = [         torch.tensor(ts, dtype=torch.bfloat16...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `freq_emb`

Occurrences: 2

Context: ...der.input_ff_layer.residual_layer.bias",         "freq_emb.weight": "decoder.freq_emb.weight",         "hori...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `frequency_input`

Occurrences: 3

Context: ...       np.sin(np.linspace(0, 20, 400)),     ]     frequency_input = [0, 1, 2]      # Get predictions from original ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `frequency_input_tensor`

Occurrences: 2

Context: ..."cpu")         for ts in forecast_input     ]     frequency_input_tensor = torch.tensor(frequency_input, dtype=torch.long)...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...l     converted_model = TimesFmModelForPrediction.from_pretrained(         model_path,         dtype=torch.bfloat16...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `full_predictions`

Occurrences: 1

Context: ....numpy()         quantile_forecast_conv = outputs.full_predictions.float().cpu().numpy()      # Compare outputs     ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...ng",         "stacked_transformer.layers[{i}].mlp.gate_proj.weight": "decoder.layers[{i}].mlp.gate_proj.weigh...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `get_nested_attr`

Occurrences: 8

Context: ....py \     --output_dir /output/path ``` """   def get_nested_attr(obj, key):     """Recursively retrieves an attrib...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...intermediate_size=tfm.hparams.model_dims,         head_dim=tfm.hparams.model_dims // tfm.hparams.num_heads, ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `hidden_layer`

Occurrences: 4

Context: ...  MODEL_LAYER_MAPPING = {         "input_ff_layer.hidden_layer[0].weight": "decoder.input_ff_layer.input_layer.w...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_hidden_layers=tfm.hparams.num_layers,         hidden_size=tfm.hparams.model_dims,         intermediate_size...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `horizon_ff_layer`

Occurrences: 12

Context: ..._emb.weight": "decoder.freq_emb.weight",         "horizon_ff_layer.hidden_layer[0].weight": "horizon_ff_layer.input_...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `horizon_len`

Occurrences: 3

Context: ...,             per_core_batch_size=32,             horizon_len=128,             input_patch_len=32,             ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `horizon_length`

Occurrences: 1

Context: ...  context_length=tfm.hparams.context_len,         horizon_length=tfm.hparams.horizon_len,         num_hidden_layer...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `huggingface_repo_id`

Occurrences: 10

Context: ... write_model(model_path, safe_serialization=True, huggingface_repo_id="google/timesfm-2.0-500m-pytorch"):     os.makedi...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `input_ff_layer`

Occurrences: 12

Context: ...former model     MODEL_LAYER_MAPPING = {         "input_ff_layer.hidden_layer[0].weight": "decoder.input_ff_layer....

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `input_layer`

Occurrences: 4

Context: ....hidden_layer[0].weight": "decoder.input_ff_layer.input_layer.weight",         "input_ff_layer.hidden_layer[0]....

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...m.bias",         "stacked_transformer.layers[{i}].input_layernorm.weight": "decoder.layers[{i}].input_layernorm.wei...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `input_patch_len`

Occurrences: 3

Context: ...size=32,             horizon_len=128,             input_patch_len=32,             output_patch_len=128,            ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...      hidden_size=tfm.hparams.model_dims,         intermediate_size=tfm.hparams.model_dims,         head_dim=tfm.hpar...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `is_available`

Occurrences: 5

Context: ...Hparams(             backend="cuda" if torch.cuda.is_available() else "cpu",             per_core_batch_size=32,...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `k_attr`

Occurrences: 2

Context: ...replace("qkv_proj", "k_proj")                     k_attr = get_nested_attr(timesfm_model, k_key)          ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `k_key`

Occurrences: 2

Context: ...py_(q_proj.data)  # Copy data                     k_key = new_key.replace("qkv_proj", "k_proj")          ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...o q, k, v projections                     q_proj, k_proj, v_proj = (                         old_attr[: tf...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...as",         "stacked_transformer.layers[{i}].mlp.layer_norm.weight": "decoder.layers[{i}].mlp.layer_norm.weig...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `max_point_diff`

Occurrences: 4

Context: ...tile_forecast_orig - quantile_forecast_conv)      max_point_diff = point_forecast_diff.max()     mean_point_diff =...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `max_quantile_diff`

Occurrences: 4

Context: ... mean_point_diff = point_forecast_diff.mean()     max_quantile_diff = quantile_forecast_diff.max()     mean_quantile_...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `mean_point_diff`

Occurrences: 2

Context: ...   max_point_diff = point_forecast_diff.max()     mean_point_diff = point_forecast_diff.mean()     max_quantile_dif...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `mean_predictions`

Occurrences: 1

Context: ..._dict=True)         point_forecast_conv = outputs.mean_predictions.float().cpu().numpy()         quantile_forecast_c...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `mean_quantile_diff`

Occurrences: 2

Context: ..._quantile_diff = quantile_forecast_diff.max()     mean_quantile_diff = quantile_forecast_diff.mean()      print("\nOut...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `model_dims`

Occurrences: 9

Context: ...h_len=128,             num_layers=50,             model_dims=1280,             use_positional_embedding=False,...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `model_path`

Occurrences: 7

Context: ...attribute access     return obj   def write_model(model_path, safe_serialization=True, huggingface_repo_id="go...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `new_attr`

Occurrences: 4

Context: ...ey)  # Get tensor from original model             new_attr = get_nested_attr(timesfm_model, new_key)  # Get ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `new_key`

Occurrences: 7

Context: ....input_layernorm.weight",     }      for old_key, new_key in MODEL_LAYER_MAPPING.items():         try:     ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `new_template`

Occurrences: 2

Context: ...i in range(num_layers):         for old_template, new_template in TRANSFORMER_LAYER_MAPPING.items():            ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...t predictions from converted model     with torch.no_grad():         outputs = converted_model(past_values=...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rams.model_dims // tfm.hparams.num_heads,         num_attention_heads=tfm.hparams.num_heads,         use_positional_emb...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...   head_dim=tfm.hparams.model_dims // tfm.hparams.num_heads,         num_attention_heads=tfm.hparams.num_head...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...  horizon_length=tfm.hparams.horizon_len,         num_hidden_layers=tfm.hparams.num_layers,         hidden_size=tfm.h...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...32,             output_patch_len=128,             num_layers=50,             model_dims=1280,             use_...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...rgparse import os import re import shutil  import numpy as np import timesfm import torch  from transform...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...       "stacked_transformer.layers[{i}].self_attn.o_proj.weight": "decoder.layers[{i}].self_attn.o_proj.we...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `old_attr`

Occurrences: 7

Context: ...L_LAYER_MAPPING.items():         try:             old_attr = get_nested_attr(original_model, old_key)  # Get...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `old_key`

Occurrences: 7

Context: ...yers[{i}].input_layernorm.weight",     }      for old_key, new_key in MODEL_LAYER_MAPPING.items():         ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `old_template`

Occurrences: 2

Context: ...yers)     for i in range(num_layers):         for old_template, new_template in TRANSFORMER_LAYER_MAPPING.items(...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `original`

Occurrences: 9

Context: ...(timesfm_config)      # copy the weights from the original model to the new model making     original_model ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `original_model`

Occurrences: 3

Context: ...om the original model to the new model making     original_model = tfm._model      # mapping of the layers from th...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `output_dir`

Occurrences: 6

Context: .../timesfm/convert_timesfm_orignal_to_hf.py \     --output_dir /output/path ``` """   def get_nested_attr(obj, k...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `output_layer`

Occurrences: 8

Context: ..._layer.input_layer.bias",         "input_ff_layer.output_layer.weight": "decoder.input_ff_layer.output_layer.wei...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `output_patch_len`

Occurrences: 2

Context: ...=128,             input_patch_len=32,             output_patch_len=128,             num_layers=50,             model...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...D to use for the model.",     )     args = parser.parse_args()      # if the saved model file exists, skip the...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `past_values`

Occurrences: 1

Context: ...orch.no_grad():         outputs = converted_model(past_values=forecast_input_tensor, freq=frequency_input_tenso...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `patch_length`

Occurrences: 1

Context: ...   )      timesfm_config = TimesFmConfig(         patch_length=tfm.hparams.input_patch_len,         context_leng...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `per_core_batch_size`

Occurrences: 2

Context: ...torch.cuda.is_available() else "cpu",             per_core_batch_size=32,             horizon_len=128,             inpu...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `point_forecast_conv`

Occurrences: 3

Context: ...frequency_input_tensor, return_dict=True)         point_forecast_conv = outputs.mean_predictions.float().cpu().numpy() ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `point_forecast_diff`

Occurrences: 3

Context: ....float().cpu().numpy()      # Compare outputs     point_forecast_diff = np.abs(point_forecast_orig - point_forecast_con...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `point_forecast_mode`

Occurrences: 1

Context: ...      use_positional_embedding=False,             point_forecast_mode="mean",         ),         checkpoint=timesfm.Tim...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `point_forecast_orig`

Occurrences: 3

Context: ...2]      # Get predictions from original model     point_forecast_orig, quantile_forecast_orig = tfm.forecast(         f...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...del.safetensors" if args.safe_serialization else "pytorch_model.bin")     ):         print(f"Model already exists...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `q_attr`

Occurrences: 2

Context: ...replace("qkv_proj", "q_proj")                     q_attr = get_nested_attr(timesfm_model, q_key)          ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `q_key`

Occurrences: 2

Context: ...onding attribute in new model                     q_key = new_key.replace("qkv_proj", "q_proj")          ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...nsor into q, k, v projections                     q_proj, k_proj, v_proj = (                         old_a...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `qkv_proj`

Occurrences: 8

Context: ...       "stacked_transformer.layers[{i}].self_attn.qkv_proj.weight": "decoder.layers[{i}].self_attn.qkv_proj....

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `quantile_forecast_conv`

Occurrences: 3

Context: ...ts.mean_predictions.float().cpu().numpy()         quantile_forecast_conv = outputs.full_predictions.float().cpu().numpy() ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `quantile_forecast_diff`

Occurrences: 3

Context: ...bs(point_forecast_orig - point_forecast_conv)     quantile_forecast_diff = np.abs(quantile_forecast_orig - quantile_foreca...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `quantile_forecast_orig`

Occurrences: 3

Context: ...ions from original model     point_forecast_orig, quantile_forecast_orig = tfm.forecast(         forecast_input,         f...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `residual_layer`

Occurrences: 8

Context: ...layer.output_layer.bias",         "input_ff_layer.residual_layer.weight": "decoder.input_ff_layer.residual_layer.w...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...recast_input_tensor, freq=frequency_input_tensor, return_dict=True)         point_forecast_conv = outputs.mean_...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 7

Context: ...cess     return obj   def write_model(model_path, safe_serialization=True, huggingface_repo_id="google/timesfm-2.0-500...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...se_positional_embedding,     )     timesfm_config.save_pretrained(tmp_model_path)     timesfm_model = TimesFmModelF...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...PING = {         "stacked_transformer.layers[{i}].self_attn.qkv_proj.weight": "decoder.layers[{i}].self_attn....

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...import argparse import os import re import shutil  import numpy as np import timesfm import torch  ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `stacked_transformer`

Occurrences: 12

Context: ...    }      TRANSFORMER_LAYER_MAPPING = {         "stacked_transformer.layers[{i}].self_attn.qkv_proj.weight": "decoder....

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `timesfm`

Occurrences: 10

Context: ...mport re import shutil  import numpy as np import timesfm import torch  from transformers import TimesFmCon...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `timesfm_config`

Occurrences: 3

Context: ...gingface_repo_id=huggingface_repo_id),     )      timesfm_config = TimesFmConfig(         patch_length=tfm.hparams...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `timesfm_model`

Occurrences: 8

Context: ...imesfm_config.save_pretrained(tmp_model_path)     timesfm_model = TimesFmModelForPrediction(timesfm_config)      ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `tmp_model_path`

Occurrences: 4

Context: ...):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_path, "tmp")     os.makedirs...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ... shutil  import numpy as np import timesfm import torch  from transformers import TimesFmConfig, TimesFmM...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ort numpy as np import timesfm import torch  from transformers import TimesFmConfig, TimesFmModelForPrediction  ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `use_positional_embedding`

Occurrences: 4

Context: ...yers=50,             model_dims=1280,             use_positional_embedding=False,             context_len=2048,         ),  ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `v_attr`

Occurrences: 2

Context: ...replace("qkv_proj", "v_proj")                     v_attr = get_nested_attr(timesfm_model, v_key)          ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `v_key`

Occurrences: 2

Context: ...py_(k_proj.data)  # Copy data                     v_key = new_key.replace("qkv_proj", "v_proj")          ...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...v projections                     q_proj, k_proj, v_proj = (                         old_attr[: tfm.hparam...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...  # Regular attribute access     return obj   def write_model(model_path, safe_serialization=True, huggingface_...

[View in documentation](convert_timesfm_orignal_to_hf.py_docs.md)

