# Keywords: modeling_layoutlmv3.py

**File**: `src/transformers/models/layoutlmv3/modeling_layoutlmv3.py`
**Keywords extracted**: 262

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModel         >>> from datasets import load_dataset    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `AutoModelForQuestionAnswering`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForQuestionAnswering         >>> from datasets import load_dataset    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForSequenceClassification         >>> from datasets import load_dataset    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForTokenClassification         >>> from datasets import load_dataset    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...   ```python         >>> from transformers import AutoProcessor, AutoModel         >>> from datasets import load_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...th`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...ort torch.nn.functional as F from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `CogView`

Occurrences: 1

Context: ... to probabilities.         # Use the trick of the CogView paper to stabilize training         attention_pro...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...onal as F from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `IndexError`

Occurrences: 2

Context: ...position_embeddings(bbox[:, :, 3])         except IndexError as e:             raise IndexError("The `bbox` co...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Attention`

Occurrences: 2

Context: ...utLMv2Attention with LayoutLMv2->LayoutLMv3 class LayoutLMv3Attention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ClassificationHead`

Occurrences: 4

Context: ...ons=encoder_outputs.attentions,         )   class LayoutLMv3ClassificationHead(nn.Module):     """     Head for sentence-level c...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Config`

Occurrences: 2

Context: ...orch_int, ) from .configuration_layoutlmv3 import LayoutLMv3Config   logger = logging.get_logger(__name__)   class L...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Encoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class LayoutLMv3Encoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class LayoutLMv3ForQuestionAnswering(LayoutLMv3PreTrainedModel):     def __init__(self...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ForSequenceClassification`

Occurrences: 2

Context: ....edu/~aharley/rvl-cdip/) dataset.     """ ) class LayoutLMv3ForSequenceClassification(LayoutLMv3PreTrainedModel):     def __init__(self...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ForTokenClassification`

Occurrences: 2

Context: ...thub.com/applicaai/kleister-nda).     """ ) class LayoutLMv3ForTokenClassification(LayoutLMv3PreTrainedModel):     def __init__(self...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Intermediate`

Occurrences: 2

Context: ...LMv3Attention(config)         self.intermediate = LayoutLMv3Intermediate(config)         self.output = LayoutLMv3Output(co...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Layer`

Occurrences: 2

Context: ...LayoutLMv2Layer with LayoutLMv2->LayoutLMv3 class LayoutLMv3Layer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Model`

Occurrences: 6

Context: ...nit_weights(module)         if isinstance(module, LayoutLMv3Model):             if self.config.visual_embed:       ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3Output`

Occurrences: 2

Context: ...outLMv3Intermediate(config)         self.output = LayoutLMv3Output(config)      def forward(         self,         h...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3PatchEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class LayoutLMv3PatchEmbeddings(nn.Module):     """LayoutLMv3 image (patch) embed...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3PreTrainedModel`

Occurrences: 6

Context: ...        return embeddings   @auto_docstring class LayoutLMv3PreTrainedModel(PreTrainedModel):     config: LayoutLMv3Config   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3SelfAttention`

Occurrences: 2

Context: ...            init.zeros_(module.pos_embed)   class LayoutLMv3SelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3SelfOutput`

Occurrences: 2

Context: ....roberta.modeling_roberta.RobertaSelfOutput class LayoutLMv3SelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3TextEmbeddings`

Occurrences: 2

Context: ...transpose(1, 2)         return embeddings   class LayoutLMv3TextEmbeddings(nn.Module):     """     LayoutLMv3 text embedding...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `LongTensor`

Occurrences: 31

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         bbox: Optional[torch.LongTensor]...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([LayoutLMv3Layer(config) for _ in range(config.nu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `Optional`

Occurrences: 45

Context: ...import collections import math from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LayoutLMv3 model."""  import collections import m...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 1

