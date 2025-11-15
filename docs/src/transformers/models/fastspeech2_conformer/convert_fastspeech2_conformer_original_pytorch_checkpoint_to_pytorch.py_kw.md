# Keywords: convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/fastspeech2_conformer/convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 131

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 6

Context: ...rgparse import json import re from pathlib import Path from tempfile import TemporaryDirectory  import t...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ... re from pathlib import Path from tempfile import TemporaryDirectory  import torch import yaml  from transformers impo...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...nvert FastSpeech2Conformer checkpoint."""  import argparse import json import re from pathlib import Path fr...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 5

Context: ...         new_key = new_key.replace(".1.weight", ".batch_norm.weight")                 new_key = new_key.replac...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...convert_FastSpeech2ConformerModel_checkpoint(     checkpoint_path,     yaml_config_path,     pytorch_dump_folder_pa...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conformer_dec_kernel_size`

Occurrences: 1

Context: ..._size",     "aheads": "num_attention_heads",     "conformer_dec_kernel_size": "decoder_kernel_size",     "conformer_enc_kerne...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conformer_enc_kernel_size`

Occurrences: 1

Context: ...mer_dec_kernel_size": "decoder_kernel_size",     "conformer_enc_kernel_size": "encoder_kernel_size",     "decoder_normalize_b...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conformer_layers`

Occurrences: 1

Context: ...           new_key = new_key.replace("encoders", "conformer_layers")                 new_key = new_key.replace("norm...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layer_norm`

Occurrences: 1

Context: ...          new_key = new_key.replace("norm_conv", "conv_layer_norm")             if "lid_emb" in key:               ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 1

Context: ...             new_key = new_key.replace(".conv", ".conv_layers")                 pattern = r"(\d)\.(\d)"        ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_FastSpeech2ConformerModel_checkpoint`

Occurrences: 2

Context: ...     return new_state_dict   @torch.no_grad() def convert_FastSpeech2ConformerModel_checkpoint(     checkpoint_path,     yaml_config_path,     p...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_espnet_state_dict_to_hf`

Occurrences: 2

Context: ... remapped_config, args.g2p, args.token_list   def convert_espnet_state_dict_to_hf(state_dict):     new_state_dict = {}     for key ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_attention_dropout_rate`

Occurrences: 1

Context: ...ictor",     "transformer_dec_attn_dropout_rate": "decoder_attention_dropout_rate",     "transformer_dec_dropout_rate": "decoder_dr...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_dropout_rate`

Occurrences: 1

Context: ...opout_rate",     "transformer_dec_dropout_rate": "decoder_dropout_rate",     "transformer_dec_positional_dropout_rate": ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_kernel_size`

Occurrences: 1

Context: ...tention_heads",     "conformer_dec_kernel_size": "decoder_kernel_size",     "conformer_enc_kernel_size": "encoder_kerne...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ore": "decoder_normalize_before",     "dlayers": "decoder_layers",     "dunits": "decoder_linear_units",     "dura...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_linear_units`

Occurrences: 1

Context: ...,     "dlayers": "decoder_layers",     "dunits": "decoder_linear_units",     "duration_predictor_chans": "duration_predi...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_normalize_before`

Occurrences: 2

Context: ...mer_enc_kernel_size": "encoder_kernel_size",     "decoder_normalize_before": "decoder_normalize_before",     "dlayers": "dec...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_positional_dropout_rate`

Occurrences: 1

Context: ...,     "transformer_dec_positional_dropout_rate": "decoder_positional_dropout_rate",     "transformer_enc_attn_dropout_rate": "encod...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `duration_predictor_channels`

Occurrences: 1

Context: ...r_linear_units",     "duration_predictor_chans": "duration_predictor_channels",     "duration_predictor_kernel_size": "duration...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `duration_predictor_chans`

Occurrences: 1

Context: ...yers",     "dunits": "decoder_linear_units",     "duration_predictor_chans": "duration_predictor_channels",     "duration_pr...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `duration_predictor_kernel_size`

Occurrences: 2

Context: ...ictor_chans": "duration_predictor_channels",     "duration_predictor_kernel_size": "duration_predictor_kernel_size",     "duration...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `duration_predictor_layers`

Occurrences: 2

Context: ...nel_size": "duration_predictor_kernel_size",     "duration_predictor_layers": "duration_predictor_layers",     "elayers": "en...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_dropout_rate`

Occurrences: 1

Context: ..._rate",     "transformer_enc_attn_dropout_rate": "encoder_attention_dropout_rate",     "transformer_enc_dropout_rate": "encoder_dr...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_dropout_rate`

Occurrences: 1

Context: ...opout_rate",     "transformer_enc_dropout_rate": "encoder_dropout_rate",     "transformer_enc_positional_dropout_rate": ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_kernel_size`

Occurrences: 1

Context: ...r_kernel_size",     "conformer_enc_kernel_size": "encoder_kernel_size",     "decoder_normalize_before": "decoder_normal...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...rs": "duration_predictor_layers",     "elayers": "encoder_layers",     "encoder_normalize_before": "encoder_normal...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_linear_units`

Occurrences: 1

Context: ...ayers": "energy_predictor_layers",     "eunits": "encoder_linear_units",     "pitch_embed_dropout": "pitch_embed_dropout...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_normalize_before`

Occurrences: 2

Context: ...or_layers",     "elayers": "encoder_layers",     "encoder_normalize_before": "encoder_normalize_before",     "energy_embed_d...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_positional_dropout_rate`

Occurrences: 1

Context: ...,     "transformer_enc_positional_dropout_rate": "encoder_positional_dropout_rate",     "use_cnn_in_conformer": "use_cnn_in_conform...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_embed`

Occurrences: 1

Context: ... new_key)             if "pitch_embed" in key or "energy_embed" in key:                 new_key = new_key.replac...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_embed_dropout`

Occurrences: 2

Context: ...rmalize_before": "encoder_normalize_before",     "energy_embed_dropout": "energy_embed_dropout",     "energy_embed_kerne...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_embed_kernel_size`

Occurrences: 2

Context: ...ergy_embed_dropout": "energy_embed_dropout",     "energy_embed_kernel_size": "energy_embed_kernel_size",     "energy_predict...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_predictor_channels`

Occurrences: 1

Context: ...mbed_kernel_size",     "energy_predictor_chans": "energy_predictor_channels",     "energy_predictor_dropout": "energy_predict...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_predictor_chans`

Occurrences: 1

Context: ...ed_kernel_size": "energy_embed_kernel_size",     "energy_predictor_chans": "energy_predictor_channels",     "energy_predic...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_predictor_dropout`

Occurrences: 2

Context: ...edictor_chans": "energy_predictor_channels",     "energy_predictor_dropout": "energy_predictor_dropout",     "energy_predict...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_predictor_kernel_size`

Occurrences: 2

Context: ...dictor_dropout": "energy_predictor_dropout",     "energy_predictor_kernel_size": "energy_predictor_kernel_size",     "energy_pre...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `energy_predictor_layers`

Occurrences: 2

Context: ...ernel_size": "energy_predictor_kernel_size",     "energy_predictor_layers": "energy_predictor_layers",     "eunits": "encod...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `espnet_checkpoint`

Occurrences: 2

Context: ...   model = FastSpeech2ConformerModel(config)      espnet_checkpoint = torch.load(checkpoint_path, weights_only=True) ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `espnet_config_key`

Occurrences: 4

Context: ...l_params = args.tts_conf["text2mel_params"]     # espnet_config_key -> hf_config_key, any keys not included are ignor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_out`

Occurrences: 3

Context: ....batch_norm.num_batches_tracked")             if "feat_out" in key:                 if "weight" in key:     ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ff_layer_norm`

Occurrences: 1

Context: ...            new_key = new_key.replace("norm_ff", "ff_layer_norm")                 new_key = new_key.replace("norm...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ff_macaron_layer_norm`

Occurrences: 1

Context: ...    new_key = new_key.replace("norm_ff_macaron", "ff_macaron_layer_norm")                 new_key = new_key.replace("norm...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...         new_key = new_key.replace("norm_final", "final_layer_norm")                 new_key = new_key.replace("norm...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.FastSpeech2Conformer")  CONF...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_compatible_state_dict`

Occurrences: 2

Context: ...orch.load(checkpoint_path, weights_only=True)     hf_compatible_state_dict = convert_espnet_state_dict_to_hf(espnet_checkpoi...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_config_key`

Occurrences: 3

Context: ...onf["text2mel_params"]     # espnet_config_key -> hf_config_key, any keys not included are ignored     for espnet...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...eech2Conformer")  CONFIG_MAPPING = {     "adim": "hidden_size",     "aheads": "num_attention_heads",     "confo...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_dim`

Occurrences: 1

Context: ...ed_masking": "use_weighted_masking",     "idim": "input_dim",     "odim": "num_mel_bins",     "spk_embed_dim"...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...2Conformer checkpoint."""  import argparse import json import re from pathlib import Path from tempfile ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `language_id_embedding`

