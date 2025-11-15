# Keywords: convert_pixtral_weights_to_hf.py

**File**: `src/transformers/models/pixtral/convert_pixtral_weights_to_hf.py`
**Keywords extracted**: 117

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...d(output_dir)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `ChatCompletionRequest`

Occurrences: 2

Context: ...m mistral_common.protocol.instruct.request import ChatCompletionRequest, UserMessage, ImageChunk, TextChunk  EXPECTED_TOK...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `ImageChunk`

Occurrences: 2

Context: ...equest import ChatCompletionRequest, UserMessage, ImageChunk, TextChunk  EXPECTED_TOKENS = tok.encode_chat_com...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...kenizer(model_file):     from transformers import LlamaTokenizer      mistral_tokenizer = MistralTokenizer.from_fi...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `LlavaConfig`

Occurrences: 2

Context: ...as safe_load_file  from transformers import (     LlavaConfig,     LlavaForConditionalGeneration,     MistralCo...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 3

Context: ...  from transformers import (     LlavaConfig,     LlavaForConditionalGeneration,     MistralConfig,     PixtralImageProcessor,   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `MistralConfig`

Occurrences: 3

Context: ...avaConfig,     LlavaForConditionalGeneration,     MistralConfig,     PixtralImageProcessor,     PixtralProcessor,...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `MistralTokenizer`

Occurrences: 3

Context: ...m mistral_common.tokens.tokenizers.mistral import MistralTokenizer from safetensors.torch import load_file as safe_l...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `PixtralImageProcessor`

Occurrences: 2

Context: ...aForConditionalGeneration,     MistralConfig,     PixtralImageProcessor,     PixtralProcessor,     PixtralVisionConfig, )...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `PixtralProcessor`

Occurrences: 2

Context: ...    MistralConfig,     PixtralImageProcessor,     PixtralProcessor,     PixtralVisionConfig, )   """ # Here is how t...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `PixtralVisionConfig`

Occurrences: 2

Context: ... PixtralImageProcessor,     PixtralProcessor,     PixtralVisionConfig, )   """ # Here is how to get the original tokens...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `TextChunk`

Occurrences: 2

Context: ...t ChatCompletionRequest, UserMessage, ImageChunk, TextChunk  EXPECTED_TOKENS = tok.encode_chat_completion(   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `UserMessage`

Occurrences: 2

Context: ...ol.instruct.request import ChatCompletionRequest, UserMessage, ImageChunk, TextChunk  EXPECTED_TOKENS = tok.enc...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `adapter_bias`

Occurrences: 3

Context: ...lse,             vocab_size=131072,         )     adapter_bias = vision_config.pop("adapter_bias", True)     vis...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...tokens that are already special?     hf_tokenizer.add_special_tokens({"additional_special_tokens": all_special})     h...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...dy special?     hf_tokenizer.add_special_tokens({"additional_special_tokens": all_special})     hf_tokenizer.model_input_name...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 5

Context: ...sion_config, text_config):     new_dict = {}      all_keys = "\n" + "\n".join(original_state_dict.keys())   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `all_special`

Occurrences: 2

