# Keywords: convert_phi4_multimodal_weights_to_hf.py

**File**: `src/transformers/models/phi4_multimodal/convert_phi4_multimodal_weights_to_hf.py`
**Keywords extracted**: 115

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...afetensors"))   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",  ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...d_file, save_file  from transformers import (     AutoProcessor,     Phi4MultimodalAudioConfig,     Phi4Multimoda...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `LoraConfig`

Occurrences: 3

Context: ...mport os import re  import torch from peft import LoraConfig from safetensors.torch import load_file, save_fil...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...  if missing != ["lm_head.weight"]:         raise ValueError("Missing keys:\n{missing}")     if len(unexpected...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `activation_checkpointing`

Occurrences: 1

Context: ...or")["config"]     # remove     audio_config.pop("activation_checkpointing", None)     audio_config.pop("cnn_layer_norm", No...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `adapter_model`

Occurrences: 2

Context: ...ch_lora, os.path.join(output_dir, "speech-lora", "adapter_model.safetensors"))     save_file(vision_lora, os.path...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",         help="Location of t...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...|>' }}{% endif %}{{ '<|end|>' }}{% endfor %}{% if add_generation_prompt %}{{ '<|assistant|>' }}{% else %}{{ eos_token }}{...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `added_tokens`

Occurrences: 2

Context: ...output_dir}/tokenizer.json", "r"))     tokenizer["added_tokens"][1]["content"] = "<|image|>"     tokenizer["adde...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `added_tokens_decoder`

Occurrences: 2

Context: ...kenizer_config.json", "r"))     tokenizer_config["added_tokens_decoder"]["200010"]["content"] = "<|image|>"     tokenize...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os import re  import torch fro...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `attention_dim`

Occurrences: 1

Context: ...  audio_config["hidden_size"] = audio_config.pop("attention_dim")     audio_config["num_attention_heads"] = audio...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...config["num_attention_heads"] = audio_config.pop("attention_heads")     audio_config["intermediate_size"] = audio_c...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_config`

Occurrences: 25

Context: ...ayer.items() if k in keep_vision_embd_layer}      audio_config = original_config.pop("audio_processor")["config"...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_embd_layer`

Occurrences: 5

Context: ...mbd_layer = original_config.pop("embd_layer")     audio_embd_layer = embd_layer["audio_embd_layer"]     vision_embd_...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_embed`

Occurrences: 16

Context: ...DICT_MAPPING = {     r"^model.embed_tokens_extend.audio_embed.encoder.encoders.(\d+).feed_forward_(in|out).net....

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_processor`

Occurrences: 2

Context: ...d_layer}      audio_config = original_config.pop("audio_processor")["config"]     # remove     audio_config.pop("ac...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_projection`

Occurrences: 4

