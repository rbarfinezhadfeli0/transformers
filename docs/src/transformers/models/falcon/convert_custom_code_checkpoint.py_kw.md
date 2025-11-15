# Keywords: convert_custom_code_checkpoint.py

**File**: `src/transformers/models/falcon/convert_custom_code_checkpoint.py`
**Keywords extracted**: 38

---

## Keyword Index

### `ArgumentParser`

Occurrences: 2

Context: ...import json from argparse import ArgumentParser from pathlib import Path   """ This script conver...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `Path`

Occurrences: 2

Context: ...rgparse import ArgumentParser from pathlib import Path   """ This script converts Falcon custom code che...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...xt)         if json_config["tokenizer_class"] == "PreTrainedTokenizerFast":             json_config["model_input_names"] = ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `RefinedWeb`

Occurrences: 1

Context: ...inedWebModel", "falcon")     text = text.replace("RefinedWeb", "falcon")     json_config = json.loads(text)   ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `RefinedWebModel`

Occurrences: 1

Context: ...M", "FalconForCausalLM")     text = text.replace("RefinedWebModel", "falcon")     text = text.replace("RefinedWeb",...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...f not args.checkpoint_dir.is_dir():         raise ValueError("--checkpoint_dir argument should be a directory!...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...main__":     parser = ArgumentParser()     parser.add_argument(         "--checkpoint_dir",         type=Path,  ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `argparse`

Occurrences: 1

Context: ...import json from argparse import ArgumentParser from pathlib import Path   ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...json_config["model_input_names"] = ["input_ids", "attention_mask"]             tokenizer_config.unlink()          ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...on_config = json.loads(text)     del json_config["auto_map"]      if "n_head" in json_config:         json_c...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...on_config["new_decoder_architecture"] = False     bos_token_id = json_config.get("bos_token_id", 1)     eos_toke...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `checkpoint_dir`

Occurrences: 10

Context: ...umentParser()     parser.add_argument(         "--checkpoint_dir",         type=Path,         required=True,      ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...token_id = json_config.get("bos_token_id", 1)     eos_token_id = json_config.get("eos_token_id", 2)     config.u...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...  generation_config_path = args.checkpoint_dir / "generation_config.json"     generation_dict = {         "_from_mode...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `generation_config_path`

Occurrences: 2

Context: ...umps(json_config, indent=2, sort_keys=True))      generation_config_path = args.checkpoint_dir / "generation_config.json" ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `generation_dict`

Occurrences: 2

Context: ...rgs.checkpoint_dir / "generation_config.json"     generation_dict = {         "_from_model_config": True,         "...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...             json_config["model_input_names"] = ["input_ids", "attention_mask"]             tokenizer_config....

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...rser.parse_args()      if not args.checkpoint_dir.is_dir():         raise ValueError("--checkpoint_dir arg...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `is_file`

Occurrences: 3

Context: ...not (args.checkpoint_dir / "configuration_RW.py").is_file()         or not (args.checkpoint_dir / "modellin...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `json`

Occurrences: 9

Context: ...import json from argparse import ArgumentParser from pathlib ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `json_config`

Occurrences: 20

Context: ...  text = text.replace("RefinedWeb", "falcon")     json_config = json.loads(text)     del json_config["auto_map"...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...reTrainedTokenizerFast":             json_config["model_input_names"] = ["input_ids", "attention_mask"]             t...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `n_head`

Occurrences: 2

Context: ...ds(text)     del json_config["auto_map"]      if "n_head" in json_config:         json_config["num_attenti...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `n_head_kv`

Occurrences: 2

Context: ...den_layers"] = json_config.pop("n_layer")     if "n_head_kv" in json_config:         json_config["num_kv_head...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...ntion_heads"] = json_config.pop("n_head")     if "n_layer" in json_config:         json_config["num_hidden_...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `new_decoder_architecture`

Occurrences: 2

Context: ...json_config.pop("n_head_kv")         json_config["new_decoder_architecture"] = True     else:         json_config["new_decod...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ... if "n_head" in json_config:         json_config["num_attention_heads"] = json_config.pop("n_head")     if "n_layer" in...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...if "n_layer" in json_config:         json_config["num_hidden_layers"] = json_config.pop("n_layer")     if "n_head_kv"...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `num_kv_heads`

Occurrences: 1

Context: ... "n_head_kv" in json_config:         json_config["num_kv_heads"] = json_config.pop("n_head_kv")         json_con...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...dern Falcon checkpoint.",     )     args = parser.parse_args()      if not args.checkpoint_dir.is_dir():      ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort json from argparse import ArgumentParser from pathlib import Path   """ This script converts Falcon cus...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `read_text`

Occurrences: 2

Context: ....checkpoint_dir / "config.json"     text = config.read_text()     text = text.replace("RWForCausalLM", "Falco...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `sort_keys`

Occurrences: 3

Context: ...nfig.write_text(json.dumps(json_config, indent=2, sort_keys=True))      tokenizer_config = args.checkpoint_di...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...config = json.loads(text)         if json_config["tokenizer_class"] == "PreTrainedTokenizerFast":             json_...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `tokenizer_config`

Occurrences: 6

Context: ...umps(json_config, indent=2, sort_keys=True))      tokenizer_config = args.checkpoint_dir / "tokenizer_config.json"  ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...d,         "eos_token_id": eos_token_id,         "transformers_version": "4.33.0.dev0",     }     generation_config_path...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ... and the checkpoint can be loaded without needing trust_remote_code=True. """  if __name__ == "__main__":     parser ...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

### `write_text`

Occurrences: 3

Context: ..."eos_token_id", 2)     config.unlink()     config.write_text(json.dumps(json_config, indent=2, sort_keys=True)...

[View in documentation](convert_custom_code_checkpoint.py_docs.md)