Context: ....instruct_tokenizer.tokenizer._control_tokens     all_special = [vocab[id] for id in control_token_ids]     hf_...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os  import regex as re import ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...         text_config = MistralConfig(             attention_dropout=0.0,             bos_token_id=1,             eos_...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...  hf_tokenizer.model_input_names = ["input_ids", "attention_mask"]     return hf_tokenizer   def permute_for_rope(...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 2

Context: ...orm.weight": r"vision_tower.transformer.layers.\1.attention_norm.weight",     r"vision_encoder.transformer.layers....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...g(             attention_dropout=0.0,             bos_token_id=1,             eos_token_id=2,             head_d...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...    if args.chat_template_file:         processor.chat_template = open(args.chat_template_file).read()     proces...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `chat_template_file`

Occurrences: 3

Context: ...ed=True     )     parser.add_argument(         "--chat_template_file",         help="Optional file containing a raw ch...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `control_token_ids`

Occurrences: 2

Context: ...okenizer.instruct_tokenizer.tokenizer.vocab()     control_token_ids = mistral_tokenizer.instruct_tokenizer.tokenizer....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `convert_dictionary`

Occurrences: 2

Context: ..., dim2).transpose(1, 2).reshape(dim1, dim2)   def convert_dictionary(original_state_dict, vision_config, text_config):...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `convert_mistral_model`

Occurrences: 2

Context: ...ds",     "n_layers": "num_hidden_layers", }   def convert_mistral_model(input_dir, output_dir):     vision_config = {}   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `convert_mistral_tokenizer`

Occurrences: 2

Context: ...ht": r"language_model.model.norm.weight", }   def convert_mistral_tokenizer(model_file):     from transformers import LlamaTo...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...r"vision_tower.transformer.layers.\1.feed_forward.down_proj.weight",     r"vision_encoder.transformer.layers....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ... r"tok_embeddings.weight": r"language_model.model.embed_tokens.weight",     r"output.weight": r"language_model.l...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `encode_chat_completion`

Occurrences: 1

Context: ...age, ImageChunk, TextChunk  EXPECTED_TOKENS = tok.encode_chat_completion(     ChatCompletionRequest(         messages=[   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...pout=0.0,             bos_token_id=1,             eos_token_id=2,             head_dim=128,             hidden_a...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 9

Context: ...ons     r"vision_encoder.transformer.layers.(\d+).feed_forward.w1.weight": r"vision_tower.transformer.layers.\1....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 3

Context: ...t",     r"vision_encoder.transformer.layers.(\d+).ffn_norm.weight": r"vision_tower.transformer.layers.\1.ffn...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `from_file`

Occurrences: 1

Context: ...kenizer      mistral_tokenizer = MistralTokenizer.from_file(model_file)     vocab = mistral_tokenizer.instruc...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `from_model`

Occurrences: 1

Context: ...istralai/Pixtral-12B-2409" tok = MistralTokenizer.from_model(model_name)  from mistral_common.protocol.instruc...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `full_original_state_dict`

Occurrences: 4

Context: ...tion"]     config.save_pretrained(output_dir)     full_original_state_dict = {}     safetensors_files = sorted([file for fil...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...r"vision_tower.transformer.layers.\1.feed_forward.gate_proj.weight",     r"vision_encoder.transformer.layers....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...ken_id=1,             eos_token_id=2,             head_dim=128,             hidden_act="silu",             h...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `hf_tokenizer`

Occurrences: 4

Context: ...ial = [vocab[id] for id in control_token_ids]     hf_tokenizer = LlamaTokenizer(model_file)     # Do I need to e...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...(k)             param_json[v] = value         if "hidden_act" not in vision_config:             vision_config[...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...CONFIG_MAPPING = {     "dim": "hidden_size",     "hidden_dim": "intermediate_size",     "n_kv_heads": "num_key...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...fig):     dim1 = value.shape[0]     dim2 = config.hidden_size     return value.view(n_heads, dim1 // n_heads //...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...onvert_mistral_tokenizer(args.tokenizer_file)     image_processor = PixtralImageProcessor()     processor = Pixtral...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...   vision_feature_select_strategy="full",         image_seq_length=1,         multimodal_projector_bias=adapter_bias...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...nizer=tokenizer, image_processor=image_processor, image_token="[IMG]")     if args.chat_template_file:         ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..._config,         vision_feature_layer=-1,         image_token_id=10,         vision_feature_select_strategy="full"...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..."silu",             hidden_size=5120,             initializer_range=0.02,             intermediate_size=14336,       ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 8

Context: ...num_hidden_layers", }   def convert_mistral_model(input_dir, output_dir):     vision_config = {}     if os.pa...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...pixtral",     ) ) assert tokenizer.decode(inputs["input_ids"][0]) == EXPECTED_TOKENS """  OLD_KEY_TO_NEW_KEY_...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...hts     r"vision_encoder.transformer.layers.(\d+).input_layernorm.weight": r"vision_tower.transformer.layers.\1.att...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `instruct_tokenizer`

Occurrences: 2

Context: ...om_file(model_file)     vocab = mistral_tokenizer.instruct_tokenizer.tokenizer.vocab()     control_token_ids = mistral...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ... = {     "dim": "hidden_size",     "hidden_dim": "intermediate_size",     "n_kv_heads": "num_key_value_heads",     "n...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `json`

Occurrences: 4

Context: ...tations under the License. import argparse import json import os  import regex as re import torch from m...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...": r"vision_tower.transformer.layers.\1.attention.k_proj.weight",     r"vision_encoder.transformer.layers....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...ar_2",     r"layers.(\d+).attention.wq.weight": r"language_model.model.layers.\1.self_attn.q_proj.weight",     r"l...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...s.weight",     r"output.weight": r"language_model.lm_head.weight",     r"norm.weight": r"language_model.mod...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...rt MistralTokenizer from safetensors.torch import load_file as safe_load_file  from transformers import (    ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= LlavaForConditionalGeneration(config)     model.load_state_dict(new_dict, strict=True, assign=True)     model.sav...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `loaded_dict`

Occurrences: 2

Context: ...       for file in safetensors_files:             loaded_dict = safe_load_file(f"{input_dir}/{file}")          ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...             intermediate_size=14336,             max_position_embeddings=1024000,             model_type="mistral",       ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `mistral_common`

Occurrences: 2

Context: ...n import os  import regex as re import torch from mistral_common.tokens.tokenizers.mistral import MistralTokenizer...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `mistral_common.protocol.instruct.request`

Occurrences: 1

Context: ...k = MistralTokenizer.from_model(model_name)  from mistral_common.protocol.instruct.request import ChatCompletionRequest, UserMessage, ImageC...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `mistral_common.tokens.tokenizers.mistral`

Occurrences: 1

Context: ...n import os  import regex as re import torch from mistral_common.tokens.tokenizers.mistral import MistralTokenizer from safetensors.torch im...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `mistral_tokenizer`

Occurrences: 3

Context: ...     from transformers import LlamaTokenizer      mistral_tokenizer = MistralTokenizer.from_file(model_file)     voca...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `model_file`

Occurrences: 3

Context: ...l.norm.weight", }   def convert_mistral_tokenizer(model_file):     from transformers import LlamaTokenizer    ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...l_special_tokens": all_special})     hf_tokenizer.model_input_names = ["input_ids", "attention_mask"]     return hf_t...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...)   """ # Here is how to get the original tokens! model_name = "mistralai/Pixtral-12B-2409" tok = MistralToken...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     max_position_embeddings=1024000,             model_type="mistral",             num_attention_heads=32,   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...on_tower",     r"vision_language_adapter.w_in": r"multi_modal_projector.linear_1",     r"vision_language_adapter.w_out": ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 1

Context: ...ategy="full",         image_seq_length=1,         multimodal_projector_bias=adapter_bias,     )     config.architectures = ["...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 4

Context: ...return hf_tokenizer   def permute_for_rope(value, n_heads, config):     dim1 = value.shape[0]     dim2 = co...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 1

Context: ...ize",     "hidden_dim": "intermediate_size",     "n_kv_heads": "num_key_value_heads",     "n_heads": "num_atte...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...eads",     "n_heads": "num_attention_heads",     "n_layers": "num_hidden_layers", }   def convert_mistral_mo...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 5

Context: ...inal_state_dict, vision_config, text_config):     new_dict = {}      all_keys = "\n" + "\n".join(original_st...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 6

Context: ...ey, value in original_state_dict.items():         new_key = OLD_TO_NEW[key]         if "vision_encoder" in ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...:             _config = vision_config             num_attention_heads = _config.num_attention_heads         else:      ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...n_heads": "num_attention_heads",     "n_layers": "num_hidden_layers", }   def convert_mistral_model(input_dir, output...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...ey:                 num_attention_heads = _config.num_key_value_heads          if "q_proj" in new_key or "k_proj" in ne...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...": r"vision_tower.transformer.layers.\1.attention.o_proj.weight",     # MLP Projections     r"vision_encod...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `old_keys`

Occurrences: 2

Context: ... "\n" + "\n".join(original_state_dict.keys())     old_keys = all_keys     for old, new in OLD_KEY_TO_NEW_KEY...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ..., 2).reshape(dim1, dim2)   def convert_dictionary(original_state_dict, vision_config, text_config):     new_dict = {}  ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 6

Context: ...layers", }   def convert_mistral_model(input_dir, output_dir):     vision_config = {}     if os.path.isfile(f"...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `param_json`

Occurrences: 5

Context: ...pen(f"{input_dir}/params.json") as f:             param_json = json.load(f)         vision_config = param_json...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...         required=False,     )      args = parser.parse_args()     convert_mistral_model(args.input_dir, args....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 2

Context: ..., "attention_mask"]     return hf_tokenizer   def permute_for_rope(value, n_heads, config):     dim1 = value.shape[0...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...fn_norm.weight": r"language_model.model.layers.\1.post_attention_layernorm.weight",     r"layers.(\d+).attention_norm.weight...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...": r"vision_tower.transformer.layers.\1.attention.q_proj.weight",     r"vision_encoder.transformer.layers....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ...se. import argparse import json import os  import regex as re import torch from mistral_common.tokens.tok...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...           tie_word_embeddings=False,             rms_norm_eps=1e-5,         )     else:         text_config = M...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ds=8,             rms_norm_eps=1e-05,             rope_theta=1000000000.0,             sliding_window=None,   ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `safe_load_file`

Occurrences: 3

Context: ...enizer from safetensors.torch import load_file as safe_load_file  from transformers import (     LlavaConfig,     ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...s.tokenizers.mistral import MistralTokenizer from safetensors.torch import load_file as safe_load_file  from transfor...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `safetensors_files`

Occurrences: 3

Context: ...output_dir)     full_original_state_dict = {}     safetensors_files = sorted([file for file in os.listdir(input_dir) ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...es = ["LlavaForConditionalGeneration"]     config.save_pretrained(output_dir)     full_original_state_dict = {}    ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...tion.wq.weight": r"language_model.model.layers.\1.self_attn.q_proj.weight",     r"layers.(\d+).attention.wk.w...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ..._json,             hidden_act="silu",             sliding_window=None,             tie_word_embeddings=False,     ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...rt_dictionary(original_state_dict, vision_config, text_config):     new_dict = {}      all_keys = "\n" + "\n".j...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...lu",             sliding_window=None,             tie_word_embeddings=False,             rms_norm_eps=1e-5,         )  ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...el.model.layers.\1.input_layernorm.weight",     r"tok_embeddings.weight": r"language_model.model.embed_tokens.weig...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `tokenizer_file`

Occurrences: 2

Context: ...d=True,     )     parser.add_argument(         "--tokenizer_file", help="Location of the specific tokenizer model ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import json import os  import regex as re import torch from mistral_common.tokens.tokenizers.mistral imp...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rs.torch import load_file as safe_load_file  from transformers import (     LlavaConfig,     LlavaForConditional...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...r"vision_tower.transformer.layers.\1.feed_forward.up_proj.weight",     # Additional mappings     r"vision_e...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...": r"vision_tower.transformer.layers.\1.attention.v_proj.weight",     r"vision_encoder.transformer.layers....

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...m2)   def convert_dictionary(original_state_dict, vision_config, text_config):     new_dict = {}      all_keys = ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 12

Context: ...PPING = {     # Layer Normalization Weights     r"vision_encoder.transformer.layers.(\d+).input_layernorm.weight":...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...      vision_config,         text_config,         vision_feature_layer=-1,         image_token_id=10,         vision_fea...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ...ture_layer=-1,         image_token_id=10,         vision_feature_select_strategy="full",         image_seq_length=1,         multi...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vision_language_adapter`

Occurrences: 2

Context: ...ngs     r"vision_encoder": r"vision_tower",     r"vision_language_adapter.w_in": r"multi_modal_projector.linear_1",     r"v...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 10

Context: ...ansformer.layers.(\d+).input_layernorm.weight": r"vision_tower.transformer.layers.\1.attention_norm.weight",    ...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...           tie_word_embeddings=False,             vocab_size=131072,         )     adapter_bias = vision_confi...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `w_in`

Occurrences: 1

Context: ...": r"vision_tower",     r"vision_language_adapter.w_in": r"multi_modal_projector.linear_1",     r"vision...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

### `w_out`

Occurrences: 1

Context: ...rojector.linear_1",     r"vision_language_adapter.w_out": r"multi_modal_projector.linear_2",     r"layers...

[View in documentation](convert_pixtral_weights_to_hf.py_docs.md)

