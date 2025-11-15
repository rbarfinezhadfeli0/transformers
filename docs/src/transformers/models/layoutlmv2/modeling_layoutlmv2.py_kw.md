# Keywords: modeling_layoutlmv2.py

**File**: `src/transformers/models/layoutlmv2/modeling_layoutlmv2.py`
**Keywords extracted**: 304

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...   ```python         >>> from transformers import AutoProcessor, LayoutLMv2Model, set_seed         >>> from PIL i...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     QuestionAnsw...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->LayoutLMv2 class LayoutLMv2Intermediat...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->LayoutLM class LayoutLMv2Output(nn.Mod...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...LongTensor] = None,         image: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2021 Microsoft Research The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `Image`

Occurrences: 5

Context: ...utLMv2Model, set_seed         >>> from PIL import Image         >>> import torch         >>> from dataset...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `ImageList`

Occurrences: 4

Context: ...hannels, height, width)` or `detectron.structures.ImageList` whose `tensors` is of shape `(batch_size, num_ch...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `IndexError`

Occurrences: 2

Context: ...position_embeddings(bbox[:, :, 3])         except IndexError as e:             raise IndexError("The `bbox` co...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Attention`

Occurrences: 2

Context: ...e (context_layer,)         return outputs   class LayoutLMv2Attention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Config`

Occurrences: 2

Context: ...es_backends from .configuration_layoutlmv2 import LayoutLMv2Config   # soft dependency if is_detectron2_available():...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Embeddings`

Occurrences: 2

Context: ...ct  logger = logging.get_logger(__name__)   class LayoutLMv2Embeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Encoder`

Occurrences: 2

Context: ...is_small, n, val_if_large)     return ret   class LayoutLMv2Encoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2ForQuestionAnswering`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class LayoutLMv2ForQuestionAnswering(LayoutLMv2PreTrainedModel):     def __init__(self...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2ForSequenceClassification`

Occurrences: 4

Context: ....edu/~aharley/rvl-cdip/) dataset.     """ ) class LayoutLMv2ForSequenceClassification(LayoutLMv2PreTrainedModel):     def __init__(self...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2ForTokenClassification`

Occurrences: 4

Context: ...thub.com/applicaai/kleister-nda).     """ ) class LayoutLMv2ForTokenClassification(LayoutLMv2PreTrainedModel):     def __init__(self...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Intermediate`

Occurrences: 2

Context: ...bert.BertIntermediate with Bert->LayoutLMv2 class LayoutLMv2Intermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Layer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class LayoutLMv2Layer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Model`

Occurrences: 8

Context: ...s_(module.v_bias)         elif isinstance(module, LayoutLMv2Model):             if hasattr(module, "visual_segment_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Output`

Occurrences: 2

Context: ...odeling_bert.BertOutput with Bert->LayoutLM class LayoutLMv2Output(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2Pooler`

Occurrences: 2

Context: ... process_group=sync_bn_groups[node_rank])   class LayoutLMv2Pooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2PreTrainedModel`

Occurrences: 6

Context: ...elf_attentions,         )   @auto_docstring class LayoutLMv2PreTrainedModel(PreTrainedModel):     config: LayoutLMv2Config   ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2SelfAttention`

Occurrences: 3

Context: ...       return spatial_position_embeddings   class LayoutLMv2SelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2SelfOutput`

Occurrences: 2

Context: ...utLMv2SelfAttention(config)         self.output = LayoutLMv2SelfOutput(config)      def forward(         self,         h...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2VisualBackbone`

Occurrences: 2

Context: ...)     del module     return module_output   class LayoutLMv2VisualBackbone(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `LongTensor`

Occurrences: 35

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         bbox: Optional[torch.LongTensor]...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `META_ARCH_REGISTRY`

Occurrences: 2

Context: ...rt detectron2     from detectron2.modeling import META_ARCH_REGISTRY      # This is needed as otherwise their overload...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `Mesh`

Occurrences: 1

Context: ...s=32, max_distance=128):     """     Adapted from Mesh Tensorflow:     https://github.com/tensorflow/mes...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([LayoutLMv2Layer(config) for _ in range(config.nu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `Optional`