Occurrences: 1

Context: ...            new_key = new_key.replace("lid_emb", "language_id_embedding")             if "sid_emb" in key:               ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ... new_key) and ("2.bias" not in new_key) else r"\1.layer_norm"                 )                 new_key = re.s...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lid_emb`

Occurrences: 2

Context: ...e("norm_conv", "conv_layer_norm")             if "lid_emb" in key:                 new_key = new_key.replac...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...et_state_dict_to_hf(espnet_checkpoint)      model.load_state_dict(hf_compatible_state_dict)      model.save_pretrai...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_params`

Occurrences: 5

Context: ....Namespace(**args)      remapped_config = {}      model_params = args.tts_conf["text2mel_params"]     # espnet_c...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 48

Context: ... if "tts.generator.text2mel." in key:             new_key = key.replace("tts.generator.text2mel.", "")     ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ... convert_espnet_state_dict_to_hf(state_dict):     new_state_dict = {}     for key in state_dict:         if "tts.g...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ate_dict[key]      return new_state_dict   @torch.no_grad() def convert_FastSpeech2ConformerModel_checkpoin...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_space`

Occurrences: 1

Context: ...son.dump(vocab, f)         should_strip_spaces = "no_space" in tokenizer_name         tokenizer = FastSpeech...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_conv`

Occurrences: 1

Context: ...norm")                 new_key = new_key.replace("norm_conv", "conv_layer_norm")             if "lid_emb" in ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_ff`

