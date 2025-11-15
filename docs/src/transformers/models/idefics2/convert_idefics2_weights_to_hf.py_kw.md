# Keywords: convert_idefics2_weights_to_hf.py

**File**: `src/transformers/models/idefics2/convert_idefics2_weights_to_hf.py`
**Keywords extracted**: 69

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...private=True)   def main():     parser = argparse.ArgumentParser(         epilog=EPILOG_TXT,         formatter_cla...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...nit_empty_weights  from transformers import (     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,    ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t (     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,     Idefics2Config,     Idefics2ForConditionalGe...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `MistralConfig`

Occurrences: 2

Context: ...defics2ImageProcessor,     Idefics2Processor,     MistralConfig, )   EPILOG_TXT = """Example:     python transfor...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `RawDescriptionHelpFormatter`

Occurrences: 1

Context: ...ilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--origin...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ....  import argparse import copy  import torch from accelerate import init_empty_weights  from transformers impo...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...rse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--original_model_id",         help="Hub...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `additional_embedding`

Occurrences: 1

Context: ...("model.embed_tokens.weight", "model.embed_tokens.additional_embedding.weight"),         "model.text_model.embed_tokens....

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `additional_fc`

Occurrences: 1

Context: ...s.weight",     ),     (("lm_head.linear.weight", "additional_fc.weight"), "lm_head.weight"), )   def convert_stat...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `additional_vocab_size`

Occurrences: 1

Context: ...            vocab_size=config.vocab_size + config.additional_vocab_size,             hidden_size=config.hidden_size,     ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import copy  import torch from accelerate import ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...sliding_window=config.sliding_window,             attention_dropout=config.attention_dropout,             pad_token_i...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...    pad_token_id=config.pad_token_id,             bos_token_id=config.bos_token_id,             eos_token_id=con...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `convert_idefics2_hub_to_hf`

Occurrences: 2

Context: ...turn AutoConfig.from_pretrained(checkpoint)   def convert_idefics2_hub_to_hf(original_model_id, output_hub_path, push_to_hub):...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...dditional_fc.weight"), "lm_head.weight"), )   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...g order), (new weight name)     (         ("model.embed_tokens.weight", "model.embed_tokens.additional_embedding...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...    bos_token_id=config.bos_token_id,             eos_token_id=config.eos_token_id,         )         perceiver_...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...rgumentParser(         epilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     p...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...o use the text_config         config = AutoConfig.from_pretrained(checkpoint)         text_config = MistralConfig( ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...dict.pop(weight)      return new_state_dict   def get_config(checkpoint):     if checkpoint == "HuggingFaceM4/...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...lue_heads=config.num_key_value_heads,             hidden_act=config.hidden_act,             max_position_embed...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ..._size + config.additional_vocab_size,             hidden_size=config.hidden_size,             intermediate_size...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...l.config.perceiver_config.resampler_n_latents     image_processor = Idefics2ImageProcessor()     tokenizer = AutoTo...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `image_seq_len`

Occurrences: 3

Context: ...l doesn't use the idefics2 processing objects     image_seq_len = original_model.config.perceiver_config.resample...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...          use_cache=config.use_cache,             image_token_id=config.image_token_id,             tie_word_embed...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ... import copy  import torch from accelerate import init_empty_weights  from transformers import (     AutoConfig,     A...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...dings=config.max_position_embeddings,             initializer_range=config.initializer_range,             rms_norm_ep...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...      hidden_size=config.hidden_size,             intermediate_size=config.intermediate_size,             num_hidden_...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...rg/idefics2 """   KEYS_TO_MODIFY_MAPPING = {     "lm_head.weight": "lm_head.linear.weight",     "model.laye...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...efics2ForConditionalGeneration(config)      model.load_state_dict(state_dict, strict=True, assign=True)      model....

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...        hidden_act=config.hidden_act,             max_position_embeddings=config.max_position_embeddings,             initi...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `merge_weights`

Occurrences: 2

Context: ...dict[key] = value     return new_state_dict   def merge_weights(state_dict):     new_state_dict = copy.deepcopy(s...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `modality_projection`

Occurrences: 2

Context: ..."model.connector.perceiver_resampler",     "model.modality_projection": "model.connector.modality_projection", }   WEIG...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 12

Context: ...)   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `new_weight_name`

Occurrences: 8

Context: ...    # Merge the weights     for weights_to_merge, new_weight_name in WEIGHTS_TO_MERGE_MAPPING:         for weight i...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...dden_layers=config.num_hidden_layers,             num_attention_heads=config.num_attention_heads,             num_key_v...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ediate_size=config.intermediate_size,             num_hidden_layers=config.num_hidden_layers,             num_attenti...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...ion_heads=config.num_attention_heads,             num_key_value_heads=config.num_key_value_heads,             hidden_ac...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `original_model`

Occurrences: 3

Context: ...ed we map to Idefics2ForConditionalGeneration     original_model = AutoModelForCausalLM.from_pretrained(original_m...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `original_model_id`

Occurrences: 7

Context: ...dels/idefics2/convert_idefics2_weights_to_hf.py --original_model_id HuggingFaceM4/idefics2-8b --output_hub_path org/i...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 8

Context: ...y --original_model_id HuggingFaceM4/idefics2-8b --output_hub_path org/idefics2 """   KEYS_TO_MODIFY_MAPPING = {    ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ion_dropout=config.attention_dropout,             pad_token_id=config.pad_token_id,             bos_token_id=con...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e hub after conversion.",     )     args = parser.parse_args()     convert_idefics2_hub_to_hf(args.original_mo...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `perceiver_config`

Occurrences: 5

Context: ...s_token_id=config.eos_token_id,         )         perceiver_config = config.perceiver_config.to_dict()         confi...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `perceiver_resampler`

Occurrences: 2

Context: ..."model.norm": "model.text_model.norm",     "model.perceiver_resampler": "model.connector.perceiver_resampler",     "mod...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...cs2_hub_to_hf(original_model_id, output_hub_path, push_to_hub):     # The original model maps to AutoModelForCa...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `resampler_n_latents`

Occurrences: 1

Context: ..._seq_len = original_model.config.perceiver_config.resampler_n_latents     image_processor = Idefics2ImageProcessor()   ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...lizer_range=config.initializer_range,             rms_norm_eps=config.rms_norm_eps,             tie_word_embeddi...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...mbeddings=config.tie_word_embeddings,             rope_theta=config.rope_theta,             sliding_window=con...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...(state_dict, strict=True, assign=True)      model.save_pretrained(output_hub_path)     processor.save_pretrained(ou...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...        rope_theta=config.rope_theta,             sliding_window=config.sliding_window,             attention_drop...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...m_head.weight"), )   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in s...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="If set, the model will be pushed ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...    # We load the config then recreate to use the text_config         config = AutoConfig.from_pretrained(check...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `text_model`

Occurrences: 3

Context: ...m_head.linear.weight",     "model.layers": "model.text_model.layers",     "model.norm": "model.text_model.norm...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    rms_norm_eps=config.rms_norm_eps,             tie_word_embeddings=config.tie_word_embeddings,             rope_thet...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...       perceiver_config = config.perceiver_config.to_dict()         config = Idefics2Config(             te...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 2

Context: ...the License.  import argparse import copy  import torch from accelerate import init_empty_weights  from t...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...h from accelerate import init_empty_weights  from transformers import (     AutoConfig,     AutoModelForCausalLM...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...delForCausalLM.from_pretrained(original_model_id, trust_remote_code=True)     # The original model doesn't use the id...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...   perceiver_config=perceiver_config,             use_cache=config.use_cache,             image_token_id=conf...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...   text_config=text_config.to_dict(),             vision_config=config.vision_config,             perceiver_confi...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...         text_config = MistralConfig(             vocab_size=config.vocab_size + config.additional_vocab_size,...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

### `weights_to_merge`

Occurrences: 4

Context: ...copy(state_dict)      # Merge the weights     for weights_to_merge, new_weight_name in WEIGHTS_TO_MERGE_MAPPING:    ...

[View in documentation](convert_idefics2_weights_to_hf.py_docs.md)

