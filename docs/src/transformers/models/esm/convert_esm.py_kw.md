# Keywords: convert_esm.py

**File**: `src/transformers/models/esm/convert_esm.py`
**Keywords extracted**: 144

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_esm.py_docs.md)

### `ESMStructuralSplitDataset`

Occurrences: 1

Context: ...head)      # Prepare data (first 2 sequences from ESMStructuralSplitDataset superfamily / 4)     if is_folding_model:        ...

[View in documentation](convert_esm.py_docs.md)

### `EsmConfig`

Occurrences: 2

Context: ... transformers.models.esm.configuration_esm import EsmConfig, EsmFoldConfig from transformers.models.esm.model...

[View in documentation](convert_esm.py_docs.md)

### `EsmFoldConfig`

Occurrences: 2

Context: ...rs.models.esm.configuration_esm import EsmConfig, EsmFoldConfig from transformers.models.esm.modeling_esm import ...

[View in documentation](convert_esm.py_docs.md)

### `EsmForProteinFolding`

Occurrences: 2

Context: ...m transformers.models.esm.modeling_esmfold import EsmForProteinFolding from transformers.models.esm.tokenization_esm imp...

[View in documentation](convert_esm.py_docs.md)

### `EsmForSequenceClassification`

Occurrences: 2

Context: ...esm.modeling_esm import (     EsmForMaskedLM,     EsmForSequenceClassification,     EsmIntermediate,     EsmLayer,     EsmOutput...

[View in documentation](convert_esm.py_docs.md)

### `EsmIntermediate`

Occurrences: 2

Context: ...orMaskedLM,     EsmForSequenceClassification,     EsmIntermediate,     EsmLayer,     EsmOutput,     EsmSelfAttentio...

[View in documentation](convert_esm.py_docs.md)

### `EsmLayer`

Occurrences: 2

Context: ...rSequenceClassification,     EsmIntermediate,     EsmLayer,     EsmOutput,     EsmSelfAttention,     EsmSelf...

[View in documentation](convert_esm.py_docs.md)

### `EsmOutput`

Occurrences: 2

Context: ...ification,     EsmIntermediate,     EsmLayer,     EsmOutput,     EsmSelfAttention,     EsmSelfOutput, ) from ...

[View in documentation](convert_esm.py_docs.md)

### `EsmSelfAttention`

Occurrences: 2

Context: ...EsmIntermediate,     EsmLayer,     EsmOutput,     EsmSelfAttention,     EsmSelfOutput, ) from transformers.models.es...

[View in documentation](convert_esm.py_docs.md)

### `EsmSelfOutput`

Occurrences: 2

Context: ...smLayer,     EsmOutput,     EsmSelfAttention,     EsmSelfOutput, ) from transformers.models.esm.modeling_esmfold ...

[View in documentation](convert_esm.py_docs.md)

### `EsmTokenizer`

Occurrences: 3

Context: ...m transformers.models.esm.tokenization_esm import EsmTokenizer from transformers.utils import logging   logging....