Occurrences: 45

Context: ...outLMv2 model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LayoutLMv2 model."""  import math from typing imp...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...uted.get_rank() > -1         ):             raise RuntimeError("Make sure torch.distributed is set up properly."...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ithPooling,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `SyncBatchNorm`

Occurrences: 3

Context: ...e, process_group=None):     # same as `nn.modules.SyncBatchNorm.convert_sync_batchnorm` but allowing converting f...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 28

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_calc_img_embeddings`

Occurrences: 3

Context: ...ut(embeddings)         return embeddings      def _calc_img_embeddings(self, image, bbox, position_ids):         visual_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_calc_spatial_position_embeddings`

Occurrences: 3

Context: ...and((1, -1)), persistent=False         )      def _calc_spatial_position_embeddings(self, bbox):         try:             left_positi...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_calc_text_embeddings`

Occurrences: 2

Context: ... self.embeddings.word_embeddings = value      def _calc_text_embeddings(self, input_ids, bbox, position_ids, token_type_i...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_calc_visual_bbox`

Occurrences: 3

Context: ...ut(embeddings)         return embeddings      def _calc_visual_bbox(self, image_feature_pool_shape, bbox, device, fin...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_calculate_1d_position_embeddings`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def _calculate_1d_position_embeddings(self, position_ids):         rel_pos_mat = positi...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_calculate_2d_position_embeddings`

Occurrences: 2

Context: ..._pos.contiguous()         return rel_pos      def _calculate_2d_position_embeddings(self, bbox):         position_coord_x = bbox[:, :...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_get_input_shape`

Occurrences: 3

Context: ...pe[0], 1, 1)          return visual_bbox      def _get_input_shape(self, input_ids=None, inputs_embeds=None):       ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...= ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...in module.named_children():         module_output.add_module(name, my_convert_sync_batchnorm(child, process_gr...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...x=None,         position_ids=None,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          rel_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import auto_docstring, is_detectron...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `are_deterministic_algorithms_enabled`

Occurrences: 1

Context: ...     self.out_feature_key = "p2"         if torch.are_deterministic_algorithms_enabled():             logger.warning("using `AvgPool2d` ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...ard(         self,         hidden_states,         attention_mask=None,         output_attentions=False,         re...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...         rel_2d_pos=rel_2d_pos,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...nfo(attention_scores.dtype).min         )         attention_probs = nn.functional.softmax(attention_scores, dim=-1,...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def compute_qkv(self, hidden_states):      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `attention_scores`

Occurrences: 7

Context: ...ion_head_size)         # [BSZ, NAT, L, L]         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...rt apply_chunking_to_forward from ...utils import auto_docstring, is_detectron2_available, logging, requires_backe...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `backbone_stride`

Occurrences: 3

Context: ...             input_shape = (224, 224)             backbone_stride = self.backbone.output_shape()[self.out_feature_k...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: LayoutLMv2Config     base_model_prefix = "layoutlmv2"     input_modalities = ["image", "...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...cc628619f0e4fd913453b4d7d61db3f/detectron2/layers/batch_norm.py#L83-L86     detectron2.layers.batch_norm.Froze...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...pos=None,         rel_2d_pos=None,     ):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `cls_final_output`

Occurrences: 3

Context: ...:seq_length], outputs[0][:, seq_length:]          cls_final_output = sequence_output[:, 0, :]          # average-poo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `compute_qkv`

Occurrences: 2

Context: ...out(config.attention_probs_dropout_prob)      def compute_qkv(self, hidden_states):         if self.fast_qkv:  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `convert_sync_batchnorm`

Occurrences: 2

Context: ...up=None):     # same as `nn.modules.SyncBatchNorm.convert_sync_batchnorm` but allowing converting from `detectron2.layers....

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `coordinate_size`

Occurrences: 2

Context: ...bedding(config.max_2d_position_embeddings, config.coordinate_size)         self.y_position_embeddings = nn.Embeddin...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     LayoutLMv2 Model with a sequence classifi...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `datasets`

Occurrences: 7

Context: ...t Image         >>> import torch         >>> from datasets import load_dataset          >>> set_seed(0)     ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `detectron2`

Occurrences: 9

Context: ...pendency if is_detectron2_available():     import detectron2     from detectron2.modeling import META_ARCH_REG...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `detectron2.modeling`

Occurrences: 2

Context: ...tron2_available():     import detectron2     from detectron2.modeling import META_ARCH_REGISTRY      # This is needed a...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...ributed.get_rank()         node_size = torch.cuda.device_count()         world_size = torch.distributed.get_worl...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...tion_mask) * torch.finfo(self.dtype).min          encoder_outputs = self.encoder(             final_emb,           ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `end_logits`

Occurrences: 9

Context: ...1).item()         >>> predicted_end_idx = outputs.end_logits.argmax(-1).item()         >>> predicted_start_idx...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...         position_ids = position_ids.unsqueeze(0).expand_as(input_ids)         if token_type_ids is None:    ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `extended_attention_mask`

Occurrences: 6

Context: ...at([text_layout_emb, visual_emb], dim=1)          extended_attention_mask = final_attention_mask.unsqueeze(1).unsqueeze(2) ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `fast_qkv`

Occurrences: 5

Context: ...num_attention_heads})"             )         self.fast_qkv = config.fast_qkv         self.num_attention_head...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `final_attention_mask`

Occurrences: 2

Context: ...= torch.ones(visual_shape, device=device)         final_attention_mask = torch.cat([attention_mask, visual_attention_mas...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `final_bbox`

Occurrences: 2

Context: ...re_pool_shape, bbox, device, final_shape)         final_bbox = torch.cat([bbox, visual_bbox], dim=1)          ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `final_emb`

Occurrences: 2

Context: ...sition_ids=visual_position_ids,         )         final_emb = torch.cat([text_layout_emb, visual_emb], dim=1)...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `final_image_embeddings`

Occurrences: 2

Context: ..._length = input_shape[1]         sequence_output, final_image_embeddings = outputs[0][:, :seq_length], outputs[0][:, seq_l...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `final_position_ids`

Occurrences: 2

Context: ...(             input_shape[0], 1         )         final_position_ids = torch.cat([position_ids, visual_position_ids], ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `final_shape`

Occurrences: 12

Context: ...box(self, image_feature_pool_shape, bbox, device, final_shape):         visual_bbox_x = torch.div(             ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `fixtures_docvqa`

Occurrences: 2

Context: ...  >>> dataset = load_dataset("hf-internal-testing/fixtures_docvqa")         >>> image = dataset["test"][0]["image"]...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ue(hidden_states)         return q, k, v      def forward(         self,         hidden_states,         att...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...et_seed(0)          >>> processor = AutoProcessor.from_pretrained("microsoft/layoutlmv2-base-uncased")         >>> ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...     val_if_large = torch.min(val_if_large, torch.full_like(val_if_large, num_buckets - 1))      ret += torch...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nn.Module._load_from_state_dict  logger = logging.get_logger(__name__)   class LayoutLMv2Embeddings(nn.Module)...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `get_rank`

Occurrences: 2

Context: ...s_initialized()             and torch.distributed.get_rank() > -1         ):             raise RuntimeError(...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...ce_count()         world_size = torch.distributed.get_world_size()         if not (world_size % node_size == 0):  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ig.num_attention_heads, bias=False)          self.gradient_checkpointing = False      def _calculate_1d_position_embedding...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `h_position_embeddings`

Occurrences: 4

Context: ..._embeddings, config.coordinate_size)         self.h_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 7

Context: ...on_heads * self.attention_head_size          self.has_relative_attention_bias = config.has_relative_attention_bias         self...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `has_spatial_attention_bias`

Occurrences: 7

Context: ...= config.has_relative_attention_bias         self.has_spatial_attention_bias = config.has_spatial_attention_bias          if c...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `has_visual_segment_embedding`

Occurrences: 8

Context: ...config)         self.config = config         self.has_visual_segment_embedding = config.has_visual_segment_embedding         sel...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          self.register_buffer(             "posi...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...on_probs_dropout_prob)      def compute_qkv(self, hidden_states):         if self.fast_qkv:             qkv = sel...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `image_feature_pool_shape`

Occurrences: 22

Context: ...h.ceil(input_shape[0] / backbone_stride) / config.image_feature_pool_shape[0]),                     math.ceil(math.ceil(inpu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `image_path`

Occurrences: 1

Context: ... datasets[0]         >>> image = Image.open(data["image_path"]).convert("RGB")         >>> words = data["words...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `images_input`

Occurrences: 2

Context: ..._shape[2]      def forward(self, images):         images_input = ((images if torch.is_tensor(images) else images...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `initial_image_embeddings`

Occurrences: 2

Context: ...             input_shape[0], 1         )          initial_image_embeddings = self.layoutlmv2._calc_img_embeddings(          ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...sual_segment_embedding, mean=0.0, std=self.config.initializer_range)   def my_convert_sync_batchnorm(module, process_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `input_ids`

Occurrences: 47

Context: ...ings = value      def _calc_text_embeddings(self, input_ids, bbox, position_ids, token_type_ids, inputs_embed...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...v2Config     base_model_prefix = "layoutlmv2"     input_modalities = ["image", "text"]      @torch.no_grad()     def...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `input_shape`

Occurrences: 29

Context: ...l2d` instead of `AdaptiveAvgPool2d`")             input_shape = (224, 224)             backbone_stride = self.b...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ...f, input_ids, bbox, position_ids, token_type_ids, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...):         if not (             torch.distributed.is_available()             and torch.distributed.is_initialize...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ....is_available()             and torch.distributed.is_initialized()             and torch.distributed.get_rank() > ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...in positions     max_exact = num_buckets // 2     is_small = n < max_exact      # The other half of the buck...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...images):         images_input = ((images if torch.is_tensor(images) else images.tensor) - self.pixel_mean) / ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...self.attention_head_size).transpose(1, 2)         key_layer = key.view(batch_size, -1, self.num_attention_hea...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...    )         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...      >>> outputs = model(**encoding)         >>> last_hidden_states = outputs.last_hidden_state          >>> last_hid...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._spatial_attention_bias else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `left_position_embeddings`

Occurrences: 2

Context: ..._embeddings(self, bbox):         try:             left_position_embeddings = self.x_position_embeddings(bbox[:, :, 0])      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...>>> import torch         >>> from datasets import load_dataset          >>> set_seed(0)          >>> processor =...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `lower_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 2])             lower_position_embeddings = self.y_position_embeddings(bbox[:, :, 3])      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...      attention_scores = attention_scores.float().masked_fill_(             attention_mask.to(torch.bool), torch...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `math`

Occurrences: 7

Context: ... License. """PyTorch LayoutLMv2 model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `max_distance`