Occurrences: 1

Context: ...norm")                 new_key = new_key.replace("norm_ff", "ff_layer_norm")                 new_key = new_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_ff_macaron`

Occurrences: 1

Context: ...norm")                 new_key = new_key.replace("norm_ff_macaron", "ff_macaron_layer_norm")                 new_ke...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_final`

Occurrences: 1

Context: ...yers")                 new_key = new_key.replace("norm_final", "final_layer_norm")                 new_key = n...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_mha`

Occurrences: 1

Context: ...norm")                 new_key = new_key.replace("norm_mha", "self_attn_layer_norm")                 new_key...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ING = {     "adim": "hidden_size",     "aheads": "num_attention_heads",     "conformer_dec_kernel_size": "decoder_kerne...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_batches_tracked`

Occurrences: 2

Context: ...r")                 new_key = new_key.replace(".1.num_batches_tracked", ".batch_norm.num_batches_tracked")             ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_languages`

Occurrences: 1

Context: ...pk_embed_dim": "speaker_embed_dim",     "langs": "num_languages",     "spks": "num_speakers", }   def remap_model...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...d_masking",     "idim": "input_dim",     "odim": "num_mel_bins",     "spk_embed_dim": "speaker_embed_dim",     "...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_speakers`

Occurrences: 1

Context: ..._dim",     "langs": "num_languages",     "spks": "num_speakers", }   def remap_model_yaml_config(yaml_config_pat...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_FastSpeech2ConformerModel_checkpoin...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t."""  import argparse import json import re from pathlib import Path from tempfile import TemporaryDirecto...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_embed`

Occurrences: 1

Context: ...ub(pattern, replacement, new_key)             if "pitch_embed" in key or "energy_embed" in key:                ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_embed_dropout`

Occurrences: 2

Context: ...yers",     "eunits": "encoder_linear_units",     "pitch_embed_dropout": "pitch_embed_dropout",     "pitch_embed_kernel_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_embed_kernel_size`

Occurrences: 2

Context: ...pitch_embed_dropout": "pitch_embed_dropout",     "pitch_embed_kernel_size": "pitch_embed_kernel_size",     "pitch_predictor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_predictor_channels`

Occurrences: 1

Context: ...embed_kernel_size",     "pitch_predictor_chans": "pitch_predictor_channels",     "pitch_predictor_dropout": "pitch_predictor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_predictor_chans`

Occurrences: 1

Context: ...bed_kernel_size": "pitch_embed_kernel_size",     "pitch_predictor_chans": "pitch_predictor_channels",     "pitch_predicto...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_predictor_dropout`

Occurrences: 2

