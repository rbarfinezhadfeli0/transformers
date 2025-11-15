# Keywords: convert_musicgen_melody_transformers.py

**File**: `src/transformers/models/musicgen_melody/convert_musicgen_melody_transformers.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...s import MusicGen  from transformers import (     AutoTokenizer,     EncodecModel,     T5EncoderModel, ) from tra...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `EncodecModel`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     EncodecModel,     T5EncoderModel, ) from transformers.models.m...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `MusicGen`

Occurrences: 2

Context: ... Path  import torch from audiocraft.models import MusicGen  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `MusicgenMelody`

Occurrences: 1

Context: ...ct, dict]:     """Function that takes the fairseq MusicgenMelody state dict and renames it according to the HF    ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `MusicgenMelodyDecoderConfig`

Occurrences: 3

Context: ...icgen_melody.configuration_musicgen_melody import MusicgenMelodyDecoderConfig from transformers.models.musicgen_melody.feature_...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `MusicgenMelodyFeatureExtractor`

Occurrences: 2

Context: ..._melody.feature_extraction_musicgen_melody import MusicgenMelodyFeatureExtractor from transformers.models.musicgen_melody.modeling...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `MusicgenMelodyForConditionalGeneration`

Occurrences: 2

Context: ...elody import (     MusicgenMelodyForCausalLM,     MusicgenMelodyForConditionalGeneration, ) from transformers.models.musicgen_melody.proce...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `MusicgenMelodyProcessor`

Occurrences: 2

Context: ...musicgen_melody.processing_musicgen_melody import MusicgenMelodyProcessor from transformers.utils import logging   logging....

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...tory."""  import argparse from collections import OrderedDict from pathlib import Path  import torch from audio...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ollections import OrderedDict from pathlib import Path  import torch from audiocraft.models import Music...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... num_attention_heads = 32     else:         raise ValueError(             "Checkpoint should be one of `['face...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint",         default="faceboo...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ckpoints from the original repository."""  import argparse from collections import OrderedDict from pathlib ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...tributes             )              torch.testing.assert_close(                 original_logits.squeeze(2).resha...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `audio_channels`

Occurrences: 4

Context: ...        )      if "stereo" in checkpoint:         audio_channels = 2         num_codebooks = 8     else:         a...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `audio_enc_to_dec_proj`

Occurrences: 4

Context: ...ion_provider.conditioners.self_wav.output_proj", "audio_enc_to_dec_proj")     return name   def rename_state_dict(state_d...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `audio_enc_to_dec_proj_state_dict`

Occurrences: 5

Context: ...dict.keys())     enc_dec_proj_state_dict = {}     audio_enc_to_dec_proj_state_dict = {}     for key in keys:         val = state_dic...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `audio_encoder`

Occurrences: 5