Occurrences: 9

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):     """     Adapted from Mesh Tensorflow:  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...buckets are for exact increments in positions     max_exact = num_buckets // 2     is_small = n < max_exact  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...word_labels=word_labels,         ...     padding="max_length",         ...     truncation=True,         ...   ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)          self.x_position_emb...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `max_rel_pos`

Occurrences: 3

Context: ...l_pos_bins = config.rel_pos_bins             self.max_rel_pos = config.max_rel_pos             self.rel_pos_bia...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `memory_position`

Occurrences: 1

Context: ...ttention. The relative position is defined as     memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `mesh_tensorflow`

Occurrences: 1

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593     Transl...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `meta_arch`

Occurrences: 2

Context: ...self.cfg = config.get_detectron2_config()         meta_arch = self.cfg.MODEL.META_ARCHITECTURE         model ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ...n_states   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->LayoutLMv2 class Layo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `module_output`

Occurrences: 9

Context: ...convert_sync_batchnorm(module, process_group)     module_output = module     if isinstance(module, detectron2.lay...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `my_convert_sync_batchnorm`

Occurrences: 3

Context: ...ean=0.0, std=self.config.initializer_range)   def my_convert_sync_batchnorm(module, process_group=None):     # same as `nn.mo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...unning_mean.device)     for name, child in module.named_children():         module_output.add_module(name, my_conv...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `ner_tags`

Occurrences: 2

Context: ...t="test")         >>> labels = datasets.features["ner_tags"].feature.names         >>> id2label = {v: k for ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `new_group`

Occurrences: 1

Context: ... sync_bn_groups = [             torch.distributed.new_group(ranks=node_global_ranks[i]) for i in range(world_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...r this operation         #         # Without this no_grad context, training speed slows down significantly ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `no_ocr`

Occurrences: 1

Context: ...ed("microsoft/layoutlmv2-base-uncased", revision="no_ocr")         >>> model = LayoutLMv2ForTokenClassific...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `node_global_ranks`

Occurrences: 2

Context: ... can be divided by the number of nodes")          node_global_ranks = [list(range(i * node_size, (i + 1) * node_size)...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `node_rank`

Occurrences: 2

Context: ... range(world_size // node_size)         ]         node_rank = self_rank // node_size          self.backbone =...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `node_size`

Occurrences: 7

Context: ... self_rank = torch.distributed.get_rank()         node_size = torch.cuda.device_count()         world_size = ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...ng_var = module.running_var         module_output.num_batches_tracked = torch.tensor(0, dtype=torch.long, device=module...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_buckets`

Occurrences: 11

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):     """     Adapted from M...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...EL_MEAN) == len(self.cfg.MODEL.PIXEL_STD)         num_channels = len(self.cfg.MODEL.PIXEL_MEAN)         self.reg...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...cased", num_labels=dataset.info.features["label"].num_classes         ... )          >>> encoding = processor(i...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...dule_output = torch.nn.SyncBatchNorm(             num_features=module.num_features,             eps=module.eps, ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...st([LayoutLMv2Layer(config) for _ in range(config.num_hidden_layers)])          self.has_relative_attention_bias = co...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.layoutlmv2 = Lay...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `out_feature_key`

