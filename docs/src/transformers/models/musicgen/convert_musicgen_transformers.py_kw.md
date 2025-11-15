# Keywords: convert_musicgen_transformers.py

**File**: `src/transformers/models/musicgen/convert_musicgen_transformers.py`
**Keywords extracted**: 88

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...s import MusicGen  from transformers import (     AutoFeatureExtractor,     AutoTokenizer,     EncodecModel,     Musicge...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ansformers import (     AutoFeatureExtractor,     AutoTokenizer,     EncodecModel,     MusicgenDecoderConfig,    ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `EncodecModel`

Occurrences: 2

Context: ...     AutoFeatureExtractor,     AutoTokenizer,     EncodecModel,     MusicgenDecoderConfig,     MusicgenForCondit...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `MusicGen`

Occurrences: 4

Context: ...s and # limitations under the License. """Convert MusicGen checkpoints from the original repository."""  imp...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `MusicgenDecoderConfig`

Occurrences: 3

Context: ...tractor,     AutoTokenizer,     EncodecModel,     MusicgenDecoderConfig,     MusicgenForConditionalGeneration,     Musicg...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `MusicgenForCausalLM`

Occurrences: 2

Context: ...sformers.models.musicgen.modeling_musicgen import MusicgenForCausalLM from transformers.utils import logging   logging....

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `MusicgenForConditionalGeneration`

Occurrences: 2

Context: ...     EncodecModel,     MusicgenDecoderConfig,     MusicgenForConditionalGeneration,     MusicgenProcessor,     T5EncoderModel, ) fro...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `MusicgenProcessor`

Occurrences: 2

Context: ...Config,     MusicgenForConditionalGeneration,     MusicgenProcessor,     T5EncoderModel, ) from transformers.models.m...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...tory."""  import argparse from collections import OrderedDict from pathlib import Path  import torch from audio...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ollections import OrderedDict from pathlib import Path  import torch from audiocraft.models import Music...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... num_attention_heads = 32     else:         raise ValueError(             "Checkpoint should be one of `['smal...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint",         default="small",...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ckpoints from the original repository."""  import argparse from collections import OrderedDict from pathlib ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `audio_channels`

Occurrences: 5

Context: ...        )      if "stereo" in checkpoint:         audio_channels = 2         num_codebooks = 8     else:         a...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `audio_encoder`

Occurrences: 5