Context: ...redictor_chans": "pitch_predictor_channels",     "pitch_predictor_dropout": "pitch_predictor_dropout",     "pitch_predictor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_predictor_kernel_size`

Occurrences: 2

Context: ...edictor_dropout": "pitch_predictor_dropout",     "pitch_predictor_kernel_size": "pitch_predictor_kernel_size",     "pitch_predi...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pitch_predictor_layers`

Occurrences: 2

Context: ...kernel_size": "pitch_predictor_kernel_size",     "pitch_predictor_layers": "pitch_predictor_layers",     "positionwise_con...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `positionwise_conv_kernel_size`

Occurrences: 2

Context: ...predictor_layers": "pitch_predictor_layers",     "positionwise_conv_kernel_size": "positionwise_conv_kernel_size",     "postnet_c...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `postnet_chans`

Occurrences: 1

Context: ...rnel_size": "positionwise_conv_kernel_size",     "postnet_chans": "speech_decoder_postnet_units",     "postnet_fi...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `postnet_filts`

Occurrences: 1

Context: ...tnet_chans": "speech_decoder_postnet_units",     "postnet_filts": "speech_decoder_postnet_kernel",     "postnet_l...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `postnet_layers`

Occurrences: 1

Context: ...net_filts": "speech_decoder_postnet_kernel",     "postnet_layers": "speech_decoder_postnet_layers",     "reduction...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...     print("Pushing to the hub...")         model.push_to_hub(repo_id)         tokenizer.push_to_hub(repo_id)  ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...t(     checkpoint_path,     yaml_config_path,     pytorch_dump_folder_path,     repo_id=None, ):     model_params, tokenizer...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `reduction_factor`

Occurrences: 2

Context: ...et_layers": "speech_decoder_postnet_layers",     "reduction_factor": "reduction_factor",     "stop_gradient_from_ene...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `remap_model_yaml_config`

Occurrences: 2

Context: ...m_languages",     "spks": "num_speakers", }   def remap_model_yaml_config(yaml_config_path):     with Path(yaml_config_path...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `remapped_config`

Occurrences: 3

Context: ...f)         args = argparse.Namespace(**args)      remapped_config = {}      model_params = args.tts_conf["text2mel_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...ml_config_path,     pytorch_dump_folder_path,     repo_id=None, ):     model_params, tokenizer_name, vocab ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 2

Context: ...s")                 new_key = new_key.replace(".1.running_mean", ".batch_norm.running_mean")                 new...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 2

Context: ...n")                 new_key = new_key.replace(".1.running_var", ".batch_norm.running_var")                 new_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ...("r", encoding="utf-8") as f:         args = yaml.safe_load(f)         args = argparse.Namespace(**args)     ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...d_state_dict(hf_compatible_state_dict)      model.save_pretrained(pytorch_dump_folder_path)      # Prepare the toke...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...           new_key = new_key.replace("norm_mha", "self_attn_layer_norm")                 new_key = new_key.replace("norm...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...eech2ConformerTokenizer,     logging, )   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `should_strip_spaces`

Occurrences: 3

Context: ...w") as f:             json.dump(vocab, f)         should_strip_spaces = "no_space" in tokenizer_name         tokenizer ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sid_emb`

Occurrences: 2

Context: ...id_emb", "language_id_embedding")             if "sid_emb" in key:                 new_key = new_key.replac...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speaker_embed_dim`

Occurrences: 1

Context: ...    "odim": "num_mel_bins",     "spk_embed_dim": "speaker_embed_dim",     "langs": "num_languages",     "spks": "num_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speaker_id_embedding`

Occurrences: 1

Context: ...            new_key = new_key.replace("sid_emb", "speaker_id_embedding")              new_state_dict[new_key] = state_di...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_decoder_postnet`

Occurrences: 3

Context: ...    new_key = new_key.replace("postnet.postnet", "speech_decoder_postnet.layers")                 new_key = new_key.replac...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_decoder_postnet_kernel`

Occurrences: 1

Context: ...ech_decoder_postnet_units",     "postnet_filts": "speech_decoder_postnet_kernel",     "postnet_layers": "speech_decoder_postnet_l...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 1

Context: ...h_decoder_postnet_kernel",     "postnet_layers": "speech_decoder_postnet_layers",     "reduction_factor": "reduction_factor",    ...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 1

Context: ...tionwise_conv_kernel_size",     "postnet_chans": "speech_decoder_postnet_units",     "postnet_filts": "speech_decoder_postnet_ke...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `spk_embed_dim`

