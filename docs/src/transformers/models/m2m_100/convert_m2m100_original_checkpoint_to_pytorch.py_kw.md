# Keywords: convert_m2m100_original_checkpoint_to_pytorch.py

**File**: `src/transformers/models/m2m_100/convert_m2m100_original_checkpoint_to_pytorch.py`
**Keywords extracted**: 44

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `M2M100Config`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import M2M100Config, M2M100ForConditionalGeneration   def remove_igno...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()     model...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...attention_dropout=args.attention_dropout,         activation_dropout=args.activation_dropout,         activation_funct...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...tivation_dropout=args.activation_dropout,         activation_function="relu",     )      state_dict["shared.weight"] = ...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument("fairseq_path", type=str, help="path to a model.p...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch from torch import nn  from transfor...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ..._layerdrop,         dropout=args.dropout,         attention_dropout=args.attention_dropout,         activation_dropou...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...  def convert_fairseq_m2m100_checkpoint_from_disk(checkpoint_path):     m2m_100 = torch.load(checkpoint_path, map_l...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `convert_fairseq_m2m100_checkpoint_from_disk`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def convert_fairseq_m2m100_checkpoint_from_disk(checkpoint_path):     m2m_100 = torch.load(checkp...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...coder_ffn_dim=args.decoder_ffn_embed_dim,         d_model=args.encoder_embed_dim,         encoder_layerdrop...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...ntion_heads=args.encoder_attention_heads,         decoder_attention_heads=args.decoder_attention_heads,         encoder_ffn...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=args.encoder_ffn_embed_dim,         decoder_ffn_dim=args.decoder_ffn_embed_dim,         d_model=args....

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `decoder_ffn_embed_dim`

Occurrences: 1

Context: ...coder_ffn_embed_dim,         decoder_ffn_dim=args.decoder_ffn_embed_dim,         d_model=args.encoder_embed_dim,         ...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `decoder_layerdrop`

Occurrences: 2

Context: ...encoder_layerdrop=args.encoder_layerdrop,         decoder_layerdrop=args.decoder_layerdrop,         dropout=args.drop...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...      encoder_layers=args.encoder_layers,         decoder_layers=args.decoder_layers,         encoder_attention_he...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...eight",         "_float_tensor",         "encoder.embed_positions._float_tensor",         "decoder.embed_positions....

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...(state_dict)     vocab_size = state_dict["encoder.embed_tokens.weight"].shape[0]      config = M2M100Config(    ...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...      decoder_layers=args.decoder_layers,         encoder_attention_heads=args.encoder_attention_heads,         decoder_att...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...=args.decoder_ffn_embed_dim,         d_model=args.encoder_embed_dim,         encoder_layerdrop=args.encoder_layerdrop...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=args.decoder_attention_heads,         encoder_ffn_dim=args.encoder_ffn_embed_dim,         decoder_ffn_d...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...der_attention_heads,         encoder_ffn_dim=args.encoder_ffn_embed_dim,         decoder_ffn_dim=args.decoder_ffn_embed_d...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_layerdrop`

Occurrences: 2

Context: ...,         d_model=args.encoder_embed_dim,         encoder_layerdrop=args.encoder_layerdrop,         decoder_layerdrop...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...ze,         max_position_embeddings=1024,         encoder_layers=args.encoder_layers,         decoder_layers=args....

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `fairseq_path`

Occurrences: 1

Context: ...   # Required parameters     parser.add_argument("fairseq_path", type=str, help="path to a model.pt on local fil...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...ration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version",         "decoder.v...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ad_state_dict(state_dict, strict=False)     model.lm_head = make_linear_from_emb(model.model.shared)      r...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...0ForConditionalGeneration(config)     model.model.load_state_dict(state_dict, strict=False)     model.lm_head = mak...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ..._path):     m2m_100 = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     args = m2m_100["arg...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...100Config(         vocab_size=vocab_size,         max_position_embeddings=1024,         encoder_layers=args.encoder_layers,...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...        "model.decoder.version",         "decoder.output_projection.weight",         "_float_tensor",         "encode...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()     model = convert_fairseq_m2m100_checkpoint_f...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...t on local filesystem.")     parser.add_argument("pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...2M100Config, M2M100ForConditionalGeneration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...heckpoint_from_disk(args.fairseq_pathß)     model.save_pretrained(args.pytorch_dump_folder_path) ...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...orConditionalGeneration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version", ...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...tions under the License.  import argparse  import torch from torch import nn  from transformers import M2...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...argparse  import torch from torch import nn  from transformers import M2M100Config, M2M100ForConditionalGenerati...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     args = m2m_100["args"] or m2m_100["cfg"...

[View in documentation](convert_m2m100_original_checkpoint_to_pytorch.py_docs.md)

