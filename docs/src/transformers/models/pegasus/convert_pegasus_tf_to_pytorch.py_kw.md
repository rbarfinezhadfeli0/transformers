# Keywords: convert_pegasus_tf_to_pytorch.py

**File**: `src/transformers/models/pegasus/convert_pegasus_tf_to_pytorch.py`
**Keywords extracted**: 65

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `DEFAULTS`

Occurrences: 2

Context: ...rmers.models.pegasus.configuration_pegasus import DEFAULTS, task_specific_params   PATTERNS = [     # replac...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 Google and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...    ["attention", "attn"],     ["/", "."],     [".LayerNorm.gamma", "_layer_norm.weight"],     [".LayerNorm.b...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `Path`

Occurrences: 5

Context: ...e.  import argparse import os from pathlib import Path  import tensorflow as tf import torch from tqdm i...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `PegasusConfig`

Occurrences: 2

Context: ...h from tqdm import tqdm  from transformers import PegasusConfig, PegasusForConditionalGeneration, PegasusTokenize...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `PegasusForConditionalGeneration`

Occurrences: 3

Context: ...ort tqdm  from transformers import PegasusConfig, PegasusForConditionalGeneration, PegasusTokenizer from transformers.models.pegasu...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `PegasusTokenizer`

Occurrences: 2

Context: ...t PegasusConfig, PegasusForConditionalGeneration, PegasusTokenizer from transformers.models.pegasus.configuration_pe...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()     if ar...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...(k)         if new_k not in sd:             raise ValueError(f"could not find new key {new_k} in state dict. (...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument("tf_ckpt_path", type=str, help="passed to tf.trai...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os from pathlib import Path  import tensor...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `cfg_kwargs`

Occurrences: 3

Context: ...es: dict) -> PegasusForConditionalGeneration:     cfg_kwargs = DEFAULTS.copy()     cfg_kwargs.update(cfg_updat...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `cfg_updates`

Occurrences: 5

Context: ...perparams   def convert_pegasus(tf_weights: dict, cfg_updates: dict) -> PegasusForConditionalGeneration:     cf...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `ckpt_path`

Occurrences: 3

Context: ... tf_weights   def convert_pegasus_ckpt_to_pytorch(ckpt_path: str, save_dir: str):     # save tokenizer first ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `configuration_pegasus`

Occurrences: 1

Context: ...PegasusTokenizer from transformers.models.pegasus.configuration_pegasus import DEFAULTS, task_specific_params   PATTERNS ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `convert_pegasus`

Occurrences: 2

Context: ...See appendix C of paper for all hyperparams   def convert_pegasus(tf_weights: dict, cfg_updates: dict) -> PegasusFo...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `convert_pegasus_ckpt_to_pytorch`

Occurrences: 2

Context: ...weights[name] = array     return tf_weights   def convert_pegasus_ckpt_to_pytorch(ckpt_path: str, save_dir: str):     # save tokeni...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `decoder_layer_norm`

Occurrences: 1

Context: ...coder_layer_norm.", "encoder.layer_norm."],     ["decoder_layer_norm.", "decoder.layer_norm."],     ["embeddings.weigh...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `desired_max_model_length`

Occurrences: 3

Context: ...rst     dataset = Path(ckpt_path).parent.name     desired_max_model_length = task_specific_params[f"summarization_{dataset}"...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...         k for k in missing if k not in ["encoder.embed_positions.weight", "decoder.embed_positions.weight"]     ] ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ght"][cfg.pad_token_id + 1])     mapping["encoder.embed_tokens.weight"] = mapping["shared.weight"]     mapping["...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `empty_biases`

Occurrences: 2

Context: ...ed_tokens.weight"] = mapping["shared.weight"]     empty_biases = {k: torch.zeros_like(v) for k, v in sd.items() ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...cal state dict to bart)     ["memory_attention", "encoder_attn"],     ["attention", "attn"],     ["/", "."],    ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `encoder_layer_norm`

Occurrences: 1

Context: ...nal_layer_norm"],     ["kernel", "weight"],     ["encoder_layer_norm.", "encoder.layer_norm."],     ["decoder_layer_no...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `ffn_layer_norm`

Occurrences: 1

Context: ...e_1.", "fc2."],     ["ffn.dense.", "fc1."],     ["ffn_layer_norm", "final_layer_norm"],     ["kernel", "weight"], ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...  ["ffn.dense.", "fc1."],     ["ffn_layer_norm", "final_layer_norm"],     ["kernel", "weight"],     ["encoder_layer_...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._position_embeddings"]     tok = PegasusTokenizer.from_pretrained("sshleifer/pegasus", model_max_length=desired_max...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `get_tf_weights_as_numpy`

Occurrences: 2

Context: ...ing tf keys {extra}"     return torch_model   def get_tf_weights_as_numpy(path="./ckpt/aeslc/model.ckpt-32000") -> dict:   ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ... tf_weights = {}     ignore_name = ["Adafactor", "global_step"]     for name, shape in tqdm(init_vars, desc="co...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `hf_name`

Occurrences: 2

Context: ...f rename_state_dict_key(k):     for pegasus_name, hf_name in PATTERNS:         k = k.replace(pegasus_name, ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `ignore_name`

Occurrences: 2

Context: ...rain.list_variables(path)     tf_weights = {}     ignore_name = ["Adafactor", "global_step"]     for name, shap...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ...ath="./ckpt/aeslc/model.ckpt-32000") -> dict:     init_vars = tf.train.list_variables(path)     tf_weights = ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ..., "weight"],     ["encoder_layer_norm.", "encoder.layer_norm."],     ["decoder_layer_norm.", "decoder.layer_no...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 2

Context: ...el.ckpt-32000") -> dict:     init_vars = tf.train.list_variables(path)     tf_weights = {}     ignore_name = ["Ada...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ty_biases)     missing, extra = torch_model.model.load_state_dict(mapping, strict=False)     unexpected_missing = [...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...ey:             continue         array = tf.train.load_variable(path, name)         tf_weights[name] = array     ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...task_specific_params[f"summarization_{dataset}"]["max_position_embeddings"]     tok = PegasusTokenizer.from_pretrained("ssh...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `memory_attention`

Occurrences: 1

Context: ...ate_dict key (identical state dict to bart)     ["memory_attention", "encoder_attn"],     ["attention", "attn"],    ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...susTokenizer.from_pretrained("sshleifer/pegasus", model_max_length=desired_max_model_length)     assert tok.model_ma...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `new_k`

Occurrences: 9

Context: ... = {}     for k, v in tf_weights.items():         new_k = rename_state_dict_key(k)         if new_k not i...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...  ["r.layer_", "r.layers."],     ["output_proj", "out_proj"],     ["ffn.dense_1.", "fc2."],     ["ffn.dense....

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `output_proj`

Occurrences: 1

Context: ...norm.bias"],     ["r.layer_", "r.layers."],     ["output_proj", "out_proj"],     ["ffn.dense_1.", "fc2."],     ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...idx is respected     mapping["shared.weight"][cfg.pad_token_id] = torch.zeros_like(mapping["shared.weight"][cfg....

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...pe}, {sd[new_k].shape}"     # make sure embedding.padding_idx is respected     mapping["shared.weight"][cfg.pad...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()     if args.save_dir is None:         dataset =...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...nder the License.  import argparse import os from pathlib import Path  import tensorflow as tf import torch...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `pegasus_name`

Occurrences: 2

Context: ...ight"], ]   def rename_state_dict_key(k):     for pegasus_name, hf_name in PATTERNS:         k = k.replace(pegas...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...ons.weight")     torch.save(sd, Path(save_dir) / "pytorch_model.bin")   if __name__ == "__main__":     parser = a...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `rename_state_dict_key`

Occurrences: 2

Context: ... ["embeddings.weights", "shared.weight"], ]   def rename_state_dict_key(k):     for pegasus_name, hf_name in PATTERNS:   ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `save_dir`

Occurrences: 8

Context: ...f convert_pegasus_ckpt_to_pytorch(ckpt_path: str, save_dir: str):     # save tokenizer first     dataset = P...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...el_max_length == desired_max_model_length     tok.save_pretrained(save_dir)      # convert model     tf_weights = g...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `skip_key`

Occurrences: 2

Context: ...desc="converting tf checkpoint to dict"):         skip_key = any(pat in name for pat in ignore_name)        ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...left string with right string to get the relevant state_dict key (identical state dict to bart)     ["memory_a...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `task_specific_params`

Occurrences: 5

Context: ...ls.pegasus.configuration_pegasus import DEFAULTS, task_specific_params   PATTERNS = [     # replace left string with rig...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 1

Context: ...gparse import os from pathlib import Path  import tensorflow as tf import torch from tqdm import tqdm  from tr...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `tf_ckpt_path`

Occurrences: 3

Context: ...   # Required parameters     parser.add_argument("tf_ckpt_path", type=str, help="passed to tf.train.list_variabl...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 7

Context: ...f paper for all hyperparams   def convert_pegasus(tf_weights: dict, cfg_updates: dict) -> PegasusForConditiona...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ...thlib import Path  import tensorflow as tf import torch from tqdm import tqdm  from transformers import P...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `torch_model`

Occurrences: 7

Context: ...pdates)     cfg = PegasusConfig(**cfg_kwargs)     torch_model = PegasusForConditionalGeneration(cfg)     sd = t...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...t Path  import tensorflow as tf import torch from tqdm import tqdm  from transformers import PegasusConf...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ow as tf import torch from tqdm import tqdm  from transformers import PegasusConfig, PegasusForConditionalGenera...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `transformers.models.pegasus.configuration_pegasus`

Occurrences: 1

Context: ...usForConditionalGeneration, PegasusTokenizer from transformers.models.pegasus.configuration_pegasus import DEFAULTS, task_specific_params   PATTERNS ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `unexpected_missing`

Occurrences: 3

Context: ....model.load_state_dict(mapping, strict=False)     unexpected_missing = [         k for k in missing if k not in ["enco...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...apping["shared.weight"][cfg.pad_token_id] = torch.zeros_like(mapping["shared.weight"][cfg.pad_token_id + 1])  ...

[View in documentation](convert_pegasus_tf_to_pytorch.py_docs.md)

