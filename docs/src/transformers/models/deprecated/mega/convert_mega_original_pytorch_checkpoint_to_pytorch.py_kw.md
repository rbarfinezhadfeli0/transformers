# Keywords: convert_mega_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/deprecated/mega/convert_mega_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 114

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--pretrained...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import AutoTokenizer, MegaConfig, MegaForMaskedLM  from ....utils impo...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `EncoderLayer`

Occurrences: 1

Context: ...M  from ....utils import strtobool   # import the EncoderLayer class used to pretrain # !! NOTE !! this requires...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...modules.mega_layer import MegaEncoderLayer except ImportError:     raise ImportError("You need to install the v...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MegaConfig`

Occurrences: 2

Context: ...mport nn  from transformers import AutoTokenizer, MegaConfig, MegaForMaskedLM  from ....utils import strtobool...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MegaEncoderLayer`

Occurrences: 2

Context: ...e try:     from fairseq.modules.mega_layer import MegaEncoderLayer except ImportError:     raise ImportError("You ne...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MegaForMaskedLM`

Occurrences: 3

Context: ...om transformers import AutoTokenizer, MegaConfig, MegaForMaskedLM  from ....utils import strtobool   # import the E...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MegaLM`

Occurrences: 3

Context: ...e/1qfUO6o5HRdxBblWlw058HVyvaEPhPpH8?usp=sharing # MegaLM outputs hidden states class MegaLM(nn.Module):   ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...rgs.encoder_embed_dim)         self.encoders = nn.ModuleList([MegaEncoderLayer(self.mega_args) for _ in range(...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MovingAverageGatedAttention`

Occurrences: 2

Context: ...iginal repository;         # beta is used in EMA, MovingAverageGatedAttention, and RotaryRelativePositionalBias, and must be re...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMegaForMaskedLM`

Occurrences: 2

Context: ...MaskedLM to avoid confusion with new module class OriginalMegaForMaskedLM(nn.Module):     "A wrapper class for doing masked...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...eights and config file import os import pickle  # PyTorch + new model classes import torch from torch impor...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RotaryRelativePositionalBias`

Occurrences: 1