Context: ...r = T5EncoderModel.from_pretrained("t5-base")     audio_encoder = EncodecModel.from_pretrained("facebook/encodec_...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `audiocraft.models`

Occurrences: 1

Context: ...dDict from pathlib import Path  import torch from audiocraft.models import MusicGen  from transformers import (     A...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `chroma_length`

Occurrences: 1

Context: ...ut_length = 1 + input_ids.shape[1] + model.config.chroma_length     if logits.shape != (2 * decoder_config.num_co...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `collections`

Occurrences: 1

Context: ...the original repository."""  import argparse from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `condition_provider`

Occurrences: 5

Context: ..._positions.weights"] EXPECTED_ADDITIONAL_KEYS = ["condition_provider.conditioners.self_wav.chroma.spec.window"]   def ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `configuration_musicgen_melody`

Occurrences: 1

Context: ...Model, ) from transformers.models.musicgen_melody.configuration_musicgen_melody import MusicgenMelodyDecoderConfig from transform...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `convert_musicgen_melody_checkpoint`

Occurrences: 2

Context: ...s,     )     return config   @torch.no_grad() def convert_musicgen_melody_checkpoint(     checkpoint, pytorch_dump_folder=None, repo_i...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `create_pr`

Occurrences: 2

Context: ...to {repo_id}")         model.push_to_hub(repo_id, create_pr=True)         processor.push_to_hub(repo_id, crea...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...e.replace("transformer", "model.decoder")     if "cross_attention" in name:         name = name.replace("cross_atte...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `decoder_config`

Occurrences: 9

Context: ...et_pretrained(checkpoint, device=args.device)     decoder_config = decoder_config_from_checkpoint(checkpoint)     ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `decoder_config_from_checkpoint`

Occurrences: 2

Context: ...tate_dict, audio_enc_to_dec_proj_state_dict   def decoder_config_from_checkpoint(checkpoint: str) -> MusicgenMelodyDecoderConfig: ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ..., dtype=torch.long).reshape(2, -1).to(device)     decoder_input_ids = input_ids.reshape(2 * decoder_config.num_codebo...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...ate bos/pad token ids     model.generation_config.decoder_start_token_id = 2048     model.generation_config.pad_token_id =...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `decoder_state_dict`

Occurrences: 4

Context: ...= decoder_config_from_checkpoint(checkpoint)      decoder_state_dict = fairseq_model.lm.state_dict()     decoder_state...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...er.config.frame_rate)     model.generation_config.do_sample = True     model.generation_config.guidance_scale...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...name__)   EXPECTED_MISSING_KEYS = ["model.decoder.embed_positions.weights"] EXPECTED_ADDITIONAL_KEYS = ["condition_...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...        name = name.replace("emb", "model.decoder.embed_tokens")     if "transformer" in name:         name = na...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `enc_dec_proj_state_dict`

Occurrences: 5

Context: ...ection."""     keys = list(state_dict.keys())     enc_dec_proj_state_dict = {}     audio_enc_to_dec_proj_state_dict = {}   ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `enc_to_dec_proj`

Occurrences: 4

Context: ..._provider.conditioners.description.output_proj", "enc_to_dec_proj")     if "condition_provider.conditioners.self_wa...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...:         name = name.replace("cross_attention", "encoder_attn")     if "linear1" in name:         name = name.r...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ... name:         name = name.replace("norm_cross", "encoder_attn_layer_norm")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...not None:         Path(pytorch_dump_folder).mkdir(exist_ok=True)         logger.info(f"Saving model {checkpo...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `fairseq_model`

Occurrences: 4

Context: ...None, device="cpu", test_same_output=False ):     fairseq_model = MusicGen.get_pretrained(checkpoint, device=args...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `feature_extraction_musicgen_melody`

Occurrences: 1

Context: ...erConfig from transformers.models.musicgen_melody.feature_extraction_musicgen_melody import MusicgenMelodyFeatureExtractor from transf...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...er = AutoTokenizer.from_pretrained("t5-base")     feature_extractor = MusicgenMelodyFeatureExtractor()      processor...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...rConfig(         hidden_size=hidden_size,         ffn_dim=hidden_size * 4,         num_hidden_layers=num_hi...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "final_layer_norm")     if "out_norm" in name:         name = name....

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `frame_rate`

Occurrences: 1

Context: ...config.max_length = int(30 * audio_encoder.config.frame_rate)     model.generation_config.do_sample = True    ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...den_size     )      text_encoder = T5EncoderModel.from_pretrained("t5-base")     audio_encoder = EncodecModel.from_...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `generation_config`

Occurrences: 6

Context: ...# set the appropriate bos/pad token ids     model.generation_config.decoder_start_token_id = 2048     model.generatio...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   EXPECTED_MISSING_KEYS = ["model.decod...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `get_pretrained`

Occurrences: 1

Context: ...same_output=False ):     fairseq_model = MusicGen.get_pretrained(checkpoint, device=args.device)     decoder_confi...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `guidance_scale`

Occurrences: 1

Context: ...nfig.do_sample = True     model.generation_config.guidance_scale = 3.0      if test_same_output:         # check s...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...   def rename_state_dict(state_dict: OrderedDict, hidden_size: int) -> tuple[dict, dict]:     """Function that ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...p(key)         key = rename_keys(key)         if "in_proj_weight" in key:             # split fused qkv proj      ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...e_dict)      # check we can do a forward pass     input_ids = torch.arange(0, 2 * decoder_config.num_codebook...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...        state_dict[key.replace("in_proj_weight", "k_proj.weight")] = val[hidden_size : 2 * hidden_size, :]...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...   name = name.replace("out_norm", "model.decoder.layer_norm")     if "linears" in name:         name = name.r...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `lm_heads`

Occurrences: 1

Context: ... in name:         name = name.replace("linears", "lm_heads")     if "condition_provider.conditioners.descrip...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...ction     missing_keys, unexpected_keys = decoder.load_state_dict(decoder_state_dict, strict=False)      for key in...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `logging`

Occurrences: 3

Context: ...genMelodyProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...eration config params     model.generation_config.max_length = int(30 * audio_encoder.config.frame_rate)     m...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `missing_keys`

Occurrences: 5

Context: ... be missing embeddings and enc-dec projection     missing_keys, unexpected_keys = decoder.load_state_dict(decode...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `modeling_musicgen_melody`

Occurrences: 1

Context: ...xtractor from transformers.models.musicgen_melody.modeling_musicgen_melody import (     MusicgenMelodyForCausalLM,     Music...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `musicgen_melody`

Occurrences: 4

Context: ...l,     T5EncoderModel, ) from transformers.models.musicgen_melody.configuration_musicgen_melody import MusicgenMelo...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...=audio_channels,     )     return config   @torch.no_grad() def convert_musicgen_melody_checkpoint(     che...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `norm_cross`

Occurrences: 2

Context: ....replace("norm1", "self_attn_layer_norm")     if "norm_cross" in name:         name = name.replace("norm_cross...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ize = 1536         num_hidden_layers = 48         num_attention_heads = 24     elif checkpoint == "facebook/musicgen-me...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `num_codebooks`

Occurrences: 10

Context: ...in checkpoint:         audio_channels = 2         num_codebooks = 8     else:         audio_channels = 1         ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...tereo-melody":         hidden_size = 1536         num_hidden_layers = 48         num_attention_heads = 24     elif ch...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... original model         decoder_input_ids = torch.ones_like(decoder_input_ids).to(device) * model.generation_...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `original_logits`

Occurrences: 2

Context: ..._tokens_and_attributes(["gen"], None)             original_logits = fairseq_model.lm.forward(                 decod...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `out_norm`

Occurrences: 2

Context: ...name.replace("norm2", "final_layer_norm")     if "out_norm" in name:         name = name.replace("out_norm",...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `output_length`

Occurrences: 2

Context: ... decoder_input_ids=decoder_input_ids).logits      output_length = 1 + input_ids.shape[1] + model.config.chroma_le...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...  if "condition_provider.conditioners.description.output_proj" in name:         name = name.replace("condition_...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...start_token_id = 2048     model.generation_config.pad_token_id = 2048      # set other default generation config...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... test if same output logits.")      args = parser.parse_args()     convert_musicgen_melody_checkpoint(        ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse from collections import OrderedDict from pathlib import Path  import torch from audiocraft.models ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `processing_musicgen_melody`

Occurrences: 1

Context: ...ation, ) from transformers.models.musicgen_melody.processing_musicgen_melody import MusicgenMelodyProcessor from transformers....

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `prompt_tokens`

Occurrences: 1

Context: ...ecoder_input_ids).logits              attributes, prompt_tokens = fairseq_model._prepare_tokens_and_attributes(["...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...g model {checkpoint} to {repo_id}")         model.push_to_hub(repo_id, create_pr=True)         processor.push_t...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 8

Context: ...nvert_musicgen_melody_checkpoint(     checkpoint, pytorch_dump_folder=None, repo_id=None, device="cpu", test_same_outpu...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...        state_dict[key.replace("in_proj_weight", "q_proj.weight")] = val[:hidden_size, :]             stat...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ....conditioners.self_wav.chroma.spec.window"]   def rename_keys(name):     if "emb" in name:         name = name....

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `rename_state_dict`

Occurrences: 2

Context: ...", "audio_enc_to_dec_proj")     return name   def rename_state_dict(state_dict: OrderedDict, hidden_size: int) -> tup...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...kpoint(     checkpoint, pytorch_dump_folder=None, repo_id=None, device="cpu", test_same_output=False ):    ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...oks]             inputs = processor(text=["gen"], return_tensors="pt", padding=True).to(device)             logits...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ckpoint} to {pytorch_dump_folder}")         model.save_pretrained(pytorch_dump_folder)         processor.save_pretr...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "self_attn_layer_norm")     if "norm_cross" in name:         name = nam...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `self_wav`

Occurrences: 3

Context: ...DITIONAL_KEYS = ["condition_provider.conditioners.self_wav.chroma.spec.window"]   def rename_keys(name):    ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   EXPECTE...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...ec_proj")     return name   def rename_state_dict(state_dict: OrderedDict, hidden_size: int) -> tuple[dict, di...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `test_same_output`

Occurrences: 4

Context: ...rch_dump_folder=None, repo_id=None, device="cpu", test_same_output=False ):     fairseq_model = MusicGen.get_pretrai...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `text_encoder`

Occurrences: 4

Context: ...hidden_size=decoder_config.hidden_size     )      text_encoder = T5EncoderModel.from_pretrained("t5-base")     a...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `torch`

Occurrences: 8

Context: ...port OrderedDict from pathlib import Path  import torch from audiocraft.models import MusicGen  from tran...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...orch from audiocraft.models import MusicGen  from transformers import (     AutoTokenizer,     EncodecModel,    ...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `transformers.models.musicgen_melody.configuration_musicgen_melody`

Occurrences: 1

Context: ...zer,     EncodecModel,     T5EncoderModel, ) from transformers.models.musicgen_melody.configuration_musicgen_melody import MusicgenMelodyDecoderConfig from transform...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `transformers.models.musicgen_melody.feature_extraction_musicgen_melody`

Occurrences: 1

Context: ...en_melody import MusicgenMelodyDecoderConfig from transformers.models.musicgen_melody.feature_extraction_musicgen_melody import MusicgenMelodyFeatureExtractor from transf...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `transformers.models.musicgen_melody.modeling_musicgen_melody`

Occurrences: 1

Context: ...melody import MusicgenMelodyFeatureExtractor from transformers.models.musicgen_melody.modeling_musicgen_melody import (     MusicgenMelodyForCausalLM,     Music...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `transformers.models.musicgen_melody.processing_musicgen_melody`

Occurrences: 1

Context: ...   MusicgenMelodyForConditionalGeneration, ) from transformers.models.musicgen_melody.processing_musicgen_melody import MusicgenMelodyProcessor from transformers....

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sicgen_melody import MusicgenMelodyProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `unexpected_keys`

Occurrences: 5

Context: ...beddings and enc-dec projection     missing_keys, unexpected_keys = decoder.load_state_dict(decoder_state_dict, str...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...        state_dict[key.replace("in_proj_weight", "v_proj.weight")] = val[-hidden_size:, :]         elif "a...

[View in documentation](convert_musicgen_melody_transformers.py_docs.md)

