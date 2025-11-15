# Keywords: convert_xmod_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/xmod/convert_xmod_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 94

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 5

Context: ...config.hidden_size))         ):             raise AssertionError("Dimensions of self-attention weights do not matc...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `FairseqXmodModel`

Occurrences: 2

Context: ...orch from fairseq.models.xmod import XMODModel as FairseqXmodModel from packaging import version  from transformers ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...d doesn't use them.      model.roberta.embeddings.LayerNorm.weight = xmod_sent_encoder.layernorm_embedding.we...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 8

Context: ...eckpoint."""  import argparse from pathlib import Path  import fairseq import torch from fairseq.models....

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ype_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq         pre_norm=xmod.cfg...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `XMODModel`

Occurrences: 1

Context: ...rseq import torch from fairseq.models.xmod import XMODModel as FairseqXmodModel from packaging import version...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `XmodConfig`

Occurrences: 2

Context: ...ackaging import version  from transformers import XmodConfig, XmodForMaskedLM, XmodForSequenceClassification f...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `XmodForSequenceClassification`

Occurrences: 2

Context: ... transformers import XmodConfig, XmodForMaskedLM, XmodForSequenceClassification from transformers.utils import logging   if versi...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `adapter_layer_norm`

Occurrences: 7

Context: ...getattr(xmod.cfg.model, "bottleneck", 2),         adapter_layer_norm=xmod.cfg.model.adapter_layer_norm,         adapte...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `adapter_modules`

Occurrences: 5

Context: ...er_layer_norm.bias          if sorted(bert_output.adapter_modules.keys()) != sorted(xmod_layer.adapter_modules.keys...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `adapter_reduction_factor`

Occurrences: 1

Context: ...=xmod.cfg.model.encoder_normalize_before,         adapter_reduction_factor=getattr(xmod.cfg.model, "bottleneck", 2),        ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `adapter_reuse_layer_norm`

Occurrences: 2

Context: ...r_norm=xmod.cfg.model.adapter_layer_norm,         adapter_reuse_layer_norm=xmod.cfg.model.adapter_reuse_layer_norm,         ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--xmod_checkpoint_path", default=None, ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert X-MOD checkpoint."""  import argparse from pathlib import Path  import fairseq import t...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bert_output`

Occurrences: 11

Context: ...s = xmod_layer.fc1.bias          # output         bert_output = layer.output         if bert_output.dense.weigh...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_file`

Occurrences: 1

Context: ...h=str(Path(xmod_checkpoint_path).parent),         checkpoint_file=Path(xmod_checkpoint_path).name,         _name="x...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_head`

Occurrences: 7

Context: ...ckpoint_path: str, pytorch_dump_folder_path: str, classification_head: bool ):     data_dir = Path("data_bin")     xmod...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_heads`

Occurrences: 6

Context: ...tion_head:         config.num_labels = xmod.model.classification_heads["mnli"].out_proj.weight.shape[0]      print("Our ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_xmod_checkpoint_to_pytorch`

Occurrences: 2

Context: ...= "Hello, World!" SAMPLE_LANGUAGE = "en_XX"   def convert_xmod_checkpoint_to_pytorch(     xmod_checkpoint_path: str, pytorch_dump_fold...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `data_bin`

Occurrences: 1

Context: ...classification_head: bool ):     data_dir = Path("data_bin")     xmod = FairseqXmodModel.from_pretrained(   ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `data_dir`

Occurrences: 3

Context: ...older_path: str, classification_head: bool ):     data_dir = Path("data_bin")     xmod = FairseqXmodModel.fr...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `data_name_or_path`

Occurrences: 1

Context: ...",         task="multilingual_masked_lm",         data_name_or_path=str(data_dir),         bpe="sentencepiece",      ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...gs.position_embeddings.weight = xmod_sent_encoder.embed_positions.weight     model.roberta.embeddings.token_type_em...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ... XmodConfig(         vocab_size=xmod_sent_encoder.embed_tokens.num_embeddings,         hidden_size=xmod.cfg.mode...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ayers,         num_attention_heads=xmod.cfg.model.encoder_attention_heads,         intermediate_size=xmod.cfg.model.encoder...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...um_embeddings,         hidden_size=xmod.cfg.model.encoder_embed_dim,         num_hidden_layers=xmod.cfg.model.encoder...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...n_heads,         intermediate_size=xmod.cfg.model.encoder_ffn_embed_dim,         max_position_embeddings=514,         typ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...bed_dim,         num_hidden_layers=xmod.cfg.model.encoder_layers,         num_attention_heads=xmod.cfg.model.encod...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_normalize_before`

