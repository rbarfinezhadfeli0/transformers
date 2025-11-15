# Keywords: convert_mluke_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mluke/convert_mluke_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 85

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ... from transformers.tokenization_utils_base import AddedToken   @torch.no_grad() def convert_luke_checkpoint(ch...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LukeConfig`

Occurrences: 2

Context: ...deredDict  import torch  from transformers import LukeConfig, LukeForMaskedLM, MLukeTokenizer, XLMRobertaToken...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...tates     if model_size == "large":         raise NotImplementedError     else:  # base         expected_shape = torch....

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...rse import json import os from collections import OrderedDict  import torch  from transformers import LukeConfi...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ..."en:")][0] == "en:Japan"      # Finally, save our PyTorch model and tokenizer     print(f"Saving PyTorch mo...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...= {"luke.embeddings.position_ids"}:         raise ValueError(f"Unexpected unexpected_keys: {unexpected_keys}")...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument("--checkpoint_path", type=str, help="Path to a py...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ent2>", lstrip=False, rstrip=False)     tokenizer.add_special_tokens({"additional_special_tokens": [entity_token_1, en...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ... rstrip=False)     tokenizer.add_special_tokens({"additional_special_tokens": [entity_token_1, entity_token_2]})     config.v...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert mLUKE checkpoint."""  import argparse import json import os from collections import Ord...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bert_model_name`

Occurrences: 1

Context: ...kenizer.from_pretrained(metadata["model_config"]["bert_model_name"])      # Add special tokens to the token vocabul...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bias_name`

Occurrences: 3

Context: ...cial tokens for 'entity_predictions.bias'     for bias_name in ["lm_head.decoder.bias", "lm_head.bias"]:     ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...en   @torch.no_grad() def convert_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path, pytorch_dump_f...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...t."""  import argparse import json import os from collections import OrderedDict  import torch  from transforme...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_luke_checkpoint`

Occurrences: 2

Context: ...ils_base import AddedToken   @torch.no_grad() def convert_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...the special tokens     ent_init_index = tokenizer.convert_tokens_to_ids(["@"])[0]     ent2_init_index = tokenizer.convert...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_bias`

Occurrences: 4

Context: ...["lm_head.decoder.bias", "lm_head.bias"]:         decoder_bias = state_dict[bias_name]         ent_decoder_bias ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ent_decoder_bias`

Occurrences: 2

Context: ...     decoder_bias = state_dict[bias_name]         ent_decoder_bias = decoder_bias[ent_init_index].unsqueeze(0)      ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ent_emb`

Occurrences: 2

Context: ...ate_dict["embeddings.word_embeddings.weight"]     ent_emb = word_emb[ent_init_index].unsqueeze(0)     ent2_...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ent_init_index`

Occurrences: 3

Context: ...itialize the embeddings of the special tokens     ent_init_index = tokenizer.convert_tokens_to_ids(["@"])[0]     e...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_classification`

Occurrences: 1

Context: ...r.from_pretrained(pytorch_dump_folder_path, task="entity_classification")      text = "ISO 639-3 uses the code fas for th...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_emb`

Occurrences: 3

Context: ...hat of the [MASK] entity for downstream tasks     entity_emb = state_dict["entity_embeddings.entity_embeddings...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_embeddings`

Occurrences: 6

Context: ...for downstream tasks     entity_emb = state_dict["entity_embeddings.entity_embeddings.weight"]     entity_mask_emb = ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_id`

Occurrences: 5

Context: ...predicted_entities = [         entity for entity, entity_id in tokenizer.entity_vocab.items() if entity_id ==...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_last_hidden_state`

Occurrences: 4

Context: ...[[-0.1482, 0.0609, 0.0322]])      if not (outputs.entity_last_hidden_state.shape == expected_shape):         raise ValueErro...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_logits`

Occurrences: 1

Context: ...(predicted_id)      predicted_entity_id = outputs.entity_logits[0][0].argmax().item()     multilingual_predicted_...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_mask_bias`

Occurrences: 2

Context: ..._bias = state_dict["entity_predictions.bias"]     entity_mask_bias = entity_prediction_bias[entity_vocab["[MASK]"]]....

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_mask_emb`

Occurrences: 2

Context: ..."entity_embeddings.entity_embeddings.weight"]     entity_mask_emb = entity_emb[entity_vocab["[MASK]"]].unsqueeze(0)...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_name`

Occurrences: 4

Context: ...data:         entity_id = entry["id"]         for entity_name, language in entry["entities"]:             if en...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_prediction_bias`

Occurrences: 3

Context: ...  # add [MASK2] for 'entity_predictions.bias'     entity_prediction_bias = state_dict["entity_predictions.bias"]     entit...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_predictions`

Occurrences: 8

Context: ...ent_emb, ent2_emb])     # add special tokens for 'entity_predictions.bias'     for bias_name in ["lm_head.decoder.bias...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_spans`

Occurrences: 2

Context: ...     span = (0, 9)     encoding = tokenizer(text, entity_spans=[span], return_tensors="pt")      outputs = model...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab`

Occurrences: 8

Context: ...)["module"]      # Load the entity vocab file     entity_vocab = load_original_entity_vocab(entity_vocab_path)  ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab_file`

Occurrences: 1

Context: ...mp_folder_path, MLukeTokenizer.vocab_files_names["entity_vocab_file"]), "w") as f:         json.dump(entity_vocab, f)...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab_path`

Occurrences: 6

Context: ...t_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path, pytorch_dump_folder_path, model_size):     # Loa...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `entity_vocab_size`

Occurrences: 1

Context: ...K2]"] = max(entity_vocab.values()) + 1     config.entity_vocab_size += 1      tokenizer = XLMRobertaTokenizer.from_pr...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...ise NotImplementedError     else:  # base         expected_shape = torch.Size((1, 33, 768))         expected_slice...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...expected_shape = torch.Size((1, 33, 768))         expected_slice = torch.tensor([[0.0892, 0.0596, -0.2819], [0.013...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ab_size += 1      tokenizer = XLMRobertaTokenizer.from_pretrained(metadata["model_config"]["bert_model_name"])     ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...nsors="pt")      outputs = model(**encoding)      input_ids = encoding["input_ids"][0].tolist()     mask_posi...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 9

Context: ...vert mLUKE checkpoint."""  import argparse import json import os from collections import OrderedDict  im...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ... [-0.0169, 0.0927, 0.0644]])      if not (outputs.last_hidden_state.shape == expected_shape):         raise ValueErro...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...the entity-aware self-attention mechanism     for layer_index in range(config.num_hidden_layers):         for m...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ... 'entity_predictions.bias'     for bias_name in ["lm_head.decoder.bias", "lm_head.bias"]:         decoder_b...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_original_entity_vocab`

Occurrences: 2

Context: ...  # Load the entity vocab file     entity_vocab = load_original_entity_vocab(entity_vocab_path)     # add an entry for [MASK2]...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...t[key]      missing_keys, unexpected_keys = model.load_state_dict(state_dict_for_hugging_face, strict=False)      i...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...path     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["module"]      # Load t...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_position_id`