Context: ...r",      r"^model.embed_tokens_extend.audio_embed.audio_projection.speech.0": r"model.embed_tokens_extend.audio_embe...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_token`

Occurrences: 3

Context: ...ra_special_tokens = {"image_token": "<|image|>", "audio_token": "<|audio|>"}     # We need to add those tempora...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ...oken_id = 200010     original_processor.tokenizer.audio_token_id = 200011      converted_processor = Phi4Multimoda...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...p("architectures", None)     original_config.pop("auto_map", None)     original_config.pop("vision_lora", No...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `base_layer`

Occurrences: 2

Context: ...nal weight before adding the lora adapter     if "base_layer." in old_key:         return old_key.replace("bas...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ...ig.pop("input_layer", None)     audio_config.pop("batch_norm", None)     audio_config.pop("encoder_embedding_c...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `bias_in_glu`

Occurrences: 1

Context: ..."ext_pw_kernel_size", None)     audio_config.pop("bias_in_glu", None)     audio_config.pop("causal", None)     ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `bias_max_distance`

Occurrences: 1

Context: ...onv_settings")["conv_channels"]     audio_config["bias_max_distance"] = audio_config.pop("relative_attention_bias_arg...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...ocessor=Phi4MultimodalFeatureExtractor(),         chat_template=CHAT_TEMPLATE,     )     # We remove them before ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `cnn_layer_norm`

Occurrences: 1

Context: ...ation_checkpointing", None)     audio_config.pop("cnn_layer_norm", None)     audio_config.pop("input_layer", None)...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `conv_channels`

Occurrences: 1

Context: ...nnels"] = audio_config.pop("nemo_conv_settings")["conv_channels"]     audio_config["bias_max_distance"] = audio_c...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `convert_and_save_processor`

Occurrences: 2

Context: ...hts()     model.save_pretrained(output_dir)   def convert_and_save_processor(input_dir: str, output_dir: str):     """Convert ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `convert_and_write_model`

Occurrences: 2

Context: ...ath, "r") as f:         return json.load(f)   def convert_and_write_model(input_dir: str, output_dir: str):     """Convert ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ..._dict[new_key] = tensor     return new_dict   def convert_config(original_config: dict):     # Remove unused args ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...e keep the original name     return old_key   def convert_state_dict(original_state_dict: dict):     """Convert a stat...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `converted_processor`

Occurrences: 6

Context: ..._processor.tokenizer.audio_token_id = 200011      converted_processor = Phi4MultimodalProcessor(         tokenizer=orig...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ..."downsample_rate"]     keep_vision_embd_layer = ["crop_size"]     audio_embd_layer = {k: v for k, v in audio_...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...d.audio_embed.encoder.encoders.\1.feed_forward_\2.down_proj",      r"^model.embed_tokens_extend.audio_embed.e...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `down_proj_for_speech`

Occurrences: 1

Context: ...peech.2": r"model.embed_tokens_extend.audio_embed.down_proj_for_speech",     r"^model.embed_tokens_extend.audio_embed.au...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `down_proj_for_vision_speech`

Occurrences: 1

Context: ...ision.2": r"model.embed_tokens_extend.audio_embed.down_proj_for_vision_speech", } # fmt: on   def map_old_key_to_new(old_key): ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `downsample_rate`

Occurrences: 1

Context: ...some of the subdict     keep_audio_embd_layer = ["downsample_rate"]     keep_vision_embd_layer = ["crop_size"]     ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `embd_layer`

Occurrences: 4

Context: ...nal_config.pop("_attn_implementation", None)      embd_layer = original_config.pop("embd_layer")     audio_emb...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `embed_tokens_extend`

Occurrences: 24

Context: ..."  # fmt: off STATE_DICT_MAPPING = {     r"^model.embed_tokens_extend.audio_embed.encoder.encoders.(\d+).feed_forward_(...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `encoder_embedding_config`

Occurrences: 1

Context: ...fig.pop("batch_norm", None)     audio_config.pop("encoder_embedding_config", None)     audio_config.pop("ext_pw_kernel_size"...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...ration_prompt %}{{ '<|assistant|>' }}{% else %}{{ eos_token }}{% endif %}"  # fmt: off STATE_DICT_MAPPING = {...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...     # Add 2nd eos to config     original_config["eos_token_id"] = [199999, 200020]      new_config = Phi4Multim...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `ext_pw_kernel_size`

Occurrences: 1

Context: ...er_embedding_config", None)     audio_config.pop("ext_pw_kernel_size", None)     audio_config.pop("bias_in_glu", None)...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...emote_code=True)     original_processor.tokenizer.extra_special_tokens = {"image_token": "<|image|>", "audio_token": "<|...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `extract_adapters_data`

Occurrences: 2

Context: ..."{output_dir}/tokenizer_config.json", "w"))   def extract_adapters_data(input_dir: str, output_dir: str):     """Extract ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `feed_forward_`

Occurrences: 4

Context: ..._tokens_extend.audio_embed.encoder.encoders.(\d+).feed_forward_(in|out).net.0.linear": r"model.embed_tokens_exten...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...cessor."""     original_processor = AutoProcessor.from_pretrained(input_dir, trust_remote_code=True)     original_p...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `full_state_dict`

Occurrences: 3

Context: ...    config = convert_config(original_config)      full_state_dict = {}     shards = [file for file in os.listdir(in...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `gate_up`

Occurrences: 2

Context: ..."model.layers.\d+.((self_attn.(qkv|o)_proj)|(mlp.(gate_up|down)_proj))",         lora_dropout=0.01,        ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...d.audio_embed.encoder.encoders.\1.feed_forward_\2.gate_up_proj",     r"^model.embed_tokens_extend.audio_embed.en...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `global_img_feature_extensor`

Occurrences: 1

Context: ....glb_GN": r"model.embed_tokens_extend.image_embed.global_img_feature_extensor",     r"^model.embed_tokens_extend.image_embed.su...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...op("causal", None)     # rename     audio_config["hidden_size"] = audio_config.pop("attention_dim")     audio_c...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `image_embd_layer`

Occurrences: 1

Context: ..._embd_layer"]     vision_embd_layer = embd_layer["image_embd_layer"]      # Keep only some of the subdict     keep_a...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `image_embed`

Occurrences: 8

Context: ...f_attn.o_proj",      r"^model.embed_tokens_extend.image_embed.img_projection.0": r"model.embed_tokens_extend.im...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...  tokenizer=original_processor.tokenizer,         image_processor=Phi4MultimodalImageProcessorFast(),         audio...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...inal_processor.tokenizer.extra_special_tokens = {"image_token": "<|image|>", "audio_token": "<|audio|>"}     # ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...en = "<|audio|>"     original_processor.tokenizer.image_token_id = 200010     original_processor.tokenizer.audio_t...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `img_projection`

Occurrences: 2

Context: ...j",      r"^model.embed_tokens_extend.image_embed.img_projection.0": r"model.embed_tokens_extend.image_embed.img_p...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `img_projection_down`

Occurrences: 1

Context: ...ction.2": r"model.embed_tokens_extend.image_embed.img_projection_down",      r"^model.embed_tokens_extend.image_embed.g...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `img_projection_up`

Occurrences: 1

Context: ...ction.0": r"model.embed_tokens_extend.image_embed.img_projection_up",     r"^model.embed_tokens_extend.image_embed.im...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 13

Context: ...return json.load(f)   def convert_and_write_model(input_dir: str, output_dir: str):     """Convert the model ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `input_layer`

Occurrences: 1

Context: ...pop("cnn_layer_norm", None)     audio_config.pop("input_layer", None)     audio_config.pop("batch_norm", None) ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...o_config.pop("attention_heads")     audio_config["intermediate_size"] = audio_config.pop("linear_units")     audio_co...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `json`

Occurrences: 16

Context: ...tations under the License. import argparse import json import os import re  import torch from peft impor...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `keep_audio_embd_layer`

Occurrences: 2

Context: ..._layer"]      # Keep only some of the subdict     keep_audio_embd_layer = ["downsample_rate"]     keep_vision_embd_layer ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `keep_vision_embd_layer`

Occurrences: 2

Context: ...  keep_audio_embd_layer = ["downsample_rate"]     keep_vision_embd_layer = ["crop_size"]     audio_embd_layer = {k: v for ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `linear_out`

Occurrences: 1

Context: ...tend.audio_embed.encoder.encoders.(\d+).self_attn.linear_out": r"model.embed_tokens_extend.audio_embed.encoder...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `linear_units`

Occurrences: 1

Context: ...o_config["intermediate_size"] = audio_config.pop("linear_units")     audio_config["nemo_conv_channels"] = audio_...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ..._state_dict, strict=False, assign=True)     # The lm_head is missing because it's tied     if missing != ["...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 3

Context: ...t import LoraConfig from safetensors.torch import load_file, save_file  from transformers import (     AutoPr...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...rCausalLM(config)     missing, unexpected = model.load_state_dict(full_state_dict, strict=False, assign=True)     #...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `lora_alpha`

Occurrences: 2

Context: ..._lora_config = LoraConfig(         r=320,         lora_alpha=640,         target_modules=r"model.layers.\d+.((...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `lora_dropout`

Occurrences: 2

Context: ...qkv|o)_proj)|(mlp.(gate_up|down)_proj))",         lora_dropout=0.01,         task_type="CAUSAL_LM",     )     sp...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `map_old_key_to_new`

Occurrences: 2

Context: ...d.down_proj_for_vision_speech", } # fmt: on   def map_old_key_to_new(old_key):     """Map of a key of the original sta...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...t in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_key)         ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `nemo_conv_channels`

Occurrences: 1

Context: ...udio_config.pop("linear_units")     audio_config["nemo_conv_channels"] = audio_config.pop("nemo_conv_settings")["conv_...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `nemo_conv_settings`

Occurrences: 1

Context: ..._config["nemo_conv_channels"] = audio_config.pop("nemo_conv_settings")["conv_channels"]     audio_config["bias_max_dis...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...al_config["eos_token_id"] = [199999, 200020]      new_config = Phi4MultimodalConfig(**original_config, vision_...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 5

Context: ...: dict):     """Convert a state dict file."""     new_dict = {}     for old_key, tensor in original_state_di...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ...eplacement in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_ke...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...dio_config.pop("attention_dim")     audio_config["num_attention_heads"] = audio_config.pop("attention_heads")     audio...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..._extend.audio_embed.encoder.encoders.\1.self_attn.o_proj",      r"^model.embed_tokens_extend.image_embed.i...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 8

Context: ...ion_speech", } # fmt: on   def map_old_key_to_new(old_key):     """Map of a key of the original state dict ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 14

Context: ...= tensor     return new_dict   def convert_config(original_config: dict):     # Remove unused args     original_con...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `original_processor`

Occurrences: 7

Context: ...t_dir: str):     """Convert the processor."""     original_processor = AutoProcessor.from_pretrained(input_dir, trust_...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 6

Context: ... name     return old_key   def convert_state_dict(original_state_dict: dict):     """Convert a state dict file."""     ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 19

Context: ...(f)   def convert_and_write_model(input_dir: str, output_dir: str):     """Convert the model and save it (this...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...tion to write HF model.",     )     args = parser.parse_args()      # Convert     convert_and_write_model(args...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `peft`

Occurrences: 1

Context: ...mport json import os import re  import torch from peft import LoraConfig from safetensors.torch import l...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 2

Context: ..._config=audio_config)     return new_config   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `relative_attention_bias_args`

Occurrences: 1

Context: ...o_config["bias_max_distance"] = audio_config.pop("relative_attention_bias_args")["t5_bias_max_distance"]     # add     audio_con...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...re  import torch from peft import LoraConfig from safetensors.torch import load_file, save_file  from transformers im...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `save_file`

Occurrences: 3

Context: ...raConfig from safetensors.torch import load_file, save_file  from transformers import (     AutoProcessor,   ...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...{unexpected}")      model.tie_weights()     model.save_pretrained(output_dir)   def convert_and_save_processor(inpu...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ..._tokens_extend.audio_embed.encoder.encoders.(\d+).self_attn.linear_(q|k|v)": r"model.embed_tokens_extend.audi...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `shard_file`

Occurrences: 4

Context: ...ut_dir) if file.endswith(".safetensors")]     for shard_file in shards:         original_state_dict = load_fil...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `speech_lora`

Occurrences: 4

Context: ...pop("vision_lora", None)     original_config.pop("speech_lora", None)     original_config.pop("transformers_ver...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `speech_lora_config`

Occurrences: 2

Context: ...] = v      # Create and save the lora configs     speech_lora_config = LoraConfig(         r=320,         lora_alpha=6...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `sub_img_feature_extensor`

Occurrences: 1

Context: ....sub_GN": r"model.embed_tokens_extend.image_embed.sub_img_feature_extensor",      r"^model.embed_tokens_extend.audio_embed.a...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `target_modules`

Occurrences: 2

Context: ...g(         r=320,         lora_alpha=640,         target_modules=r"model.layers.\d+.((self_attn.(qkv|o)_proj)|(mlp...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `task_type`

Occurrences: 2

Context: ...down)_proj))",         lora_dropout=0.01,         task_type="CAUSAL_LM",     )     speech_lora_config.save_pr...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...ror(f"Unexpected keys:\n{unexpected}")      model.tie_weights()     model.save_pretrained(output_dir)   def con...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 6

Context: ..., open(f"{output_dir}/tokenizer.json", "w"))      tokenizer_config = json.load(open(f"{output_dir}/tokenizer_config....

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ... argparse import json import os import re  import torch from peft import LoraConfig from safetensors.torc...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...fetensors.torch import load_file, save_file  from transformers import (     AutoProcessor,     Phi4MultimodalAud...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...pop("speech_lora", None)     original_config.pop("transformers_version", None)     original_config.pop("_attn_implementa...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...cessor = AutoProcessor.from_pretrained(input_dir, trust_remote_code=True)     original_processor.tokenizer.extra_spec...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `up_proj_for_speech`

Occurrences: 1

Context: ...peech.0": r"model.embed_tokens_extend.audio_embed.up_proj_for_speech",     r"^model.embed_tokens_extend.audio_embed.au...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `up_proj_for_vision_speech`

Occurrences: 1

Context: ...ision.0": r"model.embed_tokens_extend.audio_embed.up_proj_for_vision_speech",     r"^model.embed_tokens_extend.audio_embed.au...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...g = Phi4MultimodalAudioConfig(**audio_config)     vision_config = Phi4MultimodalVisionConfig(**vision_embd_layer)...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `vision_embd_layer`

Occurrences: 4

Context: ...o_embd_layer = embd_layer["audio_embd_layer"]     vision_embd_layer = embd_layer["image_embd_layer"]      # Keep only...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `vision_lora`

Occurrences: 4

Context: ...ig.pop("auto_map", None)     original_config.pop("vision_lora", None)     original_config.pop("speech_lora", No...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

### `vision_lora_config`

Occurrences: 2

Context: ...ined(os.path.join(output_dir, "speech-lora"))     vision_lora_config = LoraConfig(         r=256,         lora_alpha=5...

[View in documentation](convert_phi4_multimodal_weights_to_hf.py_docs.md)

