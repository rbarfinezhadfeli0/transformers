# Keywords: convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/visual_bert/convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 60

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...dding_dim": 1024}         else:             raise NotImplementedError(f"No implementation found for `{checkpoint_path}`...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...oint."""  import argparse from collections import OrderedDict from pathlib import Path  import torch  from tran...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ollections import OrderedDict from pathlib import Path  import torch  from transformers import (     Vis...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ..._folder_path", type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()     conve...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VisualBert`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert VisualBert checkpoint."""  import argparse from collections ...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VisualBertConfig`

Occurrences: 2

Context: ...ath  import torch  from transformers import (     VisualBertConfig,     VisualBertForMultipleChoice,     VisualBertF...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VisualBertForMultipleChoice`

Occurrences: 2

Context: ...m transformers import (     VisualBertConfig,     VisualBertForMultipleChoice,     VisualBertForPreTraining,     VisualBertForQ...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VisualBertForPreTraining`

Occurrences: 2

Context: ...lBertConfig,     VisualBertForMultipleChoice,     VisualBertForPreTraining,     VisualBertForQuestionAnswering,     VisualBe...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VisualBertForQuestionAnswering`

Occurrences: 2

Context: ...MultipleChoice,     VisualBertForPreTraining,     VisualBertForQuestionAnswering,     VisualBertForVisualReasoning, ) from transfo...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VisualBertForVisualReasoning`

Occurrences: 2

Context: ...Training,     VisualBertForQuestionAnswering,     VisualBertForVisualReasoning, ) from transformers.utils import logging   loggi...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument("orig_checkpoint_path", type=str, help="A path to...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert VisualBert checkpoint."""  import argparse from collections import OrderedDict from pathlib ...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 15

Context: ...    "vqa_pre_trained.th", ]   def load_state_dict(checkpoint_path):     sd = torch.load(checkpoint_path, map_locati...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...t VisualBert checkpoint."""  import argparse from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_params`

Occurrences: 9

Context: ...         if "vcr" in checkpoint_path:             config_params = {"visual_embedding_dim": 512}         elif "vqa...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_visual_bert_checkpoint`

Occurrences: 2

Context: ...ns.bias"]     return new_d   @torch.no_grad() def convert_visual_bert_checkpoint(checkpoint_path, pytorch_dump_folder_path):     "...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detector_d`

Occurrences: 2

Context: ...ig.max_position_embeddings).expand((1, -1))     # detector_d = OrderedDict()     for key in d:         if "det...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ckpoints     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  rename_keys_prefix = [     ("bert.bert...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_new_dict`

Occurrences: 2

Context: ...ion="cpu", weights_only=True)     return sd   def get_new_dict(d, config, rename_keys_prefix=rename_keys_prefix)...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...fine_tuned.th",     "vqa_pre_trained.th", ]   def load_state_dict(checkpoint_path):     sd = torch.load(checkpoint_...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...VisualReasoning, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...point_path):     sd = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     return sd   def get...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...t.embeddings.position_ids"] = torch.arange(config.max_position_embeddings).expand((1, -1))     # detector_d = OrderedDict()...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 9

Context: ...t Config     if "pre" in checkpoint_path:         model_type = "pretraining"         if "vcr" in checkpoint_pa...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `name_pair`

Occurrences: 3

Context: ...       continue         new_key = key         for name_pair in rename_keys_prefix:             new_key = new_...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_d`

Occurrences: 6

Context: ...nfig, rename_keys_prefix=rename_keys_prefix):     new_d = OrderedDict()     new_d["visual_bert.embeddings...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 4

Context: ...ctor.','')] = d[key]             continue         new_key = key         for name_pair in rename_keys_prefix...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...tate_dict = load_state_dict(checkpoint_path)      new_state_dict = get_new_dict(state_dict, config)      if model_...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..."cls.predictions.bias"]     return new_d   @torch.no_grad() def convert_visual_bert_checkpoint(checkpoint_p...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...  config_params = {"visual_embedding_dim": 2048, "num_labels": 3129}             model_type = "vqa"         el...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `orig_checkpoint_path`

Occurrences: 2

Context: ...   # Required parameters     parser.add_argument("orig_checkpoint_path", type=str, help="A path to .th on local filesyst...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()     convert_visual_bert_checkpoint(args.orig_ch...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse from collections import OrderedDict from pathlib import Path  import torch  from transformers impo...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings_visual`

