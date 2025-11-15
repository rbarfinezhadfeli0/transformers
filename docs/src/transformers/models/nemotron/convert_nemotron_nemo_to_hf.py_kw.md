# Keywords: convert_nemotron_nemo_to_hf.py

**File**: `src/transformers/models/nemotron/convert_nemotron_nemo_to_hf.py`
**Keywords extracted**: 165

---

## Keyword Index

### `ArgumentParser`

Occurrences: 2

Context: ...json import os import shutil from argparse import ArgumentParser from collections import OrderedDict  import torch...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...mmon.tokenizers.huggingface.auto_tokenizer import AutoTokenizer from nemo.collections.nlp.models.language_modelin...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...a nemotron checkpoint in nemo (mcore path) into a HuggingFace checkpoint. This script can be used to 1) generat...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `LlamaConverter`

Occurrences: 2

Context: ...t from transformers.convert_slow_tokenizer import LlamaConverter   """ Script to convert a nemotron checkpoint in ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `LlamaTokenizer`

Occurrences: 5

Context: ...ightning import Trainer  from transformers import LlamaTokenizer, PreTrainedTokenizerFast from transformers.conver...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `MegatronGPTModel`

Occurrences: 3

Context: ...odels.language_modeling.megatron_gpt_model import MegatronGPTModel from nemo.collections.nlp.parts.nlp_overrides imp...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `NLPDDPStrategy`

Occurrences: 2

Context: ...m nemo.collections.nlp.parts.nlp_overrides import NLPDDPStrategy from nemo.utils import logging from pytorch_light...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `NeMo`

Occurrences: 3

Context: ...l="nvidia/Minitron-8B-Base"):     """     Convert NeMo config to HF config     """     NEMO_ACT2HF = {  ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...rse import ArgumentParser from collections import OrderedDict  import torch from nemo.collections.common.tokeni...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 4

Context: ...Trainer  from transformers import LlamaTokenizer, PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import L...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `Trainer`

Occurrences: 2

Context: ...tils import logging from pytorch_lightning import Trainer  from transformers import LlamaTokenizer, PreTrai...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ved to {output_hf_path}")     else:         raise ValueError(f"Unsupported tokenizer type: library: {tokenizer...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ..._args():     parser = ArgumentParser()     parser.add_argument(         "--input_name_or_path",         type=str...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `argparse`

Occurrences: 1

Context: ...icense.  import json import os import shutil from argparse import ArgumentParser from collections import Ord...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `auto_tokenizer`

Occurrences: 1

Context: ...om nemo.collections.common.tokenizers.huggingface.auto_tokenizer import AutoTokenizer from nemo.collections.nlp.mo...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `bos_id`

Occurrences: 1

Context: ...nForCausalLM"],         "bos_token_id": tokenizer.bos_id,         "eos_token_id": tokenizer.eos_id,       ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...architectures": ["NemotronForCausalLM"],         "bos_token_id": tokenizer.bos_id,         "eos_token_id": token...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `collections`

Occurrences: 4

Context: ...t shutil from argparse import ArgumentParser from collections import OrderedDict  import torch from nemo.collec...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `convert`

Occurrences: 4

Context: ...w_tokenizer import LlamaConverter   """ Script to convert a nemotron checkpoint in nemo (mcore path) into a...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `convert_hf_config`

Occurrences: 2