Context: ...r sentence-level classification tasks. Reference: RobertaClassificationHead     """      def __init__(self, config, pool_feat...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...     """     LayoutLMv3 text embeddings. Same as `RobertaEmbeddings` but with added spatial (layout) embeddings.     ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `RobertaIntermediate`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaIntermediate class LayoutLMv3Intermediate(nn.Module):     def ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in RobertaModel forward() function)             attention_scores ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `RobertaOutput`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaOutput class LayoutLMv3Output(nn.Module):     def __init...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `RobertaSelfOutput`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaSelfOutput class LayoutLMv3SelfOutput(nn.Module):     def __...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...beddings for varying     image sizes."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `_cal_1d_pos_emb`

Occurrences: 2

Context: ...all, n, val_if_large)         return ret      def _cal_1d_pos_emb(self, position_ids):         rel_pos_mat = positi...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `_cal_2d_pos_emb`

Occurrences: 2

Context: ..._pos.contiguous()         return rel_pos      def _cal_2d_pos_emb(self, bbox):         position_coord_x = bbox[:, :...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...= ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ht=None,         patch_width=None,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          rel_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `also`

Occurrences: 1

Context: ...""LayoutLMv3 image (patch) embeddings. This class also automatically interpolates the position embedding...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `apply_ocr`

Occurrences: 4

Context: ...ssor.from_pretrained("microsoft/layoutlmv3-base", apply_ocr=False)         >>> model = AutoModel.from_pretrai...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `attention_head_size`

Occurrences: 8

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...ard(         self,         hidden_states,         attention_mask=None,         output_attentions=False,         re...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...         rel_2d_pos=rel_2d_pos,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `attention_probs`

Occurrences: 6

Context: ....Softmax(dim=-1)(attention_scores). Seems the new attention_probs         will result in a slower speed and a littl...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.has_relative_attention_bias = confi...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `attention_scores`

Occurrences: 9

Context: ...l_attention_bias      def cogview_attention(self, attention_scores, alpha=32):         """         https://huggingfa...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...ly_chunking_to_forward from ...utils import (     auto_docstring,     logging,     torch_int, ) from .configuratio...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: LayoutLMv3Config     base_model_prefix = "layoutlmv3"     input_modalities = ["image", "...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...pos=None,         rel_2d_pos=None,     ):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `calculate_spatial_position_embeddings`

Occurrences: 2

Context: ..._position_embeddings, config.shape_size)      def calculate_spatial_position_embeddings(self, bbox):         try:             left_positi...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `calculate_visual_bbox`

Occurrences: 2

Context: ...cat([cls_token_box, visual_bbox], dim=0)      def calculate_visual_bbox(self, device, dtype, batch_size):         visual_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...r(config.hidden_size, config.hidden_size)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ....visual_embed:                 init.zeros_(module.cls_token)                 init.zeros_(module.pos_embed)   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `cls_token_box`

Occurrences: 2

Context: ...           dim=-1,         ).view(-1, 4)          cls_token_box = torch.tensor([[0 + 1, 0 + 1, max_len - 1, max_l...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...atch_size, seq_len, _ = embeddings.size()         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `cogview_attention`

Occurrences: 2

Context: ...bias = config.has_spatial_attention_bias      def cogview_attention(self, attention_scores, alpha=32):         """   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `cogview_attention_probs`

Occurrences: 1

Context: ... torch.allclose(standard_attention_probs,         cogview_attention_probs, atol=1e-08) for comparison. The smaller atol (e....

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `collections`

Occurrences: 3

Context: ... License. """PyTorch LayoutLMv3 model."""  import collections import math from typing import Optional, Union  i...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `coordinate_size`

Occurrences: 2

Context: ...bedding(config.max_2d_position_embeddings, config.coordinate_size)         self.y_position_embeddings = nn.Embeddin...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...      return spatial_position_embeddings      def create_position_ids_from_input_ids(self, input_ids, padding_idx):         """       ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...incremental_indices.long() + padding_idx      def create_position_ids_from_inputs_embeds(self, inputs_embeds):         """         We are ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...t_proj(x)         return x   @auto_docstring(     custom_intro="""     LayoutLMv3 Model with a token classificat...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `datasets`

Occurrences: 4

Context: ... import AutoProcessor, AutoModel         >>> from datasets import load_dataset          >>> processor = Auto...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `embedding_output`

Occurrences: 10

Context: ...]), dtype=torch.long, device=device)              embedding_output = self.embeddings(                 input_ids=inpu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ..., dtype=embedding_output.dtype         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...uts.start_logits         >>> end_scores = outputs.end_logits         ```"""          return_dict = return_dict...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `end_positions`

Occurrences: 11

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `end_scores`

Occurrences: 1

Context: ...> start_scores = outputs.start_logits         >>> end_scores = outputs.end_logits         ```"""          retu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...e[1]]                 position_ids = position_ids.expand_as(input_ids)                 final_position_ids = p...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...       final_position_ids = position_ids          extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...       symbols are ignored. This is modified from fairseq's `utils.make_positions`.         """         # T...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `final_bbox`

Occurrences: 5

Context: ...puts_embeds=inputs_embeds,             )          final_bbox = final_position_ids = None         patch_height ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `final_position_ids`

Occurrences: 5

Context: ...nputs_embeds,             )          final_bbox = final_position_ids = None         patch_height = patch_width = None ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `forward`

Occurrences: 16

Context: ...rnel_size=patch_size, stride=patch_size)      def forward(self, pixel_values, position_embedding=None):    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `forward_image`

Occurrences: 2

Context: ...).type(dtype)         return visual_bbox      def forward_image(self, pixel_values):         embeddings = self.pa...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ad_dataset          >>> processor = AutoProcessor.from_pretrained("microsoft/layoutlmv3-base", apply_ocr=False)    ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...     val_if_large = torch.min(val_if_large, torch.full_like(val_if_large, num_buckets - 1))          ret += t...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(             attention_mask, None, device, dtype=...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ncoder(config)          self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...utlmv3 import LayoutLMv3Config   logger = logging.get_logger(__name__)   class LayoutLMv3PatchEmbeddings(nn.Mo...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False          self.has_relative_attention_bias...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `h_position_embeddings`

Occurrences: 4

Context: ..._embeddings, config.coordinate_size)         self.h_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 12

Context: ...config.attention_probs_dropout_prob)         self.has_relative_attention_bias = config.has_relative_attention_bias         self...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `has_spatial_attention_bias`

Occurrences: 12

Context: ...= config.has_relative_attention_bias         self.has_spatial_attention_bias = config.has_spatial_attention_bias      def cogv...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...self.proj = nn.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stride=patch_size)      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `hidden_states`

Occurrences: 48

Context: ...n_scores)      def forward(         self,         hidden_states,         attention_mask=None,         output_atte...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...elf, config):         super().__init__()          image_size = (             config.input_size             if ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask)) * mas...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `init_visual_bbox`

Occurrences: 2

Context: ....has_spatial_attention_bias:                 self.init_visual_bbox(image_size=(size, size))              self.norm =...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...     def create_position_ids_from_input_ids(self, input_ids, padding_idx):         """         Replace non-pa...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...v3Config     base_model_prefix = "layoutlmv3"     input_modalities = ["image", "text"]      @torch.no_grad()     def...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `input_shape`

Occurrences: 18

Context: ...rate sequential position ids.         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `input_size`

Occurrences: 7

Context: ...it__()          image_size = (             config.input_size             if isinstance(config.input_size, coll...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `inputs_embeds`

Occurrences: 30

Context: ... def create_position_ids_from_inputs_embeds(self, inputs_embeds):         """         We are provided embeddings ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = n < max_exact          # The other half of the ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...n.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...    )         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...      >>> outputs = model(**encoding)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._spatial_attention_bias else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `left_position_embeddings`

Occurrences: 2

Context: ..._embeddings(self, bbox):         try:             left_position_embeddings = self.x_position_embeddings(bbox[:, :, 0])      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...essor, AutoModel         >>> from datasets import load_dataset          >>> processor = AutoProcessor.from_pretr...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `lower_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 2])             lower_position_embeddings = self.y_position_embeddings(bbox[:, :, 3])      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.         """         # The series of casts and t...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `math`

Occurrences: 5

Context: ...h LayoutLMv3 model."""  import collections import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `max_distance`

Occurrences: 6

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         ret = 0         if bidirectional:  ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = n < max_exa...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `max_len`

Occurrences: 7

Context: ...  def init_visual_bbox(self, image_size=(14, 14), max_len=1000):         """         Create the bounding bo...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `max_rel_pos`

Occurrences: 3

Context: ...l_pos_bins = config.rel_pos_bins             self.max_rel_pos = config.max_rel_pos             self.rel_pos_bia...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `max_value`

Occurrences: 2

Context: ...tention_scores = attention_scores / alpha         max_value = scaled_attention_scores.amax(dim=(-1)).unsqueez...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     QuestionAnsweri...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `modeling_roberta`

Occurrences: 3

Context: ...tputs   # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfOutput class LayoutLMv3SelfOutput(nn.M...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `ner_tags`

Occurrences: 1

Context: ...mple["bboxes"]         >>> word_labels = example["ner_tags"]          >>> encoding = processor(image, words,...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `new_attention_scores`

Occurrences: 2

Context: ...ntion_scores.amax(dim=(-1)).unsqueeze(-1)         new_attention_scores = (scaled_attention_scores - max_value) * alpha  ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ... input_modalities = ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `num_buckets`

Occurrences: 9

Context: ...cket(self, relative_position, bidirectional=True, num_buckets=32, max_distance=128):         ret = 0         if...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...tch_size[1])         self.proj = nn.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stri...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...st([LayoutLMv3Layer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)      def forward(self, x):         x = self.drop...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...dden_states,         attention_mask=None,         output_attentions=False,         rel_pos=None,         rel_2d_pos=N...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,         position...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `padding_idx`

Occurrences: 11

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embe...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...e position embeddings in forward             self.patch_embed = LayoutLMv3PatchEmbeddings(config)              ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `patch_height`

Occurrences: 7

Context: ...osition_embedding.permute(0, 3, 1, 2)             patch_height, patch_width = embeddings.shape[2], embeddings.sh...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `patch_sequence_length`

Occurrences: 8

Context: ...e that `sequence_length = token_sequence_length + patch_sequence_length + 1` where `1` is for [CLS]             token. Se...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `patch_shape`

Occurrences: 3

Context: ...h_size, config.patch_size)         )         self.patch_shape = (image_size[0] // patch_size[0], image_size[1] ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ....input_size, config.input_size)         )         patch_size = (             config.patch_size             if ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `patch_width`

Occurrences: 7

Context: ...ing.permute(0, 3, 1, 2)             patch_height, patch_width = embeddings.shape[2], embeddings.shape[3]       ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `pixel_values`

Occurrences: 26

Context: ...h_size, stride=patch_size)      def forward(self, pixel_values, position_embedding=None):         embeddings = s...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `pool_feature`

Occurrences: 7

Context: ...ationHead     """      def __init__(self, config, pool_feature=False):         super().__init__()         self.p...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `pos_drop`

Occurrences: 2

Context: ...* size + 1, config.hidden_size))             self.pos_drop = nn.Dropout(p=0.0)              self.LayerNorm =...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `pos_embed`

