# Keywords: convert_mamba_ssm_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mamba/convert_mamba_ssm_checkpoint_to_pytorch.py`
**Keywords extracted**: 68

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...port math  import torch  from transformers import AutoTokenizer, MambaConfig, MambaForCausalLM from transformers....

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...utf-8 # Copyright 2024 state-spaces/mamba org and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...   if not is_mamba_ssm_available():         raise ImportError(             "Calling convert_mamba_ssm_checkpoin...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `MambaConfig`

Occurrences: 8

Context: ...rt torch  from transformers import AutoTokenizer, MambaConfig, MambaForCausalLM from transformers.utils import ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `MambaLMHeadModel`

Occurrences: 2

Context: ...    from mamba_ssm.models.mixer_seq_simple import MambaLMHeadModel      def convert_ssm_config_to_hf_config(config_s...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ogits, hf_model_logits, atol=1e-3):         raise ValueError("The converted model did not return the same logi...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         "--mamba_checkpoint_file",...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e `mamba_ssm` package to be installed."""  import argparse import json import math  import torch  from trans...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_json_file`

Occurrences: 5

Context: ...gface_model_file(     mamba_checkpoint_path: str, config_json_file: str, output_dir: str ) -> None:     if not is_ma...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_mamba`

Occurrences: 1

Context: ..._mamba_ssm_available():     from mamba_ssm.models.config_mamba import MambaConfig as MambaConfigSSM     from mam...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_ssm`

Occurrences: 7

Context: ...eadModel      def convert_ssm_config_to_hf_config(config_ssm: MambaConfigSSM) -> MambaConfig:         """Conve...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `convert_mamba_checkpoint_file_to_huggingface_model_file`

Occurrences: 3

Context: ..."Model conversion validated successfully.")   def convert_mamba_checkpoint_file_to_huggingface_model_file(     mamba_checkpoint_path: str, config_json_file...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `convert_mamba_ssm_checkpoint_to_huggingface_model`

Occurrences: 3

Context: ...nfo() logger = logging.get_logger(__name__)   def convert_mamba_ssm_checkpoint_to_huggingface_model(     original_state_dict: dict, original_ssm_conf...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `convert_ssm_config_to_hf_config`

Occurrences: 2

Context: ...mixer_seq_simple import MambaLMHeadModel      def convert_ssm_config_to_hf_config(config_ssm: MambaConfigSSM) -> MambaConfig:      ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `converted_state_dict`

Occurrences: 2

Context: ...ts need to be renamed between the two models.     converted_state_dict = original_state_dict      # Load reshaped state ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...config         hf_config.hidden_size = config_ssm.d_model         hf_config.intermediate_size = config_ssm....

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...CausalLM(hf_config)     tokenizer = AutoTokenizer.from_pretrained("EleutherAI/gpt-neox-20b")     hf_model.load_stat...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def convert_mamba_ssm_checkpoint_to_h...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 9

Context: ...sm to a MambaConfig from transformers."""         hf_config = MambaConfig()         # Set config hidden size,...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 10

Context: ...reshaped state dict into a huggingface model.     hf_model = MambaForCausalLM(hf_config)     tokenizer = Aut...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `hf_model_logits`

Occurrences: 2

Context: ...logits = original_model(input_ids).logits         hf_model_logits = hf_model(input_ids).logits     if not torch.all...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...rectly from the original config         hf_config.hidden_size = config_ssm.d_model         hf_config.intermedia...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...mers.utils import logging from transformers.utils.import_utils import is_mamba_ssm_available   if is_mamba_ssm_a...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...ct)      hf_model = hf_model.to(torch_device)     input_ids = tokenizer("Hey how are you doing?", return_tens...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...idden_size = config_ssm.d_model         hf_config.intermediate_size = config_ssm.d_model * 2         hf_config.time_s...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...tall mamba_ssm`."         )     if not torch.cuda.is_available():         raise ValueError(             "This sc...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 4

Context: ...gging from transformers.utils.import_utils import is_mamba_ssm_available   if is_mamba_ssm_available():     from mamba_ssm...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ckage to be installed."""  import argparse import json import math  import torch  from transformers impo...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `json_file`

Occurrences: 2

Context: ... open(config_json_file, "r", encoding="utf-8") as json_file:         original_ssm_config_dict = json.load(jso...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...retrained("EleutherAI/gpt-neox-20b")     hf_model.load_state_dict(converted_state_dict)     return (hf_model, token...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ..., MambaForCausalLM from transformers.utils import logging from transformers.utils.import_utils import is_ma...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `mamba_checkpoint_file`

Occurrences: 2

Context: ...    parser.add_argument(         "-i",         "--mamba_checkpoint_file",         type=str,         required=True,       ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `mamba_checkpoint_path`

Occurrences: 3

Context: ...ba_checkpoint_file_to_huggingface_model_file(     mamba_checkpoint_path: str, config_json_file: str, output_dir: str ) ->...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `mamba_ssm`

Occurrences: 13

Context: ...n be used to convert checkpoints provided in the `mamba_ssm` library into the format provided in HuggingFace ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `mamba_ssm.models.config_mamba`

Occurrences: 1

Context: ...available   if is_mamba_ssm_available():     from mamba_ssm.models.config_mamba import MambaConfig as MambaConfigSSM     from mam...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `mamba_ssm.models.mixer_seq_simple`

Occurrences: 1

Context: ...mba import MambaConfig as MambaConfigSSM     from mamba_ssm.models.mixer_seq_simple import MambaLMHeadModel      def convert_ssm_conf...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...al_state_dict = torch.load(mamba_checkpoint_path, map_location="cpu", weights_only=True)     with open(config_js...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `math`

Occurrences: 2

Context: ...installed."""  import argparse import json import math  import torch  from transformers import AutoToken...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `mixer_seq_simple`

Occurrences: 1

Context: ...onfig as MambaConfigSSM     from mamba_ssm.models.mixer_seq_simple import MambaLMHeadModel      def convert_ssm_conf...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...         hf_config.num_hidden_layers = config_ssm.n_layer         vocab_size = config_ssm.vocab_size       ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   # Assert model logits are close     with torch.no_grad():         original_model_logits = original_model...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ....ceil(config_ssm.d_model / 16)          hf_config.num_hidden_layers = config_ssm.n_layer         vocab_size = config_...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_config`

Occurrences: 2

Context: ...original model."""     torch_device = "cuda"      original_config = MambaConfigSSM(**original_ssm_config_dict)     ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 3

Context: ... = MambaConfigSSM(**original_ssm_config_dict)     original_model = MambaLMHeadModel(original_config).to(torch_devi...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_model_logits`

Occurrences: 2

Context: ...ogits are close     with torch.no_grad():         original_model_logits = original_model(input_ids).logits         hf_mod...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_ssm_config`

Occurrences: 2

Context: ...l it with `pip install mamba_ssm`."         )     original_ssm_config = MambaConfigSSM(**original_ssm_config_dict)     ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_ssm_config_dict`

Occurrences: 7

Context: ...huggingface_model(     original_state_dict: dict, original_ssm_config_dict: dict ) -> tuple[MambaForCausalLM, AutoTokenizer]...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_state_dict`

Occurrences: 7

Context: ...rt_mamba_ssm_checkpoint_to_huggingface_model(     original_state_dict: dict, original_ssm_config_dict: dict ) -> tuple[...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `output_dir`

Occurrences: 6

Context: ...amba_checkpoint_path: str, config_json_file: str, output_dir: str ) -> None:     if not is_mamba_ssm_available...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `pad_vocab_size_multiple`

Occurrences: 5

Context: ...       vocab_size = config_ssm.vocab_size         pad_vocab_size_multiple = config_ssm.pad_vocab_size_multiple         if (...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nverted output model to."     )     args = parser.parse_args()      convert_mamba_checkpoint_file_to_huggingfa...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `paths`

Occurrences: 1

Context: ...g_json_file}")     # Load weights and config from paths     original_state_dict = torch.load(mamba_checkp...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 1

Context: ... model to {output_dir}")      # Save new model to pytorch_dump_path     hf_model.save_pretrained(output_dir)     toke...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...,         required=True,         help="Path to a `pytorch_model.bin` mamba_ssm checkpoint file to be converted.",...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  input_ids = tokenizer("Hey how are you doing?", return_tensors="pt")["input_ids"].to(torch_device)     # Assert ...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... Save new model to pytorch_dump_path     hf_model.save_pretrained(output_dir)     tokenizer.save_pretrained(output_...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...e = vocab_size         return hf_config   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def con...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `time_step_rank`

Occurrences: 1

Context: ...e_size = config_ssm.d_model * 2         hf_config.time_step_rank = math.ceil(config_ssm.d_model / 16)          hf_...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ...  import argparse import json import math  import torch  from transformers import AutoTokenizer, MambaCon...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...rns the same output as the original model."""     torch_device = "cuda"      original_config = MambaConfigSSM(**...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... library into the format provided in HuggingFace `transformers`. It depends on the `mamba_ssm` package to be ins...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `transformers.`

Occurrences: 2

Context: ...AutoTokenizer, MambaConfig, MambaForCausalLM from transformers.utils import logging from transformers.utils.impor...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...AutoTokenizer, MambaConfig, MambaForCausalLM from transformers.utils import logging from transformers.utils.import_uti...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...salLM from transformers.utils import logging from transformers.utils.import_utils import is_mamba_ssm_available   if is_mamba_ssm_a...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `validate_converted_model`

Occurrences: 2

Context: ...tate_dict)     return (hf_model, tokenizer)   def validate_converted_model(     original_state_dict: dict, original_ssm_conf...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ig.num_hidden_layers = config_ssm.n_layer         vocab_size = config_ssm.vocab_size         pad_vocab_size_mu...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...h.load(mamba_checkpoint_path, map_location="cpu", weights_only=True)     with open(config_json_file, "r", encodi...

[View in documentation](convert_mamba_ssm_checkpoint_to_pytorch.py_docs.md)