Context: ... args = parser.parse_args()     return args   def convert_hf_config(nemo_config, tokenizer, vocab_size, dtype, hf_out...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `convert_nemotron_nemo_to_hf`

Occurrences: 2

Context: ...ate only HF weights from a nemo file:      python convert_nemotron_nemo_to_hf.py \     --input_name_or_path /path/to/file.nemo ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...enizer, PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import LlamaConverter   """ Script to convert a n...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `cpu_only`

Occurrences: 5

Context: ...(input_nemo_file, output_hf_file, precision=None, cpu_only=False) -> None:     """     Convert NeMo weights ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `dist_ckpt_load_on_device`

Occurrences: 1

Context: ...se_cpu_initialization = True         model_config.dist_ckpt_load_on_device = False     else:         map_location = None    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...   mlp_up_proj_base_name = f"model.layers.{l}.mlp.down_proj.weight"         checkpoint[mlp_up_proj_base_name]...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `dummy_trainer`

Occurrences: 3

Context: ...   Convert NeMo weights to HF weights     """     dummy_trainer = Trainer(devices=1, accelerator="cpu", strategy=...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ngs.weight"]     embed_weights_base_name = "model.embed_tokens.weight"     checkpoint[embed_weights_base_name] =...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `embed_weight`

Occurrences: 2

Context: ...d_num + 2 * num_query_groups      # Embedding     embed_weight = model.state_dict()["model.embedding.word_embedd...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `embed_weights_base_name`

Occurrences: 2

Context: ...t()["model.embedding.word_embeddings.weight"]     embed_weights_base_name = "model.embed_tokens.weight"     checkpoint[embe...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `eos_id`

Occurrences: 1

Context: ...kenizer.bos_id,         "eos_token_id": tokenizer.eos_id,         "hidden_act": NEMO_ACT2HF[nemo_config.ac...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...       "bos_token_id": tokenizer.bos_id,         "eos_token_id": tokenizer.eos_id,         "hidden_act": NEMO_AC...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...     os.makedirs(os.path.dirname(output_hf_file), exist_ok=True)     torch.save(checkpoint, output_hf_file) ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `extract_nemotron_tokenizer`

Occurrences: 2

Context: ..._config, model.tokenizer, dtype, vocab_size   def extract_nemotron_tokenizer(nemo_file, model_config, output_hf_path, nemo_tok...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `extracted_folder`

Occurrences: 2

Context: ...input_name_or_path /path/to/file.nemo or /path/to/extracted_folder \     --output_path /path/to/pytorch_model.bin  2...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `ffn_hidden_size`

Occurrences: 5

Context: ...hod_std,         "intermediate_size": nemo_config.ffn_hidden_size,         "max_position_embeddings": nemo_config.m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `final_layernorm`

Occurrences: 3

Context: ...nal_ln_weight = model.state_dict()["model.decoder.final_layernorm.weight"]     final_ln_base_name = "model.norm.wei...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `final_ln_base_name`

Occurrences: 2

Context: ...ict()["model.decoder.final_layernorm.weight"]     final_ln_base_name = "model.norm.weight"     checkpoint[final_ln_bas...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `final_ln_bias`

Occurrences: 2

Context: ...final_layernorm.bias", None) is not None:         final_ln_bias = model.state_dict()["model.decoder.final_layerno...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `final_ln_bias_name`

Occurrences: 2

Context: ...t()["model.decoder.final_layernorm.bias"]         final_ln_bias_name = "model.norm.bias"         checkpoint[final_ln_b...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `final_ln_weight`

Occurrences: 2

Context: ...n_ln_bias)          print(f"done layer {l}")      final_ln_weight = model.state_dict()["model.decoder.final_layerno...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ased tokenizer         tokenizer = LlamaTokenizer.from_pretrained(output_hf_path, legacy=False)         # Convert t...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ... mlp_down_proj_base_name = f"model.layers.{l}.mlp.gate_proj.weight"             mlp_gate_proj_base_name = f"m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `get_args`

Occurrences: 2

Context: ...conversion script significantly slower. """   def get_args():     parser = ArgumentParser()     parser.add_a...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `head_num`

Occurrences: 7

Context: ...ct()      hidden_size = model.cfg.hidden_size     head_num = model.cfg.num_attention_heads     num_layers = ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `heads_per_group`

Occurrences: 8

Context: ... is None:         num_query_groups = head_num     heads_per_group = head_num // num_query_groups     qkv_total_dim ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `hf_config`

Occurrences: 3

Context: ...t16",         torch.float32: "float32",     }     hf_config = {         "_name_or_path": hf_url,         "arc...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `hf_input_path`

Occurrences: 5

Context: ...to/file.nemo or /path/to/extracted_folder \     --hf_input_path /path/to/input_hf_folder \     --hf_output_path /...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `hf_output_path`

Occurrences: 11

Context: ... --hf_input_path /path/to/input_hf_folder \     --hf_output_path /path/to/output_hf_folder \      Use the --cpu-on...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `hf_url`

Occurrences: 2

Context: ...ig, tokenizer, vocab_size, dtype, hf_output_path, hf_url="nvidia/Minitron-8B-Base"):     """     Convert N...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...       "eos_token_id": tokenizer.eos_id,         "hidden_act": NEMO_ACT2HF[nemo_config.activation],         "h...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...t": NEMO_ACT2HF[nemo_config.activation],         "hidden_size": nemo_config.hidden_size,         "initializer_r...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `init_method_std`

Occurrences: 1

Context: ...en_size,         "initializer_range": nemo_config.init_method_std,         "intermediate_size": nemo_config.ffn_hid...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ... "hidden_size": nemo_config.hidden_size,         "initializer_range": nemo_config.init_method_std,         "intermedi...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_hf_folder`

Occurrences: 1

Context: ...o/extracted_folder \     --hf_input_path /path/to/input_hf_folder \     --hf_output_path /path/to/output_hf_folder ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...erter(tokenizer).converted(), model_input_names=["input_ids", "token_type_ids"]         )         tokenizer.s...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...]         input_ln_base_name = f"model.layers.{l}.input_layernorm.weight"         checkpoint[input_ln_base_name] = ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_ln_base_name`

Occurrences: 2

Context: ..._attention.linear_qkv.layer_norm_weight"]         input_ln_base_name = f"model.layers.{l}.input_layernorm.weight"     ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_ln_bias`

Occurrences: 2

Context: ...e)             is not None         ):             input_ln_bias = model.state_dict()[f"model.decoder.layers.{l}.s...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_ln_bias_name`

Occurrences: 2

Context: ...ttention.linear_qkv.layer_norm_bias"]             input_ln_bias_name = f"model.layers.{l}.input_layernorm.bias"       ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_ln_weight`

Occurrences: 2

Context: ...(mlp_up_proj_weight)          # layernorm         input_ln_weight = model.state_dict()[f"model.decoder.layers.{l}.s...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_name_or_path`

Occurrences: 5

Context: ...    python convert_nemotron_nemo_to_hf.py \     --input_name_or_path /path/to/file.nemo or /path/to/extracted_folder \...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `input_nemo_file`

Occurrences: 3

Context: ...path}/config.json", "w"), indent=2)   def convert(input_nemo_file, output_hf_file, precision=None, cpu_only=False) ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...zer_range": nemo_config.init_method_std,         "intermediate_size": nemo_config.ffn_hidden_size,         "max_posit...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...ions and # limitations under the License.  import json import os import shutil from argparse import Argu...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._weights_base_name = f"model.layers.{l}.self_attn.k_proj.weight"         v_weights_base_name = f"model.lay...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `k_slice`

Occurrences: 4

Context: ...num_query_groups)             ]         )         k_slice = torch.arange(heads_per_group, qkv_total_dim, (h...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `k_weights_base_name`

Occurrences: 2

Context: ...model.layers.{l}.self_attn.q_proj.weight"         k_weights_base_name = f"model.layers.{l}.self_attn.k_proj.weight"    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `kv_channels`

Occurrences: 3

Context: ...vocab_size": vocab_size,     }     if nemo_config.kv_channels is not None:         hf_config["kv_channels"] = n...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `language_modeling`

Occurrences: 1

Context: ...rt AutoTokenizer from nemo.collections.nlp.models.language_modeling.megatron_gpt_model import MegatronGPTModel from n...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `layer_norm_bias`

Occurrences: 4

Context: ...odel.decoder.layers.{l}.self_attention.linear_qkv.layer_norm_bias", None)             is not None         ):       ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `layer_norm_weight`

Occurrences: 2

Context: ...odel.decoder.layers.{l}.self_attention.linear_qkv.layer_norm_weight"]         input_ln_base_name = f"model.layers.{l}...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `layernorm_epsilon`

Occurrences: 1

Context: ...attention_heads),         "norm_eps": nemo_config.layernorm_epsilon,         "rope_theta": nemo_config.get("rotary_ba...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `linear_proj`

Occurrences: 1

Context: ..._dict()[f"model.decoder.layers.{l}.self_attention.linear_proj.weight"]         o_weight_base_name = f"model.lay...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `linear_qkv`

Occurrences: 4

Context: ..._dict()[f"model.decoder.layers.{l}.self_attention.linear_qkv.weight"]         qkv_weights = qkv_weights.reshap...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...tput_layer.weight"]     output_layer_base_name = "lm_head.weight"     checkpoint[output_layer_base_name] = ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `logging`

Occurrences: 11

Context: ...ides import NLPDDPStrategy from nemo.utils import logging from pytorch_lightning import Trainer  from trans...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `map_location`

Occurrences: 4

Context: ...ransformer_engine = True     if cpu_only:         map_location = torch.device("cpu")         model_config.use_cp...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...iate_size": nemo_config.ffn_hidden_size,         "max_position_embeddings": nemo_config.max_position_embeddings,         "m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `megatron_gpt_model`

Occurrences: 1

Context: ...rom nemo.collections.nlp.models.language_modeling.megatron_gpt_model import MegatronGPTModel from nemo.collections.nlp...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_down_proj_base_name`

Occurrences: 4

Context: ...t = mlp_weights[ffn_hidden_size:, :]              mlp_down_proj_base_name = f"model.layers.{l}.mlp.gate_proj.weight"       ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_down_proj_weight`

Occurrences: 4

Context: ...] == 2 * mlp_up_proj_weight.shape[1]              mlp_down_proj_weight = mlp_weights[:ffn_hidden_size, :]             ml...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_gate_proj_base_name`

Occurrences: 2

Context: ...odel.layers.{l}.mlp.gate_proj.weight"             mlp_gate_proj_base_name = f"model.layers.{l}.mlp.up_proj.weight"         ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_gate_proj_weight`

Occurrences: 2

Context: ...ht = mlp_weights[:ffn_hidden_size, :]             mlp_gate_proj_weight = mlp_weights[ffn_hidden_size:, :]              m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_up_proj_base_name`

Occurrences: 2

Context: ...= param_to_weights(mlp_down_proj_weight)          mlp_up_proj_base_name = f"model.layers.{l}.mlp.down_proj.weight"       ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_up_proj_weight`

Occurrences: 4

Context: ...ecoder.layers.{l}.mlp.linear_fc1.weight"]         mlp_up_proj_weight = model.state_dict()[f"model.decoder.layers.{l}.m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `mlp_weights`

Occurrences: 6

Context: ...param_to_weights(o_weight)          # mlp         mlp_weights = model.state_dict()[f"model.decoder.layers.{l}.m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `model_config`

Occurrences: 11

Context: ...accelerator="cpu", strategy=NLPDDPStrategy())     model_config = MegatronGPTModel.restore_from(input_nemo_file, ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...zer_object=LlamaConverter(tokenizer).converted(), model_input_names=["input_ids", "token_type_ids"]         )        ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...s": nemo_config.max_position_embeddings,         "model_type": "nemotron",         "num_attention_heads": nemo...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo.collections.common.tokenizers.huggingface.auto_tokenizer`

Occurrences: 1

Context: ...collections import OrderedDict  import torch from nemo.collections.common.tokenizers.huggingface.auto_tokenizer import AutoTokenizer from nemo.collections.nlp.mo...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo.collections.nlp.models.language_modeling.megatron_gpt_model`

Occurrences: 1

Context: ...gingface.auto_tokenizer import AutoTokenizer from nemo.collections.nlp.models.language_modeling.megatron_gpt_model import MegatronGPTModel from nemo.collections.nlp...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo.collections.nlp.parts.nlp_overrides`

Occurrences: 1

Context: ...g.megatron_gpt_model import MegatronGPTModel from nemo.collections.nlp.parts.nlp_overrides import NLPDDPStrategy from nemo.utils import logg...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo.utils`

Occurrences: 1

Context: ...lp.parts.nlp_overrides import NLPDDPStrategy from nemo.utils import logging from pytorch_lightning import Trai...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo_config`

Occurrences: 18

Context: ...se_args()     return args   def convert_hf_config(nemo_config, tokenizer, vocab_size, dtype, hf_output_path, hf...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo_file`

Occurrences: 5

Context: ...type, vocab_size   def extract_nemotron_tokenizer(nemo_file, model_config, output_hf_path, nemo_tokenizer):  ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nemo_tokenizer`

Occurrences: 6

Context: ...okenizer(nemo_file, model_config, output_hf_path, nemo_tokenizer):     tokenizer_cfg = model_config.tokenizer     ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `nlp_overrides`

Occurrences: 1

Context: ... MegatronGPTModel from nemo.collections.nlp.parts.nlp_overrides import NLPDDPStrategy from nemo.utils import logg...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...oups", nemo_config.num_attention_heads),         "norm_eps": nemo_config.layernorm_epsilon,         "rope_th...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...dings,         "model_type": "nemotron",         "num_attention_heads": nemo_config.num_attention_heads,         "num_h...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...heads": nemo_config.num_attention_heads,         "num_hidden_layers": nemo_config.num_layers,         "num_key_value_...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ..._hidden_layers": nemo_config.num_layers,         "num_key_value_heads": nemo_config.get("num_query_groups", nemo_config...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...n_heads,         "num_hidden_layers": nemo_config.num_layers,         "num_key_value_heads": nemo_config.get("...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `num_query_groups`

Occurrences: 11

Context: ...,         "num_key_value_heads": nemo_config.get("num_query_groups", nemo_config.num_attention_heads),         "norm...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...o_weight_base_name = f"model.layers.{l}.self_attn.o_proj.weight"         checkpoint[o_weight_base_name] = ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `o_weight`

Occurrences: 2

Context: ... hidden_size))          # attention dense         o_weight = model.state_dict()[f"model.decoder.layers.{l}.s...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `o_weight_base_name`

Occurrences: 2

Context: ...s.{l}.self_attention.linear_proj.weight"]         o_weight_base_name = f"model.layers.{l}.self_attn.o_proj.weight"    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_hf_file`

Occurrences: 4

Context: ...", "w"), indent=2)   def convert(input_nemo_file, output_hf_file, precision=None, cpu_only=False) -> None:     """...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_hf_folder`

Occurrences: 1

Context: ...o/input_hf_folder \     --hf_output_path /path/to/output_hf_folder \      Use the --cpu-only flag if the model canno...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_hf_path`