[View in documentation](convert_esm.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_esm.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...= esm_layer.self_attn.rot_emb.inv_freq          # LayerNorm changes for pre-activation         layer.attentio...

[View in documentation](convert_esm.py_docs.md)

### `Path`

Occurrences: 5

Context: ...mport argparse import pathlib from pathlib import Path from tempfile import TemporaryDirectory  import e...

[View in documentation](convert_esm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ..._embeddings=1026,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq         attention_probs_d...

[View in documentation](convert_esm.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...lib from pathlib import Path from tempfile import TemporaryDirectory  import esm as esm_module import torch from esm.e...

[View in documentation](convert_esm.py_docs.md)

### `TransformerSentenceEncoderLayer`

Occurrences: 1

Context: ...= model.esm.encoder.layer[i]         # esm_layer: TransformerSentenceEncoderLayer = original_esm_model.layers[i]         esm_layer ...

[View in documentation](convert_esm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...dict())     if status.missing_keys:         raise ValueError(f"Missing keys: {status.missing_keys}")     if st...

[View in documentation](convert_esm.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--pytorch_dump_folder_path", type=str, ...

[View in documentation](convert_esm.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... sample_data], return_tensors="pt", padding=True, add_special_tokens=False         )         esmfold_aas, esmfold_mask...

[View in documentation](convert_esm.py_docs.md)

### `all_toks`

Occurrences: 2

Context: ... esm.esm.alphabet     vocab_list = tuple(alphabet.all_toks)     mask_token_id = alphabet.mask_idx     pad_to...

[View in documentation](convert_esm.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...he License. """Convert ESM checkpoint."""  import argparse import pathlib from pathlib import Path from temp...

[View in documentation](convert_esm.py_docs.md)

### `attention_heads`

Occurrences: 3

Context: ....num_layers         num_attention_heads = esm.esm.attention_heads         intermediate_size = 4 * embed_dim        ...

[View in documentation](convert_esm.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...smfold_aas) and torch.all(             hf_tokens["attention_mask"] == esmfold_mask         )     else:         # L...

[View in documentation](convert_esm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...=1e-5,  # PyTorch default used in fairseq         attention_probs_dropout_prob=0.0,         hidden_dropout_prob=0.0,         pad...

[View in documentation](convert_esm.py_docs.md)

### `auth_token`

Occurrences: 5

Context: ...tr, classification_head: bool, push_to_repo: str, auth_token: str ):     """     Copy/paste/tweak esm's weight...

[View in documentation](convert_esm.py_docs.md)

### `batch_converter`

Occurrences: 2

Context: ...Let's check that we get the same results.         batch_converter = alphabet.get_batch_converter()         batch_la...

[View in documentation](convert_esm.py_docs.md)

### `batch_encode_sequences`

Occurrences: 1

Context: ...dule import torch from esm.esmfold.v1.misc import batch_encode_sequences as esmfold_encode_sequences from esm.esmfold.v1.p...

[View in documentation](convert_esm.py_docs.md)

### `batch_labels`

Occurrences: 1

Context: ...onverter = alphabet.get_batch_converter()         batch_labels, batch_strs, batch_tokens = batch_converter(sampl...

[View in documentation](convert_esm.py_docs.md)

### `batch_strs`

Occurrences: 1

Context: ...habet.get_batch_converter()         batch_labels, batch_strs, batch_tokens = batch_converter(sample_data)     ...

[View in documentation](convert_esm.py_docs.md)

### `batch_tokens`

Occurrences: 3

Context: ...tch_converter()         batch_labels, batch_strs, batch_tokens = batch_converter(sample_data)         # Prepare ...

[View in documentation](convert_esm.py_docs.md)

### `bert_output`

Occurrences: 4

Context: ...as = esm_layer.fc1.bias          # output         bert_output: EsmOutput = layer.output         assert bert_out...

[View in documentation](convert_esm.py_docs.md)

### `classification_head`

Occurrences: 7

Context: ...h(     model: str, pytorch_dump_folder_path: str, classification_head: bool, push_to_repo: str, auth_token: str ):     ...

[View in documentation](convert_esm.py_docs.md)

### `classification_heads`

Occurrences: 6

Context: ...ssification_head:         config.num_labels = esm.classification_heads["mnli"].out_proj.weight.shape[0]     print("Our E...

[View in documentation](convert_esm.py_docs.md)

### `configuration_esm`

Occurrences: 1

Context: ...d import esmfold_v1  from transformers.models.esm.configuration_esm import EsmConfig, EsmFoldConfig from transformers...

[View in documentation](convert_esm.py_docs.md)

### `contact_head`

Occurrences: 2

Context: ...rediction head     transfer_and_check_weights(esm.contact_head, model.esm.contact_head)      # Prepare data (fir...

[View in documentation](convert_esm.py_docs.md)

### `convert_esm_checkpoint_to_pytorch`

Occurrences: 2

Context: ...Unexpected keys: {status.unexpected_keys}")   def convert_esm_checkpoint_to_pytorch(     model: str, pytorch_dump_folder_path: str, c...

[View in documentation](convert_esm.py_docs.md)

### `distogram_head`

Occurrences: 2

Context: ...del.trunk)         transfer_and_check_weights(esm.distogram_head, model.distogram_head)         transfer_and_check...

[View in documentation](convert_esm.py_docs.md)

### `emb_layer_norm_after`

Occurrences: 4

Context: ...emb_layer_norm_before.bias      model.esm.encoder.emb_layer_norm_after.weight = original_esm_model.emb_layer_norm_after....

[View in documentation](convert_esm.py_docs.md)

### `emb_layer_norm_before`

Occurrences: 9

Context: ...    token_dropout = esm.esm.token_dropout         emb_layer_norm_before = False  # This code path does not exist in ESM-2...

[View in documentation](convert_esm.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...pout      if model.startswith("esmfold"):         embed_dim = esm.esm.embed_dim         num_layers = esm.esm....

[View in documentation](convert_esm.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...s.position_embeddings.weight = original_esm_model.embed_positions.weight      if config.emb_layer_norm_before:     ...

[View in documentation](convert_esm.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ... EsmConfig(         vocab_size=original_esm_model.embed_tokens.num_embeddings,         mask_token_id=mask_token_...

[View in documentation](convert_esm.py_docs.md)

### `esm.esmfold.v1.misc`

Occurrences: 1

Context: ...ctory  import esm as esm_module import torch from esm.esmfold.v1.misc import batch_encode_sequences as esmfold_encode_s...

[View in documentation](convert_esm.py_docs.md)

### `esm.esmfold.v1.pretrained`

Occurrences: 1

Context: ...encode_sequences as esmfold_encode_sequences from esm.esmfold.v1.pretrained import esmfold_v1  from transformers.models.esm.c...

[View in documentation](convert_esm.py_docs.md)

### `esm_layer`

Occurrences: 26

Context: ...: EsmLayer = model.esm.encoder.layer[i]         # esm_layer: TransformerSentenceEncoderLayer = original_esm_m...

[View in documentation](convert_esm.py_docs.md)

### `esm_module`

Occurrences: 13

Context: ...tempfile import TemporaryDirectory  import esm as esm_module import torch from esm.esmfold.v1.misc import batc...

[View in documentation](convert_esm.py_docs.md)

### `esm_s_combine`

Occurrences: 2

Context: ... of layer      if is_folding_model:         model.esm_s_combine.data = esm.esm_s_combine.data         model.af2_t...

[View in documentation](convert_esm.py_docs.md)

### `esm_s_mlp`

Occurrences: 2

Context: ...embedding)         transfer_and_check_weights(esm.esm_s_mlp, model.esm_s_mlp)         transfer_and_check_weig...

[View in documentation](convert_esm.py_docs.md)

### `esmfold_aas`

Occurrences: 2

Context: ...=True, add_special_tokens=False         )         esmfold_aas, esmfold_mask, _, _, _ = esmfold_encode_sequences...

[View in documentation](convert_esm.py_docs.md)

### `esmfold_config`

Occurrences: 11

Context: ... "rotary"         is_folding_model = True         esmfold_config = EsmFoldConfig()         for key, val in esm.cfg...

[View in documentation](convert_esm.py_docs.md)

### `esmfold_encode_sequences`

Occurrences: 2

Context: ....esmfold.v1.misc import batch_encode_sequences as esmfold_encode_sequences from esm.esmfold.v1.pretrained import esmfold_v1 ...

[View in documentation](convert_esm.py_docs.md)

### `esmfold_mask`

Occurrences: 2

Context: ...ecial_tokens=False         )         esmfold_aas, esmfold_mask, _, _, _ = esmfold_encode_sequences([row[1] for r...

[View in documentation](convert_esm.py_docs.md)

### `esmfold_v1`

Occurrences: 3

Context: ...e_sequences from esm.esmfold.v1.pretrained import esmfold_v1  from transformers.models.esm.configuration_esm i...

[View in documentation](convert_esm.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ath(pytorch_dump_folder_path).mkdir(parents=True, exist_ok=True)         print(f"Saving model to {pytorch_du...

[View in documentation](convert_esm.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...tput = esm.model.classification_heads["mnli"](esm.extract_features(batch_tokens))             else:                 ...

[View in documentation](convert_esm.py_docs.md)

### `ffn_embed_dim`

Occurrences: 1

Context: ...ention_heads         intermediate_size = esm.args.ffn_embed_dim         token_dropout = esm.args.token_dropout   ...

[View in documentation](convert_esm.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...m.bias         layer.LayerNorm.weight = esm_layer.final_layer_norm.weight         layer.LayerNorm.bias = esm_layer.f...

[View in documentation](convert_esm.py_docs.md)

### `get_batch_converter`

Occurrences: 1

Context: ... same results.         batch_converter = alphabet.get_batch_converter()         batch_labels, batch_strs, batch_tokens ...

[View in documentation](convert_esm.py_docs.md)

### `get_esmfold_tokenizer`

Occurrences: 2

Context: ...pad>", "<mask>", "<cls>", "<sep>", "<eos>"]   def get_esmfold_tokenizer():     with TemporaryDirectory() as tempdir:     ...

[View in documentation](convert_esm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_DATA = [     (         "protein...

[View in documentation](convert_esm.py_docs.md)

### `hf_tokenizer`

Occurrences: 9

Context: ...txt"         vocab_file.write_text(vocab)         hf_tokenizer = EsmTokenizer(vocab_file=str(vocab_file))     hf...

[View in documentation](convert_esm.py_docs.md)

### `hf_tokens`

Occurrences: 12

Context: ...   hf_tokenizer = get_esmfold_tokenizer()         hf_tokens = hf_tokenizer(             [row[1] for row in sa...

[View in documentation](convert_esm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...        attention_probs_dropout_prob=0.0,         hidden_dropout_prob=0.0,         pad_token_id=pad_token_id,         e...

[View in documentation](convert_esm.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...ngs,         mask_token_id=mask_token_id,         hidden_size=embed_dim,         num_hidden_layers=num_layers, ...

[View in documentation](convert_esm.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...ple_data])         success = torch.all(hf_tokens["input_ids"] == esmfold_aas) and torch.all(             hf_t...

[View in documentation](convert_esm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...attention_heads = esm.esm.attention_heads         intermediate_size = 4 * embed_dim         token_dropout = esm.esm.t...

[View in documentation](convert_esm.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ..., None) is not None:             # Matt: Although inv_freq is not a trainable weight, it is computed at mode...

[View in documentation](convert_esm.py_docs.md)

### `is_folding_model`

Occurrences: 13

Context: ...       position_embedding_type = "rotary"         is_folding_model = True         esmfold_config = EsmFoldConfig()  ...

[View in documentation](convert_esm.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...         assert (             esm_layer.self_attn.k_proj.weight.data.shape             == esm_layer.self_a...

[View in documentation](convert_esm.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...b_layer_norm_before:         model.esm.embeddings.layer_norm.weight = original_esm_model.emb_layer_norm_before...

[View in documentation](convert_esm.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...ze,         max_position_embeddings=1026,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq         ...

[View in documentation](convert_esm.py_docs.md)

### `lddt_head`

Occurrences: 2

Context: ...l.lm_head)         transfer_and_check_weights(esm.lddt_head, model.lddt_head)      elif classification_head: ...

[View in documentation](convert_esm.py_docs.md)

### `lm_head`

Occurrences: 14

Context: ....ptm_head)         transfer_and_check_weights(esm.lm_head, model.lm_head)         transfer_and_check_weight...

[View in documentation](convert_esm.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...inal_module, our_module):     status = our_module.load_state_dict(original_module.state_dict())     if status.missi...

[View in documentation](convert_esm.py_docs.md)

### `logging`

Occurrences: 3

Context: ...mport EsmTokenizer from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_esm.py_docs.md)

### `mask_idx`

Occurrences: 1

Context: ...e(alphabet.all_toks)     mask_token_id = alphabet.mask_idx     pad_token_id = alphabet.padding_idx      if i...

[View in documentation](convert_esm.py_docs.md)

### `mask_token_id`

Occurrences: 3

Context: ...bet     vocab_list = tuple(alphabet.all_toks)     mask_token_id = alphabet.mask_idx     pad_token_id = alphabet.p...

[View in documentation](convert_esm.py_docs.md)

### `max_absolute_diff`

Occurrences: 7

Context: ...ogits"]          if is_folding_model:             max_absolute_diff = torch.max(torch.abs(our_output["positions"] - t...

[View in documentation](convert_esm.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...     intermediate_size=intermediate_size,         max_position_embeddings=1026,         layer_norm_eps=1e-5,  # PyTorch def...

[View in documentation](convert_esm.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ..._dict(original_module.state_dict())     if status.missing_keys:         raise ValueError(f"Missing keys: {status...

[View in documentation](convert_esm.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...fig)      if model.startswith("esmfold"):         model_class = EsmForProteinFolding     elif classification_he...

[View in documentation](convert_esm.py_docs.md)

### `modeling_esm`

Occurrences: 1

Context: ...onfig, EsmFoldConfig from transformers.models.esm.modeling_esm import (     EsmForMaskedLM,     EsmForSequenceCl...

[View in documentation](convert_esm.py_docs.md)

### `modeling_esmfold`

Occurrences: 1

Context: ...    EsmSelfOutput, ) from transformers.models.esm.modeling_esmfold import EsmForProteinFolding from transformers.mod...

[View in documentation](convert_esm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...n("Tokenization does not match!")      with torch.no_grad():         if is_folding_model:             # Let...

[View in documentation](convert_esm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...m         num_layers = esm.esm.num_layers         num_attention_heads = esm.esm.attention_heads         intermediate_si...

[View in documentation](convert_esm.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...       vocab_size=original_esm_model.embed_tokens.num_embeddings,         mask_token_id=mask_token_id,         hid...

[View in documentation](convert_esm.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..._token_id,         hidden_size=embed_dim,         num_hidden_layers=num_layers,         num_attention_heads=num_atten...

[View in documentation](convert_esm.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...     )     if classification_head:         config.num_labels = esm.classification_heads["mnli"].out_proj.weigh...

[View in documentation](convert_esm.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ..."):         embed_dim = esm.esm.embed_dim         num_layers = esm.esm.num_layers         num_attention_heads ...

[View in documentation](convert_esm.py_docs.md)

### `original_esm_model`

Occurrences: 11

Context: ...bet.padding_idx      if is_folding_model:         original_esm_model = esm.esm     else:         original_esm_model = ...

[View in documentation](convert_esm.py_docs.md)

### `original_module`

Occurrences: 2

Context: ...urn hf_tokenizer   def transfer_and_check_weights(original_module, our_module):     status = our_module.load_state_...

[View in documentation](convert_esm.py_docs.md)

### `our_module`

Occurrences: 2

Context: ...  def transfer_and_check_weights(original_module, our_module):     status = our_module.load_state_dict(origina...

[View in documentation](convert_esm.py_docs.md)

### `our_output`

Occurrences: 11

Context: ...nfer([row[1] for row in sample_data])             our_output = model.cuda()(                 input_ids=hf_toke...

[View in documentation](convert_esm.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...fig.num_labels = esm.classification_heads["mnli"].out_proj.weight.shape[0]     print("Our ESM config:", conf...

[View in documentation](convert_esm.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...else:             our_output = model(**hf_tokens, output_hidden_states=True)             our_output = our_output["logits...

[View in documentation](convert_esm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...izer(vocab_file=str(vocab_file))     hf_tokenizer.pad_token_id = 0  # Overlaps with 'A' but that seems to be wha...

[View in documentation](convert_esm.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...d = alphabet.mask_idx     pad_token_id = alphabet.padding_idx      if is_folding_model:         original_esm_mo...

[View in documentation](convert_esm.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...help="HuggingFace auth token.")     args = parser.parse_args()     convert_esm_checkpoint_to_pytorch(         ...

[View in documentation](convert_esm.py_docs.md)

### `pathlib`

Occurrences: 3

Context: ...onvert ESM checkpoint."""  import argparse import pathlib from pathlib import Path from tempfile import Tem...

[View in documentation](convert_esm.py_docs.md)

### `position_embedding_type`

Occurrences: 6

Context: ... # This code path does not exist in ESM-2         position_embedding_type = "rotary"         is_folding_model = True       ...

[View in documentation](convert_esm.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ..._type == "absolute":         model.esm.embeddings.position_embeddings.weight = original_esm_model.embed_positions.weigh...

[View in documentation](convert_esm.py_docs.md)

### `predict_contacts`

Occurrences: 2

Context: ...act prediction too             our_output = model.predict_contacts(hf_tokens["input_ids"], hf_tokens["attention_mask...

[View in documentation](convert_esm.py_docs.md)

### `ptm_head`

Occurrences: 2

Context: ...gram_head)         transfer_and_check_weights(esm.ptm_head, model.ptm_head)         transfer_and_check_weigh...

[View in documentation](convert_esm.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..._folder_path)      if push_to_repo:         model.push_to_hub(repo_id=push_to_repo, token_token=auth_token)    ...

[View in documentation](convert_esm.py_docs.md)

### `push_to_repo`

Occurrences: 6

Context: ...dump_folder_path: str, classification_head: bool, push_to_repo: str, auth_token: str ):     """     Copy/paste/t...

[View in documentation](convert_esm.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...onvert_esm_checkpoint_to_pytorch(     model: str, pytorch_dump_folder_path: str, classification_head: bool, push_to_repo: st...

[View in documentation](convert_esm.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ght.data.shape             == esm_layer.self_attn.q_proj.weight.data.shape             == esm_layer.self_a...

[View in documentation](convert_esm.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...)      if push_to_repo:         model.push_to_hub(repo_id=push_to_repo, token_token=auth_token)         hf_...

[View in documentation](convert_esm.py_docs.md)

### `repr_layers`

Occurrences: 1

Context: ...       their_output = esm(hf_tokens["input_ids"], repr_layers=list(range(999)))                 their_output = ...

[View in documentation](convert_esm.py_docs.md)

### `restypes_with_extras`

Occurrences: 2

Context: ...ILKMFPSTWYV")  restypes_with_x = restypes + ["X"] restypes_with_extras = restypes_with_x + ["<pad>", "<mask>", "<cls>", ...

[View in documentation](convert_esm.py_docs.md)

### `restypes_with_x`

Occurrences: 2

Context: ...d_v1, }  restypes = list("ARNDCQEGHILKMFPSTWYV")  restypes_with_x = restypes + ["X"] restypes_with_extras = restype...

[View in documentation](convert_esm.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...zer(             [row[1] for row in sample_data], return_tensors="pt", padding=True, add_special_tokens=False     ...

[View in documentation](convert_esm.py_docs.md)

### `rot_emb`

Occurrences: 2

Context: ...oj.bias          if getattr(esm_layer.self_attn, "rot_emb", None) is not None:             # Matt: Although...

[View in documentation](convert_esm.py_docs.md)

### `rotary_embeddings`

Occurrences: 1

Context: ...data from the old inv_freq.             self_attn.rotary_embeddings.inv_freq.data = esm_layer.self_attn.rot_emb.inv_f...

[View in documentation](convert_esm.py_docs.md)

### `sample_data`

Occurrences: 7

Context: ...masked inputs and don't like mask tokens.         sample_data = SAMPLE_DATA[:2]     else:         sample_data =...

[View in documentation](convert_esm.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...del to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)          del esm  # Fre...

[View in documentation](convert_esm.py_docs.md)

### `self_attn`

Occurrences: 22

Context: ...model.layers[i]          # self attention         self_attn: EsmSelfAttention = layer.attention.self         ...

[View in documentation](convert_esm.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...     layer.attention.LayerNorm.weight = esm_layer.self_attn_layer_norm.weight         layer.attention.LayerNorm.bias = e...

[View in documentation](convert_esm.py_docs.md)

### `self_output`

Occurrences: 4

Context: ...orm.bias          # self-attention output         self_output: EsmSelfOutput = layer.attention.output         a...

[View in documentation](convert_esm.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_D...

[View in documentation](convert_esm.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...atus = our_module.load_state_dict(original_module.state_dict())     if status.missing_keys:         raise Valu...

[View in documentation](convert_esm.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--classification_head", action="store_true", help="Whether to convert a final classification...

[View in documentation](convert_esm.py_docs.md)

### `structure_module`

Occurrences: 4

Context: ...if hasattr(esmfold_config.trunk, key) and key != "structure_module":                 setattr(esmfold_config.trunk, k...

[View in documentation](convert_esm.py_docs.md)

### `tempfile`

Occurrences: 1

Context: ...arse import pathlib from pathlib import Path from tempfile import TemporaryDirectory  import esm as esm_modu...

[View in documentation](convert_esm.py_docs.md)

### `their_output`

Occurrences: 12

Context: ...ed model on the GPU at the same time.             their_output = esm.cuda().infer([row[1] for row in sample_data...

[View in documentation](convert_esm.py_docs.md)

### `token_dropout`

Occurrences: 8

Context: ...        intermediate_size = 4 * embed_dim         token_dropout = esm.esm.token_dropout         emb_layer_norm_be...

[View in documentation](convert_esm.py_docs.md)

### `token_token`

Occurrences: 2

Context: ...:         model.push_to_hub(repo_id=push_to_repo, token_token=auth_token)         hf_tokenizer.push_to_hub(repo...

[View in documentation](convert_esm.py_docs.md)

### `tokenization_esm`

Occurrences: 1

Context: ...EsmForProteinFolding from transformers.models.esm.tokenization_esm import EsmTokenizer from transformers.utils impor...

[View in documentation](convert_esm.py_docs.md)

### `torch`

Occurrences: 15

Context: ...mporaryDirectory  import esm as esm_module import torch from esm.esmfold.v1.misc import batch_encode_sequ...

[View in documentation](convert_esm.py_docs.md)

### `transfer_and_check_weights`

Occurrences: 9

Context: ...o be what they want     return hf_tokenizer   def transfer_and_check_weights(original_module, our_module):     status = our_mo...

[View in documentation](convert_esm.py_docs.md)

### `transformers.models.esm.configuration_esm`

Occurrences: 1

Context: ...esm.esmfold.v1.pretrained import esmfold_v1  from transformers.models.esm.configuration_esm import EsmConfig, EsmFoldConfig from transformers...

[View in documentation](convert_esm.py_docs.md)

### `transformers.models.esm.modeling_esm`

Occurrences: 1

Context: ...guration_esm import EsmConfig, EsmFoldConfig from transformers.models.esm.modeling_esm import (     EsmForMaskedLM,     EsmForSequenceCl...

[View in documentation](convert_esm.py_docs.md)

### `transformers.models.esm.modeling_esmfold`

Occurrences: 1

Context: ...,     EsmSelfAttention,     EsmSelfOutput, ) from transformers.models.esm.modeling_esmfold import EsmForProteinFolding from transformers.mod...

[View in documentation](convert_esm.py_docs.md)

### `transformers.models.esm.tokenization_esm`

Occurrences: 1

Context: ...modeling_esmfold import EsmForProteinFolding from transformers.models.esm.tokenization_esm import EsmTokenizer from transformers.utils impor...

[View in documentation](convert_esm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...els.esm.tokenization_esm import EsmTokenizer from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_esm.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ssing keys: {status.missing_keys}")     if status.unexpected_keys:         raise ValueError(f"Unexpected keys: {sta...

[View in documentation](convert_esm.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ght.data.shape             == esm_layer.self_attn.v_proj.weight.data.shape             == torch.Size((conf...

[View in documentation](convert_esm.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...  vocab = "\n".join(restypes_with_extras)         vocab_file = Path(tempdir) / "vocab.txt"         vocab_file....

[View in documentation](convert_esm.py_docs.md)

### `vocab_list`

Occurrences: 3

Context: ...ng_model:         alphabet = esm.esm.alphabet     vocab_list = tuple(alphabet.all_toks)     mask_token_id = al...

[View in documentation](convert_esm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ..._esm_model = esm      config = EsmConfig(         vocab_size=original_esm_model.embed_tokens.num_embeddings,  ...

[View in documentation](convert_esm.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...eights.     # Embeddings     model.esm.embeddings.word_embeddings.weight = original_esm_model.embed_tokens.weight  ...

[View in documentation](convert_esm.py_docs.md)

### `write_text`

Occurrences: 2

Context: ... = Path(tempdir) / "vocab.txt"         vocab_file.write_text(vocab)         hf_tokenizer = EsmTokenizer(vocab_...

[View in documentation](convert_esm.py_docs.md)

