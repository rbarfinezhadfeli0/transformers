# Keywords: convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/data2vec/convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 76

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertIntermediate`

Occurrences: 2

Context: ...ansformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAtten...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ....modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertS...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertOutput`

Occurrences: 2

Context: ...import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertSelfOutput, )  # ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...tIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertSelfOutput, )  # IMPORTANT: In order for...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertSelfOutput`

Occurrences: 2

Context: ...Layer,     BertOutput,     BertSelfAttention,     BertSelfOutput, )  # IMPORTANT: In order for this script to run,...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...sn't use them.     model.data2vec_text.embeddings.LayerNorm.weight = data2vec_sent_encoder.layernorm_embeddin...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ype_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq     )     if classificati...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TransformerSentenceEncoderLayer`

Occurrences: 2

Context: ... fairseq import torch from fairseq.modules import TransformerSentenceEncoderLayer from packaging import version  from transformers ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_path", default=None, type=...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert data2vec checkpoint."""  import argparse import os import pathlib  import fairseq import t...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bert_output`

Occurrences: 7

Context: ...data2vec_layer.fc1.bias          # output         bert_output: BertOutput = layer.output         assert bert_ou...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_file`

Occurrences: 1

Context: ...from_pretrained(         data2vec_checkpoint_dir, checkpoint_file=data2vec_checkpoint_file_name     )     data2vec....

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...ed parameters     parser.add_argument(         "--checkpoint_path", default=None, type=str, required=True, help="Pa...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_head`

Occurrences: 7

Context: ...ckpoint_path: str, pytorch_dump_folder_path: str, classification_head: bool ):     """     Copy/paste/tweak data2vec's ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_heads`

Occurrences: 6

Context: ..._head:         config.num_labels = data2vec.model.classification_heads["mnli"].out_proj.weight.shape[0]     print("Our B...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_data2vec_checkpoint_to_pytorch`

Occurrences: 2

Context: ... SAMPLE_TEXT = "Hello world! cécé herlolip"   def convert_data2vec_checkpoint_to_pytorch(     data2vec_checkpoint_path: str, pytorch_dump_...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...osition_embeddings.weight = data2vec_sent_encoder.embed_positions.weight     model.data2vec_text.embeddings.token_t...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...tConfig(         vocab_size=data2vec_sent_encoder.embed_tokens.num_embeddings,         hidden_size=data2vec_mode...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...,         num_attention_heads=data2vec_model.args.encoder_attention_heads,         intermediate_size=data2vec_model.args.en...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...beddings,         hidden_size=data2vec_model.args.encoder_embed_dim,         num_hidden_layers=data2vec_model.args.en...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...ds,         intermediate_size=data2vec_model.args.encoder_ffn_embed_dim,         max_position_embeddings=514,         typ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...im,         num_hidden_layers=data2vec_model.args.encoder_layers,         num_attention_heads=data2vec_model.args....

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ath(pytorch_dump_folder_path).mkdir(parents=True, exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...a2vec.model.classification_heads["mnli"](data2vec.extract_features(input_ids))     else:         their_output = data...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 7

Context: ... import argparse import os import pathlib  import fairseq import torch from fairseq.modules import Transfor...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.modules`

Occurrences: 1

Context: ... import pathlib  import fairseq import torch from fairseq.modules import TransformerSentenceEncoderLayer from packa...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...    bert_output.LayerNorm.weight = data2vec_layer.final_layer_norm.weight         bert_output.LayerNorm.bias = data2...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...checkpoint_path)     data2vec = Data2VecTextModel.from_pretrained(         data2vec_checkpoint_dir, checkpoint_file...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_TEXT = "Hello world! cécé herlo...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...sent_encoder.embed_tokens.num_embeddings,         hidden_size=data2vec_model.args.encoder_embed_dim,         nu...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `https`

Occurrences: 2

Context: ... to download the dictionary: `dict.txt` from wget https://dl.fbaipublicfiles.com/fairseq/models/roberta.l...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...  # Let's check that we get the same results.     input_ids: torch.Tensor = data2vec.encode(SAMPLE_TEXT).unsq...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...a2vec_model.args.encoder_attention_heads,         intermediate_size=data2vec_model.args.encoder_ffn_embed_dim,       ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...tion.self         assert data2vec_layer.self_attn.k_proj.weight.data.shape == torch.Size(             (con...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ....encoder.lm_head.dense.bias         model.lm_head.layer_norm.weight = data2vec_model.encoder.lm_head.layer_nor...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...mbeddings=514,         type_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq     )   ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_embedding`

Occurrences: 2

Context: ...beddings.LayerNorm.weight = data2vec_sent_encoder.layernorm_embedding.weight     model.data2vec_text.embeddings.LayerNo...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 12

Context: ...oj.bias     else:         # LM Head         model.lm_head.dense.weight = data2vec_model.encoder.lm_head.den...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...s/data2vec_text.py from transformers.utils import logging   if version.parse(fairseq.__version__) < version...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_absolute_diff`

Occurrences: 3

Context: ...  print(our_output.shape, their_output.shape)     max_absolute_diff = torch.max(torch.abs(our_output - their_output))...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ata2vec_model.args.encoder_ffn_embed_dim,         max_position_embeddings=514,         type_vocab_size=1,         layer_nor...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ata2VecTextModel, ) from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ayers=data2vec_model.args.encoder_layers,         num_attention_heads=data2vec_model.args.encoder_attention_heads,     ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...    vocab_size=data2vec_sent_encoder.embed_tokens.num_embeddings,         hidden_size=data2vec_model.args.encoder_...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ze=data2vec_model.args.encoder_embed_dim,         num_hidden_layers=data2vec_model.args.encoder_layers,         num_a...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...     )     if classification_head:         config.num_labels = data2vec.model.classification_heads["mnli"].out...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_output`

Occurrences: 4

Context: ...SAMPLE_TEXT).unsqueeze(0)  # batch of size 1      our_output = model(input_ids)[0]     if classification_head:...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 9

Context: ...els = data2vec.model.classification_heads["mnli"].out_proj.weight.shape[0]     print("Our BERT config:", con...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...dules import TransformerSentenceEncoderLayer from packaging import version  from transformers import (     Da...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nal classification head."     )     args = parser.parse_args()     convert_data2vec_checkpoint_to_pytorch(    ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 2

Context: ... checkpoint."""  import argparse import os import pathlib  import fairseq import torch from fairseq.modules...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ..._tokens.weight     model.data2vec_text.embeddings.position_embeddings.weight = data2vec_sent_encoder.embed_positions.we...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...nt_to_pytorch(     data2vec_checkpoint_path: str, pytorch_dump_folder_path: str, classification_head: bool ):     """     Co...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...        )         assert data2vec_layer.self_attn.q_proj.weight.data.shape == torch.Size(             (con...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 23

Context: ...coder.layers[i]          # self attention         self_attn: BertSelfAttention = layer.attention.self        ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...    self_output.LayerNorm.weight = data2vec_layer.self_attn_layer_norm.weight         self_output.LayerNorm.bias = data2...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_output`

Occurrences: 7

Context: ...roj.bias          # self-attention output         self_output: BertSelfOutput = layer.attention.output         ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sentence_encoder`

Occurrences: 1

Context: ...   data2vec_sent_encoder = data2vec_model.encoder.sentence_encoder     config = Data2VecTextConfig(         vocab_si...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... Exception("requires fairseq >= 0.9.0")   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_T...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--classification_head", action="store_true", help="Whether to convert a final classification...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `their_output`

Occurrences: 5

Context: ...input_ids)[0]     if classification_head:         their_output = data2vec.model.classification_heads["mnli"](dat...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...sitions.weight     model.data2vec_text.embeddings.token_type_embeddings.weight.data = torch.zeros_like(         model.dat...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 12

Context: ...e import os import pathlib  import fairseq import torch from fairseq.modules import TransformerSentenceEn...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...eEncoderLayer from packaging import version  from transformers import (     Data2VecTextConfig,     Data2VecText...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.bert.modeling_bert`

Occurrences: 1

Context: ...enceClassification,     Data2VecTextModel, ) from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...in/examples/data2vec/models/data2vec_text.py from transformers.utils import logging   if version.parse(fairseq.__versi...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...dim,         max_position_embeddings=514,         type_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch defaul...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...        )         assert data2vec_layer.self_attn.v_proj.weight.data.shape == torch.Size(             (con...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `version`

Occurrences: 3

Context: ...sformerSentenceEncoderLayer from packaging import version  from transformers import (     Data2VecTextConfi...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ..._encoder     config = Data2VecTextConfig(         vocab_size=data2vec_sent_encoder.embed_tokens.num_embeddings...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `wget`

Occurrences: 1

Context: ... sure to download the dictionary: `dict.txt` from wget https://dl.fbaipublicfiles.com/fairseq/models/rob...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...  # Embeddings     model.data2vec_text.embeddings.word_embeddings.weight = data2vec_sent_encoder.embed_tokens.weigh...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...eddings.token_type_embeddings.weight.data = torch.zeros_like(         model.data2vec_text.embeddings.token_typ...

[View in documentation](convert_data2vec_text_original_pytorch_checkpoint_to_pytorch.py_docs.md)