Occurrences: 8

Context: ...tract_nemotron_tokenizer(nemo_file, model_config, output_hf_path, nemo_tokenizer):     tokenizer_cfg = model_confi...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_layer`

Occurrences: 1

Context: ...  output_layer_weight = model.state_dict()["model.output_layer.weight"]     output_layer_base_name = "lm_head.we...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_layer_base_name`

Occurrences: 2

Context: ...del.state_dict()["model.output_layer.weight"]     output_layer_base_name = "lm_head.weight"     checkpoint[output_layer_ba...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_layer_weight`

Occurrences: 2

Context: ...bias_name] = param_to_weights(final_ln_bias)      output_layer_weight = model.state_dict()["model.output_layer.weight"]...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_path`

Occurrences: 8

Context: ...to/file.nemo or /path/to/extracted_folder \     --output_path /path/to/pytorch_model.bin  2) Generate the full ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `output_tokenizer`

Occurrences: 4

Context: ...   tokenizer_fn = tokenizer_cfg.model[5:]         output_tokenizer = f"{output_hf_path}/tokenizer.model"         if ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `override_config_path`

Occurrences: 1

Context: ...(         input_nemo_file, trainer=dummy_trainer, override_config_path=model_config, map_location=map_location     )    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `padded_vocab_size`

