# Keywords: processing_mgp_str.py

**File**: `src/transformers/models/mgp_str/processing_mgp_str.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...r class for MGP-STR."""  from transformers import AutoTokenizer from transformers.utils import is_torch_available...

[View in documentation](processing_mgp_str.py_docs.md)

### `DecodeType`

Occurrences: 7

Context: ...if is_torch_available():     import torch   class DecodeType(ExplicitEnum):     CHARACTER = "char"     BPE = "...

[View in documentation](processing_mgp_str.py_docs.md)

### `DecoderType`

Occurrences: 1

Context: ...del prediction logits.             format (`Union[DecoderType, str]`):                 Type of model prediction...

[View in documentation](processing_mgp_str.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ..._available from transformers.utils.generic import ExplicitEnum  from ...processing_utils import ProcessorMixin f...

[View in documentation](processing_mgp_str.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_mgp_str.py_docs.md)

### `MgpstrProcessor`

Occurrences: 5

Context: ...E)   @requires(backends=("sentencepiece",)) class MgpstrProcessor(ProcessorMixin):     r"""     Constructs a MGP-ST...

[View in documentation](processing_mgp_str.py_docs.md)

### `MgpstrTokenizer`

Occurrences: 4

Context: ...the functionalities of `ViTImageProcessor`] and [`MgpstrTokenizer`]. See the     [`~MgpstrProcessor.__call__`] and ...

[View in documentation](processing_mgp_str.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...        This method forwards all its arguments to PreTrainedTokenizer's [`~PreTrainedTokenizer.batch_decode`]. Please  ...

[View in documentation](processing_mgp_str.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ort ExplicitEnum  from ...processing_utils import ProcessorMixin from ...utils.import_utils import requires   if i...

[View in documentation](processing_mgp_str.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mages is None and text is None:             raise ValueError("You need to specify either an `images` or `text`...

[View in documentation](processing_mgp_str.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...MgpstrTokenizer`]. See the     [`~MgpstrProcessor.__call__`] and [`~MgpstrProcessor.batch_decode`] for more ...

[View in documentation](processing_mgp_str.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_mgp_str.py_docs.md)

### `_decode_helper`

Occurrences: 4

Context: ...ds.size(0)          char_strs, char_scores = self._decode_helper(char_preds, "char")         bpe_strs, bpe_scores ...

