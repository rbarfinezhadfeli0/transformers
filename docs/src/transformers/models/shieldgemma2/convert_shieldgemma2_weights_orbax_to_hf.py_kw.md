# Keywords: convert_shieldgemma2_weights_orbax_to_hf.py

**File**: `src/transformers/models/shieldgemma2/convert_shieldgemma2_weights_orbax_to_hf.py`
**Keywords extracted**: 156

---

## Keyword Index

### `ConversionResult`

Occurrences: 3

Context: ...ous()   @dataclasses.dataclass(frozen=True) class ConversionResult:     state_tree: dict[str, torch.Tensor]     conf...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `Gemma3ImageProcessor`

Occurrences: 2

Context: ...ma import GemmaTokenizerFast from ..gemma3 import Gemma3ImageProcessor, Gemma3TextConfig from ..siglip import SiglipVisi...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 2

Context: ...ils import PILImageResampling from ..gemma import GemmaTokenizerFast from ..gemma3 import Gemma3ImageProcessor, Gemma3...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ..."  import dataclasses from collections.abc import Iterator, Mapping, Sequence from typing import Any  import...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...idx}"          if encoder_block_path.startswith("/LayerNorm"):             normalized_path += ".layer_norm1" ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `Orbax`

Occurrences: 5

Context: ...r"""Utility to convert Gemma models from Orbax to HF Transformers checkpoint.  python -m transfo...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...ort checkpoint as obc  from ...image_utils import PILImageResampling from ..gemma import GemmaTokenizerFast from ..gem...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `PyTreeCheckpointer`

Occurrences: 1

Context: ...converts it to HF tree."""     checkpointer = obc.PyTreeCheckpointer()      sg2_ckpt = checkpointer.restore(shieldgemm...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `SafeTensors`

Occurrences: 1

Context: ...ion=True)     logging.info("Saved Shieldgemma2 to SafeTensors in %s", output_path)     del model     del result...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...er_path",     default=None,     help="Path to the SentencePiece model file.",     required=True, )   def convert_...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `ShieldGemma2Config`

Occurrences: 4

Context: ... ..siglip import SiglipVisionConfig from . import ShieldGemma2Config, ShieldGemma2ForImageClassification, ShieldGemma2...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...eProcessor, Gemma3TextConfig from ..siglip import SiglipVisionConfig from . import ShieldGemma2Config, ShieldGemma2For...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...weights = weights         else:             raise ValueError(f"Unexpected member, `{prop}`, for path `{path}`....

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `absl`

Occurrences: 1

Context: ... import numpy as np import torch import tree from absl import app, flags, logging from orbax import chec...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ... Mapping, Sequence from typing import Any  import accelerate import numpy as np import torch import tree from ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...             "layer_norm_eps": 1e-6,             "attention_dropout": 0.0,             "vision_use_head": False,     ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `attn_head_dim`

Occurrences: 3

Context: ...] = []     converted_weights: list[Any] = []      attn_head_dim = config.num_attention_heads * config.head_dim   ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 1

Context: ...         rope_local_base_freq=10_000,             attn_logit_softcapping=None,             query_pre_attn_scalar=256,     ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `attn_vec_einsum`

Occurrences: 1

Context: ...yers.{layer_idx}"          if path.endswith("attn/attn_vec_einsum"):             converted_paths = [f"{base_path}.s...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `base_path`

Occurrences: 14

Context: ...der_block_path[next_path_separator_idx:]          base_path = f"language_model.model.layers.{layer_idx}"     ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...oft_token>",  # Should be ID=262_144             "boi_token": "<start_of_image>",  # Should be ID=255_999    ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...onstants and Classes ====  _CHAT_TEMPLATE = """{{ bos_token }} {%- for message in messages -%}     {%- if mes...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...tions=_SHIELDGEMMA2_POLICIES,     )     tokenizer.chat_template = _CHAT_TEMPLATE     processor.chat_template = _C...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...onvert Gemma models from Orbax to HF Transformers checkpoint.  python -m transformers.models.shieldgemma2.conv...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `checkpoint_path_gemma`

Occurrences: 2

Context: ...er/gemma3_cleaned_262144_v2.spiece.model" \     --checkpoint_path_gemma="$HOME/gemma3/gemma3_4b_pt_orbax/" \     --checkp...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `checkpoint_path_shieldgemma`

Occurrences: 2

