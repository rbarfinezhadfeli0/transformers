# Keywords: convert_gemma3_weights.py

**File**: `src/transformers/models/gemma3/convert_gemma3_weights.py`
**Keywords extracted**: 190

---

## Keyword Index

### `BitextMining`

Occurrences: 1

Context: ... "document": "title: none | text: ",             "BitextMining": "task: search result | query: ",             "C...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `EmbeddingGemma`

Occurrences: 1

Context: ...== _VARIANT_EMBEDDINGGEMMA:                     # EmbeddingGemma only the Gemma3TextModel instead of an LLM of VLM...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `GemmaTokenizer`

Occurrences: 1

Context: ...e_pretrained(output_path)     logging.info("Saved GemmaTokenizer for %s to %s", variant, output_path)      if _INC...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 2

Context: ...r,     Gemma3TextConfig,     Gemma3TextModel,     GemmaTokenizerFast,     GenerationConfig,     SiglipVisionConfig, ) ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...     Gemma3TextModel,     GemmaTokenizerFast,     GenerationConfig,     SiglipVisionConfig, ) from transformers.imag...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `InstructionRetrieval`

Occurrences: 1

Context: ...": "task: classification | query: ",             "InstructionRetrieval": "task: code retrieval | query: ",             "...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...e_vision_encoder """  from collections.abc import Iterator, Sequence from typing import Any, Optional  impor...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...idx}"          if encoder_block_path.startswith("/LayerNorm"):             normalized_path += ".layer_norm1" ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `MultilabelClassification`

Occurrences: 1

Context: ...": "task: code retrieval | query: ",             "MultilabelClassification": "task: classification | query: ",             "...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `Orbax`

Occurrences: 4

Context: ...icense.  r"""Utility to convert Gemma models from Orbax to HF Transformers checkpoint.  python src/transf...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...ionConfig, ) from transformers.image_utils import PILImageResampling   # ==== Internal Constants and Classes ====   _C...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `PairClassification`

Occurrences: 1

Context: ...": "task: classification | query: ",             "PairClassification": "task: sentence similarity | query: ",         ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `PyTreeCheckpointer`

Occurrences: 1

Context: ...converts it to HF tree."""     checkpointer = obc.PyTreeCheckpointer()     ckpt = checkpointer.restore(checkpoint_path...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ound loading"         " the weights will throw a `RuntimeError`."     ), )  _OUTPUT_PATH = flags.DEFINE_string( ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `SafeTensors`

Occurrences: 1

Context: ...     logging.info(         "Saved Gemma 3 (%s) to SafeTensors in %s using %s",         variant,         output_...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...er_path",     default=None,     help="Path to the SentencePiece model file.",     required=True, )  _VARIANT = fl...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `SentenceTransformer`

Occurrences: 2

Context: ...GGEMMA:         from sentence_transformers import SentenceTransformer, models          # TODO: Support Retrieval tasks ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `SentenceTransformers`

Occurrences: 2

Context: ...             # defers final model construction to SentenceTransformers, so the "model." portion of the path             ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...    GemmaTokenizerFast,     GenerationConfig,     SiglipVisionConfig, ) from transformers.image_utils import PILImageR...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...weights = weights         else:             raise ValueError(f"Unexpected member, `{prop}`, for path `{path}`....

[View in documentation](convert_gemma3_weights.py_docs.md)

### `absl`

Occurrences: 1

Context: ... import numpy as np import torch import tree from absl import app, flags, logging from orbax import chec...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...Sequence from typing import Any, Optional  import accelerate import numpy as np import torch import tree from ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...nse = models.Dense(in_size, out_size, bias=False, activation_function=None)             dense.linear.weight.data = torc...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...nizerFast(         _TOKENIZER_PATH.value,         add_bos_token=True,         add_eos_token=variant == _VARIANT_E...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ...R_PATH.value,         add_bos_token=True,         add_eos_token=variant == _VARIANT_EMBEDDINGGEMMA,         paddi...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...    {{ '<end_of_turn>\n' }} {%- endfor -%} {%- if add_generation_prompt -%}     {{'<start_of_turn>model\n'}} {%- endif -%...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...u_pytorch_tanh",     "layer_norm_eps": 1e-6,     "attention_dropout": 0.0,     "vision_use_head": False, }  _VARIANT_...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `attn_head_dim`

Occurrences: 3

Context: ...] = []     converted_weights: list[Any] = []      attn_head_dim = config.num_attention_heads * config.head_dim   ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 4

Context: ...         rope_local_base_freq=10_000,             attn_logit_softcapping=None,             query_pre_attn_scalar=256,     ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `attn_vec_einsum`

Occurrences: 1

Context: ...yers.{layer_idx}"          if path.endswith("attn/attn_vec_einsum"):             converted_paths = [f"{base_path}.s...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `base_path`

Occurrences: 14

Context: ...der_block_path[next_path_separator_idx:]          base_path = f"model.language_model.layers.{layer_idx}"     ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...oft_token>",  # Should be ID=262_144             "boi_token": "<start_of_image>",  # Should be ID=255_999    ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...nstants and Classes ====   _CHAT_TEMPLATE = """{{ bos_token }} {%- if messages[0]['role'] == 'system' -%}    ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...        pad_token_id=config.pad_token_id,         bos_token_id=config.bos_token_id,         eos_token_id=config....

