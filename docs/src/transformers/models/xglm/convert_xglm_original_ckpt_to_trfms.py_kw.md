# Keywords: convert_xglm_original_ckpt_to_trfms.py

**File**: `src/transformers/models/xglm/convert_xglm_original_ckpt_to_trfms.py`
**Keywords extracted**: 46

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `Namespace`

Occurrences: 2

Context: ...import argparse from argparse import Namespace  import torch from torch import nn  from transfor...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()     model...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `XGLMConfig`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import XGLMConfig, XGLMForCausalLM   def remove_ignore_keys_(state_...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...attention_dropout=args.attention_dropout,         activation_dropout=args.activation_dropout,         activation_funct...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...tivation_dropout=args.activation_dropout,         activation_function="gelu",         scale_embedding=not args.no_scale...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument("fairseq_path", type=str, help="path to a model.p...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...import argparse from argparse import Namespace  import torch from...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ..._layerdrop,         dropout=args.dropout,         attention_dropout=args.attention_dropout,         activation_dropou...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...,         num_layers=args.decoder_layers,         attention_heads=args.decoder_attention_heads,         ffn_dim=arg...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...r   def convert_fairseq_xglm_checkpoint_from_disk(checkpoint_path):     checkpoint = torch.load(checkpoint_path, ma...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `convert_fairseq_xglm_checkpoint_from_disk`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def convert_fairseq_xglm_checkpoint_from_disk(checkpoint_path):     checkpoint = torch.load(che...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...      ffn_dim=args.decoder_ffn_embed_dim,         d_model=args.decoder_embed_dim,         layerdrop=args.de...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...args.decoder_layers,         attention_heads=args.decoder_attention_heads,         ffn_dim=args.decoder_ffn_embed_dim,     ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `decoder_embed_dim`

Occurrences: 1

Context: ...=args.decoder_ffn_embed_dim,         d_model=args.decoder_embed_dim,         layerdrop=args.decoder_layerdrop,       ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `decoder_ffn_embed_dim`

Occurrences: 1

Context: ...rgs.decoder_attention_heads,         ffn_dim=args.decoder_ffn_embed_dim,         d_model=args.decoder_embed_dim,         ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ...el=args.decoder_embed_dim,         layerdrop=args.decoder_layerdrop,         dropout=args.dropout,         attention_...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...rgs.max_target_positions,         num_layers=args.decoder_layers,         attention_heads=args.decoder_attention_h...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...eight",         "_float_tensor",         "decoder.embed_positions._float_tensor",     ]     for k in ignore_keys:  ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...(state_dict)     vocab_size = state_dict["decoder.embed_tokens.weight"].shape[0]      state_dict = {key.replace(...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `fairseq_path`

Occurrences: 2

Context: ...   # Required parameters     parser.add_argument("fairseq_path", type=str, help="path to a model.pt on local fil...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=args.decoder_attention_heads,         ffn_dim=args.decoder_ffn_embed_dim,         d_model=args....

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...usalLM   def remove_ignore_keys_(state_dict):     ignore_keys = [         "decoder.version",         "decoder.o...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ..._dict, strict=False)     print(missing)     model.lm_head = make_linear_from_emb(model.model.embed_tokens) ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...del = XGLMForCausalLM(config)     missing = model.load_state_dict(state_dict, strict=False)     print(missing)     ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...th):     checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     args = Namespace(**...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...GLMConfig(         vocab_size=vocab_size,         max_position_embeddings=args.max_target_positions,         num_layers=arg...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...=vocab_size,         max_position_embeddings=args.max_target_positions,         num_layers=args.decoder_layers,         ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `no_scale_embedding`

Occurrences: 1

Context: ...function="gelu",         scale_embedding=not args.no_scale_embedding,         tie_word_embeddings=args.share_decoder_i...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...ion_embeddings=args.max_target_positions,         num_layers=args.decoder_layers,         attention_heads=args...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...s = [         "decoder.version",         "decoder.output_projection.weight",         "_float_tensor",         "decode...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()     model = convert_fairseq_xglm_checkpoint_fro...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...t on local filesystem.")     parser.add_argument("pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...sformers import XGLMConfig, XGLMForCausalLM   def remove_ignore_keys_(state_dict):     ignore_keys = [         "decoder...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...checkpoint_from_disk(args.fairseq_path)     model.save_pretrained(args.pytorch_dump_folder_path) ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...pout,         activation_function="gelu",         scale_embedding=not args.no_scale_embedding,         tie_word_emb...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `share_decoder_input_output_embed`

Occurrences: 1

Context: ...scale_embedding,         tie_word_embeddings=args.share_decoder_input_output_embed,     )      model = XGLMForCausalLM(config)     m...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...Config, XGLMForCausalLM   def remove_ignore_keys_(state_dict):     ignore_keys = [         "decoder.version", ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...le_embedding=not args.no_scale_embedding,         tie_word_embeddings=args.share_decoder_input_output_embed,     )     ...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `torch`

Occurrences: 3

Context: ...t argparse from argparse import Namespace  import torch from torch import nn  from transformers import XG...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...amespace  import torch from torch import nn  from transformers import XGLMConfig, XGLMForCausalLM   def remove_i...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     args = Namespace(**checkpoint["cfg"]["m...

[View in documentation](convert_xglm_original_ckpt_to_trfms.py_docs.md)