Context: ...derModel.from_pretrained("google-t5/t5-base")     audio_encoder = EncodecModel.from_pretrained("facebook/encodec_...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `audiocraft.models`

Occurrences: 1

Context: ...dDict from pathlib import Path  import torch from audiocraft.models import MusicGen  from transformers import (     A...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `collections`

Occurrences: 1

Context: ...the original repository."""  import argparse from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `condition_provider`

Occurrences: 2

Context: ...ame = name.replace("linears", "lm_heads")     if "condition_provider.conditioners.description.output_proj" in name:   ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `convert_musicgen_checkpoint`

Occurrences: 2

Context: ...s,     )     return config   @torch.no_grad() def convert_musicgen_checkpoint(     checkpoint, pytorch_dump_folder=None, repo_i...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...e.replace("transformer", "model.decoder")     if "cross_attention" in name:         name = name.replace("cross_atte...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `decoder_config`

Occurrences: 7

Context: ...Gen.get_pretrained(checkpoint, device=device)     decoder_config = decoder_config_from_checkpoint(checkpoint)     ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `decoder_config_from_checkpoint`

Occurrences: 2

Context: ... return state_dict, enc_dec_proj_state_dict   def decoder_config_from_checkpoint(checkpoint: str) -> MusicgenDecoderConfig:     if...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...m_codebooks, dtype=torch.long).reshape(2, -1)     decoder_input_ids = input_ids.reshape(2 * decoder_config.num_codebo...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...ate bos/pad token ids     model.generation_config.decoder_start_token_id = 2048     model.generation_config.pad_token_id =...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `decoder_state_dict`

Occurrences: 4

Context: ...= decoder_config_from_checkpoint(checkpoint)      decoder_state_dict = fairseq_model.lm.state_dict()     decoder_state...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...er.config.frame_rate)     model.generation_config.do_sample = True     model.generation_config.guidance_scale...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...name__)   EXPECTED_MISSING_KEYS = ["model.decoder.embed_positions.weights"]   def rename_keys(name):     if "emb" i...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...        name = name.replace("emb", "model.decoder.embed_tokens")     if "transformer" in name:         name = na...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `enc_dec_proj_state_dict`

Occurrences: 5

Context: ...ection."""     keys = list(state_dict.keys())     enc_dec_proj_state_dict = {}     for key in keys:         val = state_dic...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `enc_to_dec_proj`

Occurrences: 4

Context: ..._provider.conditioners.description.output_proj", "enc_to_dec_proj")     return name   def rename_state_dict(state_d...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...:         name = name.replace("cross_attention", "encoder_attn")     if "linear1" in name:         name = name.r...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ... name:         name = name.replace("norm_cross", "encoder_attn_layer_norm")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...not None:         Path(pytorch_dump_folder).mkdir(exist_ok=True)         logger.info(f"Saving model {checkpo...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...ne, device="cpu", safe_serialization=False ):     fairseq_model = MusicGen.get_pretrained(checkpoint, device=devi...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...okenizer.from_pretrained("google-t5/t5-base")     feature_extractor = AutoFeatureExtractor.from_pretrained(         "...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...   "facebook/encodec_32khz", padding_side="left", feature_size=decoder_config.audio_channels     )      processo...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...rConfig(         hidden_size=hidden_size,         ffn_dim=hidden_size * 4,         num_hidden_layers=num_hi...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "final_layer_norm")     if "out_norm" in name:         name = name....

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `frame_rate`

Occurrences: 1

Context: ...config.max_length = int(30 * audio_encoder.config.frame_rate)     model.generation_config.do_sample = True    ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...den_size     )      text_encoder = T5EncoderModel.from_pretrained("google-t5/t5-base")     audio_encoder = EncodecM...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...# set the appropriate bos/pad token ids     model.generation_config.decoder_start_token_id = 2048     model.generatio...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   EXPECTED_MISSING_KEYS = ["model.decod...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `get_pretrained`

Occurrences: 1

Context: ...rialization=False ):     fairseq_model = MusicGen.get_pretrained(checkpoint, device=device)     decoder_config = d...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `guidance_scale`

Occurrences: 1

Context: ...nfig.do_sample = True     model.generation_config.guidance_scale = 3.0      if pytorch_dump_folder is not None:   ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...   def rename_state_dict(state_dict: OrderedDict, hidden_size: int) -> tuple[dict, dict]:     """Function that ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...p(key)         key = rename_keys(key)         if "in_proj_weight" in key:             # split fused qkv proj      ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...e_dict)      # check we can do a forward pass     input_ids = torch.arange(0, 2 * decoder_config.num_codebook...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...        state_dict[key.replace("in_proj_weight", "k_proj.weight")] = val[hidden_size : 2 * hidden_size, :]...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...   name = name.replace("out_norm", "model.decoder.layer_norm")     if "linears" in name:         name = name.r...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `lm_heads`

Occurrences: 1

Context: ... in name:         name = name.replace("linears", "lm_heads")     if "condition_provider.conditioners.descrip...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...ction     missing_keys, unexpected_keys = decoder.load_state_dict(decoder_state_dict, strict=False)      for key in...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `logging`

Occurrences: 3

Context: ...usicgenForCausalLM from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...eration config params     model.generation_config.max_length = int(30 * audio_encoder.config.frame_rate)     m...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `missing_keys`

Occurrences: 5

Context: ... be missing embeddings and enc-dec projection     missing_keys, unexpected_keys = decoder.load_state_dict(decode...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `modeling_musicgen`

Occurrences: 1

Context: ...EncoderModel, ) from transformers.models.musicgen.modeling_musicgen import MusicgenForCausalLM from transformers.util...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...=audio_channels,     )     return config   @torch.no_grad() def convert_musicgen_checkpoint(     checkpoint...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `norm_cross`

Occurrences: 2

Context: ....replace("norm1", "self_attn_layer_norm")     if "norm_cross" in name:         name = name.replace("norm_cross...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ize = 1024         num_hidden_layers = 24         num_attention_heads = 16     elif checkpoint.endswith("medium"):     ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `num_codebooks`

Occurrences: 7

Context: ...in checkpoint:         audio_channels = 2         num_codebooks = 8     else:         audio_channels = 1         ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... config values         hidden_size = 1024         num_hidden_layers = 24         num_attention_heads = 16     elif ch...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `out_norm`

Occurrences: 2

Context: ...name.replace("norm2", "final_layer_norm")     if "out_norm" in name:         name = name.replace("out_norm",...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...  if "condition_provider.conditioners.description.output_proj" in name:         name = name.replace("condition_...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...start_token_id = 2048     model.generation_config.pad_token_id = 2048      # set other default generation config...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...rom_pretrained(         "facebook/encodec_32khz", padding_side="left", feature_size=decoder_config.audio_channel...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... (that uses `pickle`).",     )      args = parser.parse_args()     convert_musicgen_checkpoint(args.checkpoint...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse from collections import OrderedDict from pathlib import Path  import torch from audiocraft.models ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...g model {checkpoint} to {repo_id}")         model.push_to_hub(repo_id, safe_serialization=safe_serialization)  ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 8

Context: ... def convert_musicgen_checkpoint(     checkpoint, pytorch_dump_folder=None, repo_id=None, device="cpu", safe_serializat...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...        state_dict[key.replace("in_proj_weight", "q_proj.weight")] = val[:hidden_size, :]             stat...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...= ["model.decoder.embed_positions.weights"]   def rename_keys(name):     if "emb" in name:         name = name....

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `rename_state_dict`

Occurrences: 2

Context: ...t_proj", "enc_to_dec_proj")     return name   def rename_state_dict(state_dict: OrderedDict, hidden_size: int) -> tup...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...kpoint(     checkpoint, pytorch_dump_folder=None, repo_id=None, device="cpu", safe_serialization=False ):  ...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...rch_dump_folder=None, repo_id=None, device="cpu", safe_serialization=False ):     fairseq_model = MusicGen.get_pretrai...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ckpoint} to {pytorch_dump_folder}")         model.save_pretrained(pytorch_dump_folder, safe_serialization=safe_seri...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "self_attn_layer_norm")     if "norm_cross" in name:         name = nam...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   EXPECTE...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...ec_proj")     return name   def rename_state_dict(state_dict: OrderedDict, hidden_size: int) -> tuple[dict, di...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...(         "--safe_serialization",         action="store_true",         help="Whether to save the model using `...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `text_encoder`

Occurrences: 4

Context: ...hidden_size=decoder_config.hidden_size     )      text_encoder = T5EncoderModel.from_pretrained("google-t5/t5-ba...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `torch`

Occurrences: 5

Context: ...port OrderedDict from pathlib import Path  import torch from audiocraft.models import MusicGen  from tran...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...orch from audiocraft.models import MusicGen  from transformers import (     AutoFeatureExtractor,     AutoTokeni...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `transformers.models.musicgen.modeling_musicgen`

Occurrences: 1

Context: ...    MusicgenProcessor,     T5EncoderModel, ) from transformers.models.musicgen.modeling_musicgen import MusicgenForCausalLM from transformers.util...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...modeling_musicgen import MusicgenForCausalLM from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...beddings and enc-dec projection     missing_keys, unexpected_keys = decoder.load_state_dict(decoder_state_dict, str...

[View in documentation](convert_musicgen_transformers.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...        state_dict[key.replace("in_proj_weight", "v_proj.weight")] = val[-hidden_size:, :]         elif "e...

[View in documentation](convert_musicgen_transformers.py_docs.md)