Occurrences: 1

Context: ...t used in fairseq         pre_norm=xmod.cfg.model.encoder_normalize_before,         adapter_reduction_factor=getattr(xmod.cf...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ath(pytorch_dump_folder_path).mkdir(parents=True, exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...ut = xmod.model.classification_heads["mnli"](xmod.extract_features(input_ids))     else:         their_output = xmod...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 7

Context: ... import argparse from pathlib import Path  import fairseq import torch from fairseq.models.xmod import XMOD...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.models.xmod`

Occurrences: 1

Context: ...lib import Path  import fairseq import torch from fairseq.models.xmod import XMODModel as FairseqXmodModel from packagi...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...        bert_output.LayerNorm.weight = xmod_layer.final_layer_norm.weight         bert_output.LayerNorm.bias = xmod_...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_adapter`

Occurrences: 5

Context: ...ert_output.adapter_modules[lang_code]             from_adapter = xmod_layer.adapter_modules[lang_code]          ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ir = Path("data_bin")     xmod = FairseqXmodModel.from_pretrained(         model_name_or_path=str(Path(xmod_checkpo...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...")  logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_TEXT = "Hello, World!" SAMPLE_L...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...sent_encoder.embed_tokens.num_embeddings,         hidden_size=xmod.cfg.model.encoder_embed_dim,         num_hid...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...  # Let's check that we get the same results.     input_ids = xmod.encode(SAMPLE_TEXT).unsqueeze(0)  # batch ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...s=xmod.cfg.model.encoder_attention_heads,         intermediate_size=xmod.cfg.model.encoder_ffn_embed_dim,         max...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...        if not (             xmod_layer.self_attn.k_proj.weight.data.shape             == xmod_layer.self_...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lang_code`

Occurrences: 3

Context: ... of language adapters do not match.")         for lang_code in xmod_layer.adapter_modules:             to_ada...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lang_id`

Occurrences: 1

Context: ...lse:         their_output = xmod.model(input_ids, lang_id=[SAMPLE_LANGUAGE])[0]     print(our_output.shape,...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...         # end of layer      if xmod_sent_encoder.layer_norm is not None:         model.roberta.encoder.LayerN...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...mbeddings=514,         type_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch default used in fairseq         ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_embedding`

Occurrences: 2

Context: ...a.embeddings.LayerNorm.weight = xmod_sent_encoder.layernorm_embedding.weight     model.roberta.embeddings.LayerNorm.bia...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 12

Context: ...oj.bias     else:         # LM Head         model.lm_head.dense.weight = xmod.model.encoder.lm_head.dense.w...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ln_before_adapter`

Occurrences: 2

Context: ...=xmod.cfg.model.adapter_reuse_layer_norm,         ln_before_adapter=xmod.cfg.model.ln_before_adapter,         languag...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...enceClassification from transformers.utils import logging   if version.parse(fairseq.__version__) < version...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_absolute_diff`

Occurrences: 3

Context: ...  print(our_output.shape, their_output.shape)     max_absolute_diff = torch.max(torch.abs(our_output - their_output))...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ize=xmod.cfg.model.encoder_ffn_embed_dim,         max_position_embeddings=514,         type_vocab_size=1,         layer_nor...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ... xmod = FairseqXmodModel.from_pretrained(         model_name_or_path=str(Path(xmod_checkpoint_path).parent),         c...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `multilingual_masked_lm`

Occurrences: 1

Context: ...od_base",         arch="xmod_base",         task="multilingual_masked_lm",         data_name_or_path=str(data_dir),       ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...den_layers=xmod.cfg.model.encoder_layers,         num_attention_heads=xmod.cfg.model.encoder_attention_heads,         i...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...        vocab_size=xmod_sent_encoder.embed_tokens.num_embeddings,         hidden_size=xmod.cfg.model.encoder_embed...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...en_size=xmod.cfg.model.encoder_embed_dim,         num_hidden_layers=xmod.cfg.model.encoder_layers,         num_attent...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...     )     if classification_head:         config.num_labels = xmod.model.classification_heads["mnli"].out_pro...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_output`

Occurrences: 4

Context: ...oberta.set_default_language(SAMPLE_LANGUAGE)      our_output = model(input_ids)[0]     if classification_head:...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ..._labels = xmod.model.classification_heads["mnli"].out_proj.weight.shape[0]      print("Our X-MOD config:", c...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ls.xmod import XMODModel as FairseqXmodModel from packaging import version  from transformers import XmodConf...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nal classification head."     )     args = parser.parse_args()     convert_xmod_checkpoint_to_pytorch(        ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...onvert X-MOD checkpoint."""  import argparse from pathlib import Path  import fairseq import torch from fai...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ....embed_tokens.weight     model.roberta.embeddings.position_embeddings.weight = xmod_sent_encoder.embed_positions.weight...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pre_norm`

Occurrences: 1

Context: ...=1e-5,  # PyTorch default used in fairseq         pre_norm=xmod.cfg.model.encoder_normalize_before,         ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...kpoint_to_pytorch(     xmod_checkpoint_path: str, pytorch_dump_folder_path: str, classification_head: bool ):     data_dir =...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ht.data.shape             == xmod_layer.self_attn.q_proj.weight.data.shape             == xmod_layer.self_...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 19

Context: ...coder.layers[i]          # self attention         self_attn = layer.attention.self         if not (          ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...        self_output.LayerNorm.weight = xmod_layer.self_attn_layer_norm.weight         self_output.LayerNorm.bias = xmod_...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_output`

Occurrences: 6

Context: ...roj.bias          # self-attention output         self_output = layer.attention.output         if self_output.d...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sentence_encoder`

Occurrences: 1

Context: ...xmod)      xmod_sent_encoder = xmod.model.encoder.sentence_encoder     config = XmodConfig(         vocab_size=xmod_...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sentencepiece_model`

Occurrences: 1

Context: ...r(data_dir),         bpe="sentencepiece",         sentencepiece_model=str(Path(xmod_checkpoint_path).parent / "sentence...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_default_language`

Occurrences: 1

Context: ...unsqueeze(0)  # batch of size 1     model.roberta.set_default_language(SAMPLE_LANGUAGE)      our_output = model(input_id...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...raise Exception("requires fairseq < v2")  logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_T...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_dict`

Occurrences: 1

Context: ...ath).parent / "sentencepiece.bpe.model"),         src_dict=str(data_dir / "dict.txt"),     )     xmod.eval()...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--classification_head", action="store_true", help="Whether to convert a final classification...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `their_output`

Occurrences: 5

Context: ...input_ids)[0]     if classification_head:         their_output = xmod.model.classification_heads["mnli"](xmod.ex...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `to_adapter`

Occurrences: 5

Context: ...g_code in xmod_layer.adapter_modules:             to_adapter = bert_output.adapter_modules[lang_code]         ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...bed_positions.weight     model.roberta.embeddings.token_type_embeddings.weight.data = torch.zeros_like(         model.rob...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ...e from pathlib import Path  import fairseq import torch from fairseq.models.xmod import XMODModel as Fair...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rseqXmodModel from packaging import version  from transformers import XmodConfig, XmodForMaskedLM, XmodForSequen...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...odForMaskedLM, XmodForSequenceClassification from transformers.utils import logging   if version.parse(fairseq.__versi...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...dim,         max_position_embeddings=514,         type_vocab_size=1,         layer_norm_eps=1e-5,  # PyTorch defaul...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ht.data.shape             == xmod_layer.self_attn.v_proj.weight.data.shape             == torch.Size((conf...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `version`

Occurrences: 5

Context: ...ODModel as FairseqXmodModel from packaging import version  from transformers import XmodConfig, XmodForMask...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...sentence_encoder     config = XmodConfig(         vocab_size=xmod_sent_encoder.embed_tokens.num_embeddings,   ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...ts.     # Embeddings     model.roberta.embeddings.word_embeddings.weight = xmod_sent_encoder.embed_tokens.weight   ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `xmod_base`

Occurrences: 2

Context: ...e=Path(xmod_checkpoint_path).name,         _name="xmod_base",         arch="xmod_base",         task="multili...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `xmod_checkpoint_path`

Occurrences: 6

Context: ...XX"   def convert_xmod_checkpoint_to_pytorch(     xmod_checkpoint_path: str, pytorch_dump_folder_path: str, classificati...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `xmod_layer`

Occurrences: 28

Context: ...   layer = model.roberta.encoder.layer[i]         xmod_layer = xmod_sent_encoder.layers[i]          # self att...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `xmod_sent_encoder`

Occurrences: 10

Context: ...od.eval()  # disable dropout     print(xmod)      xmod_sent_encoder = xmod.model.encoder.sentence_encoder     config ...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...eddings.token_type_embeddings.weight.data = torch.zeros_like(         model.roberta.embeddings.token_type_embe...

[View in documentation](convert_xmod_original_pytorch_checkpoint_to_pytorch.py_docs.md)

