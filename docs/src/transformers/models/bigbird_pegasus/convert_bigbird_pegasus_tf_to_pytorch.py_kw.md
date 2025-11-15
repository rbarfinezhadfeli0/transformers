# Keywords: convert_bigbird_pegasus_tf_to_pytorch.py

**File**: `src/transformers/models/bigbird_pegasus/convert_bigbird_pegasus_tf_to_pytorch.py`
**Keywords extracted**: 57

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--tf_ckpt_path", type=...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `BigBirdPegasusConfig`

Occurrences: 2

Context: ...h from tqdm import tqdm  from transformers import BigBirdPegasusConfig, BigBirdPegasusForConditionalGeneration   INIT_CO...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `BigBirdPegasusForConditionalGeneration`

Occurrences: 3

Context: ...m  from transformers import BigBirdPegasusConfig, BigBirdPegasusForConditionalGeneration   INIT_COMMON = [     # tf -> hf     ("/", "."), ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...    (".output.dense", ".fc2"),     ("intermediate.LayerNorm", "final_layer_norm"),     ("intermediate.dense",...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()     confi...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...    if new_k not in state_dict:             raise ValueError(f"could not find new key {new_k} in state dict. (...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--tf_ckpt_path", type=str, help="passed to tf.tr...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import tensorflow as tf import torch from tqdm i...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `ckpt_path`

Occurrences: 2

Context: ...hts   def convert_bigbird_pegasus_ckpt_to_pytorch(ckpt_path: str, save_dir: str, config_update: dict):     tf...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `config_update`

Occurrences: 7

Context: ...k   def convert_bigbird_pegasus(tf_weights: dict, config_update: dict) -> BigBirdPegasusForConditionalGeneration:...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `convert_bigbird_pegasus`

Occurrences: 2

Context: ... = k.replace(tf_name, hf_name)     return k   def convert_bigbird_pegasus(tf_weights: dict, config_update: dict) -> BigBird...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `convert_bigbird_pegasus_ckpt_to_pytorch`

Occurrences: 2

Context: ...weights[name] = array     return tf_weights   def convert_bigbird_pegasus_ckpt_to_pytorch(ckpt_path: str, save_dir: str, config_update: dic...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `decoder_weights`

Occurrences: 2

Context: ...apping = {}      # separating decoder weights     decoder_weights = {k: tf_weights[k] for k in tf_weights if k.star...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 5

Context: ...ht"),         ("embeddings.position_embeddings", "embed_positions.weight"),         ("attention.self.LayerNorm", "s...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...  "final_logits_bias",             "model.encoder.embed_tokens.weight",             "model.decoder.embed_tokens....

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `encdec_output`

Occurrences: 2

Context: ..., "encoder_attn_layer_norm"),         ("attention.encdec_output.dense", "encoder_attn.out_proj"),         ("atten...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...orm"),         ("attention.encdec_output.dense", "encoder_attn.out_proj"),         ("attention.encdec", "encoder...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...f_attn"),         ("attention.encdec.LayerNorm", "encoder_attn_layer_norm"),         ("attention.encdec_output.dense", "enc...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ....dense", ".fc2"),     ("intermediate.LayerNorm", "final_layer_norm"),     ("intermediate.dense", "fc1"), ]  DECODER_...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `final_logits_bias`

Occurrences: 1

Context: ...issing         if k         not in [             "final_logits_bias",             "model.encoder.embed_tokens.weight"...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...           v = v.T         mapping[new_k] = torch.from_numpy(v)         assert v.shape == state_dict[new_k].sh...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `get_tf_weights_as_numpy`

Occurrences: 2

Context: ...ing tf keys {extra}"     return torch_model   def get_tf_weights_as_numpy(path) -> dict:     init_vars = tf.train.list_vari...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...les(path)     tf_weights = {}     ignore_name = ["global_step"]     for name, shape in tqdm(init_vars, desc="co...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `hf_name`

Occurrences: 2

Context: ...ame_state_dict_key(k, patterns):     for tf_name, hf_name in patterns:         k = k.replace(tf_name, hf_na...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `ignore_name`

Occurrences: 2

Context: ...rain.list_variables(path)     tf_weights = {}     ignore_name = ["global_step"]     for name, shape in tqdm(ini...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ...   def get_tf_weights_as_numpy(path) -> dict:     init_vars = tf.train.list_variables(path)     tf_weights = ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...ention.encdec", "encoder_attn"),         ("key", "k_proj"),         ("value", "v_proj"),         ("query",...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `layernorm_embedding`

Occurrences: 2

Context: ..."q_proj"),         ("decoder.LayerNorm", "decoder.layernorm_embedding"),     ]     + END_COMMON )  REMAINING_PATTERNS =...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 2