Occurrences: 1

Context: ...cation=map_location     )      vocab_size = model.padded_vocab_size      if precision is None:         precision = mo...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `param_to_weights`

Occurrences: 17

Context: ...logging.info(f"Using precision {dtype}")      def param_to_weights(param):         return param.to(dtype)      check...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...t significantly slower.",     )     args = parser.parse_args()     return args   def convert_hf_config(nemo_co...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...: nemo_config.get("rotary_base", 10000),         "partial_rotary_factor": nemo_config.get("rotary_percentage", 1.0),     ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `pipeline_model_parallel_size`

Occurrences: 1

Context: ...g.tensor_model_parallel_size = 1     model_config.pipeline_model_parallel_size = 1     model_config.sequence_parallel = False   ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...      post_attn_ln_base_name = f"model.layers.{l}.post_attention_layernorm.weight"         checkpoint[post_attn_ln_base_name...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `post_attn_ln_base_name`

Occurrences: 2

Context: ...rs.{l}.mlp.linear_fc1.layer_norm_weight"]         post_attn_ln_base_name = f"model.layers.{l}.post_attention_layernorm.wei...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `post_attn_ln_bias`

Occurrences: 2

Context: ....layer_norm_bias", None) is not None:             post_attn_ln_bias = model.state_dict()[f"model.decoder.layers.{l}.m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `post_attn_ln_bias_name`

Occurrences: 2

Context: ....{l}.mlp.linear_fc1.layer_norm_bias"]             post_attn_ln_bias_name = f"model.layers.{l}.post_attention_layernorm.bia...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `post_attn_ln_weight`

Occurrences: 2

Context: ..._name] = param_to_weights(input_ln_bias)          post_attn_ln_weight = model.state_dict()[f"model.decoder.layers.{l}.m...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `pytorch_lightning`

Occurrences: 1

Context: ...LPDDPStrategy from nemo.utils import logging from pytorch_lightning import Trainer  from transformers import LlamaTok...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: .../to/extracted_folder \     --output_path /path/to/pytorch_model.bin  2) Generate the full HF model folder      py...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..._weights_base_name = f"model.layers.{l}.self_attn.q_proj.weight"         k_weights_base_name = f"model.lay...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `q_slice`