Occurrences: 1

Context: ...m": "input_dim",     "odim": "num_mel_bins",     "spk_embed_dim": "speaker_embed_dim",     "langs": "num_language...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ....token_list   def convert_espnet_state_dict_to_hf(state_dict):     new_state_dict = {}     for key in state_di...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `stop_gradient_from_energy_predictor`

Occurrences: 2

Context: ...     "reduction_factor": "reduction_factor",     "stop_gradient_from_energy_predictor": "stop_gradient_from_energy_predictor",     "sto...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `stop_gradient_from_pitch_predictor`

Occurrences: 2

Context: ...tor": "stop_gradient_from_energy_predictor",     "stop_gradient_from_pitch_predictor": "stop_gradient_from_pitch_predictor",     "tran...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tempfile`

Occurrences: 1

Context: ...port json import re from pathlib import Path from tempfile import TemporaryDirectory  import torch import ya...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `token_list`

Occurrences: 1

Context: ..._key]      return remapped_config, args.g2p, args.token_list   def convert_espnet_state_dict_to_hf(state_dict)...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...lder_path,     repo_id=None, ):     model_params, tokenizer_name, vocab = remap_model_yaml_config(yaml_config_path...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...h from tempfile import TemporaryDirectory  import torch import yaml  from transformers import (     FastS...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_dec_attn_dropout_rate`

Occurrences: 1

Context: ...ctor": "stop_gradient_from_pitch_predictor",     "transformer_dec_attn_dropout_rate": "decoder_attention_dropout_rate",     "transfor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_dec_dropout_rate`

Occurrences: 1

Context: ...out_rate": "decoder_attention_dropout_rate",     "transformer_dec_dropout_rate": "decoder_dropout_rate",     "transformer_dec_po...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_dec_positional_dropout_rate`

Occurrences: 1

Context: ...r_dec_dropout_rate": "decoder_dropout_rate",     "transformer_dec_positional_dropout_rate": "decoder_positional_dropout_rate",     "transfo...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_enc_attn_dropout_rate`

Occurrences: 1

Context: ...ut_rate": "decoder_positional_dropout_rate",     "transformer_enc_attn_dropout_rate": "encoder_attention_dropout_rate",     "transfor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_enc_dropout_rate`

Occurrences: 1

Context: ...out_rate": "encoder_attention_dropout_rate",     "transformer_enc_dropout_rate": "encoder_dropout_rate",     "transformer_enc_po...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_enc_positional_dropout_rate`

Occurrences: 1

Context: ...r_enc_dropout_rate": "encoder_dropout_rate",     "transformer_enc_positional_dropout_rate": "encoder_positional_dropout_rate",     "use_cnn...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...emporaryDirectory  import torch import yaml  from transformers import (     FastSpeech2ConformerConfig,     Fast...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tts_conf`

Occurrences: 1

Context: ...    remapped_config = {}      model_params = args.tts_conf["text2mel_params"]     # espnet_config_key -> hf_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_cnn_in_conformer`

Occurrences: 2

Context: ...ut_rate": "encoder_positional_dropout_rate",     "use_cnn_in_conformer": "use_cnn_in_conformer",     "use_macaron_style_...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_macaron_style_in_conformer`

Occurrences: 2

Context: ...e_cnn_in_conformer": "use_cnn_in_conformer",     "use_macaron_style_in_conformer": "use_macaron_style_in_conformer",     "use_mask...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_masking`

Occurrences: 2

Context: ...onformer": "use_macaron_style_in_conformer",     "use_masking": "use_masking",     "use_weighted_masking": "use...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_weighted_masking`

Occurrences: 2

Context: ...onformer",     "use_masking": "use_masking",     "use_weighted_masking": "use_weighted_masking",     "idim": "input_dim"...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...en: id for id, token in enumerate(vocab)}         vocab_file = Path(tempdir) / "vocab.json"         with open(...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...  espnet_checkpoint = torch.load(checkpoint_path, weights_only=True)     hf_compatible_state_dict = convert_espn...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `yaml`

Occurrences: 3

Context: ...le import TemporaryDirectory  import torch import yaml  from transformers import (     FastSpeech2Confor...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `yaml_config_path`

Occurrences: 6

Context: ...: "num_speakers", }   def remap_model_yaml_config(yaml_config_path):     with Path(yaml_config_path).open("r", encod...

[View in documentation](convert_fastspeech2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

