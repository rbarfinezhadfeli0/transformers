# Keywords: convert_s2t_fairseq_to_tfms.py

**File**: `src/transformers/models/speech_to_text/convert_s2t_fairseq_to_tfms.py`
**Keywords extracted**: 61

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()     conve...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `Speech2TextConfig`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import Speech2TextConfig, Speech2TextForConditionalGeneration   def remove...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...er.embed_positions.weights",     }:         raise ValueError(             "Only `encoder.embed_positions.weigh...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...attention_dropout=args.attention_dropout,         activation_dropout=args.activation_dropout,         activation_funct...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...tivation_dropout=args.activation_dropout,         activation_function="relu",         num_conv_layers=len(conv_kernel_s...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument("--fairseq_path", type=str, help="Path to the fai...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch from torch import nn  from transfor...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ..._embed_dim,         dropout=args.dropout,         attention_dropout=args.attention_dropout,         activation_dropou...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...ayer   def convert_fairseq_s2t_checkpoint_to_tfms(checkpoint_path, pytorch_dump_folder_path):     m2m_100 = torch.l...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `conv_channels`

Occurrences: 2

Context: ...  num_conv_layers=len(conv_kernel_sizes),         conv_channels=args.conv_channels,         conv_kernel_sizes=con...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `conv_kernel_sizes`

Occurrences: 5

Context: ...beds = args.share_decoder_input_output_embed      conv_kernel_sizes = [int(i) for i in args.conv_kernel_sizes.split("...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `convert_fairseq_s2t_checkpoint_to_tfms`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def convert_fairseq_s2t_checkpoint_to_tfms(checkpoint_path, pytorch_dump_folder_path):     m...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...coder_ffn_dim=args.decoder_ffn_embed_dim,         d_model=args.encoder_embed_dim,         dropout=args.drop...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...ntion_heads=args.encoder_attention_heads,         decoder_attention_heads=args.decoder_attention_heads,         encoder_ffn...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=args.encoder_ffn_embed_dim,         decoder_ffn_dim=args.decoder_ffn_embed_dim,         d_model=args....

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `decoder_ffn_embed_dim`

Occurrences: 1

Context: ...coder_ffn_embed_dim,         decoder_ffn_dim=args.decoder_ffn_embed_dim,         d_model=args.encoder_embed_dim,         ...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...      encoder_layers=args.encoder_layers,         decoder_layers=args.decoder_layers,         encoder_attention_he...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...  max_length=200,         use_cache=True,         decoder_start_token_id=2,         early_stopping=True,     )      model ...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...e=True,         decoder_start_token_id=2,         early_stopping=True,     )      model = Speech2TextForConditiona...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `embed_positions`

Occurrences: 6

Context: ...eight",         "_float_tensor",         "encoder.embed_positions._float_tensor",         "decoder.embed_positions....

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...state_dict)      vocab_size = state_dict["decoder.embed_tokens.weight"].shape[0]      tie_embeds = args.share_de...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...      decoder_layers=args.decoder_layers,         encoder_attention_heads=args.encoder_attention_heads,         decoder_att...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...=args.decoder_ffn_embed_dim,         d_model=args.encoder_embed_dim,         dropout=args.dropout,         attention_...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=args.decoder_attention_heads,         encoder_ffn_dim=args.encoder_ffn_embed_dim,         decoder_ffn_d...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...der_attention_heads,         encoder_ffn_dim=args.encoder_ffn_embed_dim,         decoder_ffn_dim=args.decoder_ffn_embed_d...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...rget_positions=args.max_target_positions,         encoder_layers=args.encoder_layers,         decoder_layers=args....

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `fairseq_path`

Occurrences: 2

Context: ... # Required parameters     parser.add_argument("--fairseq_path", type=str, help="Path to the fairseq model (.pt)...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...ration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version",         "decoder.v...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `input_channels`

Occurrences: 2

Context: ..._per_channel=args.input_feat_per_channel,         input_channels=args.input_channels,         tie_word_embeddings=...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `input_feat_per_channel`

Occurrences: 2

Context: ...     conv_kernel_sizes=conv_kernel_sizes,         input_feat_per_channel=args.input_feat_per_channel,         input_channe...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...ing}"         )      if tie_embeds:         model.lm_head = make_linear_from_emb(model.model.decoder.embed_...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `lm_head_weights`

Occurrences: 2

Context: ...100["args"]     state_dict = m2m_100["model"]     lm_head_weights = state_dict["decoder.output_projection.weight"] ...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ion(config)     missing, unexpected = model.model.load_state_dict(state_dict, strict=False)     if len(missing) > 0...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ...ace("subsample", "conv")] = s_dict.pop(key)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `map_location`

Occurrences: 1

Context: ..._path):     m2m_100 = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     args = m2m_100["arg...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...beddings=tie_embeds,         num_beams=5,         max_length=200,         use_cache=True,         decoder_star...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `max_source_positions`

Occurrences: 2

Context: ...extConfig(         vocab_size=vocab_size,         max_source_positions=args.max_source_positions,         max_target_pos...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `max_target_positions`

Occurrences: 2

Context: ...urce_positions=args.max_source_positions,         max_target_positions=args.max_target_positions,         encoder_layers...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...,         tie_word_embeddings=tie_embeds,         num_beams=5,         max_length=200,         use_cache=True...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `num_conv_layers`

Occurrences: 1

Context: ...pout,         activation_function="relu",         num_conv_layers=len(conv_kernel_sizes),         conv_channels=arg...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `output_projection`

Occurrences: 2

Context: ...        "model.decoder.version",         "decoder.output_projection.weight",         "_float_tensor",         "encode...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()     convert_fairseq_s2t_checkpoint_to_tfms(args...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...t_fairseq_s2t_checkpoint_to_tfms(checkpoint_path, pytorch_dump_folder_path):     m2m_100 = torch.load(checkpoint_path, map_l...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...Config, Speech2TextForConditionalGeneration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_keys(s_dict):     keys = list(s_dict.keys())     for k...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `s_dict`

Occurrences: 6

Context: ...        state_dict.pop(k, None)   def rename_keys(s_dict):     keys = list(s_dict.keys())     for key in k...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ....lm_head.weight.data = lm_head_weights      model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `share_decoder_input_output_embed`

Occurrences: 1

Context: ...d_tokens.weight"].shape[0]      tie_embeds = args.share_decoder_input_output_embed      conv_kernel_sizes = [int(i) for i in args.co...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...orConditionalGeneration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version", ...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `tie_embeds`

Occurrences: 3

Context: ...dict["decoder.embed_tokens.weight"].shape[0]      tie_embeds = args.share_decoder_input_output_embed      conv...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...      input_channels=args.input_channels,         tie_word_embeddings=tie_embeds,         num_beams=5,         max_leng...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `torch`

Occurrences: 3

Context: ...tions under the License.  import argparse  import torch from torch import nn  from transformers import Sp...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ...t(s_dict.keys())     for key in keys:         if "transformer_layers" in key:             s_dict[key.replace("transfor...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...argparse  import torch from torch import nn  from transformers import Speech2TextConfig, Speech2TextForCondition...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...     num_beams=5,         max_length=200,         use_cache=True,         decoder_start_token_id=2,         e...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...ict.pop(key)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     args = m2m_100["args"]     state_dict =...

[View in documentation](convert_s2t_fairseq_to_tfms.py_docs.md)