Context: ..._gemma="$HOME/gemma3/gemma3_4b_pt_orbax/" \     --checkpoint_path_shieldgemma="$HOME/shieldgemma2/shieldgemma-2_4b_orbax/" \   ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...precision='bfloat16' """  import dataclasses from collections.abc import Iterator, Mapping, Sequence from typing im...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `convert`

Occurrences: 3

Context: ...r"""Utility to convert Gemma models from Orbax to HF Transformers checkp...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `convert_siglip_weight`

Occurrences: 2

Context: ...ncePiece model file.",     required=True, )   def convert_siglip_weight(     config: SiglipVisionConfig,     paths: Seque...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `convert_transformer_weights`

Occurrences: 2

Context: ...    return normalized_path, updated_weights   def convert_transformer_weights(     config: Gemma3TextConfig,     paths: Sequenc...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `converted_paths`

Occurrences: 19

Context: ...path[_TRANSFORMER_POST_TRAINING_PREFIX_LEN:]      converted_paths: list[str] = []     converted_weights: list[Any] ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `converted_weights`

Occurrences: 19

Context: ...IX_LEN:]      converted_paths: list[str] = []     converted_weights: list[Any] = []      attn_head_dim = config.num_a...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `dataclasses`

Occurrences: 2

Context: ...ensors/" \     --precision='bfloat16' """  import dataclasses from collections.abc import Iterator, Mapping, Se...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `decoder_block_path`

Occurrences: 5

Context: ...h.startswith(_TRANSFORMER_DECODER_BLOCK):         decoder_block_path = path[_TRANSFORMER_DECODER_BLOCK_LEN:]         n...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...             converted_paths = [f"{base_path}.mlp.down_proj.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...         converted_paths = ["language_model.model.embed_tokens.weight"]             # Gemma3 model doesn't have ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `encoder_block_path`

Occurrences: 13

Context: ...swith(_SIGLIP_TRANSFORMER_ENCODER_BLOCK):         encoder_block_path = path[_SIGLIP_TRANSFORMER_ENCODER_BLOCK_LEN:]   ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 1

Context: ...= "SigLiPFromPatches_0/siglip_encoder/Transformer/encoder_norm"  _TRANSFORMER_DECODER_BLOCK = "transformer/layer...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...# Should be ID=255_999             "eoi_token": "<end_of_image>",  # Should be ID=256_000         },     )      ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `end_of_turn`

Occurrences: 1

Context: ...h \\'Yes\\' or \\'No\\'.' }}                 {{ '<end_of_turn>\n' }}             {%- endif -%}         {%- endf...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `enum_values`

Occurrences: 1

Context: ...g point precision (aka dtype) of the model.",     enum_values=set(_DTYPES.keys()),     required=True, )  TOKENI...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ..._of_image>",  # Should be ID=255_999             "eoi_token": "<end_of_image>",  # Should be ID=256_000      ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...enizerFast(         TOKENIZER_PATH.value,         extra_special_tokens={             "image_token": "<image_soft_token>"...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `final_norm`

Occurrences: 1

Context: .../embedder" _TRANSFORMER_FINAL_NORM = "transformer/final_norm" _TRANSFORMER_POST_TRAINING_PREFIX = "rlx_network...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `flatten_with_path`

Occurrences: 2

Context: ...h}"] = torch_tensor      for paths, value in tree.flatten_with_path(g3_ckpt):         if paths[0].startswith("SigLiPF...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...np.ndarray) -> None:         torch_tensor = torch.from_numpy(weights.astype("float32")).type(target_dtype)    ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...erted_paths = [                 f"{base_path}.mlp.gate_proj.weight",                 f"{base_path}.mlp.up_pro...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `gate_proj_weight`

Occurrences: 2

Context: ...h}.mlp.up_proj.weight",             ]             gate_proj_weight, up_proj_weight = weights             converted_w...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `gating_einsum`

Occurrences: 1

