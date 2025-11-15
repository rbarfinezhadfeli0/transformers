# Keywords: convert_unispeech_original_s3prl_checkpoint_to_pytorch.py

**File**: `src/transformers/models/unispeech_sat/convert_unispeech_original_s3prl_checkpoint_to_pytorch.py`
**Keywords extracted**: 42

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--base_model_...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `ForAudioFrameClassification`

Occurrences: 1

Context: ..._config, downstream_dict)     elif arch.endswith("ForAudioFrameClassification"):         hf_model = convert_diarization(base_mo...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `ForSequenceClassification`

Occurrences: 1

Context: ... hf_config.architectures[0]     if arch.endswith("ForSequenceClassification"):         hf_model = convert_classification(base...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..._config, downstream_dict)     else:         raise NotImplementedError(f"S3PRL weights conversion is not supported for {...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechSatConfig`

Occurrences: 2

Context: ...rse  import torch  from transformers import (     UniSpeechSatConfig,     UniSpeechSatForAudioFrameClassification,    ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechSatForAudioFrameClassification`

Occurrences: 2

Context: ...transformers import (     UniSpeechSatConfig,     UniSpeechSatForAudioFrameClassification,     UniSpeechSatForSequenceClassification,     U...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechSatForSequenceClassification`

Occurrences: 2

Context: ...     UniSpeechSatForAudioFrameClassification,     UniSpeechSatForSequenceClassification,     UniSpeechSatForXVector,     Wav2Vec2FeatureE...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--base_model_name", default=None, type=...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert Hubert checkpoint."""  import argparse  import torch  from transformers import (     Uni...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `base_model_name`

Occurrences: 13

Context: ...get_logger(__name__)   def convert_classification(base_model_name, hf_config, downstream_dict):     model = UniSpee...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rt_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, model_dump_path):     """     Copy/paste/tweak m...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 4

Context: ...d() def convert_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, model_dump_path):     """     C...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_classification`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def convert_classification(base_model_name, hf_config, downstream_dict):    ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_diarization`

Occurrences: 2

Context: ...del.post_net.linear.bias"]     return model   def convert_diarization(base_model_name, hf_config, downstream_dict):    ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_s3prl_checkpoint`

Occurrences: 2

Context: ...ctive.W"]     return model   @torch.no_grad() def convert_s3prl_checkpoint(base_model_name, config_path, checkpoint_path, mo...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_xvector`

Occurrences: 2

Context: ..._dict["model.linear.bias"]     return model   def convert_xvector(base_model_name, hf_config, downstream_dict):    ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...     base_model_name, return_attention_mask=True, do_normalize=False     )      arch = hf_config.architectures[0...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `downstream_dict`

Occurrences: 22

Context: ...onvert_classification(base_model_name, hf_config, downstream_dict):     model = UniSpeechSatForSequenceClassificati...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...ure_extractor.module.{i}.kernel.bias"]      model.feature_extractor.weight.data = downstream_dict["model.utterancelev...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `framelevel_feature_extractor`

Occurrences: 2

Context: ...eight.data = downstream_dict[             f"model.framelevel_feature_extractor.module.{i}.kernel.weight"         ]         model...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...    model = UniSpeechSatForSequenceClassification.from_pretrained(base_model_name, config=hf_config)     model.proj...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def convert_classification(base_model...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 13

Context: ...__)   def convert_classification(base_model_name, hf_config, downstream_dict):     model = UniSpeechSatForSeq...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_feature_extractor`

Occurrences: 2

Context: ...iSpeechSatConfig.from_pretrained(config_path)     hf_feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(      ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 5

Context: ...ch.endswith("ForSequenceClassification"):         hf_model = convert_classification(base_model_name, hf_conf...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...ta = downstream_dict["connector.bias"]     for i, kernel_size in enumerate(hf_config.tdnn_kernel):         mode...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `layer_weights`

Occurrences: 1

Context: ...f_config.use_weighted_layer_sum:         hf_model.layer_weights.data = checkpoint["Featurizer"]["weights"]      h...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ... """     checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      downstream_dict = ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `model_dump_path`

Occurrences: 5

Context: ...nt(base_model_name, config_path, checkpoint_path, model_dump_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...eam_dict["objective.W"]     return model   @torch.no_grad() def convert_s3prl_checkpoint(base_model_name, c...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to the final converted model.")     args = parser.parse_args()     convert_s3prl_checkpoint(args.base_model_na...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `post_net`

Occurrences: 2

Context: ...l.classifier.weight.data = downstream_dict["model.post_net.linear.weight"]     model.classifier.bias.data = ...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...tractor.from_pretrained(         base_model_name, return_attention_mask=True, do_normalize=False     )      arch = hf_con...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...Featurizer"]["weights"]      hf_feature_extractor.save_pretrained(model_dump_path)     hf_model.save_pretrained(mod...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...av2Vec2FeatureExtractor,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def con...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `tdnn_kernel`

Occurrences: 1

Context: ...s"]     for i, kernel_size in enumerate(hf_config.tdnn_kernel):         model.tdnn[i].kernel.weight.data = down...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rt Hubert checkpoint."""  import argparse  import torch  from transformers import (     UniSpeechSatConfi...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...eckpoint."""  import argparse  import torch  from transformers import (     UniSpeechSatConfig,     UniSpeechSat...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 1

Context: ...n is not supported for {arch}")      if hf_config.use_weighted_layer_sum:         hf_model.layer_weights.data = checkpoint...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `utterancelevel_feature_extractor`

Occurrences: 4

Context: ...re_extractor.weight.data = downstream_dict["model.utterancelevel_feature_extractor.linear1.weight"]     model.feature_extractor.bias...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      downstream_dict = checkpoint["Downstre...

[View in documentation](convert_unispeech_original_s3prl_checkpoint_to_pytorch.py_docs.md)