Context: ..._as_numpy(path) -> dict:     init_vars = tf.train.list_variables(path)     tf_weights = {}     ignore_name = ["glo...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ..."model.decoder.embed_tokens.weight",             "lm_head.weight",         ]     ]     assert unexpected_mi...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...sitions.weight")     missing, extra = torch_model.load_state_dict(mapping, strict=False)     unexpected_missing = [...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...ey:             continue         array = tf.train.load_variable(path, name)         tf_weights[name] = array     ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `new_k`

Occurrences: 14

Context: ...tinue         patterns = DECODER_PATTERNS         new_k = rename_state_dict_key(k, patterns)         if n...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ..."),         ("attention.output.dense", "self_attn.out_proj"),         ("attention.self", "self_attn"),      ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()     config_update = {}     convert_bigbird_pega...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...beddings", "shared.weight"),         ("embeddings.position_embeddings", "embed_positions.weight"),         ("attention....

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...,         ("value", "v_proj"),         ("query", "q_proj"),         ("decoder.LayerNorm", "decoder.layerno...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `remaining_weights`

Occurrences: 2

Context: ...f_weights if k.startswith("pegasus/decoder")}     remaining_weights = {k: tf_weights[k] for k in tf_weights if not k....

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `rename_state_dict_key`

Occurrences: 3

Context: ...bias",     "attention/output/dense/bias", ]   def rename_state_dict_key(k, patterns):     for tf_name, hf_name in pattern...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...t_bigbird_pegasus_ckpt_to_pytorch(ckpt_path: str, save_dir: str, config_update: dict):     tf_weights = get_...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...egasus(tf_weights, config_update)     torch_model.save_pretrained(save_dir)   if __name__ == "__main__":     parser...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...layer_norm"),         ("attention.output.dense", "self_attn.out_proj"),         ("attention.self", "self_attn...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...MON     + [         ("attention.self.LayerNorm", "self_attn_layer_norm"),         ("attention.output.dense", "self_attn....

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `skip_key`

Occurrences: 2

Context: ...desc="converting tf checkpoint to dict"):         skip_key = any(pat in name for pat in ignore_name)        ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...= BigBirdPegasusForConditionalGeneration(cfg)     state_dict = torch_model.state_dict()     mapping = {}      ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 1

Context: ...tions under the License.  import argparse  import tensorflow as tf import torch from tqdm import tqdm  from tr...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `tf_ckpt_path`

Occurrences: 2

Context: ...parse.ArgumentParser()     parser.add_argument("--tf_ckpt_path", type=str, help="passed to tf.train.list_variabl...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `tf_name`

Occurrences: 2

Context: ...  def rename_state_dict_key(k, patterns):     for tf_name, hf_name in patterns:         k = k.replace(tf_na...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 10

Context: ..._name)     return k   def convert_bigbird_pegasus(tf_weights: dict, config_update: dict) -> BigBirdPegasusForC...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...  import argparse  import tensorflow as tf import torch from tqdm import tqdm  from transformers import B...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `torch_model`

Occurrences: 6

Context: ...  cfg = BigBirdPegasusConfig(**config_update)     torch_model = BigBirdPegasusForConditionalGeneration(cfg)    ...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `tqdm`

Occurrences: 5

Context: ...gparse  import tensorflow as tf import torch from tqdm import tqdm  from transformers import BigBirdPega...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ow as tf import torch from tqdm import tqdm  from transformers import BigBirdPegasusConfig, BigBirdPegasusForCon...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `unexpected_missing`

Occurrences: 3

Context: ..._model.load_state_dict(mapping, strict=False)     unexpected_missing = [         k         for k in missing         if...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ..."),         ("key", "k_proj"),         ("value", "v_proj"),         ("query", "q_proj"),         ("decoder...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ... = (     INIT_COMMON     + [         ("embeddings.word_embeddings", "shared.weight"),         ("embeddings.position...

[View in documentation](convert_bigbird_pegasus_tf_to_pytorch.py_docs.md)

