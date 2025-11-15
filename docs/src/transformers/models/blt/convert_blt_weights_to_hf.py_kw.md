# Keywords: convert_blt_weights_to_hf.py

**File**: `src/transformers/models/blt/convert_blt_weights_to_hf.py`
**Keywords extracted**: 207

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...en,         )   def main():     parser = argparse.ArgumentParser(         description="Convert Blt models from Hug...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `ByteLevel`

Occurrences: 2

Context: ...     )     backend.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)     backend.decoder = dec...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ser(         description="Convert Blt models from HuggingFace Hub format to unified format",         formatter_...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...Any] ) -> dict[str, torch.Tensor]:     """Convert ModuleList hash embeddings to nn.embedding format"""     ori...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...izers.models import BPE  from transformers import PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import b...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `RawDescriptionHelpFormatter`

Occurrences: 1

Context: ...unified format",         formatter_class=argparse.RawDescriptionHelpFormatter,     )      parser.add_argument(         "--model...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...", "<s>")     backend.post_processor = processors.TemplateProcessing(         single=f"{bos}:0 $A:0",         pair=f"{...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `Tokenizer`

Occurrences: 2

Context: ...mport load_file, save_file from tokenizers import Tokenizer, decoders, pre_tokenizers, processors from tokeni...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 9

Context: ...se.RawDescriptionHelpFormatter,     )      parser.add_argument(         "--model_id",         type=str,         ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `add_bos_token`

Occurrences: 3

Context: ...names": ["input_ids", "attention_mask"],         "add_bos_token": True,         "add_eos_token": True,         "b...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `add_eos_token`

Occurrences: 3

Context: ...n_mask"],         "add_bos_token": True,         "add_eos_token": True,         "bos_token": "<s>",         "eos_...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ... backend.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)     backend.decoder = decoders.ByteLevel()...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `apply_weight_mapping`

Occurrences: 2

Context: ...)} parameters")     return main_config_dict   def apply_weight_mapping(state_dict: dict[str, torch.Tensor]) -> dict[str,...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...import argparse import json import logging import os from typing ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...024),         "model_input_names": ["input_ids", "attention_mask"],         "add_bos_token": True,         "add_eo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 1

Context: ...n.",         ".feed_forward.": ".mlp.",         ".attention_norm.": ".input_layernorm.",         ".ffn_norm.": ".p...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `attn_bias_type`

Occurrences: 2