[View in documentation](convert_gemma3_weights.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...        eos_token_id=config.eos_token_id,         cache_implementation="hybrid",         temperature=1.0,         do_sam...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...age>",  # Should be ID=256_000         },         chat_template=get_chat_template(),     )     tokenizer.save_pre...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `chat_template_path`

Occurrences: 1

Context: ...AT_TEMPLATE_PATH = flags.DEFINE_string(     name="chat_template_path",     default=None,     help="Path to the chat te...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...onvert Gemma models from Orbax to HF Transformers checkpoint.  python src/transformers/models/gemma3/convert_g...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...er/gemma3_cleaned_262144_v2.spiece.model" \     --checkpoint_path="$HOME/gemma3/gemma3_4b_pt_orbax/" \     --output...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...etensors/"     --include_vision_encoder """  from collections.abc import Iterator, Sequence from typing import Any,...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `convert`

Occurrences: 4

Context: ... # limitations under the License.  r"""Utility to convert Gemma models from Orbax to HF Transformers checkp...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `convert_siglip_weight`

Occurrences: 2

Context: ... return f.read()      return _CHAT_TEMPLATE   def convert_siglip_weight(     config: SiglipVisionConfig,     paths: Seque...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `convert_transformer_weights`

Occurrences: 2

Context: ...    return normalized_path, updated_weights   def convert_transformer_weights(     config: Gemma3TextConfig,     paths: Sequenc...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `converted_paths`

Occurrences: 19

Context: ...path[_TRANSFORMER_POST_TRAINING_PREFIX_LEN:]      converted_paths: list[str] = []     converted_weights: list[Any] ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `converted_weights`

Occurrences: 19

Context: ...IX_LEN:]      converted_paths: list[str] = []     converted_weights: list[Any] = []      attn_head_dim = config.num_a...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `decoder_block_offset`

Occurrences: 2

Context: ...t = path.find(_TRANSFORMER_DECODER_BLOCK)         decoder_block_offset = decoder_block_start + _TRANSFORMER_DECODER_BLOC...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `decoder_block_path`

Occurrences: 5

Context: ...ck_start + _TRANSFORMER_DECODER_BLOCK_LEN         decoder_block_path = path[decoder_block_offset:]         next_path_s...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `decoder_block_start`

Occurrences: 2

Context: ... elif _TRANSFORMER_DECODER_BLOCK in path:         decoder_block_start = path.find(_TRANSFORMER_DECODER_BLOCK)         d...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tation="hybrid",         temperature=1.0,         do_sample=True,         top_k=64,         top_p=0.95,     )...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...             converted_paths = [f"{base_path}.mlp.down_proj.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...         converted_paths = ["model.language_model.embed_tokens.weight"]              if _INCLUDE_VISION_ENCODER....

[View in documentation](convert_gemma3_weights.py_docs.md)

### `encoder_block_path`

Occurrences: 13

Context: ...swith(_SIGLIP_TRANSFORMER_ENCODER_BLOCK):         encoder_block_path = path[_SIGLIP_TRANSFORMER_ENCODER_BLOCK_LEN:]   ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `encoder_norm`

Occurrences: 1

Context: ...= "SigLiPFromPatches_0/siglip_encoder/Transformer/encoder_norm"  _TRANSFORMER_DECODER_BLOCK = "/layer_" _TRANSFO...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...# Should be ID=255_999             "eoi_token": "<end_of_image>",  # Should be ID=256_000         },         cha...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `end_of_turn`

Occurrences: 2

Context: ...alid content type") }}     {%- endif -%}     {{ '<end_of_turn>\n' }} {%- endfor -%} {%- if add_generation_promp...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `enum_values`

Occurrences: 3

Context: ...g point precision (aka dtype) of the model.",     enum_values=_DTYPES, )  _TOKENIZER_PATH = flags.DEFINE_string...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ..._of_image>",  # Should be ID=255_999             "eoi_token": "<end_of_image>",  # Should be ID=256_000      ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ..._of_turn>" as generation stoppers.         config.eos_token_id = [1, 106]      logging.info(         "Converting...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...t == _VARIANT_EMBEDDINGGEMMA else "left",         extra_special_tokens={             "image_token": "<image_soft_token>"...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `final_norm`

Occurrences: 1

Context: ...MBEDDER = "/embedder" _TRANSFORMER_FINAL_NORM = "/final_norm" _TRANSFORMER_POST_TRAINING_PREFIX = "rlx_network...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `first_user_prefix`

Occurrences: 4

Context: ...sages[0]['content'] is string -%}         {%- set first_user_prefix = messages[0]['content'] + '\n\n' -%}     {%- els...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `flatten_with_path`

Occurrences: 1

Context: ...tr, torch.Tensor] = {}     orbax_tree_flat = tree.flatten_with_path(ckpt)      def update_tree(path: str, weights: np...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...rch.dtype) -> None:         hf_tree[path] = torch.from_numpy(weights.astype("float32")).type(target_dtype)    ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ...4,             rope_parameters={                 "full_attention": {"rope_type": "linear", "factor": 8.0},        ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...erted_paths = [                 f"{base_path}.mlp.gate_proj.weight",                 f"{base_path}.mlp.up_pro...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `gate_proj_weight`

Occurrences: 2

Context: ...h}.mlp.up_proj.weight",             ]             gate_proj_weight, up_proj_weight = weights             converted_w...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `gating_einsum`

Occurrences: 1

Context: ...ights = [weights]         elif path.endswith("mlp/gating_einsum"):             converted_paths = [               ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...e": 896,     "patch_size": 14,     "hidden_act": "gelu_pytorch_tanh",     "layer_norm_eps": 1e-6,     "attention_drop...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...th)         del processor      del tokenizer      generation_config = GenerationConfig(         pad_token_id=config.p...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `get_chat_template`

Occurrences: 2

Context: ... of the model.",     enum_values=_DTYPES, )   def get_chat_template() -> Optional[str]:     if not _INCLUDE_CHAT_TEMP...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...3,             num_key_value_heads=1,             head_dim=256,             max_position_embeddings=1024,   ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `hf_tree`

Occurrences: 8

Context: ... ckpt = checkpointer.restore(checkpoint_path)     hf_tree: dict[str, torch.Tensor] = {}     orbax_tree_flat...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...    "image_size": 896,     "patch_size": 14,     "hidden_act": "gelu_pytorch_tanh",     "layer_norm_eps": 1e-6...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...ER_POST_TRAINING_PREFIX)  _VISION_CONFIG = {     "hidden_size": 1152,     "intermediate_size": 4304,     "num_h...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...or(             image_seq_length=256,             image_mean=(0.5,) * 3,             image_std=(0.5,) * 3,    ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...h)      if _INCLUDE_VISION_ENCODER.value:         image_processor = Gemma3ImageProcessor(             image_seq_len...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...age_processor = Gemma3ImageProcessor(             image_seq_length=256,             image_mean=(0.5,) * 3,          ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...attention_heads": 16,     "num_channels": 3,     "image_size": 896,     "patch_size": 14,     "hidden_act": "g...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_soft_token`

Occurrences: 1

Context: ...tra_special_tokens={             "image_token": "<image_soft_token>",  # Should be ID=262_144             "boi_token...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...6,             image_mean=(0.5,) * 3,             image_std=(0.5,) * 3,             size={"height": 896, "wid...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...eft",         extra_special_tokens={             "image_token": "<image_soft_token>",  # Should be ID=262_144  ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...nfig,     SiglipVisionConfig, ) from transformers.image_utils import PILImageResampling   # ==== Internal Const...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `in_size`

Occurrences: 2

Context: ...inear_weight in st_linears:             out_size, in_size = linear_weight.shape[:2]             dense = mod...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `include_chat_template`

Occurrences: 1

Context: ...LUDE_CHAT_TEMPLATE = flags.DEFINE_bool(     name="include_chat_template", default=False, help="If true, will save the def...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `include_vision_encoder`

Occurrences: 2

Context: ...th="$HOME/gemma3/gemma3_4b_pt_safetensors/"     --include_vision_encoder """  from collections.abc import Iterator, Sequen...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `init_empty_weights`

Occurrences: 1

Context: ... to Hugging Face.", variant)      with accelerate.init_empty_weights():         if variant == _VARIANT_EMBEDDINGGEMMA:...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `input_embedding`

Occurrences: 1

Context: ...swith(_TRANSFORMER_EMBEDDER):         if prop == "input_embedding":             # Tied to language_model.lm_head.we...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.input_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `input_path`

Occurrences: 1

Context: ...p.ndarray]]]:     """Loads Orbax checkpoint from `input_path` and converts it to HF tree."""     checkpointer ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ... _VISION_CONFIG = {     "hidden_size": 1152,     "intermediate_size": 4304,     "num_hidden_layers": 27,     "num_att...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...       converted_paths = [f"{base_path}.self_attn.k_norm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...):                 normalized_path += ".self_attn.k_proj"             elif encoder_block_path.endswith("/o...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `k_proj_weights`

Occurrences: 2

Context: ...lf_attn.v_proj.weight",             ]             k_proj_weights, v_proj_weights = weights             converted_w...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `kv_einsum`

Occurrences: 1

Context: ...ghts = [weights]         elif path.endswith("attn/kv_einsum"):             converted_paths = [               ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `kv_head_dim`

Occurrences: 3

Context: ... config.num_attention_heads * config.head_dim     kv_head_dim = config.num_key_value_heads * config.head_dim   ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `language_model`

Occurrences: 8

Context: ... prop == "input_embedding":             # Tied to language_model.lm_head.weight, assigned at the end.             ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...arator_idx = encoder_block_path.find("/")         layer_idx = encoder_block_path[:next_path_separator_idx]   ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...: 14,     "hidden_act": "gelu_pytorch_tanh",     "layer_norm_eps": 1e-6,     "attention_dropout": 0.0,     "vision...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `linear_weight`

Occurrences: 3

Context: ...els.Normalize()         linears = []          for linear_weight in st_linears:             out_size, in_size = li...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ..._embedding":             # Tied to language_model.lm_head.weight, assigned at the end.             converte...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ... of the path needs to be removed prior to calling load_state_dict().                     path = path.replace("langu...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `loop_messages`

Occurrences: 3

Context: ...text'] + '\n\n' -%}     {%- endif -%}     {%- set loop_messages = messages[1:] -%} {%- else -%}     {%- set first...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...ue_heads=1,             head_dim=256,             max_position_embeddings=1024,             query_pre_attn_scalar=256,     ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `mm_input_embedding_extra`

Occurrences: 1

Context: ...ENCODER.value or prop in ("mm_output_embedding", "mm_input_embedding_extra"):             return zip([], [])         else:  ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `mm_input_projection`

Occurrences: 1

Context: ...   return zip([], [])          if path.endswith("/mm_input_projection"):             converted_paths = ["model.multi_mo...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `mm_input_projection_weight`

Occurrences: 1

Context: ...  converted_paths = ["model.multi_modal_projector.mm_input_projection_weight"]             converted_weights = [weights]      ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `mm_output_embedding`

Occurrences: 1

Context: ...if not _INCLUDE_VISION_ENCODER.value or prop in ("mm_output_embedding", "mm_input_embedding_extra"):             return...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `mm_soft_emb_norm`

Occurrences: 1

Context: ...  converted_paths = ["model.multi_modal_projector.mm_soft_emb_norm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `mm_soft_embedding_norm`

Occurrences: 1

Context: ..._weights = [weights]         elif path.endswith("/mm_soft_embedding_norm"):             converted_paths = ["model.multi_mo...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...ojection"):             converted_paths = ["model.multi_modal_projector.mm_input_projection_weight"]             converte...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...=True)                 new_embeddings = np.random.multivariate_normal(mu, 1e-5 * sigma, size=64)                 weight...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...eddings, rowvar=False, bias=True)                 new_embeddings = np.random.multivariate_normal(mu, 1e-5 * sigma,...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `next_path_separator_idx`

Occurrences: 6

Context: ...h[_SIGLIP_TRANSFORMER_ENCODER_BLOCK_LEN:]         next_path_separator_idx = encoder_block_path.find("/")         layer_idx ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `normalized_path`

Occurrences: 20

Context: ...uple[str, np.ndarray]:     path, prop = paths     normalized_path: str = ""     updated_weights: np.ndarray = None ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...te_size": 4304,     "num_hidden_layers": 27,     "num_attention_heads": 16,     "num_channels": 3,     "image_size": 89...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ..._layers": 27,     "num_attention_heads": 16,     "num_channels": 3,     "image_size": 896,     "patch_size": 14,...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ..._size": 1152,     "intermediate_size": 4304,     "num_hidden_layers": 27,     "num_attention_heads": 16,     "num_cha...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...4,             num_attention_heads=3,             num_key_value_heads=1,             head_dim=256,             max_posi...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `num_linear_layers`

Occurrences: 1

Context: ...M_LINEAR_LAYERS = flags.DEFINE_integer(     name="num_linear_layers",     default=2,     help="Number of linear proje...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ng import Any, Optional  import accelerate import numpy as np import torch import tree from absl import a...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...       converted_paths = [f"{base_path}.self_attn.o_proj.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `orbax`

Occurrences: 1

Context: ...rt tree from absl import app, flags, logging from orbax import checkpoint as obc  from transformers impor...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `orbax_tree_flat`

Occurrences: 3

Context: ...th)     hf_tree: dict[str, torch.Tensor] = {}     orbax_tree_flat = tree.flatten_with_path(ckpt)      def update_tr...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...):                 normalized_path += ".self_attn.out_proj"             elif encoder_block_path.endswith("/q...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `out_size`

Occurrences: 2

Context: ...     for linear_weight in st_linears:             out_size, in_size = linear_weight.shape[:2]             de...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `output_path`

Occurrences: 12

Context: ...t_path="$HOME/gemma3/gemma3_4b_pt_orbax/" \     --output_path="$HOME/gemma3/gemma3_4b_pt_safetensors/"     --in...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...    generation_config = GenerationConfig(         pad_token_id=config.pad_token_id,         bos_token_id=config....

[View in documentation](convert_gemma3_weights.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...token=variant == _VARIANT_EMBEDDINGGEMMA,         padding_side="right" if variant == _VARIANT_EMBEDDINGGEMMA els...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...ized_path = "vision_tower.vision_model.embeddings.patch_embedding.weight"             updated_weights = weights.tra...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...   "num_channels": 3,     "image_size": 896,     "patch_size": 14,     "hidden_act": "gelu_pytorch_tanh",     ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `policy_network`

Occurrences: 1

Context: ..._TRANSFORMER_POST_TRAINING_PREFIX = "rlx_networks/policy_network/" _TRANSFORMER_POST_TRAINING_PREFIX_LEN = len(_TR...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `pooling_mode`

Occurrences: 1

Context: ... = models.Pooling(config.text_config.hidden_size, pooling_mode="mean")         normalize = models.Normalize()   ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...ized_path = "vision_tower.vision_model.embeddings.position_embedding.weight"         updated_weights = weights.reshape...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.post_attention_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `post_attention_norm`

Occurrences: 1

Context: ...[weights.transpose()]         elif path.endswith("post_attention_norm"):             converted_paths = [f"{base_path}.p...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.post_feedforward_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `post_ffw_norm`

Occurrences: 1

Context: ...d_weights = [weights]         elif path.endswith("post_ffw_norm"):             converted_paths = [f"{base_path}.p...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...     normalized_path = "vision_tower.vision_model.post_layernorm.weight"             updated_weights = weights.tra...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `pre_attention_norm`

Occurrences: 1

Context: ...d_weights = [weights]         elif path.endswith("pre_attention_norm"):             converted_paths = [f"{base_path}.i...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 4

Context: ... to avoid bugs we had with Mllama                 pre_expansion_embeddings = weights                 mu = np.mean(pre_expans...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.pre_feedforward_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `pre_ffw_norm`

Occurrences: 1

Context: ...d_weights = [weights]         elif path.endswith("pre_ffw_norm"):             converted_paths = [f"{base_path}.p...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `q_einsum`

Occurrences: 1

Context: ...),             ]         elif path.endswith("attn/q_einsum"):             converted_paths = [f"{base_path}.s...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ...       converted_paths = [f"{base_path}.self_attn.q_norm.weight"]             converted_weights = [weights...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...):                 normalized_path += ".self_attn.q_proj"             elif encoder_block_path.endswith("/v...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 6

Context: ...        max_position_embeddings=1024,             query_pre_attn_scalar=256,             sliding_window=512,             ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `raise_exception`

Occurrences: 2

Context: ... 'user') != (loop.index0 % 2 == 0) -%}         {{ raise_exception("Conversation roles must alternate user/assistant...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `rlx_networks`

Occurrences: 1

Context: .../final_norm" _TRANSFORMER_POST_TRAINING_PREFIX = "rlx_networks/policy_network/" _TRANSFORMER_POST_TRAINING_PREFI...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `rope_local_base_freq`

Occurrences: 4

Context: ...000_000,  # used for global RoPE only             rope_local_base_freq=10_000,             attn_logit_softcapping=None, ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...=256,             sliding_window=512,             rope_parameters=None,             use_bidirectional_attention=Tru...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...=256,             sliding_window=512,             rope_theta=1_000_000,  # used for global RoPE only          ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `rope_type`

Occurrences: 6

Context: ..._parameters={                 "full_attention": {"rope_type": "linear", "factor": 8.0},                 "slid...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...e__,     )     model.save_pretrained(output_path, safe_serialization=True)     logging.info(         "Saved Gemma 3 (%...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...nt,         type(model).__name__,     )     model.save_pretrained(output_path, safe_serialization=True)     logging...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...ith("/key"):                 normalized_path += ".self_attn.k_proj"             elif encoder_block_path.endsw...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `sentence_transformers`

Occurrences: 1

Context: ... variant == _VARIANT_EMBEDDINGGEMMA:         from sentence_transformers import SentenceTransformer, models          # TOD...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `siglip_encoder`

Occurrences: 4

Context: ..., "float16"}  _SIGLIP_BASE = "SigLiPFromPatches_0/siglip_encoder" _SIGLIP_EMBEDDING = "SigLiPFromPatches_0/siglip_...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...type": "linear", "factor": 8.0},                 "sliding_attention": {"rope_type": "default"},             },       ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `sliding_window`

Occurrences: 6

Context: ...           query_pre_attn_scalar=256,             sliding_window=512,             rope_parameters=None,           ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `split`

Occurrences: 1

Context: ...ge}"` interally and construct this         # from split-records cached data, but externally these come th...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `st_linears`

Occurrences: 2

Context: ...       _VISION_DTYPE.value,     )     state_tree, st_linears = convert(_CHECKPOINT_PATH.value, config, variant...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `start_of_image`

Occurrences: 2

Context: ... item['type'] == 'image' -%}                 {{ '<start_of_image>' }}             {%- elif item['type'] == 'text' ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `start_of_turn`

Occurrences: 2

Context: ... = message['role'] -%}     {%- endif -%}     {{ '<start_of_turn>' + role + '\n' + (first_user_prefix if loop.firs...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `state_tree`

Occurrences: 3

Context: ...YPE.value,         _VISION_DTYPE.value,     )     state_tree, st_linears = convert(_CHECKPOINT_PATH.value, con...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `target_dtype`

Occurrences: 3

Context: ...  def update_tree(path: str, weights: np.ndarray, target_dtype: torch.dtype) -> None:         hf_tree[path] = to...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `task_prompts`

Occurrences: 2

Context: ...ng-sentencetransformer-model-with-prompts         task_prompts = {             "query": "task: search result | q...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...   _VARIANT_EMBEDDINGGEMMA: Gemma3Config(         text_config=Gemma3TextConfig(             vocab_size=262_144,...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `text_dtype`

Occurrences: 1

Context: ..._TRANSFORMER_DTYPE = flags.DEFINE_enum(     name="text_dtype",     default="bfloat16",     help="The floating ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `tokenizer_path`

Occurrences: 2

Context: ...a3_weights.py \     --variant='gemma3_4b' \     --tokenizer_path="$HOME/gemma3/tokenizer/gemma3_cleaned_262144_v2....

[View in documentation](convert_gemma3_weights.py_docs.md)

### `top_k`

Occurrences: 1

Context: ... temperature=1.0,         do_sample=True,         top_k=64,         top_p=0.95,     )     generation_conf...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...        do_sample=True,         top_k=64,         top_p=0.95,     )     generation_config.save_pretrained...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `torch`

Occurrences: 9

Context: ...onal  import accelerate import numpy as np import torch import tree from absl import app, flags, logging ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... Orbax to HF Transformers checkpoint.  python src/transformers/models/gemma3/convert_gemma3_weights.py \     --v...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... GenerationConfig,     SiglipVisionConfig, ) from transformers.image_utils import PILImageResampling   # ==== Internal Const...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `tree`

Occurrences: 4

Context: ...accelerate import numpy as np import torch import tree from absl import app, flags, logging from orbax i...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om collections.abc import Iterator, Sequence from typing import Any, Optional  import accelerate import nu...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...e_proj.weight",                 f"{base_path}.mlp.up_proj.weight",             ]             gate_proj_weig...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `up_proj_weight`

Occurrences: 2

Context: ...ght",             ]             gate_proj_weight, up_proj_weight = weights             converted_weights = [gate_p...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `update_tree`

Occurrences: 3

Context: ...tree_flat = tree.flatten_with_path(ckpt)      def update_tree(path: str, weights: np.ndarray, target_dtype: tor...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `updated_weights`

Occurrences: 13

Context: ...h, prop = paths     normalized_path: str = ""     updated_weights: np.ndarray = None      if path == _SIGLIP_BASE: ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 1

Context: ...12,             rope_parameters=None,             use_bidirectional_attention=True,         ),         vision_config=None,     ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...):                 normalized_path += ".self_attn.v_proj"             else:                 raise ValueErr...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `v_proj_weights`

Occurrences: 2

Context: ...eight",             ]             k_proj_weights, v_proj_weights = weights             converted_weights = [      ...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ..._bidirectional_attention=True,         ),         vision_config=None,     ),     _VARIANT_GEMMA_3_270M: Gemma3Con...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `vision_dtype`

Occurrences: 1

Context: ..., )  _VISION_DTYPE = flags.DEFINE_enum(     name="vision_dtype",     default="float32",     help="The floating p...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...LIP_BASE:         normalized_path = "vision_tower.vision_model.embeddings.position_embedding.weight"         upd...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ... path == _SIGLIP_BASE:         normalized_path = "vision_tower.vision_model.embeddings.position_embedding.weight...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...rm_eps": 1e-6,     "attention_dropout": 0.0,     "vision_use_head": False, }  _VARIANT_EMBEDDINGGEMMA = "embedding"...

[View in documentation](convert_gemma3_weights.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...        text_config=Gemma3TextConfig(             vocab_size=262_144,             hidden_size=768,            ...

[View in documentation](convert_gemma3_weights.py_docs.md)

