# Keywords: convert_luke_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/luke/convert_luke_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ... from transformers.tokenization_utils_base import AddedToken   @torch.no_grad() def convert_luke_checkpoint(ch...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LukeConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import LukeConfig, LukeModel, LukeTokenizer, RobertaTokenizer from ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LukeModel`

Occurrences: 2

Context: ...mport torch  from transformers import LukeConfig, LukeModel, LukeTokenizer, RobertaTokenizer from transformer...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LukeTokenizer`

Occurrences: 4

Context: ...  from transformers import LukeConfig, LukeModel, LukeTokenizer, RobertaTokenizer from transformers.tokenization_...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...        raise ValueError      # Finally, save our PyTorch model and tokenizer     print(f"Saving PyTorch mo...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RobertaTokenizer`

Occurrences: 2

Context: ...mers import LukeConfig, LukeModel, LukeTokenizer, RobertaTokenizer from transformers.tokenization_utils_base import ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...s[0] == "embeddings.position_ids"):         raise ValueError(f"Missing keys {', '.join(missing_keys)}. Expecte...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument("--checkpoint_path", type=str, help="Path to a py...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...  encoding = tokenizer(text, entity_spans=[span], add_prefix_space=True, return_tensors="pt")      outputs = model(*...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ent2>", lstrip=False, rstrip=False)     tokenizer.add_special_tokens({"additional_special_tokens": [entity_token_1, en...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ... rstrip=False)     tokenizer.add_special_tokens({"additional_special_tokens": [entity_token_1, entity_token_2]})     config.v...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert LUKE checkpoint."""  import argparse import json import os  import torch  from transfo...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bert_model_name`

Occurrences: 1

Context: ...kenizer.from_pretrained(metadata["model_config"]["bert_model_name"])      # Add special tokens to the token vocabul...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...en   @torch.no_grad() def convert_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path, pytorch_dump_f...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_luke_checkpoint`

Occurrences: 2

Context: ...ils_base import AddedToken   @torch.no_grad() def convert_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...eddings.weight"]     ent_emb = word_emb[tokenizer.convert_tokens_to_ids(["@"])[0]].unsqueeze(0)     ent2_emb = word_emb[t...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ent_emb`

Occurrences: 2

Context: ...ate_dict["embeddings.word_embeddings.weight"]     ent_emb = word_emb[tokenizer.convert_tokens_to_ids(["@"])...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_classification`

Occurrences: 1

Context: ...r.from_pretrained(pytorch_dump_folder_path, task="entity_classification")      text = (         "Top seed Ana Ivanovic sa...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_emb`

Occurrences: 3

Context: ...hat of the [MASK] entity for downstream tasks     entity_emb = state_dict["entity_embeddings.entity_embeddings...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_embeddings`

Occurrences: 2

Context: ...for downstream tasks     entity_emb = state_dict["entity_embeddings.entity_embeddings.weight"]     entity_emb[entity_...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_last_hidden_state`

Occurrences: 4

Context: ...([[0.1457, 0.1044, 0.0174]])      if not (outputs.entity_last_hidden_state.shape != expected_shape):         raise ValueErro...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_predictions`

Occurrences: 2

Context: ...gs.position_ids")     if not (all(key.startswith("entity_predictions") or key.startswith("lm_head") for key in unexpec...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_spans`

Occurrences: 1

Context: ...   span = (39, 42)     encoding = tokenizer(text, entity_spans=[span], add_prefix_space=True, return_tensors="pt...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab`

Occurrences: 8

Context: ..._only=True)      # Load the entity vocab file     entity_vocab = load_entity_vocab(entity_vocab_path)      token...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab_file`

Occurrences: 1

Context: ...ump_folder_path, LukeTokenizer.vocab_files_names["entity_vocab_file"]), "w") as f:         json.dump(entity_vocab, f)...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab_path`

Occurrences: 6

Context: ...t_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path, pytorch_dump_folder_path, model_size):     # Loa...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...dden states     if model_size == "large":         expected_shape = torch.Size((1, 42, 1024))         expected_slic...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...xpected_shape = torch.Size((1, 42, 1024))         expected_slice = torch.tensor(             [[0.0133, 0.0865, 0.0...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ity_vocab_path)      tokenizer = RobertaTokenizer.from_pretrained(metadata["model_config"]["bert_model_name"])     ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...nvert LUKE checkpoint."""  import argparse import json import os  import torch  from transformers import...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ..., [0.0765, 0.5335, 0.1179]])      if not (outputs.last_hidden_state.shape == expected_shape):         raise ValueErro...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...the entity-aware self-attention mechanism     for layer_index in range(config.num_hidden_layers):         for m...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...artswith("entity_predictions") or key.startswith("lm_head") for key in unexpected_keys)):         raise Val...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_entity_vocab`

Occurrences: 2

Context: ...  # Load the entity vocab file     entity_vocab = load_entity_vocab(entity_vocab_path)      tokenizer = RobertaTokeni...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...eval()      missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     if not (len(missing...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...path     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # Load the entity ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `matrix_name`

Occurrences: 7

Context: ...x in range(config.num_hidden_layers):         for matrix_name in ["query.weight", "query.bias"]:             pr...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `metadata_file`

Occurrences: 2

Context: ...the metadata file     with open(metadata_path) as metadata_file:         metadata = json.load(metadata_file)     ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `metadata_path`

Occurrences: 4

Context: ...ad() def convert_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path, pytorch_dump_folder_path, mod...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 4

Context: ...     model = LukeModel(config=config).eval()      missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...nfig(use_entity_aware_attention=True, **metadata["model_config"])      # Load in the weights from the checkpoint...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_size`

Occurrences: 5

Context: ...ath, entity_vocab_path, pytorch_dump_folder_path, model_size):     # Load configuration defined in the metadat...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...okenization_utils_base import AddedToken   @torch.no_grad() def convert_luke_checkpoint(checkpoint_path, me...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ion mechanism     for layer_index in range(config.num_hidden_layers):         for matrix_name in ["query.weight", "qu...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e model to be converted."     )     args = parser.parse_args()     convert_luke_checkpoint(         args.check...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...ing_keys) == 1 and missing_keys[0] == "embeddings.position_ids"):         raise ValueError(f"Missing keys {', '....

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 10

Context: ...heckpoint_path, metadata_path, entity_vocab_path, pytorch_dump_folder_path, model_size):     # Load configuration defined in...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...nt("--checkpoint_path", type=str, help="Path to a pytorch_model.bin file.")     parser.add_argument(         "--m...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...text, entity_spans=[span], add_prefix_space=True, return_tensors="pt")      outputs = model(**encoding)      # Ver...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...zer to {pytorch_dump_folder_path}")     tokenizer.save_pretrained(pytorch_dump_folder_path)     with open(os.path.j...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ... Load in the weights from the checkpoint_path     state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...LukeTokenizer, RobertaTokenizer from transformers.tokenization_utils_base import AddedToken   @torch.no_grad() def convert_...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 14

Context: ...""  import argparse import json import os  import torch  from transformers import LukeConfig, LukeModel, ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rgparse import json import os  import torch  from transformers import LukeConfig, LukeModel, LukeTokenizer, Robe...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ..., LukeModel, LukeTokenizer, RobertaTokenizer from transformers.tokenization_utils_base import AddedToken   @torch.no_grad() def convert_...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...ukeModel(config=config).eval()      missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_entity_aware_attention`

Occurrences: 1

Context: ... json.load(metadata_file)     config = LukeConfig(use_entity_aware_attention=True, **metadata["model_config"])      # Load in ...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...path.join(pytorch_dump_folder_path, LukeTokenizer.vocab_files_names["entity_vocab_file"]), "w") as f:         json.du...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...s": [entity_token_1, entity_token_2]})     config.vocab_size += 2      print(f"Saving tokenizer to {pytorch_du...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # Load the entity vocab file     entit...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_emb`

Occurrences: 4

Context: ...itialize the embeddings of the special tokens     word_emb = state_dict["embeddings.word_embeddings.weight"]...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...cial tokens     word_emb = state_dict["embeddings.word_embeddings.weight"]     ent_emb = word_emb[tokenizer.convert...

[View in documentation](convert_luke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