Context: ...y_model_params.get("attn_impl", "sdpa"),         "attn_bias_type": entropy_model_params.get("attn_bias_type", "cau...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `attn_impl`

Occurrences: 2

Context: ...model_params.get("rope_theta", 10000.0),         "attn_impl": entropy_model_params.get("attn_impl", "sdpa"), ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `blt_converted`

Occurrences: 1

Context: ...output_dir",         type=str,         default="./blt_converted",     )     parser.add_argument(         "--confi...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...n": True,         "add_eos_token": True,         "bos_token": "<s>",         "eos_token": "</s>",         "pa...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `byte_encoder`

Occurrences: 2

Context: ...son(output_dir: str, config: dict[str, Any]):     byte_encoder = bytes_to_unicode()      vocab: dict[str, int] =...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `byte_val`

Occurrences: 2

Context: ... 2     vocab["<pad>"] = 3      offset = 4     for byte_val, unicode_char in byte_encoder.items():         vo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...t from transformers.convert_slow_tokenizer import bytes_to_unicode from transformers.utils import logging as transfo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cache_dir`

Occurrences: 12

Context: ...g.json",     weights_name: str = "model.bin",     cache_dir: Optional[str] = None,     push_to_hub_repo: Opti...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...to_hub(     local_dir: str,     repo_id: str,     commit_message: str = "Upload converted Blt model",     private:...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `component_mappings`

Occurrences: 2

Context: ...r, torch.Tensor]) -> dict[str, torch.Tensor]:     component_mappings = {         ".attention.": ".self_attn.",        ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `config_name`

Occurrences: 5

Context: ...fied(     model_id: str,     output_dir: str,     config_name: str = "config.json",     weights_name: str = "mo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 6

Context: ...g.set_verbosity_info()   def merge_configurations(config_path: str, entropy_params_path: str) -> dict[str, Any]...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `continuing_subword_prefix`

Occurrences: 1

Context: ... = Tokenizer(         BPE(vocab=vocab, merges=[], continuing_subword_prefix="", end_of_word_suffix="", fuse_unk=False)     ) ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `convert_hash_embeddings_to_fused`

Occurrences: 2

Context: ...ew_key] = tensor      return new_state_dict   def convert_hash_embeddings_to_fused(     unified_weights: dict[str, torch.Tensor], co...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `convert_hf_blt_to_unified`

Occurrences: 2

Context: ...d to push model to Hub: {e}")         raise   def convert_hf_blt_to_unified(     model_id: str,     output_dir: str,     conf...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ... import PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import bytes_to_unicode from transformers.utils i...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `create_tokenizer_config`

Occurrences: 2

Context: ...refixed_weights      return unified_weights   def create_tokenizer_config(output_dir: str, config: dict[str, Any]):     tok...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `create_tokenizer_json`

Occurrences: 2

Context: ...   json.dump(tokenizer_config, f, indent=2)   def create_tokenizer_json(output_dir: str, config: dict[str, Any]):     byt...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cross_attn_all_layers`

Occurrences: 2

Context: ...: unified_config.get("vocab_size", 256),         "cross_attn_all_layers": unified_config.get("cross_attn_all_layers_encod...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cross_attn_all_layers_decoder`

Occurrences: 1

Context: ...     "cross_attn_all_layers": unified_config.get("cross_attn_all_layers_decoder", False),         "cross_attn_k": unified_config....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cross_attn_all_layers_encoder`

Occurrences: 1

Context: ...     "cross_attn_all_layers": unified_config.get("cross_attn_all_layers_encoder", False),         "cross_attn_k": unified_config....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cross_attn_k`

Occurrences: 6

Context: ..."cross_attn_all_layers_encoder", False),         "cross_attn_k": unified_config.get("cross_attn_k", 2),         ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cross_attn_norm_kv`

Occurrences: 1

Context: ...     ".cross_attn_norm_q.": ".q_norm.",         ".cross_attn_norm_kv.": ".k_norm.",         ".w1.": ".gate_proj.",    ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `cross_attn_norm_q`

Occurrences: 1

Context: ...  ".tok_embeddings.": ".embed_tokens.",         ".cross_attn_norm_q.": ".q_norm.",         ".cross_attn_norm_kv.": "....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...ultiple_of - 1) // decoder_multiple_of     )      decoder_config = {         "vocab_size": unified_config.get("voc...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `decoder_hidden_size`

Occurrences: 3

Context: ...iate_size,     }      # Create decoder config     decoder_hidden_size = unified_config.get("dim_local_decoder", 1024)  ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 2

Context: ...e_of = unified_config.get("multiple_of", 256)     decoder_intermediate_size = decoder_multiple_of * (         (int(8 * decode...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `decoder_lm_head_key`

Occurrences: 3

Context: ...ghts = apply_weight_mapping(unified_weights)      decoder_lm_head_key = "local_decoder.lm_head.weight"     top_lm_head_...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `decoder_multiple_of`

Occurrences: 4

Context: ...unified_config.get("dim_local_decoder", 1024)     decoder_multiple_of = unified_config.get("multiple_of", 256)     deco...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `dim_global`

Occurrences: 3

Context: ...        "hidden_size_global": unified_config.get("dim_global", 2048),         "pm_size": unified_config.get("p...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `dim_local_decoder`

Occurrences: 1

Context: ...fig     decoder_hidden_size = unified_config.get("dim_local_decoder", 1024)     decoder_multiple_of = unified_config....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `dim_local_encoder`

Occurrences: 1

Context: ...fig     encoder_hidden_size = unified_config.get("dim_local_encoder", 1024)     encoder_multiple_of = unified_config....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...         ".w1.": ".gate_proj.",         ".w2.": ".down_proj.",         ".w3.": ".up_proj.",         ".wq.": "...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ention_layernorm.",         ".tok_embeddings.": ".embed_tokens.",         ".cross_attn_norm_q.": ".q_norm.",    ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_config`

Occurrences: 4

Context: ...ultiple_of - 1) // encoder_multiple_of     )      encoder_config = {         "vocab_size": unified_config.get("voc...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_hash_byte_group_nb_functions`