Occurrences: 4

Context: ...eshape([qkv_total_dim, -1, hidden_size])          q_slice = torch.cat(             [                 torch....

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `q_weights_base_name`

Occurrences: 2

Context: ...    ## v_slice = [9, 19, 29, ... 69, 79]          q_weights_base_name = f"model.layers.{l}.self_attn.q_proj.weight"    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `qkv_total_dim`

Occurrences: 4

Context: ...eads_per_group = head_num // num_query_groups     qkv_total_dim = head_num + 2 * num_query_groups      # Embeddin...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `qkv_weights`

Occurrences: 6

Context: ...:         print(f"converting layer {l}")          qkv_weights = model.state_dict()[f"model.decoder.layers.{l}.s...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `restore_from`

Occurrences: 2

Context: ...DPStrategy())     model_config = MegatronGPTModel.restore_from(input_nemo_file, trainer=dummy_trainer, return_co...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `return_config`

Occurrences: 1

Context: ...tore_from(input_nemo_file, trainer=dummy_trainer, return_config=True)     model_config.tensor_model_parallel_size...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...orm_eps": nemo_config.layernorm_epsilon,         "rope_theta": nemo_config.get("rotary_base", 10000),         ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `rotary_base`

Occurrences: 1

Context: ...m_epsilon,         "rope_theta": nemo_config.get("rotary_base", 10000),         "partial_rotary_factor": nemo_c...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `rotary_percentage`

Occurrences: 1

Context: ...        "partial_rotary_factor": nemo_config.get("rotary_percentage", 1.0),         "tie_word_embeddings": False,    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...s", "token_type_ids"]         )         tokenizer.save_pretrained(output_hf_path)         logging.info(f"Setencepie...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `self_attention`

Occurrences: 5

Context: ...s = model.state_dict()[f"model.decoder.layers.{l}.self_attention.linear_qkv.weight"]         qkv_weights = qkv_wei...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...         q_weights_base_name = f"model.layers.{l}.self_attn.q_proj.weight"         k_weights_base_name = f"mo...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `sequence_parallel`

Occurrences: 1

Context: ...pipeline_model_parallel_size = 1     model_config.sequence_parallel = False     model_config.transformer_engine = Tru...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil from argparse import ArgumentParser from collecti...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `state_dict`

Occurrences: 15

Context: ..._groups      # Embedding     embed_weight = model.state_dict()["model.embedding.word_embeddings.weight"]     e...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...d_argument(         "--cpu-only",         action="store_true",         help="Load model in cpu only. Useful if...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tarfile`

Occurrences: 2

Context: ...f nemo_file.endswith(".nemo"):             import tarfile              archive = tarfile.open(nemo_file, "r...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tensor_model_parallel_size`

Occurrences: 1

Context: ...mmy_trainer, return_config=True)     model_config.tensor_model_parallel_size = 1     model_config.pipeline_model_parallel_size...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...mo_config.get("rotary_percentage", 1.0),         "tie_word_embeddings": False,         "dtype": DTYPE2HF[dtype],       ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...er).converted(), model_input_names=["input_ids", "token_type_ids"]         )         tokenizer.save_pretrained(out...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tokenizer_cfg`

Occurrences: 5

Context: ...odel_config, output_hf_path, nemo_tokenizer):     tokenizer_cfg = model_config.tokenizer     if tokenizer_cfg.lib...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tokenizer_filename`

Occurrences: 2

Context: ...rchive = tarfile.open(nemo_file, "r")             tokenizer_filename = "./" + tokenizer_fn  # exclude 'nemo:' prefix  ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tokenizer_fn`

Occurrences: 4

Context: ...d convert it to a PreTrainedTokenizerFast         tokenizer_fn = tokenizer_cfg.model[5:]         output_tokenize...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ... tokenizer = PreTrainedTokenizerFast(             tokenizer_object=LlamaConverter(tokenizer).converted(), model_inpu...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `torch`

Occurrences: 14

Context: ...arser from collections import OrderedDict  import torch from nemo.collections.common.tokenizers.huggingfa...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `transformer_engine`

Occurrences: 1

Context: ...config.sequence_parallel = False     model_config.transformer_engine = True     if cpu_only:         map_location = to...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...gging from pytorch_lightning import Trainer  from transformers import LlamaTokenizer, PreTrainedTokenizerFast fr...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...port LlamaTokenizer, PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import LlamaConverter   """ Script to convert a n...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...False,         "dtype": DTYPE2HF[dtype],         "transformers_version": "4.32.0.dev0",  # TODO         "use_cache": Tru...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... mlp_gate_proj_base_name = f"model.layers.{l}.mlp.up_proj.weight"              checkpoint[mlp_down_proj_bas...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...formers_version": "4.32.0.dev0",  # TODO         "use_cache": True,         "vocab_size": vocab_size,     }  ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `use_cpu_initialization`

Occurrences: 1

Context: ...cation = torch.device("cpu")         model_config.use_cpu_initialization = True         model_config.dist_ckpt_load_on_dev...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ..._weights_base_name = f"model.layers.{l}.self_attn.v_proj.weight"          checkpoint[q_weights_base_name] ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `v_slice`

Occurrences: 4

Context: ...up, qkv_total_dim, (heads_per_group + 2))         v_slice = torch.arange(heads_per_group + 1, qkv_total_dim...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `v_weights_base_name`

Occurrences: 2

Context: ...model.layers.{l}.self_attn.k_proj.weight"         v_weights_base_name = f"model.layers.{l}.self_attn.v_proj.weight"    ...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...s   def convert_hf_config(nemo_config, tokenizer, vocab_size, dtype, hf_output_path, hf_url="nvidia/Minitron-8...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...mbed_weight = model.state_dict()["model.embedding.word_embeddings.weight"]     embed_weights_base_name = "model.emb...

[View in documentation](convert_nemotron_nemo_to_hf.py_docs.md)

