# Keywords: convert_hubert_original_s3prl_checkpoint_to_pytorch.py

**File**: `src/transformers/models/hubert/convert_hubert_original_s3prl_checkpoint_to_pytorch.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--base_model_...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HubertConfig`

Occurrences: 2

Context: ... argparse  import torch  from transformers import HubertConfig, HubertForSequenceClassification, Wav2Vec2Feature...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HubertForSequenceClassification`

Occurrences: 2

Context: ...ort torch  from transformers import HubertConfig, HubertForSequenceClassification, Wav2Vec2FeatureExtractor, logging   logging.set_...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...["select"] not in SUPPORTED_MODELS:         raise NotImplementedError(f"The supported s3prl models are {SUPPORTED_MODEL...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `UtteranceLevel`

Occurrences: 1

Context: ...ogging.get_logger(__name__)  SUPPORTED_MODELS = ["UtteranceLevel"]   @torch.no_grad() def convert_s3prl_checkpoint...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--base_model_name", default=None, type=...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert Hubert checkpoint."""  import argparse  import torch  from transformers import HubertCon...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `base_model_name`

Occurrences: 5

Context: ...]   @torch.no_grad() def convert_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, model_dump_path): ...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rt_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, model_dump_path):     """     Copy/paste/tweak m...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 4

Context: ...d() def convert_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, model_dump_path):     """     C...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_s3prl_checkpoint`

Occurrences: 2

Context: ...ODELS = ["UtteranceLevel"]   @torch.no_grad() def convert_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, mo...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...     base_model_name, return_attention_mask=True, do_normalize=False     )      if hf_congfig.use_weighted_layer...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `downstream_dict`

Occurrences: 5

Context: ...ported s3prl models are {SUPPORTED_MODELS}")      downstream_dict = checkpoint["Downstream"]      hf_congfig = Hube...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `downstream_expert`

Occurrences: 1

Context: ..., weights_only=True)     if checkpoint["Config"]["downstream_expert"]["modelrc"]["select"] not in SUPPORTED_MODELS:  ...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...oint["Downstream"]      hf_congfig = HubertConfig.from_pretrained(config_path)     hf_model = HubertForSequenceClas...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SUPPORTED_MODELS = ["UtteranceLevel"] ...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_congfig`

Occurrences: 3

Context: ...  downstream_dict = checkpoint["Downstream"]      hf_congfig = HubertConfig.from_pretrained(config_path)     h...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_feature_extractor`

Occurrences: 2

Context: ...retrained(base_model_name, config=hf_congfig)     hf_feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(      ...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 7

Context: ...g = HubertConfig.from_pretrained(config_path)     hf_model = HubertForSequenceClassification.from_pretrained...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `layer_weights`

Occurrences: 1

Context: ..._congfig.use_weighted_layer_sum:         hf_model.layer_weights.data = checkpoint["Featurizer"]["weights"]      h...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ... """     checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     if checkpoint["Conf...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `model_dump_path`

Occurrences: 5

Context: ...nt(base_model_name, config_path, checkpoint_path, model_dump_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...)  SUPPORTED_MODELS = ["UtteranceLevel"]   @torch.no_grad() def convert_s3prl_checkpoint(base_model_name, c...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to the final converted model.")     args = parser.parse_args()     convert_s3prl_checkpoint(args.base_model_na...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `post_net`

Occurrences: 2

Context: ...l.classifier.weight.data = downstream_dict["model.post_net.linear.weight"]     hf_model.classifier.bias.data...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...tractor.from_pretrained(         base_model_name, return_attention_mask=True, do_normalize=False     )      if hf_congfig...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ....post_net.linear.bias"]      hf_feature_extractor.save_pretrained(model_dump_path)     hf_model.save_pretrained(mod...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...tion, Wav2Vec2FeatureExtractor, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SUPPORTE...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rt Hubert checkpoint."""  import argparse  import torch  from transformers import HubertConfig, HubertFor...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...eckpoint."""  import argparse  import torch  from transformers import HubertConfig, HubertForSequenceClassificat...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 1

Context: ...True, do_normalize=False     )      if hf_congfig.use_weighted_layer_sum:         hf_model.layer_weights.data = checkpoint...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     if checkpoint["Config"]["downstream_exp...

[View in documentation](convert_hubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