Occurrences: 1

Context: ...s_visual", "visual_token_type_embeddings"),     ("position_embeddings_visual", "visual_position_embeddings"),     ("projection...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...= OrderedDict()     new_d["visual_bert.embeddings.position_ids"] = torch.arange(config.max_position_embeddings)....

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...f convert_visual_bert_checkpoint(checkpoint_path, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_prefix`

Occurrences: 4

Context: ...ity_info() logger = logging.get_logger(__name__)  rename_keys_prefix = [     ("bert.bert", "visual_bert"),     ("bert....

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  rename_k...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...onfig(**config_params)      # Load State Dict     state_dict = load_state_dict(checkpoint_path)      new_state...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings_visual`

Occurrences: 1

Context: ...s", "cls"),     ("bert.classifier", "cls"),     ("token_type_embeddings_visual", "visual_token_type_embeddings"),     ("position...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...port OrderedDict from pathlib import Path  import torch  from transformers import (     VisualBertConfig,...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...Dict from pathlib import Path  import torch  from transformers import (     VisualBertConfig,     VisualBertForM...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...swering,     VisualBertForVisualReasoning, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vcr_coco_pre_train`

Occurrences: 1

Context: ..._fine_tuned.th",     "nlvr2_pre_trained.th",     "vcr_coco_pre_train.th",     "vcr_fine_tune.th",     "vcr_pre_train.t...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vcr_fine_tune`

Occurrences: 1

Context: ...re_trained.th",     "vcr_coco_pre_train.th",     "vcr_fine_tune.th",     "vcr_pre_train.th",     "vqa_coco_pre_tr...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vcr_pre_train`

Occurrences: 1

Context: ..._coco_pre_train.th",     "vcr_fine_tune.th",     "vcr_pre_train.th",     "vqa_coco_pre_trained.th",     "vqa_fine...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `visual_bert`

Occurrences: 2

Context: ...ame__)  rename_keys_prefix = [     ("bert.bert", "visual_bert"),     ("bert.cls", "cls"),     ("bert.classifier...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `visual_embedding_dim`

Occurrences: 8

Context: ...in checkpoint_path:             config_params = {"visual_embedding_dim": 512}         elif "vqa_advanced" in checkpoint_...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `visual_position_embeddings`

Occurrences: 1

Context: ...embeddings"),     ("position_embeddings_visual", "visual_position_embeddings"),     ("projection", "visual_projection"), ]  AC...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ...visual_position_embeddings"),     ("projection", "visual_projection"), ]  ACCEPTABLE_CHECKPOINTS = [     "nlvr2_coco_...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `visual_token_type_embeddings`

Occurrences: 1

Context: ...r", "cls"),     ("token_type_embeddings_visual", "visual_token_type_embeddings"),     ("position_embeddings_visual", "visual_pos...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vqa_advanced`

Occurrences: 3

Context: ...ams = {"visual_embedding_dim": 512}         elif "vqa_advanced" in checkpoint_path:             config_params = ...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vqa_coco_pre_trained`

Occurrences: 1

Context: ... "vcr_fine_tune.th",     "vcr_pre_train.th",     "vqa_coco_pre_trained.th",     "vqa_fine_tuned.th",     "vqa_pre_traine...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vqa_fine_tuned`

Occurrences: 1

Context: ...re_train.th",     "vqa_coco_pre_trained.th",     "vqa_fine_tuned.th",     "vqa_pre_trained.th", ]   def load_state...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vqa_pre_trained`

Occurrences: 1

Context: ...co_pre_trained.th",     "vqa_fine_tuned.th",     "vqa_pre_trained.th", ]   def load_state_dict(checkpoint_path):   ...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     return sd   def get_new_dict(d, config,...

[View in documentation](convert_visual_bert_original_pytorch_checkpoint_to_pytorch.py_docs.md)

