# Keywords: convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/xlm_roberta_xl/convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 81

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertIntermediate`

Occurrences: 2

Context: ...ansformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAtten...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ....modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertS...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertOutput`

Occurrences: 2

Context: ...import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertSelfOutput, ) fro...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...tIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertSelfOutput, ) from transformers.models.r...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BertSelfOutput`

Occurrences: 2

Context: ...Layer,     BertOutput,     BertSelfAttention,     BertSelfOutput, ) from transformers.models.roberta.modeling_robe...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `FairseqRobertaModel`

Occurrences: 2

Context: ...rom fairseq.models.roberta import RobertaModel as FairseqRobertaModel from fairseq.modules import TransformerSentenceEn...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...ERTa doesn't use them.      model.roberta.encoder.LayerNorm.weight = roberta_sent_encoder.layer_norm.weight  ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ype_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq     )     if classificati...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RobertaAttention`

Occurrences: 2

Context: ...ansformers.models.roberta.modeling_roberta import RobertaAttention from transformers.utils import logging   if versi...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ...q import torch from fairseq.models.roberta import RobertaModel as FairseqRobertaModel from fairseq.modules impor...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TransformerSentenceEncoderLayer`

Occurrences: 2

Context: ...s FairseqRobertaModel from fairseq.modules import TransformerSentenceEncoderLayer from packaging import version  from transformers ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `XLMRobertaConfig`

Occurrences: 2

Context: ...ackaging import version  from transformers import XLMRobertaConfig, XLMRobertaXLForMaskedLM, XLMRobertaXLForSequence...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--roberta_checkpoint_path", default=Non...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert RoBERTa checkpoint."""  import argparse import pathlib  import fairseq import torch from ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bert_output`

Occurrences: 4

Context: ... roberta_layer.fc1.bias          # output         bert_output: BertOutput = layer.output         assert bert_ou...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_head`

Occurrences: 7

Context: ...ckpoint_path: str, pytorch_dump_folder_path: str, classification_head: bool ):     """     Copy/paste/tweak roberta's w...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_heads`

Occurrences: 6

Context: ...n_head:         config.num_labels = roberta.model.classification_heads["mnli"].out_proj.weight.shape[0]      print("Our ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_xlm_roberta_xl_checkpoint_to_pytorch`

Occurrences: 2

Context: ... SAMPLE_TEXT = "Hello world! cécé herlolip"   def convert_xlm_roberta_xl_checkpoint_to_pytorch(     roberta_checkpoint_path: str, pytorch_dump_f...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...position_embeddings.weight = roberta_sent_encoder.embed_positions.weight     model.roberta.embeddings.token_type_em...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...taConfig(         vocab_size=roberta_sent_encoder.embed_tokens.num_embeddings,         hidden_size=roberta.cfg.m...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...rs,         num_attention_heads=roberta.cfg.model.encoder_attention_heads,         intermediate_size=roberta.cfg.model.enco...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...embeddings,         hidden_size=roberta.cfg.model.encoder_embed_dim,         num_hidden_layers=roberta.cfg.model.enco...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...eads,         intermediate_size=roberta.cfg.model.encoder_ffn_embed_dim,         max_position_embeddings=514,         typ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ..._dim,         num_hidden_layers=roberta.cfg.model.encoder_layers,         num_attention_heads=roberta.cfg.model.en...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ath(pytorch_dump_folder_path).mkdir(parents=True, exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...oberta.model.classification_heads["mnli"](roberta.extract_features(input_ids))     else:         their_output = robe...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 6

Context: ...point."""  import argparse import pathlib  import fairseq import torch from fairseq.models.roberta import R...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.models.roberta`

Occurrences: 1

Context: ... import pathlib  import fairseq import torch from fairseq.models.roberta import RobertaModel as FairseqRobertaModel from f...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.modules`

Occurrences: 1