[View in documentation](processing_mgp_str.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...MgpstrProcessor.__call__`] and [`~MgpstrProcessor.batch_decode`] for more information.      Args:         image_...

[View in documentation](processing_mgp_str.py_docs.md)

### `batch_max_length`

Occurrences: 2

Context: ...         batch_size = pred_logits.size(0)         batch_max_length = pred_logits.size(1)         _, preds_index = pr...

[View in documentation](processing_mgp_str.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...ar_preds, bpe_preds, wp_preds = sequences         batch_size = char_preds.size(0)          char_strs, char_sco...

[View in documentation](processing_mgp_str.py_docs.md)

### `bpe_decode`

Occurrences: 2

Context: ...mat == DecodeType.BPE:             decoder = self.bpe_decode             eos_token = 2             eos_str = "...

[View in documentation](processing_mgp_str.py_docs.md)

### `bpe_preds`

Occurrences: 4

Context: ...t                 of character decoded sentences. bpe_preds (`list[str]`): The list of bpe decoded sentences....

[View in documentation](processing_mgp_str.py_docs.md)

### `bpe_scores`

Occurrences: 2

Context: ...code_helper(char_preds, "char")         bpe_strs, bpe_scores = self._decode_helper(bpe_preds, "bpe")         w...

[View in documentation](processing_mgp_str.py_docs.md)

### `bpe_strs`

Occurrences: 3

Context: ...= self._decode_helper(char_preds, "char")         bpe_strs, bpe_scores = self._decode_helper(bpe_preds, "bpe...

[View in documentation](processing_mgp_str.py_docs.md)

### `bpe_tokenizer`

Occurrences: 2

Context: ...     self.char_tokenizer = tokenizer         self.bpe_tokenizer = AutoTokenizer.from_pretrained("openai-community...

[View in documentation](processing_mgp_str.py_docs.md)

### `char_decode`

Occurrences: 2

Context: ... DecodeType.CHARACTER:             decoder = self.char_decode             eos_token = 1             eos_str = "...

[View in documentation](processing_mgp_str.py_docs.md)

### `char_preds`

Occurrences: 5

Context: ...e final scores after fusion of char, bpe, and wp. char_preds (`list[str]`): The list                 of charac...

[View in documentation](processing_mgp_str.py_docs.md)

### `char_scores`

Occurrences: 2

Context: ...tch_size = char_preds.size(0)          char_strs, char_scores = self._decode_helper(char_preds, "char")        ...

[View in documentation](processing_mgp_str.py_docs.md)

### `char_strs`

Occurrences: 3

Context: ...         batch_size = char_preds.size(0)          char_strs, char_scores = self._decode_helper(char_preds, "c...

[View in documentation](processing_mgp_str.py_docs.md)

### `char_tokenizer`

Occurrences: 3

Context: ...sor=None, tokenizer=None, **kwargs):         self.char_tokenizer = tokenizer         self.bpe_tokenizer = AutoToke...

[View in documentation](processing_mgp_str.py_docs.md)

### `conf_scores`

Occurrences: 4

Context: ...s(`str`): The decode strings of model prediction. conf_scores(`list[float]`): The confidence                 sc...

[View in documentation](processing_mgp_str.py_docs.md)

### `confidence_score`

Occurrences: 2

Context: ...max_prob[index][: pred_eos_index + 1]             confidence_score = pred_max_prob.cumprod(dim=0)[-1] if pred_max_pr...

[View in documentation](processing_mgp_str.py_docs.md)

### `dec_strs`

Occurrences: 4

Context: ...    Returns:             `tuple`:                 dec_strs(`str`): The decode strings of model prediction. c...

[View in documentation](processing_mgp_str.py_docs.md)

### `decode_strs`

Occurrences: 4

Context: ...st of char decoded sentences.         """         decode_strs = [seq.replace(" ", "") for seq in self.char_toke...

[View in documentation](processing_mgp_str.py_docs.md)

### `eos_str`

Occurrences: 4

Context: ...char_decode             eos_token = 1             eos_str = "[s]"         elif format == DecodeType.BPE:   ...

[View in documentation](processing_mgp_str.py_docs.md)

### `eos_token`

Occurrences: 5

Context: ...           decoder = self.char_decode             eos_token = 1             eos_str = "[s]"         elif form...

[View in documentation](processing_mgp_str.py_docs.md)

### `final_scores`

Occurrences: 3

Context: ...(wp_preds, "wp")          final_strs = []         final_scores = []         for i in range(batch_size):         ...

[View in documentation](processing_mgp_str.py_docs.md)

### `final_strs`

Occurrences: 3

Context: ...es = self._decode_helper(wp_preds, "wp")          final_strs = []         final_scores = []         for i in r...

[View in documentation](processing_mgp_str.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...enizer         self.bpe_tokenizer = AutoTokenizer.from_pretrained("openai-community/gpt2")         self.wp_tokenize...

[View in documentation](processing_mgp_str.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...e outputs of the decoded results.                 generated_text (`list[str]`): The final results after fusion of ...

[View in documentation](processing_mgp_str.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor (`ViTImageProcessor`, *optional*):             An...

[View in documentation](processing_mgp_str.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...cessing_utils import ProcessorMixin from ...utils.import_utils import requires   if is_torch_available():     im...

[View in documentation](processing_mgp_str.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      def batch_decode...

[View in documentation](processing_mgp_str.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port AutoTokenizer from transformers.utils import is_torch_available from transformers.utils.generic import ExplicitEn...

[View in documentation](processing_mgp_str.py_docs.md)

### `max_score_index`

Occurrences: 3

Context: ...har_strs[i], bpe_strs[i], wp_strs[i]]             max_score_index = scores.index(max(scores))             final_str...

[View in documentation](processing_mgp_str.py_docs.md)

### `pred_eos`

Occurrences: 2

Context: ...      for index in range(batch_size):             pred_eos = preds_str[index].find(eos_str)             pred...

[View in documentation](processing_mgp_str.py_docs.md)

### `pred_eos_index`

Occurrences: 2

Context: ...d_index = preds_index[index].tolist()             pred_eos_index = pred_index.index(eos_token) if eos_token in pre...

[View in documentation](processing_mgp_str.py_docs.md)

### `pred_index`

Occurrences: 3

Context: ...   pred = preds_str[index][:pred_eos]             pred_index = preds_index[index].tolist()             pred_eo...

[View in documentation](processing_mgp_str.py_docs.md)

### `pred_logits`

Occurrences: 6

Context: ...         return out      def _decode_helper(self, pred_logits, format):         """         Convert a list of l...

[View in documentation](processing_mgp_str.py_docs.md)

### `pred_max_prob`

Occurrences: 3

Context: ...n) if eos_token in pred_index else -1             pred_max_prob = preds_max_prob[index][: pred_eos_index + 1]    ...

[View in documentation](processing_mgp_str.py_docs.md)

### `preds_index`

Occurrences: 5

Context: ...batch_max_length = pred_logits.size(1)         _, preds_index = pred_logits.topk(1, dim=-1, largest=True, sorte...

[View in documentation](processing_mgp_str.py_docs.md)

### `preds_max_prob`

Occurrences: 4

Context: ...         preds_str = decoder(preds_index)         preds_max_prob, _ = torch.nn.functional.softmax(pred_logits, dim...

[View in documentation](processing_mgp_str.py_docs.md)

### `preds_str`

Occurrences: 3

Context: ...s_index.view(-1, batch_max_length)[:, 1:]         preds_str = decoder(preds_index)         preds_max_prob, _ ...

[View in documentation](processing_mgp_str.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ormers.utils.generic import ExplicitEnum  from ...processing_utils import ProcessorMixin from ...utils.import_utils ...

[View in documentation](processing_mgp_str.py_docs.md)

### `requires`

Occurrences: 2

Context: ... ProcessorMixin from ...utils.import_utils import requires   if is_torch_available():     import torch   cla...

[View in documentation](processing_mgp_str.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...)      def __call__(self, text=None, images=None, return_tensors=None, **kwargs):         """         When used in...

[View in documentation](processing_mgp_str.py_docs.md)

### `torch`

Occurrences: 7

Context: ...rt requires   if is_torch_available():     import torch   class DecodeType(ExplicitEnum):     CHARACTER =...

[View in documentation](processing_mgp_str.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...License. """Processor class for MGP-STR."""  from transformers import AutoTokenizer from transformers.utils impo...

[View in documentation](processing_mgp_str.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...."""  from transformers import AutoTokenizer from transformers.utils import is_torch_available from transformers.utils...

[View in documentation](processing_mgp_str.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...transformers.utils import is_torch_available from transformers.utils.generic import ExplicitEnum  from ...processing_utils imp...

[View in documentation](processing_mgp_str.py_docs.md)

### `wp_decode`

Occurrences: 2

Context: ... DecodeType.WORDPIECE:             decoder = self.wp_decode             eos_token = 102             eos_str =...

[View in documentation](processing_mgp_str.py_docs.md)

### `wp_preds`

Occurrences: 4

Context: ...(`list[str]`): The list of bpe decoded sentences. wp_preds                 (`list[str]`): The list of wp dec...

[View in documentation](processing_mgp_str.py_docs.md)

### `wp_scores`

Occurrences: 2

Context: ..._decode_helper(bpe_preds, "bpe")         wp_strs, wp_scores = self._decode_helper(wp_preds, "wp")          fi...

[View in documentation](processing_mgp_str.py_docs.md)

### `wp_strs`

Occurrences: 3

Context: ...s = self._decode_helper(bpe_preds, "bpe")         wp_strs, wp_scores = self._decode_helper(wp_preds, "wp") ...

[View in documentation](processing_mgp_str.py_docs.md)

### `wp_tokenizer`

Occurrences: 2

Context: ..._pretrained("openai-community/gpt2")         self.wp_tokenizer = AutoTokenizer.from_pretrained("google-bert/bert...

[View in documentation](processing_mgp_str.py_docs.md)