Occurrences: 5

Context: ...s, 1, 1), persistent=False         )         self.out_feature_key = "p2"         if torch.are_deterministic_algorit...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...dden_states,         attention_mask=None,         output_attentions=False,         rel_pos=None,         rel_2d_pos=N...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,         bbox=Non...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `output_shape`

Occurrences: 3

Context: ... 224)             backbone_stride = self.backbone.output_shape()[self.out_feature_key].stride             self.p...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pixel_mean`

Occurrences: 2

Context: ..._MEAN)         self.register_buffer(             "pixel_mean",             torch.Tensor(self.cfg.MODEL.PIXEL_M...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pixel_std`

Occurrences: 2

Context: ...     )         self.register_buffer(             "pixel_std", torch.Tensor(self.cfg.MODEL.PIXEL_STD).view(num...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pooled_final_image_embeddings`

Occurrences: 2

Context: ...gs = initial_image_embeddings.mean(dim=1)         pooled_final_image_embeddings = final_image_embeddings.mean(dim=1)         # co...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pooled_initial_image_embeddings`

Occurrences: 2

Context: ...     # average-pool the visual embeddings         pooled_initial_image_embeddings = initial_image_embeddings.mean(dim=1)         po...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `position_coord_x`

Occurrences: 3

Context: ...ulate_2d_position_embeddings(self, bbox):         position_coord_x = bbox[:, :, 0]         position_coord_y = bbox[:...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `position_coord_y`

Occurrences: 3

Context: ...         position_coord_x = bbox[:, :, 0]         position_coord_y = bbox[:, :, 3]         rel_pos_x_2d_mat = positi...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `position_ids`

Occurrences: 38

Context: ...prob)          self.register_buffer(             "position_ids", torch.arange(config.max_position_embeddings).ex...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_answer`

Occurrences: 4

Context: ...ed_idx = logits.argmax(dim=-1).item()         >>> predicted_answer = dataset.info.features["label"].names[4]        ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_answer_span_end`

Occurrences: 2

Context: ...utputs.start_logits.argmax(-1).item()         >>> predicted_answer_span_end = outputs.end_logits.argmax(-1).item()         >>...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_answer_span_start`

Occurrences: 2

Context: ...ndex, end_positions=target_end_index)         >>> predicted_answer_span_start = outputs.start_logits.argmax(-1).item()         ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_answer_tokens`

Occurrences: 2

Context: ... predicted_end_idx         (30, 191)          >>> predicted_answer_tokens = encoding.input_ids.squeeze()[predicted_start_id...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_end_idx`

Occurrences: 3

Context: ...utputs.start_logits.argmax(-1).item()         >>> predicted_end_idx = outputs.end_logits.argmax(-1).item()         >>...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_idx`

Occurrences: 2

Context: ...logits = outputs.loss, outputs.logits         >>> predicted_idx = logits.argmax(dim=-1).item()         >>> predic...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_start_idx`

Occurrences: 3

Context: ...      >>> outputs = model(**encoding)         >>> predicted_start_idx = outputs.start_logits.argmax(-1).item()         ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_token_class_ids`

Occurrences: 2

Context: ... loss = outputs.logits, outputs.loss          >>> predicted_token_class_ids = logits.argmax(-1)         >>> predicted_tokens_...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `predicted_tokens_classes`

Occurrences: 2

Context: ...d_token_class_ids = logits.argmax(-1)         >>> predicted_tokens_classes = [id2label[t.item()] for t in predicted_token_cl...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `process_group`

Occurrences: 6

Context: ...er_range)   def my_convert_sync_batchnorm(module, process_group=None):     # same as `nn.modules.SyncBatchNorm.co...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `q_bias`

Occurrences: 5

Context: ... self.all_head_size, bias=False)             self.q_bias = nn.Parameter(torch.zeros(1, 1, self.all_head_si...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...layoutlmv2 = LayoutLMv2Model(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `qkv_linear`

Occurrences: 2

Context: ...ias          if config.fast_qkv:             self.qkv_linear = nn.Linear(config.hidden_size, 3 * self.all_head...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...s)          # (B, L, H*D) -> (B, H, L, D)         query_layer = query.view(batch_size, -1, self.num_attention_h...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `query_position`

Occurrences: 1

Context: ...tive position is defined as     memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...Dropout(config.hidden_dropout_prob)          self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos`

Occurrences: 17

Context: ...sk=None,         output_attentions=False,         rel_pos=None,         rel_2d_pos=None,     ):         bat...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_bias`

Occurrences: 2

Context: ...max_rel_pos = config.max_rel_pos             self.rel_pos_bias = nn.Linear(self.rel_pos_bins, config.num_attenti...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_bins`

Occurrences: 4

Context: ...elf.has_relative_attention_bias:             self.rel_pos_bins = config.rel_pos_bins             self.max_rel_po...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_mat`

Occurrences: 2

Context: ..._position_embeddings(self, position_ids):         rel_pos_mat = position_ids.unsqueeze(-2) - position_ids.unsqu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_x`

Occurrences: 6

Context: ...eeze(-2) - position_coord_y.unsqueeze(-1)         rel_pos_x = relative_position_bucket(             rel_pos_x...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_x_bias`

Occurrences: 2

Context: ...os_bins = config.rel_2d_pos_bins             self.rel_pos_x_bias = nn.Linear(self.rel_2d_pos_bins, config.num_atte...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_y`

Occurrences: 6

Context: ...x_distance=self.max_rel_2d_pos,         )         rel_pos_y = relative_position_bucket(             rel_pos_y...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rel_pos_y_bias`

Occurrences: 2

Context: ...num_attention_heads, bias=False)             self.rel_pos_y_bias = nn.Linear(self.rel_2d_pos_bins, config.num_atte...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `relative_position`

Occurrences: 8

Context: ...eturn layer_output   def relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `relative_position_bucket`

Occurrences: 4

Context: ...tention_output)         return layer_output   def relative_position_bucket(relative_position, bidirectional=True, num_bucket...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative positions     >=max_distance map to...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...auto_docstring, is_detectron2_available, logging, requires_backends from .configuration_layoutlmv2 import LayoutLMv2C...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...alse,         output_hidden_states=False,         return_dict=True,         bbox=None,         position_ids=Non...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..."image"]          >>> encoding = processor(image, return_tensors="pt")          >>> outputs = model(**encoding)   ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `right_position_embeddings`

Occurrences: 2

Context: ....y_position_embeddings(bbox[:, :, 1])             right_position_embeddings = self.x_position_embeddings(bbox[:, :, 2])      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ...f.config.image_feature_pool_shape[1],             rounding_mode="floor",         )         visual_bbox_y = torch....

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `running_mean`

Occurrences: 3

Context: ...h.nn.Parameter(module.bias)         module_output.running_mean = module.running_mean         module_output.runni...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `running_var`

Occurrences: 2

Context: ..._mean = module.running_mean         module_output.running_var = module.running_var         module_output.num_ba...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `rvl_cdip`

Occurrences: 1

Context: ...d(0)          >>> dataset = load_dataset("aharley/rvl_cdip", split="train", streaming=True)         >>> data...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...pos=None,         rel_2d_pos=None,     ):         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...pos=None,         rel_2d_pos=None,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `self_rank`

Occurrences: 2

Context: ... torch.distributed is set up properly.")          self_rank = torch.distributed.get_rank()         node_size ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = LayoutLMv2Attention(...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...      rel_2d_pos=None,     ):         batch_size, seq_length, _ = hidden_states.shape         query, key, valu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `sequence_label`

Occurrences: 2

Context: ...processor(image, return_tensors="pt")         >>> sequence_label = torch.tensor([data["label"]])          >>> outp...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ... bbox (`torch.LongTensor` of shape `((batch_size, sequence_length), 4)`, *optional*):             Bounding boxes of...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `sequence_output`

Occurrences: 16

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `set_seed`

Occurrences: 8

Context: ...ansformers import AutoProcessor, LayoutLMv2Model, set_seed         >>> from PIL import Image         >>> imp...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `shape_size`

Occurrences: 2

Context: ...bedding(config.max_2d_position_embeddings, config.shape_size)         self.w_position_embeddings = nn.Embeddin...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `spatial_position_embeddings`

Occurrences: 6

Context: ...mbeddings(bbox[:, :, 2] - bbox[:, :, 0])          spatial_position_embeddings = torch.cat(             [                 left_p...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `start_dim`

Occurrences: 1

Context: ...y]         features = self.pool(features).flatten(start_dim=2).transpose(1, 2).contiguous()         return fe...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `start_logits`

Occurrences: 10

Context: ...coding)         >>> predicted_start_idx = outputs.start_logits.argmax(-1).item()         >>> predicted_end_idx =...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `sync_bn_groups`

Occurrences: 2

Context: ... for i in range(world_size // node_size)]         sync_bn_groups = [             torch.distributed.new_group(ranks...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `synchronize_batch_norm`

Occurrences: 1

Context: ... 2).contiguous()         return features      def synchronize_batch_norm(self):         if not (             torch.distrib...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `target_end_index`

Occurrences: 2

Context: ...arget_start_index = torch.tensor([7])         >>> target_end_index = torch.tensor([14])         >>> outputs = model(...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `target_start_index`

Occurrences: 2

Context: ... from'         ```          ```python         >>> target_start_index = torch.tensor([7])         >>> target_end_index ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `text_layout_emb`

Occurrences: 2

Context: ...+ [4]), dtype=torch.long, device=device)          text_layout_emb = self._calc_text_embeddings(             input_i...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ition_embeddings, config.shape_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `token_type_ids`

Occurrences: 21

Context: ...t_embeddings(self, input_ids, bbox, position_ids, token_type_ids, inputs_embeds=None):         if input_ids is not...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `torch`

Occurrences: 136

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `track_running_stats`

Occurrences: 1

Context: ...=module.eps,             affine=True,             track_running_stats=True,             process_group=process_group,   ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593     Translate relative position to a buck...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with B...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->LayoutLMv2 class LayoutLMv2Intermediat...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->LayoutLM class LayoutLMv2Output(nn.Mod...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...ax(attention_scores, dim=-1, dtype=torch.float32).type_as(value_layer)         # This is actually dropping ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""PyTorch LayoutLMv2 model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `upper_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 0])             upper_position_embeddings = self.y_position_embeddings(bbox[:, :, 1])      ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          input_shape = self._get_input_shape(inpu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...zeros(1, 1, self.all_head_size))             self.v_bias = nn.Parameter(torch.zeros(1, 1, self.all_head_si...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `val_if_large`

Occurrences: 5

Context: ...y bigger bins in positions up to max_distance     val_if_large = max_exact + (         torch.log(n.float() / max...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `value_layer`

Occurrences: 3

Context: ...self.attention_head_size).transpose(1, 2)         value_layer = value.view(batch_size, -1, self.num_attention_h...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_attention_mask`

Occurrences: 2

Context: ...= torch.ones(input_shape, device=device)          visual_attention_mask = torch.ones(visual_shape, device=device)        ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_bbox`

Occurrences: 9

Context: ...         rounding_mode="floor",         )         visual_bbox = torch.stack(             [                 visu...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_bbox_x`

Occurrences: 3

Context: ...e_pool_shape, bbox, device, final_shape):         visual_bbox_x = torch.div(             torch.arange(           ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_bbox_y`

Occurrences: 3

Context: ...         rounding_mode="floor",         )         visual_bbox_y = torch.div(             torch.arange(           ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_dropout`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.visual_dropout = nn.Dropout(config.hidden_dropout_prob)         ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_emb`

Occurrences: 2

Context: ...  inputs_embeds=inputs_embeds,         )          visual_emb = self._calc_img_embeddings(             image=im...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_embeddings`

Occurrences: 2

Context: ...eddings(self, image, bbox, position_ids):         visual_embeddings = self.visual_proj(self.visual(image))         po...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_position_ids`

Occurrences: 5

Context: ...n_ids = position_ids.expand(input_shape)          visual_position_ids = torch.arange(0, visual_shape[1], dtype=torch.lo...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_proj`

Occurrences: 2

Context: ...l = LayoutLMv2VisualBackbone(config)         self.visual_proj = nn.Linear(config.image_feature_pool_shape[-1], ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_segment_embedding`

Occurrences: 4

Context: ...LayoutLMv2Model):             if hasattr(module, "visual_segment_embedding"):                 init.normal_(module.visual_seg...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `visual_shape`

Occurrences: 13

Context: ...ds is not None else inputs_embeds.device          visual_shape = list(input_shape)         visual_shape[1] = sel...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `w_position_embeddings`

Occurrences: 4

Context: ...ition_embeddings, config.shape_size)         self.w_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `word_embeddings`

Occurrences: 7

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `word_labels`

Occurrences: 3

Context: ...sure to normalize your bounding boxes         >>> word_labels = data["ner_tags"]         >>> encoding = process...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `world_size`

Occurrences: 4

Context: ...    node_size = torch.cuda.device_count()         world_size = torch.distributed.get_world_size()         if n...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `x_position_embeddings`

Occurrences: 3

Context: ...ion_embeddings, config.hidden_size)          self.x_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `y_position_embeddings`

Occurrences: 3

Context: ..._embeddings, config.coordinate_size)         self.y_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv2.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...:         n = torch.max(-relative_position, torch.zeros_like(relative_position))     # now n is in the range [...

[View in documentation](modeling_layoutlmv2.py_docs.md)