Context: ...a import RobertaModel as FairseqRobertaModel from fairseq.modules import TransformerSentenceEncoderLayer from packa...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...rm         layer.LayerNorm.weight = roberta_layer.final_layer_norm.weight         layer.LayerNorm.bias = roberta_lay...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ucture.     """     roberta = FairseqRobertaModel.from_pretrained(roberta_checkpoint_path)     roberta.eval()  # di...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...")  logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_TEXT = "Hello world! cécé herlo...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...sent_encoder.embed_tokens.num_embeddings,         hidden_size=roberta.cfg.model.encoder_embed_dim,         num_...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...  # Let's check that we get the same results.     input_ids: torch.Tensor = roberta.encode(SAMPLE_TEXT).unsqu...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...oberta.cfg.model.encoder_attention_heads,         intermediate_size=roberta.cfg.model.encoder_ffn_embed_dim,         ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...     assert (             roberta_layer.self_attn.k_proj.weight.data.shape             == roberta_layer.se...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...a.encoder.LayerNorm.weight = roberta_sent_encoder.layer_norm.weight     model.roberta.encoder.LayerNorm.bias =...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...mbeddings=514,         type_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq     )   ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 12

Context: ...oj.bias     else:         # LM Head         model.lm_head.dense.weight = roberta.model.encoder.lm_head.dens...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...t RobertaAttention from transformers.utils import logging   if version.parse(fairseq.__version__) < version...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_absolute_diff`

Occurrences: 3

Context: ...  print(our_output.shape, their_output.shape)     max_absolute_diff = torch.max(torch.abs(our_output - their_output))...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...=roberta.cfg.model.encoder_ffn_embed_dim,         max_position_embeddings=514,         type_vocab_size=1,         layer_nor...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...uenceClassification from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...ertSelfOutput, ) from transformers.models.roberta.modeling_roberta import RobertaAttention from transformers.utils i...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._layers=roberta.cfg.model.encoder_layers,         num_attention_heads=roberta.cfg.model.encoder_attention_heads,       ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...     vocab_size=roberta_sent_encoder.embed_tokens.num_embeddings,         hidden_size=roberta.cfg.model.encoder_em...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...size=roberta.cfg.model.encoder_embed_dim,         num_hidden_layers=roberta.cfg.model.encoder_layers,         num_att...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...     )     if classification_head:         config.num_labels = roberta.model.classification_heads["mnli"].out_...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_output`

Occurrences: 4

Context: ...SAMPLE_TEXT).unsqueeze(0)  # batch of size 1      our_output = model(input_ids)[0]     if classification_head:...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...bels = roberta.model.classification_heads["mnli"].out_proj.weight.shape[0]      print("Our RoBERTa config:",...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...dules import TransformerSentenceEncoderLayer from packaging import version  from transformers import XLMRober...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nal classification head."     )     args = parser.parse_args()     convert_xlm_roberta_xl_checkpoint_to_pytorc...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 2

Context: ...rt RoBERTa checkpoint."""  import argparse import pathlib  import fairseq import torch from fairseq.models....

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ....embed_tokens.weight     model.roberta.embeddings.position_embeddings.weight = roberta_sent_encoder.embed_positions.wei...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...int_to_pytorch(     roberta_checkpoint_path: str, pytorch_dump_folder_path: str, classification_head: bool ):     """     Co...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...data.shape             == roberta_layer.self_attn.q_proj.weight.data.shape             == roberta_layer.se...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `roberta_checkpoint_path`

Occurrences: 4

Context: ...convert_xlm_roberta_xl_checkpoint_to_pytorch(     roberta_checkpoint_path: str, pytorch_dump_folder_path: str, classificati...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `roberta_layer`

Occurrences: 23

Context: ...ertLayer = model.roberta.encoder.layer[i]         roberta_layer: TransformerSentenceEncoderLayer = roberta_sent_e...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `roberta_sent_encoder`

Occurrences: 7

Context: ...t_path)     roberta.eval()  # disable dropout     roberta_sent_encoder = roberta.model.encoder.sentence_encoder     conf...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 19

Context: ...layer_norm.bias          # self attention         self_attn: BertSelfAttention = layer.attention.self        ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...ertaAttention = layer.attention         attention.self_attn_layer_norm.weight = roberta_layer.self_attn_layer_norm.weigh...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_output`

Occurrences: 4

Context: ...roj.bias          # self-attention output         self_output: BertSelfOutput = layer.attention.output         ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sentence_encoder`

Occurrences: 1

Context: ...     roberta_sent_encoder = roberta.model.encoder.sentence_encoder     config = XLMRobertaConfig(         vocab_size...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... Exception("requires fairseq >= 1.0.0a")  logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_T...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--classification_head", action="store_true", help="Whether to convert a final classification...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `their_output`

Occurrences: 5

Context: ...input_ids)[0]     if classification_head:         their_output = roberta.model.classification_heads["mnli"](robe...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...bed_positions.weight     model.roberta.embeddings.token_type_embeddings.weight.data = torch.zeros_like(         model.rob...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ...rt argparse import pathlib  import fairseq import torch from fairseq.models.roberta import RobertaModel a...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...eEncoderLayer from packaging import version  from transformers import XLMRobertaConfig, XLMRobertaXLForMaskedLM,...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.bert.modeling_bert`

Occurrences: 1

Context: ...kedLM, XLMRobertaXLForSequenceClassification from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.roberta.modeling_roberta`

Occurrences: 1

Context: ...    BertSelfAttention,     BertSelfOutput, ) from transformers.models.roberta.modeling_roberta import RobertaAttention from transformers.utils i...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rta.modeling_roberta import RobertaAttention from transformers.utils import logging   if version.parse(fairseq.__versi...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...dim,         max_position_embeddings=514,         type_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch defaul...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...data.shape             == roberta_layer.self_attn.v_proj.weight.data.shape             == torch.Size((conf...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `version`

Occurrences: 3

Context: ...sformerSentenceEncoderLayer from packaging import version  from transformers import XLMRobertaConfig, XLMRo...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ce_encoder     config = XLMRobertaConfig(         vocab_size=roberta_sent_encoder.embed_tokens.num_embeddings,...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...ts.     # Embeddings     model.roberta.embeddings.word_embeddings.weight = roberta_sent_encoder.embed_tokens.weight...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...eddings.token_type_embeddings.weight.data = torch.zeros_like(         model.roberta.embeddings.token_type_embe...

[View in documentation](convert_xlm_roberta_xl_original_pytorch_checkpoint_to_pytorch.py_docs.md)

