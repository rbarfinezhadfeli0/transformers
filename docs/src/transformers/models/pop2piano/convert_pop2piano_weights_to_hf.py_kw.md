# Keywords: convert_pop2piano_weights_to_hf.py

**File**: `src/transformers/models/pop2piano/convert_pop2piano_weights_to_hf.py`
**Keywords extracted**: 30

---

## Keyword Index

### `DenseReluDense`

Occurrences: 12

Context: ...ayer 1     state_dict[f"encoder.block.{i}.layer.1.DenseReluDense.wi_0.weight"] = official_weights["state_dict"][  ...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `EncDecAttention`

Occurrences: 8

Context: ...ayer 1     state_dict[f"decoder.block.{i}.layer.1.EncDecAttention.q.weight"] = official_weights["state_dict"][     ...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `Pop2PianoConfig`

Occurrences: 2

Context: ...port json  import torch  from transformers import Pop2PianoConfig, Pop2PianoForConditionalGeneration   ############...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `SelfAttention`

Occurrences: 20

Context: ...ttention bias state_dict["encoder.block.0.layer.0.SelfAttention.relative_attention_bias.weight"] = official_weigh...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `detokenize`

Occurrences: 4

Context: ...ER ##########################  # the tokenize and detokenize methods are taken from the official implementatio...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ... for both encoder and decoder state_dict["encoder.embed_tokens.weight"] = official_weights["state_dict"]["transf...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...ecoder.embed_tokens.weight"]  state_dict["encoder.final_layer_norm.weight"] = official_weights["state_dict"][     "t...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...e config and init the model cfg = Pop2PianoConfig.from_pretrained("sweetcocoa/pop2piano") model = Pop2PianoForCondi...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...ow how tokenizer vocab was constructed"""  import json  import torch  from transformers import Pop2Piano...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 10

Context: ...     ]     state_dict[f"encoder.block.{i}.layer.0.layer_norm.weight"] = official_weights["state_dict"][       ...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...former.decoder.final_layer_norm.weight" ]  # load lm_head, mel_conditioner.emb and shared state_dict["lm_he...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...block.{i}.layer.2.layer_norm.weight"     ]  model.load_state_dict(state_dict, strict=True)  # save the weights torc...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `mel_conditioner`

Occurrences: 3

Context: ...coder.final_layer_norm.weight" ]  # load lm_head, mel_conditioner.emb and shared state_dict["lm_head.weight"] = off...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `midi_tokenizer`

Occurrences: 2

Context: ...ano/blob/fac11e8dcfc73487513f4588e8d0c22a22f2fdc5/midi_tokenizer.py#L34 def tokenize(idx, token_type, n_special=4,...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `n_note`

Occurrences: 8

Context: ...py#L34 def tokenize(idx, token_type, n_special=4, n_note=128, n_velocity=2):     if token_type == "TOKEN_T...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `n_special`

Occurrences: 11

Context: ...di_tokenizer.py#L34 def tokenize(idx, token_type, n_special=4, n_note=128, n_velocity=2):     if token_type =...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `n_velocity`

Occurrences: 5

Context: ...okenize(idx, token_type, n_special=4, n_note=128, n_velocity=2):     if token_type == "TOKEN_TIME":         re...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ..."]  # load each encoder blocks for i in range(cfg.num_layers):     # layer 0     state_dict[f"encoder.block.{i...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `official_weights`

Occurrences: 33

Context: ...op2piano/blob/main/model-1999-val_0.67311615.ckpt official_weights = torch.load("./model-1999-val_0.67311615.ckpt", ...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...ue)  # save the weights torch.save(state_dict, "./pytorch_model.bin")  ########################## TOKENIZER #####...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `relative_attention_bias`

Occurrences: 4

Context: ...state_dict["encoder.block.0.layer.0.SelfAttention.relative_attention_bias.weight"] = official_weights["state_dict"][     "t...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 67

Context: ...del-1999-val_0.67311615.ckpt", weights_only=True) state_dict = {}   # load the config and init the model cfg =...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `time_idx_offset`

Occurrences: 2

Context: ...enize(idx, n_special=4, n_note=128, n_velocity=2, time_idx_offset=0):     if idx >= n_special + n_note + n_velocity...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `token_type`

Occurrences: 5

Context: ...a22f2fdc5/midi_tokenizer.py#L34 def tokenize(idx, token_type, n_special=4, n_note=128, n_velocity=2):     if t...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...##### TOKENIZER ##########################  # the tokenize and detokenize methods are taken from the officia...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...zer vocab was constructed"""  import json  import torch  from transformers import Pop2PianoConfig, Pop2Pi...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...s constructed"""  import json  import torch  from transformers import Pop2PianoConfig, Pop2PianoForConditionalGe...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... of the tokenizer decoder = {} for i in range(cfg.vocab_size):     decoder.update({i: f"{detokenize(i)[1]}_{de...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... = torch.load("./model-1999-val_0.67311615.ckpt", weights_only=True) state_dict = {}   # load the config and ini...

[View in documentation](convert_pop2piano_weights_to_hf.py_docs.md)

