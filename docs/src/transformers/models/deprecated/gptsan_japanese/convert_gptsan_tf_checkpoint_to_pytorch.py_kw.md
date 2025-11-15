# Keywords: convert_gptsan_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/deprecated/gptsan_japanese/convert_gptsan_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 42

---

## Keyword Index

### `ArgumentDefaultsHelpFormatter`

Occurrences: 1

Context: ...tion="model converter.", formatter_class=argparse.ArgumentDefaultsHelpFormatter     )     parser.add_argument("--tf_model_dir", m...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(         description="model converter.", formatte...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...rse import json import os from collections import OrderedDict  import numpy as np import tensorflow as tf impor...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...er_file).read())     if not params:         raise ValueError(             f"It seems that the json file at {pa...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 1

Context: ...pe(np.float16)             if key_name.endswith("/adam_m") or key_name.endswith("/adam_v"):               ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 1

Context: ...y_name.endswith("/adam_m") or key_name.endswith("/adam_v"):                 continue             if key_na...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...se.ArgumentDefaultsHelpFormatter     )     parser.add_argument("--tf_model_dir", metavar="PATH", type=str, requi...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 3

Context: ... original repository to pytorch model."""  import argparse import json import os from collections import Ord...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...l."""  import argparse import json import os from collections import OrderedDict  import numpy as np import ten...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_gptsan_to_pt`

Occurrences: 2

Context: ... as np import tensorflow as tf import torch   def convert_tf_gptsan_to_pt(args):     parameter_file = os.path.join(args.tf_...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...             ):                 nlayer = {"wte": "embed_tokens", "wpe": "position_embeddings", "ete": "extra_pos...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `extra_position_embeddings`

Occurrences: 1

Context: ...ed_tokens", "wpe": "position_embeddings", "ete": "extra_position_embeddings"}[                     key_name[-3:]             ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 9

Context: ...el"):                     name = "model.blocks.%d.feed_forward.mlp.router.classifier.weight" % player           ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `final_logits_bias`

Occurrences: 1

Context: ....startswith("model/wob"):                 name = "final_logits_bias"                 state = vnp.copy()  # same in em...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...ntParser(         description="model converter.", formatter_class=argparse.ArgumentDefaultsHelpFormatter     )     ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ... for key_name in shapes:             vnp = reader.get_tensor(key_name).astype(np.float16)             if key_n...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `get_variable_to_shape_map`

Occurrences: 1

Context: ...kpoint(args.tf_model_dir)         shapes = reader.get_variable_to_shape_map()         for key_name in shapes:             vnp...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 5

Context: ...tory to pytorch model."""  import argparse import json import os from collections import OrderedDict  im...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...      name = "model.blocks.%d.self_attn.self_attn.k_proj.weight" % player                     new_state[na...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `key_name`

Occurrences: 41

Context: ... = reader.get_variable_to_shape_map()         for key_name in shapes:             vnp = reader.get_tensor(ke...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `last_project`

Occurrences: 2

Context: ...odel/dense/kernel":                 name = "model.last_project.weight"                 state = vnp.transpose([1,...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...rtswith("model/wte"):                     name = "lm_head.weight"                     state = vnp.copy()  #...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `load_checkpoint`

Occurrences: 1

Context: ...th tf.device("/CPU:0"):         reader = tf.train.load_checkpoint(args.tf_model_dir)         shapes = reader.get_va...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `model`

Occurrences: 35

Context: ...eckpoints from the original repository to pytorch model."""  import argparse import json import os from c...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `new_state`

Occurrences: 23

Context: ..."):         args.output = args.output + ".pt"     new_state = OrderedDict()     with tf.device("/CPU:0"):    ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt os from collections import OrderedDict  import numpy as np import tensorflow as tf import torch   def ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...      name = "model.blocks.%d.self_attn.self_attn.out_proj.weight" % player                     state = (   ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `parameter_file`

Occurrences: 3

Context: ...rt torch   def convert_tf_gptsan_to_pt(args):     parameter_file = os.path.join(args.tf_model_dir, "parameters.jso...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ired=True, help="output model")     args = parser.parse_args()     convert_tf_gptsan_to_pt(args) ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...         nlayer = {"wte": "embed_tokens", "wpe": "position_embeddings", "ete": "extra_position_embeddings"}[           ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...      name = "model.blocks.%d.self_attn.self_attn.q_proj.weight" % player                     new_state[na...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...atrix                     name = "model.blocks.%d.self_attn.self_attn.q_proj.weight" % player                ...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `soft_bypass_mlp`

Occurrences: 1

Context: ...             name = "model.blocks.%d.feed_forward.soft_bypass_mlp.weight" % player                     state = vnp....

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `state_k`

Occurrences: 7

Context: ...  state_q = state[:, 0, :, :]                     state_k = state[:, 1, :, :]                     state_v =...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `state_q`

Occurrences: 7

Context: ... Mesh-tensorflow using einsum                     state_q = state[:, 0, :, :]                     state_k =...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `state_v`

Occurrences: 7

Context: ...  state_k = state[:, 1, :, :]                     state_v = state[:, 2, :, :]                     state_q =...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `switch_gating`

Occurrences: 1

Context: ...t("/")[0])                 if key_name.endswith("/switch_gating/kernel"):                     name = "model.block...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ons import OrderedDict  import numpy as np import tensorflow as tf import torch   def convert_tf_gptsan_to_pt(...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_model_dir`

Occurrences: 3

Context: ..._pt(args):     parameter_file = os.path.join(args.tf_model_dir, "parameters.json")     params = json.loads(open(...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 23

Context: ...import numpy as np import tensorflow as tf import torch   def convert_tf_gptsan_to_pt(args):     paramete...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...      name = "model.blocks.%d.self_attn.self_attn.v_proj.weight" % player                     new_state[na...

[View in documentation](convert_gptsan_tf_checkpoint_to_pytorch.py_docs.md)