Occurrences: 2

Context: ...input_ids = encoding["input_ids"][0].tolist()     mask_position_id = input_ids.index(tokenizer.convert_tokens_to_ids...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `matrix_name`

Occurrences: 7

Context: ...x in range(config.num_hidden_layers):         for matrix_name in ["query.weight", "query.bias"]:             pr...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `metadata_file`

Occurrences: 2

Context: ...the metadata file     with open(metadata_path) as metadata_file:         metadata = json.load(metadata_file)     ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `metadata_path`

Occurrences: 4

Context: ...ad() def convert_luke_checkpoint(checkpoint_path, metadata_path, entity_vocab_path, pytorch_dump_folder_path, mod...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 4

Context: ...dict_for_hugging_face[key] = state_dict[key]      missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...nfig(use_entity_aware_attention=True, **metadata["model_config"])      # Load in the weights from the checkpoint...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_size`

Occurrences: 5

Context: ...ath, entity_vocab_path, pytorch_dump_folder_path, model_size):     # Load configuration defined in the metadat...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `multilingual_predicted_entities`

Occurrences: 2

Context: ...= outputs.entity_logits[0][0].argmax().item()     multilingual_predicted_entities = [         entity for entity, entity_id in token...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_entity_name`

Occurrences: 2

Context: ...me] = entity_id                 break             new_entity_name = f"{language}:{entity_name}"             new_map...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_mapping`

Occurrences: 4

Context: ...s(line) for line in open(entity_vocab_path)]      new_mapping = {}     for entry in data:         entity_id = e...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...okenization_utils_base import AddedToken   @torch.no_grad() def convert_luke_checkpoint(checkpoint_path, me...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ion mechanism     for layer_index in range(config.num_hidden_layers):         for matrix_name in ["query.weight", "qu...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e model to be converted."     )     args = parser.parse_args()     convert_luke_checkpoint(         args.check...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...     if set(unexpected_keys) != {"luke.embeddings.position_ids"}:         raise ValueError(f"Unexpected unexpect...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `predicted_entity_id`

Occurrences: 2

Context: ...rt "Japan" == tokenizer.decode(predicted_id)      predicted_entity_id = outputs.entity_logits[0][0].argmax().item()    ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `predicted_id`

Occurrences: 2

Context: ...ex(tokenizer.convert_tokens_to_ids("<mask>"))     predicted_id = outputs.logits[0][mask_position_id].argmax(dim=...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 13

Context: ...heckpoint_path, metadata_path, entity_vocab_path, pytorch_dump_folder_path, model_size):     # Load configuration defined in...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...nt("--checkpoint_path", type=str, help="Path to a pytorch_model.bin file.")     parser.add_argument(         "--m...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  encoding = tokenizer(text, entity_spans=[span], return_tensors="pt")      outputs = model(**encoding)      # Ver...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...zer to {pytorch_dump_folder_path}")     tokenizer.save_pretrained(pytorch_dump_folder_path)     with open(os.path.j...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 21

Context: ... Load in the weights from the checkpoint_path     state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict_for_hugging_face`

Occurrences: 4

Context: ...")     state_dict.pop("lm_head.decoder.bias")     state_dict_for_hugging_face = OrderedDict()     for key in state_dict:       ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...xpected missing_keys: {missing_keys}")      model.tie_weights()     assert (model.luke.embeddings.word_embeddin...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...eTokenizer, XLMRobertaTokenizer from transformers.tokenization_utils_base import AddedToken   @torch.no_grad() def convert_...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...nizer_config = json.load(f)     tokenizer_config["tokenizer_class"] = "MLukeTokenizer"     with open(os.path.join(p...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_config`

Occurrences: 5

Context: ...with open(os.path.join(pytorch_dump_folder_path, "tokenizer_config.json"), "r") as f:         tokenizer_config = jso...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 13

Context: ...rt os from collections import OrderedDict  import torch  from transformers import LukeConfig, LukeForMask...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ollections import OrderedDict  import torch  from transformers import LukeConfig, LukeForMaskedLM, MLukeTokenize...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...askedLM, MLukeTokenizer, XLMRobertaTokenizer from transformers.tokenization_utils_base import AddedToken   @torch.no_grad() def convert_...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 4

Context: ...ng_face[key] = state_dict[key]      missing_keys, unexpected_keys = model.load_state_dict(state_dict_for_hugging_fa...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_entity_aware_attention`

Occurrences: 1

Context: ... json.load(metadata_file)     config = LukeConfig(use_entity_aware_attention=True, **metadata["model_config"])      # Load in ...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ath.join(pytorch_dump_folder_path, MLukeTokenizer.vocab_files_names["entity_vocab_file"]), "w") as f:         json.du...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...s": [entity_token_1, entity_token_2]})     config.vocab_size += 2      print(f"Saving tokenizer to {pytorch_du...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["module"]      # Load the entity vocab file...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_emb`

Occurrences: 4

Context: ... = tokenizer.convert_tokens_to_ids(["#"])[0]      word_emb = state_dict["embeddings.word_embeddings.weight"]...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ...(["#"])[0]      word_emb = state_dict["embeddings.word_embeddings.weight"]     ent_emb = word_emb[ent_init_index].u...

[View in documentation](convert_mluke_original_pytorch_checkpoint_to_pytorch.py_docs.md)