Occurrences: 3

Context: ..."encoder_hash_byte_group_vocab", 30000),         "encoder_hash_byte_group_nb_functions": unified_config.get("encoder_hash_byte_group_nb_...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_hash_byte_group_size`

Occurrences: 3

Context: ...: unified_config.get("cross_attn_k", 2),         "encoder_hash_byte_group_size": unified_config.get("encoder_hash_byte_group_siz...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_hash_byte_group_vocab`

Occurrences: 3

Context: ...fig.get("encoder_hash_byte_group_size"),         "encoder_hash_byte_group_vocab": unified_config.get("encoder_hash_byte_group_voc...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_hash_tok_embedding`

Occurrences: 2

Context: ...    for key in unified_weights.keys()         if "encoder_hash_tok_embedding." in key and ".weight" in key and key.split(".")[...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_hidden_size`

Occurrences: 3

Context: ...iate_size,     }      # Create encoder config     encoder_hidden_size = unified_config.get("dim_local_encoder", 1024)  ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_intermediate_size`

Occurrences: 2

Context: ...e_of = unified_config.get("multiple_of", 256)     encoder_intermediate_size = encoder_multiple_of * (         (int(8 * encode...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `encoder_multiple_of`

Occurrences: 4

Context: ...unified_config.get("dim_local_encoder", 1024)     encoder_multiple_of = unified_config.get("multiple_of", 256)     enco...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `end_idx`

Occurrences: 3

Context: ...keys):         start_idx = i * vocab_size         end_idx = (i + 1) * vocab_size         fused_weight[start...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `end_of_word_suffix`

Occurrences: 1

Context: ...b=vocab, merges=[], continuing_subword_prefix="", end_of_word_suffix="", fuse_unk=False)     )     backend.pre_tokeniz...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `entropy_data`

Occurrences: 3

Context: ...with open(entropy_params_path, "r") as f:         entropy_data = json.load(f)      entropy_model_params = entrop...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `entropy_model`

Occurrences: 3

Context: ...(f)      entropy_model_params = entropy_data.get("entropy_model", {})     patcher_args = entropy_data.get("data",...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `entropy_model_params`

Occurrences: 14

Context: ...") as f:         entropy_data = json.load(f)      entropy_model_params = entropy_data.get("entropy_model", {})     patch...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `entropy_params_path`

Occurrences: 4

Context: ...fo()   def merge_configurations(config_path: str, entropy_params_path: str) -> dict[str, Any]:     logger.info("Merging...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `entropy_weights`

Occurrences: 8

Context: ...:     main_weights = load_file(weights_path)      entropy_weights = torch.load(entropy_weights_path, map_location="...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `entropy_weights_path`

Occurrences: 4

Context: ...ed_weights   def merge_weights(weights_path: str, entropy_weights_path: str) -> dict[str, torch.Tensor]:     main_weight...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...oken": True,         "bos_token": "<s>",         "eos_token": "</s>",         "pad_token": "<pad>",         "...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...hts, unified_config)      os.makedirs(output_dir, exist_ok=True)      config_path = os.path.join(output_dir,...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ...{         ".attention.": ".self_attn.",         ".feed_forward.": ".mlp.",         ".attention_norm.": ".input_l...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 1

Context: ....attention_norm.": ".input_layernorm.",         ".ffn_norm.": ".post_attention_layernorm.",         ".tok_em...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...None:     try:         upload_folder(             folder_path=local_dir,             repo_id=repo_id,          ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...uggingFace Hub format to unified format",         formatter_class=argparse.RawDescriptionHelpFormatter,     )      ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `fuse_unk`

Occurrences: 1

Context: ...tinuing_subword_prefix="", end_of_word_suffix="", fuse_unk=False)     )     backend.pre_tokenizer = pre_toke...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `fused_key`

Occurrences: 2

Context: ..._idx}")         del unified_weights[old_key]      fused_key = "model.encoder_hash_tok_embedding.weight"     u...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `fused_weight`

Occurrences: 3

Context: ...ncoder_config", {}).get("hidden_size", 1024)      fused_weight = torch.zeros(vocab_size * num_embeddings, hidden...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...oss_attn_norm_kv.": ".k_norm.",         ".w1.": ".gate_proj.",         ".w2.": ".down_proj.",         ".w3.":...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers_logging   logger = transformers_logging.get_logger(__name__) transformers_logging.set_verbosity_info...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `global_config`

Occurrences: 3

Context: ...multiple_of - 1) // global_multiple_of     )      global_config = {         "hidden_size": global_hidden_size,   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `global_hidden_size`

Occurrences: 3

Context: ...    }      # Create global transformer config     global_hidden_size = unified_config.get("dim_global", 2048)     glob...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `global_intermediate_size`

Occurrences: 2

Context: ...e_of = unified_config.get("multiple_of", 256)     global_intermediate_size = global_multiple_of * (         (int(8 * global_...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `global_multiple_of`

Occurrences: 4

Context: ...size = unified_config.get("dim_global", 2048)     global_multiple_of = unified_config.get("multiple_of", 256)     glob...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 5

Context: ...ptional  import torch from huggingface_hub import hf_hub_download, upload_folder from safetensors.torch import load...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hf_token`

Occurrences: 1

Context: ..."--hub_token",         type=str,         default="hf_token",     )      args = parser.parse_args()      tran...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...e_parameters": {"rope_type": "default"},         "hidden_act": unified_config.get("hidden_act", "silu"),      ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...py_model_params.get("vocab_size", 256)),         "hidden_size": patcher_hidden_size,         "num_hidden_layers...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hidden_size_global`

Occurrences: 2

Context: ...: unified_config.get("cross_attn_k", 2),         "hidden_size_global": unified_config.get("dim_global", 2048),        ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hub_private`

Occurrences: 5

Context: ...,     push_to_hub_repo: Optional[str] = None,     hub_private: bool = False,     hub_token: Optional[str] = Non...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `hub_token`

Occurrences: 5

Context: ...l[str] = None,     hub_private: bool = False,     hub_token: Optional[str] = None, ) -> None:     # Download ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...om typing import Any, Optional  import torch from huggingface_hub import hf_hub_download, upload_folder from safete...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ax_seqlen", 1024),         "model_input_names": ["input_ids", "attention_mask"],         "add_bos_token": Tru...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...forward.": ".mlp.",         ".attention_norm.": ".input_layernorm.",         ".ffn_norm.": ".post_attention_layerno...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._params.get("attn_bias_type", "causal"),         "intermediate_size": patcher_intermediate_size,     }      # Create ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `json`

Occurrences: 12

Context: ...import argparse import json import logging import os from typing import Any, ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ....": ".q_norm.",         ".cross_attn_norm_kv.": ".k_norm.",         ".w1.": ".gate_proj.",         ".w2.":...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ....",         ".wq.": ".q_proj.",         ".wk.": ".k_proj.",         ".wv.": ".v_proj.",         ".wo.": "....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...        ".wo.": ".o_proj.",         ".output.": ".lm_head.",     }      new_state_dict = {}      for old_ke...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...load, upload_folder from safetensors.torch import load_file, save_file from tokenizers import Tokenizer, deco...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `local_decoder`

Occurrences: 1

Context: ...ping(unified_weights)      decoder_lm_head_key = "local_decoder.lm_head.weight"     top_lm_head_key = "lm_head.we...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `local_dir`

Occurrences: 3

Context: ..._dir, 'tokenizer.json')}")   def push_to_hub(     local_dir: str,     repo_id: str,     commit_message: str =...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `logging`

Occurrences: 4

Context: ...import argparse import json import logging import os from typing import Any, Optional  impor...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `main_config`

Occurrences: 2

Context: ...")      with open(config_path, "r") as f:         main_config = json.load(f)      with open(entropy_params_path...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `main_config_dict`

Occurrences: 4

Context: ... }      # Create main config with sub-configs     main_config_dict = {         "model_type": "blt",         "vocab_s...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `main_weights`

Occurrences: 2

Context: ...eights_path: str) -> dict[str, torch.Tensor]:     main_weights = load_file(weights_path)      entropy_weights = ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...ntropy_weights = torch.load(entropy_weights_path, map_location="cpu", weights_only=True)      if "model" in entr...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `max_encoder_seq_length`

Occurrences: 2

Context: ...   "max_position_embeddings": unified_config.get("max_encoder_seq_length")         or unified_config.get("max_seqlen", 102...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `max_patch_length`

Occurrences: 2

Context: ... patcher_args.get("threshold_add", 0.0),         "max_patch_length": patcher_args.get("max_patch_length"),         "...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...v_heads") is not None         else None,         "max_position_embeddings": int(entropy_model_params.get("max_seqlen", 1024...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `max_seqlen`

Occurrences: 7

Context: ... in ["vocab_size", "dim", "n_layers", "n_heads", "max_seqlen"]:         if key in unified_config and not isins...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `merge_configurations`

Occurrences: 2

Context: ...) transformers_logging.set_verbosity_info()   def merge_configurations(config_path: str, entropy_params_path: str) -> di...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `merge_weights`

Occurrences: 2

Context: ... = fused_weight      return unified_weights   def merge_weights(weights_path: str, entropy_weights_path: str) -> ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 8

Context: ...       raise   def convert_hf_blt_to_unified(     model_id: str,     output_dir: str,     config_name: str =...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...length": config.get("max_seqlen", 1024),         "model_input_names": ["input_ids", "attention_mask"],         "add_b...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ab_size": config.get("vocab_size", 256),         "model_max_length": config.get("max_seqlen", 1024),         "model_...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ith sub-configs     main_config_dict = {         "model_type": "blt",         "vocab_size": unified_config.get...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 4

Context: ...tcher_multiple_of = int(entropy_model_params.get("multiple_of", 256))     patcher_intermediate_size = patcher_m...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 2

Context: ...    for key in ["vocab_size", "dim", "n_layers", "n_heads", "max_seqlen"]:         if key in unified_config...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_heads_global`

Occurrences: 1

Context: ...       "num_attention_heads": unified_config.get("n_heads_global", 16),         "num_key_value_heads": unified_con...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_heads_local_decoder`

Occurrences: 1

Context: ...       "num_attention_heads": unified_config.get("n_heads_local_decoder", 16),         "num_key_value_heads": unified_con...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_heads_local_encoder`

Occurrences: 1

Context: ...       "num_attention_heads": unified_config.get("n_heads_local_encoder", 16),         "num_key_value_heads": unified_con...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 4

Context: ...m_key_value_heads": int(entropy_model_params.get("n_kv_heads"))         if entropy_model_params.get("n_kv_head...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_kv_heads_global`

Occurrences: 1

Context: ...       "num_key_value_heads": unified_config.get("n_kv_heads_global"),         "num_hidden_layers": unified_config.ge...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...()["args"]      for key in ["vocab_size", "dim", "n_layers", "n_heads", "max_seqlen"]:         if key in uni...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_layers_global`

Occurrences: 1

Context: ...         "num_hidden_layers": unified_config.get("n_layers_global", 25),         "norm_eps": unified_config.get("no...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_layers_local_decoder`

Occurrences: 1

Context: ...         "num_hidden_layers": unified_config.get("n_layers_local_decoder", 9),         "norm_eps": unified_config.get("nor...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `n_layers_local_encoder`

Occurrences: 1

Context: ...         "num_hidden_layers": unified_config.get("n_layers_local_encoder", 1),         "norm_eps": unified_config.get("nor...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ...or old_key, tensor in state_dict.items():         new_key = old_key          for old_pattern, new_pattern i...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `new_pattern`

Occurrences: 2

Context: ...      new_key = old_key          for old_pattern, new_pattern in component_mappings.items():             if old...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...oj.",         ".output.": ".lm_head.",     }      new_state_dict = {}      for old_key, tensor in state_dict.items...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 8

Context: ...y_model_params.get("max_seqlen", 1024)),         "norm_eps": entropy_model_params.get("norm_eps", 1e-5),    ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ntropy_model_params.get("n_layers", 8)),         "num_attention_heads": int(entropy_model_params.get("n_heads", 8)),   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ...n key and key.split(".")[-2].isdigit()     ]      num_embeddings = config.get("encoder_hash_byte_group_nb_function...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...     "hidden_size": patcher_hidden_size,         "num_hidden_layers": int(entropy_model_params.get("n_layers", 8)),  ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...entropy_model_params.get("n_heads", 8)),         "num_key_value_heads": int(entropy_model_params.get("n_kv_heads"))    ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ....",         ".wv.": ".v_proj.",         ".wo.": ".o_proj.",         ".output.": ".lm_head.",     }      ne...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 6

Context: ...m_head.",     }      new_state_dict = {}      for old_key, tensor in state_dict.items():         new_key = ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `old_pattern`

Occurrences: 3

Context: ...t.items():         new_key = old_key          for old_pattern, new_pattern in component_mappings.items():      ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `original_keys_format`

Occurrences: 2

Context: ...ist hash embeddings to nn.embedding format"""     original_keys_format = [         key         for key in unified_weight...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 17

Context: ...urn unified_weights   def create_tokenizer_config(output_dir: str, config: dict[str, Any]):     tokenizer_conf...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...en": "<s>",         "eos_token": "</s>",         "pad_token": "<pad>",         "unk_token": "<unk>",     }   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...     default="hf_token",     )      args = parser.parse_args()      transformers_logging.set_verbosity_debug()...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patch_in_forward`

Occurrences: 1

Context: ... unified_config.get("max_seqlen", 1024),         "patch_in_forward": True,         "realtime_patching": True,       ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...ified_config[key] = int(unified_config[key])      patch_size = patcher_args.get("patch_size", 8)     if isinst...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patcher_args`

Occurrences: 9

Context: ...arams = entropy_data.get("entropy_model", {})     patcher_args = entropy_data.get("data", {}).get("patcher_args"...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patcher_config`

Occurrences: 3

Context: ...ultiple_of - 1) // patcher_multiple_of     )      patcher_config = {         "vocab_size": int(entropy_model_param...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patcher_hidden_size`

Occurrences: 3

Context: ... int(patch_size)      # Create patcher config     patcher_hidden_size = int(entropy_model_params.get("dim", 512))     p...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patcher_intermediate_size`

Occurrences: 2

Context: ...entropy_model_params.get("multiple_of", 256))     patcher_intermediate_size = patcher_multiple_of * (         (int(8 * patche...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patcher_key`

Occurrences: 2

Context: ...r key, tensor in entropy_weights.items():         patcher_key = f"patcher.{key}"         unified_weights[patche...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patcher_multiple_of`

Occurrences: 4

Context: ...e = int(entropy_model_params.get("dim", 512))     patcher_multiple_of = int(entropy_model_params.get("multiple_of", 256...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patching_batch_size`

Occurrences: 2

Context: ...": patcher_args.get("max_patch_length"),         "patching_batch_size": patcher_args.get("patching_batch_size", 1),    ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patching_device`

Occurrences: 2

Context: ...cher_args.get("patching_batch_size", 1),         "patching_device": patcher_args.get("patching_device", "cuda"),   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patching_mode`

Occurrences: 1

Context: ...True,         "realtime_patching": True,         "patching_mode": "entropy",         "patch_size": patch_size,   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patching_threshold`

Occurrences: 1

Context: ...ropy",         "patch_size": patch_size,         "patching_threshold": patcher_args.get("threshold", 0.5),         "pa...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `patching_threshold_add`

Occurrences: 1

Context: ...ld": patcher_args.get("threshold", 0.5),         "patching_threshold_add": patcher_args.get("threshold_add", 0.0),        ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `pm_size`

Occurrences: 4

Context: ... unified_config.get("dim_global", 2048),         "pm_size": unified_config.get("pm_size", 0),         "hidd...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...m.": ".input_layernorm.",         ".ffn_norm.": ".post_attention_layernorm.",         ".tok_embeddings.": ".embed_tokens.", ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ... bos = config.get("bos_token", "<s>")     backend.post_processor = processors.TemplateProcessing(         single=f...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ...word_suffix="", fuse_unk=False)     )     backend.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `pre_tokenizers`

Occurrences: 2

Context: ..._file from tokenizers import Tokenizer, decoders, pre_tokenizers, processors from tokenizers.models import BPE  fr...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `prefixed_weights`

Occurrences: 5

Context: ...    del unified_weights[decoder_lm_head_key]      prefixed_weights = {}     for key, tensor in unified_weights.items...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ....path.join(output_dir, 'tokenizer.json')}")   def push_to_hub(     local_dir: str,     repo_id: str,     commit...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `push_to_hub_repo`

Occurrences: 4

Context: ...el.bin",     cache_dir: Optional[str] = None,     push_to_hub_repo: Optional[str] = None,     hub_private: bool = Fa...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ....embed_tokens.",         ".cross_attn_norm_q.": ".q_norm.",         ".cross_attn_norm_kv.": ".k_norm.",   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...",         ".w3.": ".up_proj.",         ".wq.": ".q_proj.",         ".wk.": ".k_proj.",         ".wv.": "....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `realtime_patching`

Occurrences: 1

Context: ...1024),         "patch_in_forward": True,         "realtime_patching": True,         "patching_mode": "entropy",      ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 9

Context: ...n')}")   def push_to_hub(     local_dir: str,     repo_id: str,     commit_message: str = "Upload converted...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...       commit_message=commit_message,             repo_type="model",             token=token,         )      ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...ified_config.get("rope_theta", 10000.0),         "rope_parameters": {"rope_type": "default"},         "hidden_act":...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 8

Context: ...ntropy_model_params.get("dropout", 0.0),         "rope_theta": entropy_model_params.get("rope_theta", 10000.0)...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 3

Context: ...pe_theta", 10000.0),         "rope_parameters": {"rope_type": "default"},         "hidden_act": unified_confi...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...ce_hub import hf_hub_download, upload_folder from safetensors.torch import load_file, save_file from tokenizers impor...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `save_file`

Occurrences: 2

Context: ...d_folder from safetensors.torch import load_file, save_file from tokenizers import Tokenizer, decoders, pre_t...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...config.get("add_eos_token", True))      tokenizer.save_pretrained(output_dir)     logger.info(f"Saved tokenizer.jso...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...  component_mappings = {         ".attention.": ".self_attn.",         ".feed_forward.": ".mlp.",         ".a...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `set_verbosity_debug`

Occurrences: 1

Context: ...s = parser.parse_args()      transformers_logging.set_verbosity_debug()     logging.basicConfig(level=logging.DEBUG)   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...logging.get_logger(__name__) transformers_logging.set_verbosity_info()   def merge_configurations(config_path: str, en...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `sorted_keys`

Occurrences: 2

Context: ...os(vocab_size * num_embeddings, hidden_size)      sorted_keys = sorted(original_keys_format, key=lambda k: int(...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...$A:0",         pair=f"{bos}:0 $A:0 $B:1",         special_tokens=[(bos, 1)],     )      tokenizer = PreTrainedToke...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `start_idx`

Occurrences: 3

Context: ...for i, old_key in enumerate(sorted_keys):         start_idx = i * vocab_size         end_idx = (i + 1) * voca...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...eturn main_config_dict   def apply_weight_mapping(state_dict: dict[str, torch.Tensor]) -> dict[str, torch.Tens...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ....add_argument(         "--debug",         action="store_true",         default=True,     )     parser.add_argu...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `threshold_add`

Occurrences: 1

Context: ...      "patching_threshold_add": patcher_args.get("threshold_add", 0.0),         "max_patch_length": patcher_args....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...fig": global_config,     }      main_config_dict["tie_word_embeddings"] = False      logger.info(f"Merged configuration...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...n_norm.": ".post_attention_layernorm.",         ".tok_embeddings.": ".embed_tokens.",         ".cross_attn_norm_q....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...ict[str, Any]):     tokenizer_config = {         "tokenizer_class": "PreTrainedTokenizerFast",         "vocab_size"...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 3

Context: ...fig(output_dir: str, config: dict[str, Any]):     tokenizer_config = {         "tokenizer_class": "PreTrainedTokeniz...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ...     tokenizer = PreTrainedTokenizerFast(         tokenizer_object=backend,         bos_token=config.get("bos_token"...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 2

Context: ..."<pad>",         "unk_token": "<unk>",     }      tokenizer_path = os.path.join(output_dir, "tokenizer_config.json...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...afetensors.torch import load_file, save_file from tokenizers import Tokenizer, decoders, pre_tokenizers, proce...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `tokenizers.models`

Occurrences: 1

Context: ...enizer, decoders, pre_tokenizers, processors from tokenizers.models import BPE  from transformers import PreTrainedTo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `top_lm_head_key`

Occurrences: 3

Context: ..._lm_head_key = "local_decoder.lm_head.weight"     top_lm_head_key = "lm_head.weight"     unified_weights[top_lm_hea...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...mport os from typing import Any, Optional  import torch from huggingface_hub import hf_hub_download, uplo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rocessors from tokenizers.models import BPE  from transformers import PreTrainedTokenizerFast from transformers....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ... transformers import PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import bytes_to_unicode from transformers.utils i...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nvert_slow_tokenizer import bytes_to_unicode from transformers.utils import logging as transformers_logging   logger =...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `transformers_logging`

Occurrences: 4

Context: ...unicode from transformers.utils import logging as transformers_logging   logger = transformers_logging.get_logger(__name...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rgparse import json import logging import os from typing import Any, Optional  import torch from huggingfa...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `unicode_char`

Occurrences: 2

Context: ...ab["<pad>"] = 3      offset = 4     for byte_val, unicode_char in byte_encoder.items():         vocab[unicode_ch...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `unified_config`

Occurrences: 61

Context: ...data.get("data", {}).get("patcher_args", {})      unified_config = main_config.copy()["args"]      for key in ["vo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `unified_weights`

Occurrences: 20

Context: ..._dict   def convert_hash_embeddings_to_fused(     unified_weights: dict[str, torch.Tensor], config: dict[str, Any] ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...": "</s>",         "pad_token": "<pad>",         "unk_token": "<unk>",     }      tokenizer_path = os.path.jo...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...         ".w2.": ".down_proj.",         ".w3.": ".up_proj.",         ".wq.": ".q_proj.",         ".wk.": "....

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...orch from huggingface_hub import hf_hub_download, upload_folder from safetensors.torch import load_file, save_fil...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ....",         ".wk.": ".k_proj.",         ".wv.": ".v_proj.",         ".wo.": ".o_proj.",         ".output."...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 15

Context: ...ig = main_config.copy()["args"]      for key in ["vocab_size", "dim", "n_layers", "n_heads", "max_seqlen"]:   ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `weights_name`

Occurrences: 8

Context: ...r: str,     config_name: str = "config.json",     weights_name: str = "model.bin",     cache_dir: Optional[str] ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...ch.load(entropy_weights_path, map_location="cpu", weights_only=True)      if "model" in entropy_weights:        ...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

### `weights_path`

Occurrences: 6

Context: ...t      return unified_weights   def merge_weights(weights_path: str, entropy_weights_path: str) -> dict[str, tor...

[View in documentation](convert_blt_weights_to_hf.py_docs.md)

