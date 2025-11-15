# Keywords: convert_mobilebert_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mobilebert/convert_mobilebert_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...y.shape} mismatched"             )         except AssertionError as e:             e.args += (pointer.shape, array...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...r(pointer, scope_names[0])                 except AttributeError:                     logger.info(f"Skipping {'/'....

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `FakeLayerNorm`

Occurrences: 1

Context: ...("ffn_layer", "ffn")         name = name.replace("FakeLayerNorm", "LayerNorm")         name = name.replace("extra...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...n")         name = name.replace("FakeLayerNorm", "LayerNorm")         name = name.replace("extra_output_weigh...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `MobileBertConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import MobileBertConfig, MobileBertForPreTraining from transformers.utils...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `MobileBertForPreTraining`

Occurrences: 2

Context: ...torch  from transformers import MobileBertConfig, MobileBertForPreTraining from transformers.utils import logging   logging....

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...      name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...lebert")         name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os  import torch  from transformers import...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = MobileBertForPreTraining(...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, mobilebert_config_file, pytor...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `extra_output_weights`

Occurrences: 1

Context: ...rNorm", "LayerNorm")         name = name.replace("extra_output_weights", "dense/kernel")         name = name.replace("be...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ffn_layer`

Occurrences: 1

Context: ... zip(names, arrays):         name = name.replace("ffn_layer", "ffn")         name = name.replace("FakeLayerNo...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...alise PyTorch model     config = MobileBertConfig.from_json_file(mobilebert_config_file)     print(f"Building PyTo...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array)     return model   def convert_tf_checkpoi...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf_weights_in_mobilebert(mod...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]             for n in name         ):           ...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_mobilebert`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf_weights_in_mobilebert(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...BertForPreTraining from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 6

Context: ...     continue         pointer = model         for m_name in name:             if re.fullmatch(r"[A-Za-z]+_...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `mobilebert_config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, mobilebert_config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 1

Context: ...er, "weight")             elif scope_names[0] == "output_bias" or scope_names[0] == "beta":                 poi...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 1

Context: ...nter, "bias")             elif scope_names[0] == "output_weights":                 pointer = getattr(pointer, "wei...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...torch(tf_checkpoint_path, mobilebert_config_file, pytorch_dump_path):     # Initialise PyTorch model     config = Mob...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 11

Context: ...lmatch(r"[A-Za-z]+_\d+", m_name):                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ... def load_tf_weights_in_mobilebert(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...r the License.  import argparse import os  import torch  from transformers import MobileBertConfig, Mobil...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...e.  import argparse import os  import torch  from transformers import MobileBertConfig, MobileBertForPreTraining...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...t MobileBertConfig, MobileBertForPreTraining from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_mobilebert_original_tf_checkpoint_to_pytorch.py_docs.md)

