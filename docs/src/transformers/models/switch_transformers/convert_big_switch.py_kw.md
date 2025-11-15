# Keywords: convert_big_switch.py

**File**: `src/transformers/models/switch_transformers/convert_big_switch.py`
**Keywords extracted**: 67

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_big_switch.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 2

Context: ... def sanity_check():     from transformers import SwitchTransformersConfig, SwitchTransformersForConditionalGeneration, T5To...

[View in documentation](convert_big_switch.py_docs.md)

### `SwitchTransformersForConditionalGeneration`

Occurrences: 2

Context: ...rom transformers import SwitchTransformersConfig, SwitchTransformersForConditionalGeneration, T5Tokenizer      config = SwitchTransformersConf...

[View in documentation](convert_big_switch.py_docs.md)

### `WEIGHTS_INDEX_NAME`

Occurrences: 2

Context: ...    rename_keys, ) from transformers.utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from transformers.utils.hub import ...

[View in documentation](convert_big_switch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--switch_t5x_checkpoint_path",         ...

[View in documentation](convert_big_switch.py_docs.md)

### `all_layers`

Occurrences: 5

Context: ...nfo = flatten_dict(checkpoint_info, sep="/")      all_layers = {}     for layer in checkpoint_info:         cu...

[View in documentation](convert_big_switch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import os  import tensorstore as ts i...

[View in documentation](convert_big_switch.py_docs.md)

### `arthur_huggingface_co`

Occurrences: 2

Context: ...switch-base-8")     config.save_pretrained("/home/arthur_huggingface_co/transformers/switch_converted")     model = Switc...

[View in documentation](convert_big_switch.py_docs.md)

### `checkpoint_info`

Occurrences: 8

Context: ..._tensor   def get_key_and_tensorstore_dict(layer, checkpoint_info, switch_checkpoint_path):     if "metadata" in la...

[View in documentation](convert_big_switch.py_docs.md)

### `convert_file_size_to_int`

Occurrences: 2

Context: ..., WEIGHTS_NAME from transformers.utils.hub import convert_file_size_to_int   def rename_base_flax_keys(flax_key_tuple, flax_...

[View in documentation](convert_big_switch.py_docs.md)

### `convert_switch_transformers_original_flax_checkpoint_to_pytorch`

Occurrences: 1

Context: ...ile  from transformers.models.switch_transformers.convert_switch_transformers_original_flax_checkpoint_to_pytorch import (     rename_keys, ) from transformers.uti...

[View in documentation](convert_big_switch.py_docs.md)

### `curr_real_layer_name`

Occurrences: 8

Context: ...    split_layer = layer.split("metadata")         curr_real_layer_name = "".join(split_layer[0])[:-1]         split_laye...

[View in documentation](convert_big_switch.py_docs.md)

### `current_block`

Occurrences: 14

Context: ... split_layer, content   def rename_and_save_block(current_block, save_path):     current_block = rename_keys(curr...

[View in documentation](convert_big_switch.py_docs.md)

### `current_block_size`

Occurrences: 4

Context: ...arded_state_dicts = []     current_block = {}     current_block_size = 0     total_size = 0      os.makedirs(dump_path...

[View in documentation](convert_big_switch.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...t").input_ids     out = model.generate(input_ids, decoder_start_token_id=0)     print(tokenizer.decode(out[0])) ...

[View in documentation](convert_big_switch.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ur_huggingface_co/transformers/switch_converted", device_map="auto"     )      tokenizer = T5Tokenizer.from_pr...

[View in documentation](convert_big_switch.py_docs.md)

### `disk_switch`

Occurrences: 2

Context: ...t5x_checkpoint_path",         default="/mnt/disks/disk_switch/original_checkpoints/switch-xxl-128/checkpoint_63...

[View in documentation](convert_big_switch.py_docs.md)

### `dump_path`

Occurrences: 7

Context: ...h)   def shard_on_the_fly(switch_checkpoint_path, dump_path, max_shard_size, dtype, weights_name: str = WEIGH...

[View in documentation](convert_big_switch.py_docs.md)

### `element_size`

Occurrences: 1

Context: ...  weight_size = raw_weights.numel() * raw_weights.element_size()          # use the renaming pattern from the sm...

[View in documentation](convert_big_switch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... 0     total_size = 0      os.makedirs(dump_path, exist_ok=True)     with gfile.GFile(switch_checkpoint_path...

[View in documentation](convert_big_switch.py_docs.md)

### `flatten_dict`

Occurrences: 2

Context: ...port serialization from flax.traverse_util import flatten_dict, unflatten_dict from tensorflow.io import gfile  ...

[View in documentation](convert_big_switch.py_docs.md)

### `flax`

Occurrences: 2

Context: ...rt os  import tensorstore as ts import torch from flax import serialization from flax.traverse_util impo...

[View in documentation](convert_big_switch.py_docs.md)

### `flax.traverse_util`

Occurrences: 1

Context: ... import torch from flax import serialization from flax.traverse_util import flatten_dict, unflatten_dict from tensorfl...

[View in documentation](convert_big_switch.py_docs.md)

### `flax_key_tuple`

Occurrences: 12

Context: ...vert_file_size_to_int   def rename_base_flax_keys(flax_key_tuple, flax_tensor):     """     Post renaming of basic...

[View in documentation](convert_big_switch.py_docs.md)

### `flax_tensor`

Occurrences: 7

Context: ...o_int   def rename_base_flax_keys(flax_key_tuple, flax_tensor):     """     Post renaming of basic JAX keys to ...

[View in documentation](convert_big_switch.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...5Tokenizer      config = SwitchTransformersConfig.from_pretrained("google/switch-base-8")     config.save_pretraine...

[View in documentation](convert_big_switch.py_docs.md)

### `get_key_and_tensorstore_dict`

Occurrences: 2

Context: ...",)      return flax_key_tuple, flax_tensor   def get_key_and_tensorstore_dict(layer, checkpoint_info, switch_checkpoint_path): ...

[View in documentation](convert_big_switch.py_docs.md)

### `gfile`

Occurrences: 2

Context: ...en_dict, unflatten_dict from tensorflow.io import gfile  from transformers.models.switch_transformers.con...

[View in documentation](convert_big_switch.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...1> with <extra_id_2> pinch of <extra_id_3>."      input_ids = tokenizer(text, return_tensors="pt").input_ids ...

[View in documentation](convert_big_switch.py_docs.md)

### `json`

Occurrences: 2

Context: ...import argparse import json import os  import tensorstore as ts import torch ...

[View in documentation](convert_big_switch.py_docs.md)

### `max_shard_size`

Occurrences: 6

Context: ...ard_on_the_fly(switch_checkpoint_path, dump_path, max_shard_size, dtype, weights_name: str = WEIGHTS_NAME):     ma...

[View in documentation](convert_big_switch.py_docs.md)

### `msgpack_restore`

Occurrences: 1

Context: ...") as fp:         checkpoint_info = serialization.msgpack_restore(fp.read())["optimizer"]["target"]         checkpo...

[View in documentation](convert_big_switch.py_docs.md)

### `new_current_block`

Occurrences: 3

Context: ...   current_block = rename_keys(current_block)     new_current_block = {}     for k, v in current_block.items():      ...

[View in documentation](convert_big_switch.py_docs.md)

### `original_checkpoints`

Occurrences: 2

Context: ...nt_path",         default="/mnt/disks/disk_switch/original_checkpoints/switch-xxl-128/checkpoint_634600",         type=s...

[View in documentation](convert_big_switch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e output pytorch model.",     )     args = parser.parse_args()     shard_on_the_fly(         args.switch_t5x_c...

[View in documentation](convert_big_switch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...saved model")     parser.add_argument(         "--pytorch_dump_folder_path",         default="/mnt/disks/disk_switch/origina...

[View in documentation](convert_big_switch.py_docs.md)

### `raw_weights`

Occurrences: 8

Context: ....items():         # open tensorstore file         raw_weights = ts.open(unflatten_dict(layer)).result().read()....

[View in documentation](convert_big_switch.py_docs.md)

### `rename_and_save_block`

Occurrences: 3

Context: ... curr_real_layer_name, split_layer, content   def rename_and_save_block(current_block, save_path):     current_block = re...

[View in documentation](convert_big_switch.py_docs.md)

### `rename_base_flax_keys`

Occurrences: 2

Context: ...s.utils.hub import convert_file_size_to_int   def rename_base_flax_keys(flax_key_tuple, flax_tensor):     """     Post re...

[View in documentation](convert_big_switch.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ..._original_flax_checkpoint_to_pytorch import (     rename_keys, ) from transformers.utils import WEIGHTS_INDEX_N...

[View in documentation](convert_big_switch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...f <extra_id_3>."      input_ids = tokenizer(text, return_tensors="pt").input_ids     out = model.generate(input_id...

[View in documentation](convert_big_switch.py_docs.md)

### `sanity_check`

Occurrences: 1

Context: ...s.max_shard_size,         args.dtype,     )   def sanity_check():     from transformers import SwitchTransformer...

[View in documentation](convert_big_switch.py_docs.md)

### `save_path`

Occurrences: 6

Context: ...ontent   def rename_and_save_block(current_block, save_path):     current_block = rename_keys(current_block) ...

[View in documentation](convert_big_switch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...rom_pretrained("google/switch-base-8")     config.save_pretrained("/home/arthur_huggingface_co/transformers/switch_...

[View in documentation](convert_big_switch.py_docs.md)

### `serialization`

Occurrences: 2

Context: ...t tensorstore as ts import torch from flax import serialization from flax.traverse_util import flatten_dict, unfl...

[View in documentation](convert_big_switch.py_docs.md)

### `shard_file`

Occurrences: 4

Context: ... shard in enumerate(sharded_state_dicts):         shard_file = weights_name.replace(             ".bin", f"-{i...

[View in documentation](convert_big_switch.py_docs.md)

### `shard_on_the_fly`

Occurrences: 2

Context: ...ck     torch.save(current_block, save_path)   def shard_on_the_fly(switch_checkpoint_path, dump_path, max_shard_size...

[View in documentation](convert_big_switch.py_docs.md)

### `sharded_state_dicts`

Occurrences: 10

Context: ...ze = convert_file_size_to_int(max_shard_size)     sharded_state_dicts = []     current_block = {}     current_block_siz...

[View in documentation](convert_big_switch.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ... f:         content = json.dumps(index, indent=2, sort_keys=True) + "\n"         f.write(content)      return...

[View in documentation](convert_big_switch.py_docs.md)

### `split_layer`

Occurrences: 16

Context: ...kpoint_path):     if "metadata" in layer:         split_layer = layer.split("metadata")         curr_real_layer...

[View in documentation](convert_big_switch.py_docs.md)

### `switch_checkpoint_path`

Occurrences: 5

Context: ..._key_and_tensorstore_dict(layer, checkpoint_info, switch_checkpoint_path):     if "metadata" in layer:         split_layer...

[View in documentation](convert_big_switch.py_docs.md)

### `switch_converted`

Occurrences: 2

Context: ...trained("/home/arthur_huggingface_co/transformers/switch_converted")     model = SwitchTransformersForConditionalGen...

[View in documentation](convert_big_switch.py_docs.md)

### `switch_transformers`

Occurrences: 1

Context: ...sorflow.io import gfile  from transformers.models.switch_transformers.convert_switch_transformers_original_flax_checkpo...

[View in documentation](convert_big_switch.py_docs.md)

### `temp_filename`

Occurrences: 2

Context: ...       )  # len(sharded_state_dicts):05d}         temp_filename = os.path.join(dump_path, weights_name.replace("....

[View in documentation](convert_big_switch.py_docs.md)

### `tensorflow.io`

Occurrences: 1

Context: ...rse_util import flatten_dict, unflatten_dict from tensorflow.io import gfile  from transformers.models.switch_tra...

[View in documentation](convert_big_switch.py_docs.md)

### `tensorstore`

Occurrences: 2

Context: ...import argparse import json import os  import tensorstore as ts import torch from flax import serialization...

[View in documentation](convert_big_switch.py_docs.md)

### `torch`

Occurrences: 5

Context: ...t json import os  import tensorstore as ts import torch from flax import serialization from flax.traverse...

[View in documentation](convert_big_switch.py_docs.md)

### `total_size`

Occurrences: 4

Context: ...current_block = {}     current_block_size = 0     total_size = 0      os.makedirs(dump_path, exist_ok=True)   ...

[View in documentation](convert_big_switch.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...latten_dict from tensorflow.io import gfile  from transformers.models.switch_transformers.convert_switch_transfo...

[View in documentation](convert_big_switch.py_docs.md)

### `transformers.models.switch_transformers.convert_switch_transformers_original_flax_checkpoint_to_pytorch`

Occurrences: 1

Context: ...latten_dict from tensorflow.io import gfile  from transformers.models.switch_transformers.convert_switch_transformers_original_flax_checkpoint_to_pytorch import (     rename_keys, ) from transformers.uti...

[View in documentation](convert_big_switch.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...point_to_pytorch import (     rename_keys, ) from transformers.utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from tran...

[View in documentation](convert_big_switch.py_docs.md)

### `transformers.utils.hub`

Occurrences: 1

Context: ...tils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from transformers.utils.hub import convert_file_size_to_int   def rename_base...

[View in documentation](convert_big_switch.py_docs.md)

### `traverse_util`

Occurrences: 1

Context: ...rt torch from flax import serialization from flax.traverse_util import flatten_dict, unflatten_dict from tensorfl...

[View in documentation](convert_big_switch.py_docs.md)

### `unflatten_dict`

Occurrences: 2

Context: ...tion from flax.traverse_util import flatten_dict, unflatten_dict from tensorflow.io import gfile  from transformer...

[View in documentation](convert_big_switch.py_docs.md)

### `weight_map`

Occurrences: 4

Context: ... None      # Otherwise, let's build the index     weight_map = {}     shards = {}     for idx, shard in enumer...

[View in documentation](convert_big_switch.py_docs.md)

### `weight_size`

Occurrences: 4

Context: ...  raw_weights = torch.tensor(raw_weights)         weight_size = raw_weights.numel() * raw_weights.element_size(...

[View in documentation](convert_big_switch.py_docs.md)

### `weights_name`

Occurrences: 6

Context: ...heckpoint_path, dump_path, max_shard_size, dtype, weights_name: str = WEIGHTS_NAME):     max_shard_size = conver...

[View in documentation](convert_big_switch.py_docs.md)