Context: ...ights = [weights]         elif path.endswith("mlp/gating_einsum"):             converted_paths = [               ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...     "patch_size": 14,             "hidden_act": "gelu_pytorch_tanh",             "layer_norm_eps": 1e-6,            ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `gemma_checkpoint_path`

Occurrences: 2

Context: ...onvert(     shieldgemma_checkpoint_path: str,     gemma_checkpoint_path: str,     config: ShieldGemma2Config,     target_...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...tn_head_dim = config.num_attention_heads * config.head_dim     kv_head_dim = config.num_key_value_heads * co...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `hf_tree`

Occurrences: 5

Context: ... checkpointer.restore(gemma_checkpoint_path)      hf_tree: dict[str, torch.Tensor] = {}      def update_tre...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...: 896,             "patch_size": 14,             "hidden_act": "gelu_pytorch_tanh",             "layer_norm_ep...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...     updated_weights = weights.reshape(-1, config.hidden_size)     elif path == _SIGLIP_EMBEDDING:         if p...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...eProcessor(         image_seq_length=256,         image_mean=(0.5,) * 3,         image_std=(0.5,) * 3,        ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...  )      config.save_pretrained(output_path)      image_processor = Gemma3ImageProcessor(         image_seq_length=...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...  image_processor = Gemma3ImageProcessor(         image_seq_length=256,         image_mean=(0.5,) * 3,         image...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...: 16,             "num_channels": 3,             "image_size": 896,             "patch_size": 14,             ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_soft_token`

Occurrences: 1

Context: ...tra_special_tokens={             "image_token": "<image_soft_token>",  # Should be ID=262_144             "boi_token...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ength=256,         image_mean=(0.5,) * 3,         image_std=(0.5,) * 3,         size={"height": 896, "width":...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...alue,         extra_special_tokens={             "image_token": "<image_soft_token>",  # Should be ID=262_144  ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ging from orbax import checkpoint as obc  from ...image_utils import PILImageResampling from ..gemma import Gem...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 1

Context: ...rom Orbax to Hugging Face.")      with accelerate.init_empty_weights():         model = ShieldGemma2ForImageClassifica...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `input_embedding`

Occurrences: 1

Context: ...ath == _TRANSFORMER_EMBEDDER:         if prop == "input_embedding":             # Tied to language_model.lm_head.we...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...en_index = torch.tensor(tokenizer(["Yes", "No"])["input_ids"])[:, 1].numpy()      config = ShieldGemma2Config...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.input_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `input_path`

Occurrences: 1

Context: ...ersionResult:     """Loads Orbax checkpoint from `input_path` and converts it to HF tree."""     checkpointer ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...62_208,             hidden_size=2560,             intermediate_size=2560 * 8 // 2,             num_attention_heads=8,...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...       converted_paths = [f"{base_path}.self_attn.k_norm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...):                 normalized_path += ".self_attn.k_proj"             elif encoder_block_path.endswith("/o...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `k_proj_weights`

Occurrences: 2

Context: ...lf_attn.v_proj.weight",             ]             k_proj_weights, v_proj_weights = weights             converted_w...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `kv_einsum`

Occurrences: 1

Context: ...ghts = [weights]         elif path.endswith("attn/kv_einsum"):             converted_paths = [               ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `kv_head_dim`

Occurrences: 3

Context: ... config.num_attention_heads * config.head_dim     kv_head_dim = config.num_key_value_heads * config.head_dim   ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `language_model`

Occurrences: 6

Context: ... prop == "input_embedding":             # Tied to language_model.lm_head.weight, assigned at the end.             ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...arator_idx = encoder_block_path.find("/")         layer_idx = encoder_block_path[:next_path_separator_idx]   ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...  "hidden_act": "gelu_pytorch_tanh",             "layer_norm_eps": 1e-6,             "attention_dropout": 0.0,    ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ..._embedding":             # Tied to language_model.lm_head.weight, assigned at the end.             converte...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...2ForImageClassification(config=config)      model.load_state_dict(result.state_tree, assign=True, strict=True)     ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...           query_pre_attn_scalar=256,             max_position_embeddings=8192,         ),         vision_config={         ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `mm_input_projection`

Occurrences: 1

Context: ...FORMER_EMBEDDER}/mm"):         if path.endswith("/mm_input_projection"):             converted_paths = ["multi_modal_pr...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `mm_input_projection_weight`

Occurrences: 1

Context: ...        converted_paths = ["multi_modal_projector.mm_input_projection_weight"]             converted_weights = [weights]      ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `mm_soft_emb_norm`

Occurrences: 1

Context: ...        converted_paths = ["multi_modal_projector.mm_soft_emb_norm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `mm_soft_embedding_norm`

Occurrences: 1

Context: ..._weights = [weights]         elif path.endswith("/mm_soft_embedding_norm"):             converted_paths = ["multi_modal_pr...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...put_projection"):             converted_paths = ["multi_modal_projector.mm_input_projection_weight"]             converte...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...bias=True)             new_embeddings = np.random.multivariate_normal(mu, 1e-5 * sigma, size=64)             weights = ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ..._embeddings, rowvar=False, bias=True)             new_embeddings = np.random.multivariate_normal(mu, 1e-5 * sigma,...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `next_path_separator_idx`

Occurrences: 6

Context: ...h[_SIGLIP_TRANSFORMER_ENCODER_BLOCK_LEN:]         next_path_separator_idx = encoder_block_path.find("/")         layer_idx ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `no_token_index`

Occurrences: 3

Context: ...ID=256_000         },     )      yes_token_index, no_token_index = torch.tensor(tokenizer(["Yes", "No"])["input_id...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `normalized_path`

Occurrences: 22

Context: ...uple[str, np.ndarray]:     path, prop = paths     normalized_path: str = ""     updated_weights: np.ndarray = None ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...ights: list[Any] = []      attn_head_dim = config.num_attention_heads * config.head_dim     kv_head_dim = config.num_ke...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...          "num_attention_heads": 16,             "num_channels": 3,             "image_size": 896,             "...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...on_heads=8,             head_dim=256,             num_hidden_layers=34,             num_key_value_heads=4,           ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ..._heads * config.head_dim     kv_head_dim = config.num_key_value_heads * config.head_dim      if path == _TRANSFORMER_EM...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... from typing import Any  import accelerate import numpy as np import torch import tree from absl import a...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...       converted_paths = [f"{base_path}.self_attn.o_proj.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `orbax`

Occurrences: 1

Context: ...rt tree from absl import app, flags, logging from orbax import checkpoint as obc  from ...image_utils imp...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...):                 normalized_path += ".self_attn.out_proj"             elif encoder_block_path.endswith("/q...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `output_path`

Occurrences: 8

Context: ...OME/shieldgemma2/shieldgemma-2_4b_orbax/" \     --output_path="$HOME/shieldgemma2/shieldgemma2_4b_pt_safetensor...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...ized_path = "vision_tower.vision_model.embeddings.patch_embedding.weight"             updated_weights = weights.tra...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...": 3,             "image_size": 896,             "patch_size": 14,             "hidden_act": "gelu_pytorch_tan...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `policy_definitions`

Occurrences: 1

Context: ...e_processor,         tokenizer=tokenizer,         policy_definitions=_SHIELDGEMMA2_POLICIES,     )     tokenizer.chat_...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `policy_network`

Occurrences: 1

Context: ..._TRANSFORMER_POST_TRAINING_PREFIX = "rlx_networks/policy_network/" _TRANSFORMER_POST_TRAINING_PREFIX_LEN = len(_TR...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...ized_path = "vision_tower.vision_model.embeddings.position_embedding.weight"         updated_weights = weights.reshape...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.post_attention_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `post_attention_norm`

Occurrences: 1

Context: ...[weights.transpose()]         elif path.endswith("post_attention_norm"):             converted_paths = [f"{base_path}.p...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.post_feedforward_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `post_ffw_norm`

Occurrences: 1

Context: ...d_weights = [weights]         elif path.endswith("post_ffw_norm"):             converted_paths = [f"{base_path}.p...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...     normalized_path = "vision_tower.vision_model.post_layernorm.weight"             updated_weights = weights.tra...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `pre_attention_norm`

Occurrences: 1

Context: ...d_weights = [weights]         elif path.endswith("pre_attention_norm"):             converted_paths = [f"{base_path}.i...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 4

Context: ...size to avoid bugs we had with Mllama             pre_expansion_embeddings = weights             mu = np.mean(pre_expansion_...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 1

Context: ...m"):             converted_paths = [f"{base_path}.pre_feedforward_layernorm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `pre_ffw_norm`

Occurrences: 1

Context: ...d_weights = [weights]         elif path.endswith("pre_ffw_norm"):             converted_paths = [f"{base_path}.p...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `q_einsum`

Occurrences: 1

Context: ...),             ]         elif path.endswith("attn/q_einsum"):             converted_paths = [f"{base_path}.s...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ...       converted_paths = [f"{base_path}.self_attn.q_norm.weight"]             converted_weights = [weights...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...):                 normalized_path += ".self_attn.q_proj"             elif encoder_block_path.endswith("/v...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 1

Context: ...         attn_logit_softcapping=None,             query_pre_attn_scalar=256,             max_position_embeddings=8192,   ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...rt_of_turn>model\n'}}     {%- else -%}         {{ raise_exception("Conversation messages must contain iterable cont...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `rlx_networks`

Occurrences: 1

Context: .../final_norm" _TRANSFORMER_POST_TRAINING_PREFIX = "rlx_networks/policy_network/" _TRANSFORMER_POST_TRAINING_PREFI...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `rope_local_base_freq`

Occurrences: 1

Context: ...nly             rope_theta=1_000_000,             rope_local_base_freq=10_000,             attn_logit_softcapping=None, ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...s=4,             sliding_window=1024,             rope_parameters={"rope_type": "linear", "factor": 8.0},  # used f...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...": 8.0},  # used for global RoPE only             rope_theta=1_000_000,             rope_local_base_freq=10_00...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...liding_window=1024,             rope_parameters={"rope_type": "linear", "factor": 8.0},  # used for global Ro...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...formers.")     model.save_pretrained(output_path, safe_serialization=True)     logging.info("Saved Shieldgemma2 to Saf...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...on_use_head": False,         },     )      config.save_pretrained(output_path)      image_processor = Gemma3ImagePr...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...ith("/key"):                 normalized_path += ".self_attn.k_proj"             elif encoder_block_path.endsw...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `shieldgemma_checkpoint_path`

Occurrences: 2

Context: ...    config: ShieldGemma2Config   def convert(     shieldgemma_checkpoint_path: str,     gemma_checkpoint_path: str,     config:...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `siglip_encoder`

Occurrences: 4

Context: ...)."     ), }  _SIGLIP_BASE = "SigLiPFromPatches_0/siglip_encoder" _SIGLIP_EMBEDDING = "SigLiPFromPatches_0/siglip_...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...4,             num_key_value_heads=4,             sliding_window=1024,             rope_parameters={"rope_type": "...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `start_of_image`

Occurrences: 2

Context: ... item['type'] == 'image' -%}                 {{ '<start_of_image>' }}             {%- elif item['type'] == 'text' ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `start_of_turn`

Occurrences: 2

Context: ...r item in message['content'] -%}             {{ '<start_of_turn>user\n' }}             {%- if item['type'] == 'im...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `state_tree`

Occurrences: 3

Context: ...ataclass(frozen=True) class ConversionResult:     state_tree: dict[str, torch.Tensor]     config: ShieldGemma2...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...nt_path: str,     config: ShieldGemma2Config,     target_dtype: torch.dtype, ) -> ConversionResult:     """Loads...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...ghts in convert_transformer_weights(config=config.text_config, paths=paths, weights=value):             update_...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 2

Context: ....convert_shieldgemma2_weights_orbax_to_hf \     --tokenizer_path="$HOME/gemma3/tokenizer/gemma3_cleaned_262144_v2....

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ... Any  import accelerate import numpy as np import torch import tree from absl import app, flags, logging ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `torch_tensor`

Occurrences: 3

Context: ...(path: str, weights: np.ndarray) -> None:         torch_tensor = torch.from_numpy(weights.astype("float32")).typ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `transpose_reshape`

Occurrences: 1

Context: ...urn zip(converted_paths, converted_weights)   def transpose_reshape(x: torch.Tensor) -> torch.Tensor:     x = x.trans...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `tree`

Occurrences: 5

Context: ...accelerate import numpy as np import torch import tree from absl import app, flags, logging from orbax i...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tions.abc import Iterator, Mapping, Sequence from typing import Any  import accelerate import numpy as np ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...e_proj.weight",                 f"{base_path}.mlp.up_proj.weight",             ]             gate_proj_weig...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `up_proj_weight`

Occurrences: 2

Context: ...ght",             ]             gate_proj_weight, up_proj_weight = weights             converted_weights = [gate_p...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `update_tree`

Occurrences: 3

Context: ...   hf_tree: dict[str, torch.Tensor] = {}      def update_tree(path: str, weights: np.ndarray) -> None:         ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `updated_weights`

Occurrences: 13

Context: ...h, prop = paths     normalized_path: str = ""     updated_weights: np.ndarray = None      if path == _SIGLIP_BASE: ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...):                 normalized_path += ".self_attn.v_proj"             else:                 raise ValueErr...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `v_proj_weights`

Occurrences: 2

Context: ...eight",             ]             k_proj_weights, v_proj_weights = weights             converted_weights = [      ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...th, weights = convert_siglip_weight(config=config.vision_config, paths=paths, weights=value)             update_t...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...LIP_BASE:         normalized_path = "vision_tower.vision_model.embeddings.position_embedding.weight"         upd...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ... path == _SIGLIP_BASE:         normalized_path = "vision_tower.vision_model.embeddings.position_embedding.weight...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...           "attention_dropout": 0.0,             "vision_use_head": False,         },     )      config.save_pretra...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...        text_config=Gemma3TextConfig(             vocab_size=262_208,             hidden_size=2560,           ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

### `yes_token_index`

Occurrences: 3

Context: ...>",  # Should be ID=256_000         },     )      yes_token_index, no_token_index = torch.tensor(tokenizer(["Yes", ...

[View in documentation](convert_shieldgemma2_weights_orbax_to_hf.py_docs.md)