Occurrences: 4

Context: ...ule.cls_token)                 init.zeros_(module.pos_embed)   class LayoutLMv3SelfAttention(nn.Module):     ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `position_coord_x`

Occurrences: 3

Context: ...pos      def _cal_2d_pos_emb(self, bbox):         position_coord_x = bbox[:, :, 0]         position_coord_y = bbox[:...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `position_coord_y`

Occurrences: 3

Context: ...         position_coord_x = bbox[:, :, 0]         position_coord_y = bbox[:, :, 3]         rel_pos_x_2d_mat = positi...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `position_embedding`

Occurrences: 9

Context: ...=patch_size)      def forward(self, pixel_values, position_embedding=None):         embeddings = self.proj(pixel_value...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `position_ids`

Occurrences: 38

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...encoder = LayoutLMv3Encoder(config)          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...layoutlmv3 = LayoutLMv3Model(config)         self.qa_outputs = LayoutLMv3ClassificationHead(config, pool_featu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos`

Occurrences: 18

Context: ...sk=None,         output_attentions=False,         rel_pos=None,         rel_2d_pos=None,     ):         bat...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_bias`

Occurrences: 2

Context: ...max_rel_pos = config.max_rel_pos             self.rel_pos_bias = nn.Linear(self.rel_pos_bins, config.num_attenti...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_bins`

Occurrences: 4

Context: ...elf.has_relative_attention_bias:             self.rel_pos_bins = config.rel_pos_bins             self.max_rel_po...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_mat`

Occurrences: 2

Context: ... def _cal_1d_pos_emb(self, position_ids):         rel_pos_mat = position_ids.unsqueeze(-2) - position_ids.unsqu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_x`

Occurrences: 6

Context: ...eeze(-2) - position_coord_y.unsqueeze(-1)         rel_pos_x = self.relative_position_bucket(             rel_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_x_bias`

Occurrences: 2

Context: ...os_bins = config.rel_2d_pos_bins             self.rel_pos_x_bias = nn.Linear(self.rel_2d_pos_bins, config.num_atte...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_y`

Occurrences: 6

Context: ...x_distance=self.max_rel_2d_pos,         )         rel_pos_y = self.relative_position_bucket(             rel_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rel_pos_y_bias`

Occurrences: 2

Context: ...num_attention_heads, bias=False)             self.rel_pos_y_bias = nn.Linear(self.rel_2d_pos_bins, config.num_atte...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `relative_position`

Occurrences: 5

Context: ...as=False)      def relative_position_bucket(self, relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `relative_position_bucket`

Occurrences: 4

Context: ... config.num_attention_heads, bias=False)      def relative_position_bucket(self, relative_position, bidirectional=True, num_...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...alse,         output_hidden_states=False,         return_dict=True,         position_ids=None,         patch_he...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...> encoding = processor(image, words, boxes=boxes, return_tensors="pt")          >>> outputs = model(**encoding)   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `right_position_embeddings`

Occurrences: 2

Context: ....y_position_embeddings(bbox[:, :, 1])             right_position_embeddings = self.x_position_embeddings(bbox[:, :, 2])      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ...n * (image_size[1] + 1), max_len), image_size[1], rounding_mode="trunc"         )         visual_bbox_y = torch.d...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `scaled_attention_scores`

Occurrences: 3

Context: ...ol (e.g., 1e-08), the better.         """         scaled_attention_scores = attention_scores / alpha         max_value = sc...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...pos=None,         rel_2d_pos=None,     ):         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...pos=None,         rel_2d_pos=None,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...s)          # add [CLS] token         batch_size, seq_len, _ = embeddings.size()         cls_tokens = self....

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = LayoutLMv3Attention(...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...      rel_2d_pos=None,     ):         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `sequence_label`

Occurrences: 2

Context: ...ds, boxes=boxes, return_tensors="pt")         >>> sequence_label = torch.tensor([1])          >>> outputs = model(...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...      patch_width=patch_width,         )          sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `shape_size`

Occurrences: 2

Context: ...bedding(config.max_2d_position_embeddings, config.shape_size)         self.w_position_embeddings = nn.Embeddin...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `spatial_position_embeddings`

Occurrences: 4

Context: ...torch.cat) and LayoutLMEmbeddingsV1 (add)         spatial_position_embeddings = torch.cat(             [                 left_p...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `standard_attention_probs`

Occurrences: 1

Context: ...r speed and a little bias. Can use torch.allclose(standard_attention_probs,         cogview_attention_probs, atol=1e-08) for...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...= outputs.loss         >>> start_scores = outputs.start_logits         >>> end_scores = outputs.end_logits      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `start_positions`

Occurrences: 11

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `start_scores`

Occurrences: 1

Context: ...ions)         >>> loss = outputs.loss         >>> start_scores = outputs.start_logits         >>> end_scores = o...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `text_embed`

Occurrences: 1

Context: ...)         self.config = config          if config.text_embed:             self.embeddings = LayoutLMv3TextEmbe...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `token_sequence_length`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, token_sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `token_type_ids`

Occurrences: 19

Context: ...       input_ids=None,         bbox=None,         token_type_ids=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `torch`

Occurrences: 111

Context: ...t math from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F from torch....

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F from torch.nn import BCEWithLogitsLoss, Cros...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `torch_int`

Occurrences: 3

Context: ...ils import (     auto_docstring,     logging,     torch_int, ) from .configuration_layoutlmv3 import LayoutLM...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...t_layer,)          return outputs   # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfOutput...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.modeling_layoutlmv2.LayoutLMv2Attention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.layoutlmv2.modeling_layoutlmv2.LayoutLMv2Attention with LayoutLMv2->LayoutLMv3 class LayoutLMv3Atten...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.modeling_layoutlmv2.LayoutLMv2Layer`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.layoutlmv2.modeling_layoutlmv2.LayoutLMv2Layer with LayoutLMv2->LayoutLMv3 class LayoutLMv3Layer...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaIntermediate`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.roberta.modeling_roberta.RobertaIntermediate class LayoutLMv3Intermediate(nn.Module):     def ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.roberta.modeling_roberta.RobertaOutput class LayoutLMv3Output(nn.Module):     def __init...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfOutput class LayoutLMv3SelfOutput(nn.Module):     def __...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask)) * mask         return incremental_indices....

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...v3 model."""  import collections import math from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `upper_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 0])             upper_position_embeddings = self.y_position_embeddings(bbox[:, :, 1])      ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None:             in...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `val_if_large`

Occurrences: 5

Context: ...gger bins in positions up to max_distance         val_if_large = max_exact + (             torch.log(n.float() /...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_attention_mask`

Occurrences: 3

Context: ...gs = self.forward_image(pixel_values)             visual_attention_mask = torch.ones(                 (batch_size, visual...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_bbox`

Occurrences: 11

Context: ..._size[0], rounding_mode="trunc"         )         visual_bbox = torch.stack(             [                 visu...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_bbox_x`

Occurrences: 3

Context: ...or the visual (patch) tokens.         """         visual_bbox_x = torch.div(             torch.arange(0, max_len ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_bbox_y`

Occurrences: 3

Context: ..._size[1], rounding_mode="trunc"         )         visual_bbox_y = torch.div(             torch.arange(0, max_len ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_embed`

Occurrences: 2

Context: ...ule, LayoutLMv3Model):             if self.config.visual_embed:                 init.zeros_(module.cls_token)   ...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_embeddings`

Occurrences: 5

Context: ...elf.config.patch_size),             )             visual_embeddings = self.forward_image(pixel_values)             vi...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `visual_position_ids`

Occurrences: 3

Context: ...        final_bbox = visual_bbox                  visual_position_ids = torch.arange(                     0, visual_emb...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `w_position_embeddings`

Occurrences: 4

Context: ...ition_embeddings, config.shape_size)         self.w_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `word_labels`

Occurrences: 3

Context: ...        >>> boxes = example["bboxes"]         >>> word_labels = example["ner_tags"]          >>> encoding = pro...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `x_position_embeddings`

Occurrences: 3

Context: ...ding_idx=self.padding_idx         )          self.x_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `y_position_embeddings`

Occurrences: 3

Context: ..._embeddings, config.coordinate_size)         self.y_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlmv3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...          n = torch.max(-relative_position, torch.zeros_like(relative_position))         # now n is in the ran...

[View in documentation](modeling_layoutlmv3.py_docs.md)

