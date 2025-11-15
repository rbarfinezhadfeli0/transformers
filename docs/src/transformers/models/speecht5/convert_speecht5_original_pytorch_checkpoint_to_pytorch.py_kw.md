# Keywords: convert_speecht5_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/speecht5/convert_speecht5_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 105

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...ng, ) from transformers.tokenization_utils import AddedToken   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--task",     ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...ocab_path", default=None, type=str, help="Path to SentencePiece model")     parser.add_argument("--config_path", ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--task",         default="s2t",        ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...kenizer.mask_token = mask_token         tokenizer.add_special_tokens({"mask_token": mask_token})         tokenizer.add...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...ens({"mask_token": mask_token})         tokenizer.add_tokens(["<ctc_blank>"])      feature_extractor = SpeechT...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert SpeechT5 checkpoint."""  import argparse  import torch  from transformers import (     Spe...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 5

Context: ...et.postnet.0.1": "speech_decoder_postnet.layers.0.batch_norm",     "speech_decoder_postnet.postnet.postnet.1.0...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...() def convert_speecht5_checkpoint(     task,     checkpoint_path,     pytorch_dump_folder_path,     config_path=No...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     config_path=None,     vocab_path=None,     repo_id=None, ):  ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 14

Context: ...    continue          is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_speecht5_checkpoint`

Occurrences: 2

Context: ..._weights.append(full_name)   @torch.no_grad() def convert_speecht5_checkpoint(     task,     checkpoint_path,     pytorch_dump_...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ctc_blank`

Occurrences: 1

Context: ...en": mask_token})         tokenizer.add_tokens(["<ctc_blank>"])      feature_extractor = SpeechT5FeatureExtra...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_prenet`

Occurrences: 4

Context: ...ECH_DECODER_PRENET = {     "speech_decoder_prenet.decoder_prenet.0.0.prenet.0.0": "speecht5.decoder.prenet.layers....

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 3

Context: ....pos_emb.pe_k": "speecht5.encoder.wrapped_encoder.embed_positions.pe_k", } MAPPING_DECODER = {     "decoder.layers....

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...renet.encoder_prenet.0": "speecht5.encoder.prenet.embed_tokens",     "text_encoder_prenet.encoder_prenet.1.alpha...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encode_positions`

Occurrences: 2

Context: ...encoder_prenet.1.alpha": "speecht5.encoder.prenet.encode_positions.alpha", } MAPPING_SPEECH_DECODER_PRENET = {     "...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...rs.*.self_attn_layer_norm",     "decoder.layers.*.encoder_attn.k_proj": "speecht5.decoder.wrapped_decoder.layers...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...s.*.encoder_attn.out_proj",     "decoder.layers.*.encoder_attn_layer_norm": "speecht5.decoder.wrapped_decoder.layers.*.enco...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_prenet`

Occurrences: 2

Context: ..._TEXT_ENCODER_PRENET = {     "text_encoder_prenet.encoder_prenet.0": "speecht5.encoder.prenet.embed_tokens",     "...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_checkpoint`

Occurrences: 2

Context: ...or.save_pretrained(pytorch_dump_folder_path)      fairseq_checkpoint = torch.load(checkpoint_path, weights_only=True) ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...e     return False   def recursively_load_weights(fairseq_dict, hf_model, task):     unused_weights = []      if...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_out`

Occurrences: 2

Context: ...H_DECODER_POSTNET = {     "speech_decoder_postnet.feat_out": "speech_decoder_postnet.feat_out",     "speech_...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_encoder`

Occurrences: 6

Context: ...nused_weights = []      if task == "s2t":         feature_encoder = hf_model.speecht5.encoder.prenet.feature_encode...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 16

Context: ...eights}")   def load_conv_layer(full_name, value, feature_extractor, unused_weights, use_group_norm):     name = full...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...oder_prenet.layer_norm": "speecht5.encoder.prenet.feature_projection.layer_norm",     "speech_encoder_prenet.post_extr...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ....fc1": "speecht5.encoder.wrapped_encoder.layers.*.feed_forward.intermediate_dense",     "encoder.layers.*.fc2": ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer`

Occurrences: 1

Context: ...net.decoder_prenet.0.1": "speecht5.decoder.prenet.final_layer",     "speech_decoder_prenet.decoder_prenet.1.alp...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...feed_forward.output_dense",     "encoder.layers.*.final_layer_norm": "speecht5.encoder.wrapped_encoder.layers.*.fina...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...path is not None:         config = SpeechT5Config.from_pretrained(config_path)     else:         config = SpeechT5C...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.speecht5")  MAPPING_SPEECH_E...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 5

Context: ...alse   def recursively_load_weights(fairseq_dict, hf_model, task):     unused_weights = []      if task == "...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 13

Context: ..."text_decoder_postnet.*", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...zed from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:         if key.ends...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ...ht5.encoder.wrapped_encoder.layers.*.feed_forward.intermediate_dense",     "encoder.layers.*.fc2": "speecht5.encoder.w...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ...name} was ignored")             continue          is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...PPING_ENCODER = {     "encoder.layers.*.self_attn.k_proj": "speecht5.encoder.wrapped_encoder.layers.*.atte...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...ECH_ENCODER_PRENET = {     "speech_encoder_prenet.layer_norm": "speecht5.encoder.prenet.feature_projection.lay...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...postnet.output_projection": "text_decoder_postnet.lm_head", } MAPPING_ENCODER = {     "encoder.layers.*.sel...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 9

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 # mapped_key ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ....pos_conv_embed.conv",     "speech_encoder_prenet.mask_emb": "speecht5.encoder.prenet.masked_spec_embed", } ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...al word, i.e. include the space before it         mask_token = AddedToken("<mask>", lstrip=True, rstrip=False)...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...ncoder_prenet.mask_emb": "speecht5.encoder.prenet.masked_spec_embed", } MAPPING_TEXT_ENCODER_PRENET = {     "text_enc...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...hT5Config()      if task == "s2t":         config.max_length = config.max_text_positions         model = Speec...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_speech_positions`

Occurrences: 4

Context: ...xt(config)     elif task == "t2s":         config.max_speech_positions = 1876         config.max_text_positions = 600   ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_text_positions`

Occurrences: 3

Context: ...task == "s2t":         config.max_length = config.max_text_positions         model = SpeechT5ForSpeechToText(config)  ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...        tokenizer = SpeechT5Tokenizer(vocab_path, model_max_length=config.max_text_positions)          # Mask token ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        unused_weights.append(full_name)   @torch.no_grad() def convert_speecht5_checkpoint(     task,     ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_k`

Occurrences: 4

Context: ... = [     "encoder.version",     "encoder.layers.*.norm_k.weight",     "encoder.layers.*.norm_k.bias",     ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_batches_tracked`

Occurrences: 4

Context: ...running_var.data = value     elif weight_type == "num_batches_tracked":         hf_pointer.num_batches_tracked.data = v...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...ttention.q_proj",     "encoder.layers.*.self_attn.out_proj": "speecht5.encoder.wrapped_encoder.layers.*.atte...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...ht5.encoder.wrapped_encoder.layers.*.feed_forward.output_dense",     "encoder.layers.*.final_layer_norm": "speec...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...EXT_DECODER_POSTNET = {     "text_decoder_postnet.output_projection": "text_decoder_postnet.lm_head", } MAPPING_ENCOD...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_speecht5_checkpoint(         args.t...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pe_k`

Occurrences: 3

Context: ...wrapped_encoder.layer_norm",     "encoder.pos_emb.pe_k": "speecht5.encoder.wrapped_encoder.embed_positio...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...rojection.projection",     "speech_encoder_prenet.pos_conv.0": "speecht5.encoder.prenet.pos_conv_embed.conv"...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...oder_prenet.pos_conv.0": "speecht5.encoder.prenet.pos_conv_embed.conv",     "speech_encoder_prenet.mask_emb": "spe...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_emb`

Occurrences: 2

Context: ...encoder.wrapped_encoder.layer_norm",     "encoder.pos_emb.pe_k": "speecht5.encoder.wrapped_encoder.embed_po...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ...rojection.layer_norm",     "speech_encoder_prenet.post_extract_proj": "speecht5.encoder.prenet.feature_projection.pro...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prob_out`

Occurrences: 2

Context: ...er_postnet.feat_out",     "speech_decoder_postnet.prob_out": "speech_decoder_postnet.prob_out",     "speech_...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ... print("Pushing to the hub...")         processor.push_to_hub(repo_id)         model.push_to_hub(repo_id)   if ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...t5_checkpoint(     task,     checkpoint_path,     pytorch_dump_folder_path,     config_path=None,     vocab_path=None,     r...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...ttention.v_proj",     "encoder.layers.*.self_attn.q_proj": "speecht5.encoder.wrapped_encoder.layers.*.atte...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...e:             return True     return False   def recursively_load_weights(fairseq_dict, hf_model, task):     unused_weights...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...h,     config_path=None,     vocab_path=None,     repo_id=None, ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 4

Context: ...ointer.bias.data = value     elif weight_type == "running_mean":         hf_pointer.running_mean.data = value   ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 4

Context: ...unning_mean.data = value     elif weight_type == "running_var":         hf_pointer.running_var.data = value    ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...eature_extractor=feature_extractor)     processor.save_pretrained(pytorch_dump_folder_path)      fairseq_checkpoint...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...ead", } MAPPING_ENCODER = {     "encoder.layers.*.self_attn.k_proj": "speecht5.encoder.wrapped_encoder.layers...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 3

Context: ...yers.*.attention.out_proj",     "encoder.layers.*.self_attn_layer_norm": "speecht5.encoder.wrapped_encoder.layers.*.laye...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ..._prenet.*",     "text_decoder_postnet.*", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rs.tokenization_utils import AddedToken   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `should_ignore`

Occurrences: 2

Context: ...se '')} was initialized from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:  ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speaker_embeds_layer`

Occurrences: 1

Context: ...prenet.spkembs_layer.0": "speecht5.decoder.prenet.speaker_embeds_layer", } MAPPING_SPEECH_DECODER_POSTNET = {     "speec...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_decoder_postnet`

Occurrences: 25

Context: ...layer", } MAPPING_SPEECH_DECODER_POSTNET = {     "speech_decoder_postnet.feat_out": "speech_decoder_postnet.feat_out",    ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_decoder_prenet`

Occurrences: 6

Context: ....alpha", } MAPPING_SPEECH_DECODER_PRENET = {     "speech_decoder_prenet.decoder_prenet.0.0.prenet.0.0": "speecht5.decoder...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speech_encoder_prenet`

Occurrences: 6

Context: ...peecht5")  MAPPING_SPEECH_ENCODER_PRENET = {     "speech_encoder_prenet.layer_norm": "speecht5.encoder.prenet.feature_pro...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `spkembs_layer`

Occurrences: 1

Context: ...code_positions.alpha",     "speech_decoder_prenet.spkembs_layer.0": "speecht5.decoder.prenet.speaker_embeds_layer...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `text_decoder_postnet`

Occurrences: 4

Context: ..._tokens", } MAPPING_TEXT_DECODER_POSTNET = {     "text_decoder_postnet.output_projection": "text_decoder_postnet.lm_head...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `text_decoder_prenet`

Occurrences: 4

Context: ...tch_norm", } MAPPING_TEXT_DECODER_PRENET = {     "text_decoder_prenet.embed_tokens": "speecht5.decoder.prenet.embed_tok...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `text_encoder_prenet`

Occurrences: 4

Context: ...ec_embed", } MAPPING_TEXT_ENCODER_PRENET = {     "text_encoder_prenet.encoder_prenet.0": "speecht5.encoder.prenet.embed...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...eechT5Tokenizer,     logging, ) from transformers.tokenization_utils import AddedToken   logging.set_verbosity_info() ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ... SpeechT5 checkpoint."""  import argparse  import torch  from transformers import (     SpeechT5Config,  ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...eckpoint."""  import argparse  import torch  from transformers import (     SpeechT5Config,     SpeechT5FeatureE...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...essor,     SpeechT5Tokenizer,     logging, ) from transformers.tokenization_utils import AddedToken   logging.set_verbosity_info() ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...y_load_weights(fairseq_dict, hf_model, task):     unused_weights = []      if task == "s2t":         feature_encod...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...ttention.k_proj",     "encoder.layers.*.self_attn.v_proj": "speecht5.encoder.wrapped_encoder.layers.*.atte...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_path`

Occurrences: 5

Context: ...torch_dump_folder_path,     config_path=None,     vocab_path=None,     repo_id=None, ):     """     Copy/paste...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 23

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... fairseq_checkpoint = torch.load(checkpoint_path, weights_only=True)     recursively_load_weights(fairseq_checkp...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `wrapped_decoder`

Occurrences: 13

Context: ...der.layers.*.self_attn.k_proj": "speecht5.decoder.wrapped_decoder.layers.*.self_attn.k_proj",     "decoder.layers.*...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `wrapped_encoder`

Occurrences: 10

Context: ...der.layers.*.self_attn.k_proj": "speecht5.encoder.wrapped_encoder.layers.*.attention.k_proj",     "encoder.layers.*...

[View in documentation](convert_speecht5_original_pytorch_checkpoint_to_pytorch.py_docs.md)