Context: ... is used in EMA, MovingAverageGatedAttention, and RotaryRelativePositionalBias, and must be renamed due to flax/tf weights      ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...e_pretrained(output_path)     else:         raise RuntimeError(f"Something's broken :(\nOriginal:\n{original_out...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...get("TRUST_REMOTE_CODE", "False")):         raise ValueError(             "This part uses `pickle.load` which ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...s, embed text and return encoder output"      def __init__(self, mega_args, depth, vocab_size):         supe...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...       activation=mega_original_args["mega_args"].activation_fn,         attention_activation=mega_original_args[...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--pretrained_checkpoint_path",         ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_lm_hidden_dense_layer`

Occurrences: 1

Context: ...         add_token_type_embeddings=False,         add_lm_hidden_dense_layer=False,     )      hf_mlm = MegaForMaskedLM(hf_con...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_token_type_embeddings`

Occurrences: 1

Context: ...        nffn_activation_dropout_prob=0.0,         add_token_type_embeddings=False,         add_lm_hidden_dense_layer=False,  ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...on as the path for pretrained weights """  import argparse  # utilities to import the model weights and conf...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_activation`

Occurrences: 1

Context: ...original_args["mega_args"].activation_fn,         attention_activation=mega_original_args["mega_args"].attention_activat...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_activation_fn`

Occurrences: 1

Context: ...ention_activation=mega_original_args["mega_args"].attention_activation_fn,         bidirectional=mega_original_args["mega_a...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...robs_dropout_prob=mega_original_args["mega_args"].attention_dropout,         hidden_dropout_prob=mega_original_args["...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...f.depth = depth      def forward(self, input_ids, attention_mask, batch_first=True, ignore_mask_value=0):         ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...=mega_original_args["mega_args"].dropout,         attention_probs_dropout_prob=mega_original_args["mega_args"].attention_dropout...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `b_param`

Occurrences: 1

Context: ...   new_module_name = module_name.replace("beta", "b_param")         # beta is used in EMA and MovingAverage...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batch_first`

Occurrences: 8

Context: ...     def forward(self, input_ids, attention_mask, batch_first=True, ignore_mask_value=0):         """         C...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...args["mega_args"].encoder_chunk_size > 0,         chunk_size=mega_original_args["mega_args"].encoder_chunk_siz...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_checkpoint_to_huggingface`

Occurrences: 2

Context: ...kpoint located in the user-specified location def convert_checkpoint_to_huggingface(pretrained_checkpoint_path, output_path, includes...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `damping_factor`

Occurrences: 1

Context: ...ame = module_name.replace("move.delta", "ema_gate.damping_factor")         # omega is only used in EMA; renaming t...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decay_factor`

Occurrences: 1

Context: ...ame = module_name.replace("move.alpha", "ema_gate.decay_factor")         # delta is only used in EMA; renaming t...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dropout_prob`

Occurrences: 1

Context: ...original_args["mega_args"].encoder_n_dim,         dropout_prob=mega_original_args["mega_args"].dropout,         ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ema_expansion_matrix`

Occurrences: 1

Context: ...name = module_name.replace("move.beta", "ema_gate.ema_expansion_matrix")             elif "mega_layer.beta" in module_na...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ema_gate`

Occurrences: 6

Context: ...   # the EMA sublayer was renamed from "move" to "ema_gate" for readability, so that is also done here      ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ema_projection_size`

Occurrences: 1

Context: ...nal_args["mega_args"].encoder_hidden_dim,         ema_projection_size=mega_original_args["mega_args"].encoder_n_dim,   ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embedding_layer`

Occurrences: 4

Context: ...)         self.mega_args = mega_args         self.embedding_layer = nn.Embedding(vocab_size, self.mega_args.encoder...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_chunk_size`

Occurrences: 2

Context: ...     use_chunking=mega_original_args["mega_args"].encoder_chunk_size > 0,         chunk_size=mega_original_args["mega_...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 3

Context: ...g_layer = nn.Embedding(vocab_size, self.mega_args.encoder_embed_dim)         self.encoders = nn.ModuleList([MegaEncod...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ... nffn_hidden_size=mega_original_args["mega_args"].encoder_ffn_embed_dim,         normalize_before_ffn=mega_original_args[...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 1

Context: ...intermediate_size=mega_original_args["mega_args"].encoder_hidden_dim,         ema_projection_size=mega_original_args["...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_n_dim`

Occurrences: 1

Context: ...a_projection_size=mega_original_args["mega_args"].encoder_n_dim,         dropout_prob=mega_original_args["mega_ar...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...ab size); otherwise (S, B, V)         """         encoder_output = self.mega(input_ids, attention_mask, batch_firs...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_weights`

Occurrences: 1

Context: ...        os.path.join(pretrained_checkpoint_path, "encoder_weights.pt"), map_location="cpu", weights_only=True      ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_z_dim`

Occurrences: 1

Context: ...presentation_size=mega_original_args["mega_args"].encoder_z_dim,         intermediate_size=mega_original_args["me...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.modules.mega_layer`

Occurrences: 1

Context: ...lt when you install the Mega source try:     from fairseq.modules.mega_layer import MegaEncoderLayer except ImportError:     r...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_dropout`

Occurrences: 1

Context: ...e_feature_dropout=mega_original_args["mega_args"].feature_dropout,         relative_positional_bias=mega_original_a...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `forward`

Occurrences: 5

Context: ...ange(depth)])         self.depth = depth      def forward(self, input_ids, attention_mask, batch_first=True...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ing tokenizer")         tokenizer = AutoTokenizer.from_pretrained(pretrained_checkpoint_path)         tokenizer.sav...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `g_param`

Occurrences: 1

Context: ...  new_module_name = module_name.replace("gamma", "g_param")         # alpha is used in EMA and positional b...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 3

Context: ...)      # create a new config from the old one     hf_config = MegaConfig(         num_hidden_layers=mega_orig...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_mlm`

Occurrences: 7

Context: ...      add_lm_hidden_dense_layer=False,     )      hf_mlm = MegaForMaskedLM(hf_config).eval()      # the or...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_output`

Occurrences: 5

Context: ..._mask, batch_first=True, ignore_mask_value=0)     hf_output = hf_mlm(input_ids, input_mask)[0]      # print s...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...dden_dropout_prob=mega_original_args["mega_args"].hidden_dropout,         activation=mega_original_args["mega_args...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...inal_args["mega_args"].attention_dropout,         hidden_dropout_prob=mega_original_args["mega_args"].hidden_dropout,  ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ab_size=mega_original_args["vocab_size"],         hidden_size=mega_original_args["mega_args"].encoder_embed_dim...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_mask_value`

Occurrences: 6

Context: ...elf, input_ids, attention_mask, batch_first=True, ignore_mask_value=0):         """         Code for a forward pass -...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `includes_tokenizer`

Occurrences: 4

Context: ...gingface(pretrained_checkpoint_path, output_path, includes_tokenizer):     if not strtobool(os.environ.get("TRUST_REMO...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...        self.depth = depth      def forward(self, input_ids, attention_mask, batch_first=True, ignore_mask_va...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_mask`

Occurrences: 4

Context: ...ndint(0, hf_config.vocab_size, size=(4, 256))     input_mask = torch.ones_like(input_ids)     # mask a few tok...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...original_args["mega_args"].encoder_z_dim,         intermediate_size=mega_original_args["mega_args"].encoder_hidden_di...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `kernel_projection_matrix`

Occurrences: 1

Context: ...ame = module_name.replace("move.gamma", "ema_gate.kernel_projection_matrix")             elif "mega_layer.gamma" in module_n...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 4

Context: ...riginal Mega encoder:",         original_mlm.mega.load_state_dict(             torch.load(                 os.path....

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 3

Context: ...retrained_checkpoint_path, "encoder_weights.pt"), map_location="cpu", weights_only=True             )         ),...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_positions`

Occurrences: 1

Context: ..._original_args["mega_args"].rel_pos_bias,         max_positions=mega_original_args["mega_args"].max_source_positi...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...    max_positions=mega_original_args["mega_args"].max_source_positions,         nffn_hidden_size=mega_original_args["meg...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mega_args`

Occurrences: 27

Context: ...nd return encoder output"      def __init__(self, mega_args, depth, vocab_size):         super().__init__()  ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mega_layer`

Occurrences: 3

Context: ...all the Mega source try:     from fairseq.modules.mega_layer import MegaEncoderLayer except ImportError:     r...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mega_original_args`

Occurrences: 23

Context: ...oint_path, "model_args.pkl"), "rb") as f:         mega_original_args = pickle.load(f)      # load the original encoder...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mlm_head`

Occurrences: 4

Context: ...MegaLM(mega_args, depth, vocab_size)         self.mlm_head = nn.Linear(mega_args.encoder_embed_dim, vocab_si...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mlm_head_weights`

Occurrences: 2

Context: ...        os.path.join(pretrained_checkpoint_path, "mlm_head_weights.pt"), map_location="cpu", weights_only=True      ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...th open(os.path.join(pretrained_checkpoint_path, "model_args.pkl"), "rb") as f:         mega_original_args = p...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `module_name`

Occurrences: 20

Context: ...coders.state_dict()     updated_keys = {}     for module_name in original_state_dict:         new_module_name =...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `n_classes`

Occurrences: 1

Context: ...    tensors, and returns a tensor of size (batch, n_classes) containing classification logits          Other ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_module_name`

Occurrences: 12

Context: ...  for module_name in original_state_dict:         new_module_name = None         # have to handle gamma, beta, and ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `nffn_activation_dropout_prob`

Occurrences: 1

Context: ...new arguments added for HF implementation         nffn_activation_dropout_prob=0.0,         add_token_type_embeddings=False,    ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `nffn_hidden_size`

Occurrences: 1

Context: ...l_args["mega_args"].max_source_positions,         nffn_hidden_size=mega_original_args["mega_args"].encoder_ffn_embed...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_affine`

Occurrences: 1

Context: ...type,         normalize_before_mega=True,         norm_affine=True,         use_feature_dropout=mega_original_a...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `normalization_type`

Occurrences: 2

Context: ...inal_args["mega_args"].truncation_length,         normalization_type=mega_original_args["mega_args"].normalization_typ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `normalize_before`

Occurrences: 1

Context: ...malize_before_ffn=mega_original_args["mega_args"].normalize_before,         # new arguments added for HF implementat...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `normalize_before_ffn`

Occurrences: 1

Context: ..._args["mega_args"].encoder_ffn_embed_dim,         normalize_before_ffn=mega_original_args["mega_args"].normalize_before,...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `normalize_before_mega`

Occurrences: 1

Context: ...nal_args["mega_args"].normalization_type,         normalize_before_mega=True,         norm_affine=True,         use_featu...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...m the old one     hf_config = MegaConfig(         num_hidden_layers=mega_original_args["depth"],         vocab_size=m...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...vocab_size, size=(4, 256))     input_mask = torch.ones_like(input_ids)     # mask a few tokens to make sure m...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_mlm`

Occurrences: 6

Context: ...ckle.load(f)      # load the original encoder     original_mlm = OriginalMegaForMaskedLM(**mega_original_args).e...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_output`

Occurrences: 5

Context: ...t_mask[:, -10:] = 0      # run forward passes     original_output = original_mlm(input_ids, input_mask, batch_first...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_state_dict`

Occurrences: 5

Context: ...renaming previously confusing parameter names     original_state_dict = original_mlm.mega.encoders.state_dict()     upd...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_path`

Occurrences: 5

Context: ...kpoint_to_huggingface(pretrained_checkpoint_path, output_path, includes_tokenizer):     if not strtobool(os.env...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...iginal checkpoint repo",     )      args = parser.parse_args()      convert_checkpoint_to_huggingface(args.pre...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pickle`

Occurrences: 4

Context: ...he model weights and config file import os import pickle  # PyTorch + new model classes import torch from ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrained_checkpoint_path`

Occurrences: 8

Context: ...ed location def convert_checkpoint_to_huggingface(pretrained_checkpoint_path, output_path, includes_tokenizer):     if not str...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `qk_bias`

Occurrences: 1

Context: ...   new_module_name = module_name.replace("beta", "qk_bias")             else:                 new_module_na...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `qk_weight`

Occurrences: 1

Context: ...  new_module_name = module_name.replace("gamma", "qk_weight")             else:                 new_module_na...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rel_pos_bias`

Occurrences: 1

Context: ...e_positional_bias=mega_original_args["mega_args"].rel_pos_bias,         max_positions=mega_original_args["mega_a...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_positional_bias`

Occurrences: 1

Context: ...iginal_args["mega_args"].feature_dropout,         relative_positional_bias=mega_original_args["mega_args"].rel_pos_bias,    ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `residual_weight`

Occurrences: 1

Context: ...ame = module_name.replace("move.omega", "ema_gate.residual_weight")          if new_module_name:             update...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... if success:         print("Yay!")         hf_mlm.save_pretrained(output_path)     else:         raise RuntimeError...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `shared_representation_size`

Occurrences: 1

Context: ...inal_args["mega_args"].encoder_embed_dim,         shared_representation_size=mega_original_args["mega_args"].encoder_z_dim,   ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ... original_state_dict = original_mlm.mega.encoders.state_dict()     updated_keys = {}     for module_name in or...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...(         "--includes_tokenizer",         action="store_true",         help="Use this flag if there is a Huggi...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `strtobool`

Occurrences: 2

Context: ...egaConfig, MegaForMaskedLM  from ....utils import strtobool   # import the EncoderLayer class used to pretrai...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `there`

Occurrences: 2

Context: ...   - clone the Mega repo and install fairseq from there     1. git clone https://github.com/facebookresea...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 9

Context: ...port pickle  # PyTorch + new model classes import torch from torch import nn  from transformers import Au...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...l classes import torch from torch import nn  from transformers import AutoTokenizer, MegaConfig, MegaForMaskedLM...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `truncation_length`

Occurrences: 1

Context: ...       truncation=mega_original_args["mega_args"].truncation_length,         normalization_type=mega_original_args["m...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `updated_keys`

Occurrences: 5

Context: ...ict = original_mlm.mega.encoders.state_dict()     updated_keys = {}     for module_name in original_state_dict: ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_chunking`

Occurrences: 1

Context: ...original_args["mega_args"].bidirectional,         use_chunking=mega_original_args["mega_args"].encoder_chunk_siz...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_feature_dropout`

Occurrences: 1

Context: ...fore_mega=True,         norm_affine=True,         use_feature_dropout=mega_original_args["mega_args"].feature_dropout, ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `used`

Occurrences: 7

Context: ...mport strtobool   # import the EncoderLayer class used to pretrain # !! NOTE !! this requires the versio...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...output"      def __init__(self, mega_args, depth, vocab_size):         super().__init__()         self.mega_ar...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ..._path, "encoder_weights.pt"), map_location="cpu", weights_only=True             )         ),     )     print(   ...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...tional embeddings     hf_mlm.mega.embedding_layer.word_embeddings.weight = original_mlm.mega.embedding_layer.weight...

[View in documentation](convert_mega_original_pytorch_checkpoint_to_pytorch.py_docs.md)

