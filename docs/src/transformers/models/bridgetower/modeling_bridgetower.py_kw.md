# Keywords: modeling_bridgetower.py

**File**: `src/transformers/models/bridgetower/modeling_bridgetower.py`
**Keywords extracted**: 397

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN, QuickGELUActivation from ...cache_utils import C...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     MaskedLMOutput,     ModelOutput,     Sequenc...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertAttention with Bert->BridgeTower,BERT->BRIDGE_TOWER class B...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->BridgeTower class BridgeTowerIntermedi...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertLayer.forward     def forward(         self,         hi...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...opied from transformers.models.bert.modeling_bert.BertModel.forward     def forward(         self,         in...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->BridgeTower class BridgeTowerOutput(nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->BridgeTower class BridgeTowerPooler(nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BridgeTower class BridgeTowerSelfOutpu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTower`

Occurrences: 23

Context: ...s and # limitations under the License. """PyTorch BridgeTower Model"""  from collections import OrderedDict fro...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerAttention`

Occurrences: 5

Context: ...n with Bert->BridgeTower,BERT->BRIDGE_TOWER class BridgeTowerAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerBertCrossLayer`

Occurrences: 3

Context: ...    return attention_output, attn_weights   class BridgeTowerBertCrossLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerConfig`

Occurrences: 2

Context: ...turn_tuple from .configuration_bridgetower import BridgeTowerConfig, BridgeTowerTextConfig, BridgeTowerVisionConfig  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerContrastiveHead`

Occurrences: 4

Context: ... attentions=outputs.attentions,         )   class BridgeTowerContrastiveHead(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerContrastiveOutput`

Occurrences: 3

Context: ...idgeTowerForContrastiveLearning']     """ ) class BridgeTowerContrastiveOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerCrossAttention`

Occurrences: 2

Context: ...rtaCrossAttention with Roberta->BridgeTower class BridgeTowerCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerForContrastiveLearning`

Occurrences: 6

Context: ...string(     custom_intro="""     Output type of ['BridgeTowerForContrastiveLearning']     """ ) class BridgeTowerContrastiveOutput(Mo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerForImageAndTextRetrieval`

Occurrences: 4

Context: ...oken) for image-to-text matching.     """ ) class BridgeTowerForImageAndTextRetrieval(BridgeTowerPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerForMaskedLM`

Occurrences: 4

Context: ...n top as done during pretraining.     """ ) class BridgeTowerForMaskedLM(BridgeTowerPreTrainedModel):     _tied_weights_ke...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerITMHead`

Occurrences: 2

Context: ...ore) + self.bias         return mlm_score   class BridgeTowerITMHead(nn.Module):     def __init__(self, hidden_size): ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerIntermediate`

Occurrences: 3

Context: ...ert.BertIntermediate with Bert->BridgeTower class BridgeTowerIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerLinkTower`

Occurrences: 5

Context: ...t_post)         return visual_output_post   class BridgeTowerLinkTower(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerMLMHead`

Occurrences: 3

Context: ...value)          if isinstance(module, (nn.Linear, BridgeTowerMLMHead)) and module.bias is not None:             init.z...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerModel`

Occurrences: 9

Context: ...string(     custom_intro="""     Output type of [`BridgeTowerModel`].     """ ) class BridgeTowerModelOutput(ModelOu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerModelOutput`

Occurrences: 4

Context: ...put type of [`BridgeTowerModel`].     """ ) class BridgeTowerModelOutput(ModelOutput):     r"""     text_features (`torch....

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerOutput`

Occurrences: 3

Context: ...ling_bert.BertOutput with Bert->BridgeTower class BridgeTowerOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerPooler`

Occurrences: 4

Context: ...ling_bert.BertPooler with Bert->BridgeTower class BridgeTowerPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerPreTrainedModel`

Occurrences: 8

Context: ...ices.long() + padding_idx   @auto_docstring class BridgeTowerPreTrainedModel(PreTrainedModel):     config: BridgeTowerConfig  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerPredictionHeadTransform`

Occurrences: 2

Context: ...dictionHeadTransform with Vilt->BridgeTower class BridgeTowerPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerProcessor`

Occurrences: 8

Context: ...   ```python         >>> from transformers import BridgeTowerProcessor, BridgeTowerModel         >>> from PIL import Ima...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerResidualAttention`

Occurrences: 5

Context: ...Optional[tuple[torch.FloatTensor]] = None   class BridgeTowerResidualAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerSelfAttention`

Occurrences: 3

Context: ...ertaSelfAttention with Roberta->BridgeTower class BridgeTowerSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerSelfOutput`

Occurrences: 2

Context: ..._bert.BertSelfOutput with Bert->BridgeTower class BridgeTowerSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerText`

Occurrences: 2

Context: ...rta.modeling_roberta.RobertaEncoder with Roberta->BridgeTowerText class BridgeTowerTextEncoder(nn.Module):     def ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerTextConfig`

Occurrences: 2

Context: ...nfiguration_bridgetower import BridgeTowerConfig, BridgeTowerTextConfig, BridgeTowerVisionConfig   logger = logging.get_l...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerTextEmbeddings`

Occurrences: 2

Context: ...rtaEmbeddings with Roberta->BridgeTowerText class BridgeTowerTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerTextEncoder`

Occurrences: 2

Context: ...obertaEncoder with Roberta->BridgeTowerText class BridgeTowerTextEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerTextLayer`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class BridgeTowerTextLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerTextModel`

Occurrences: 2

Context: .../huggingface.co/papers/1706.03762     """ ) class BridgeTowerTextModel(BridgeTowerPreTrainedModel):     config: BridgeTo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerTransformer`

Occurrences: 2

Context: ... hidden_state         return hidden_state   class BridgeTowerTransformer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerVisionConfig`

Occurrences: 3

Context: ... import BridgeTowerConfig, BridgeTowerTextConfig, BridgeTowerVisionConfig   logger = logging.get_logger(__name__)  _TOKENIZ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerVisionEmbeddings`

Occurrences: 2

Context: ...CLIPVisionEmbeddings with CLIP->BridgeTower class BridgeTowerVisionEmbeddings(nn.Module):     def __init__(self, config: Bridge...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerVisionModel`

Occurrences: 2

Context: ...one:             init.zeros_(module.bias)   class BridgeTowerVisionModel(BridgeTowerPreTrainedModel):     config: BridgeTo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `BridgeTowerVisionTransformer`

Occurrences: 3

Context: ...f.position_ids)         return embeddings   class BridgeTowerVisionTransformer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...N, QuickGELUActivation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...maskin...

[View in documentation](modeling_bridgetower.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns import OrderedDict from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_bridgetower.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_bridgetower.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...kGELUActivation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import...

[View in documentation](modeling_bridgetower.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...n from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional...

[View in documentation](modeling_bridgetower.py_docs.md)

### `FloatTensor`

Occurrences: 59

Context: ...(ModelOutput):     r"""     text_features (`torch.FloatTensor` of shape `(batch_size, text_sequence_length, hid...

[View in documentation](modeling_bridgetower.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Authors, The Microsoft Research Team Authors and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_bridgetower.py_docs.md)

### `Image`

Occurrences: 9

Context: ..., returned when `return_loss` is `True`):         Image-text contrastive loss.     logits (`torch.FloatTe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `LayerNorm`

Occurrences: 25

Context: ... config.hidden_size // 64)         self.ln_1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `LongTensor`

Occurrences: 21

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...oolingAndCrossAttentions,     MaskedLMOutput,     ModelOutput,     SequenceClassifierOutput, ) from ...modeling...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ... eps=config.layer_norm_eps)         self.mlp = nn.ModuleDict(             OrderedDict(                 [      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ModuleList`

Occurrences: 10

Context: ...emove_last_layer:             self.resblocks = nn.ModuleList(                 [BridgeTowerResidualAttention(co...

[View in documentation](modeling_bridgetower.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...       super().__init__()          self.attn = nn.MultiheadAttention(config.hidden_size, config.hidden_size // 64)    ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...g.layer_norm_eps)         else:             raise NotImplementedError(f"link_tower_type {config.link_tower_type} is not...

[View in documentation](modeling_bridgetower.py_docs.md)

### `Optional`

Occurrences: 102

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_bridgetower.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...rch BridgeTower Model"""  from collections import OrderedDict from collections.abc import Callable from datacla...

[View in documentation](modeling_bridgetower.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_bridgetower.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BridgeTower Model"""  from collections import Ord...

[View in documentation](modeling_bridgetower.py_docs.md)

### `RobertaCrossAttention`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaCrossAttention with Roberta->BridgeTower class BridgeTowerCrossA...

[View in documentation](modeling_bridgetower.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->BridgeTowerText class BridgeTowerTe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `RobertaEncoder`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEncoder with Roberta->BridgeTowerText class BridgeTowerTe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `RobertaSelfAttention`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaSelfAttention with Roberta->BridgeTower class BridgeTowerSelfAt...

[View in documentation](modeling_bridgetower.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...gging.get_logger(__name__)  _TOKENIZER_FOR_DOC = "RobertaTokenizer"   @dataclass @auto_docstring(     custom_intro="...

[View in documentation](modeling_bridgetower.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...entions,     MaskedLMOutput,     ModelOutput,     SequenceClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_bridgetower.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     text_embeds (`torch.FloatTensor)`, *optiona...

[View in documentation](modeling_bridgetower.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...rt apply_chunking_to_forward from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_bridgetower.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...e or width != self.image_size):             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ViltPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.vilt.modeling_vilt.ViltPredictionHeadTransform with Vilt->BridgeTower class BridgeTowerPredictio...

[View in documentation](modeling_bridgetower.py_docs.md)

### `__init__`

Occurrences: 52

Context: ... BridgeTowerResidualAttention(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...= "past_key_values"      @torch.no_grad()     def _init_weights(self, module: nn.Module):         std = self.conf...

[View in documentation](modeling_bridgetower.py_docs.md)

### `add_cross_attention`

Occurrences: 9

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         self.crossat...

[View in documentation](modeling_bridgetower.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...dalities = "text"      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_hidden_states`

Occurrences: 8

Context: ...seModelOutputWithPastAndCrossAttentions]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_hidden_states_cross`

Occurrences: 4

Context: ...ge = () if output_hidden_states else None         all_hidden_states_cross = () if output_hidden_states else None         al...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_hidden_states_image`

Occurrences: 5

Context: ...xt = () if output_hidden_states else None         all_hidden_states_image = () if output_hidden_states else None         al...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_hidden_states_text`

Occurrences: 5

Context: ...elf.config.output_hidden_states         )         all_hidden_states_text = () if output_hidden_states else None         al...

[View in documentation](modeling_bridgetower.py_docs.md)

### `all_self_attentions`

Occurrences: 9

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 3

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention`

Occurrences: 14

Context: ..._norm_eps)         self.attn_mask = None      def attention(self, hidden_state: torch.Tensor, attention_mask:...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = BridgeTowerCrossAttention if is_cross_attention...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention_mask`

Occurrences: 68

Context: ...  def attention(self, hidden_state: torch.Tensor, attention_mask: torch.Tensor):         if attention_mask is not ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention_output`

Occurrences: 17

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attn_mask`

Occurrences: 6

Context: ...den_size, eps=config.layer_norm_eps)         self.attn_mask = None      def attention(self, hidden_state: tor...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attn_std`

Occurrences: 4

Context: ...lf.config.num_hidden_layers) ** -0.5)             attn_std = self.config.hidden_size**-0.5             fc_st...

[View in documentation](modeling_bridgetower.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_bridgetower.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ..._forward from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: BridgeTowerConfig     base_model_prefix = "bridgetower"     input_modalities = ["image", ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...    # Permute as BridgeTowerResidualAttention has batch_first=True             image_embeds = image_embeds.perm...

[View in documentation](modeling_bridgetower.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...    text_features (`torch.FloatTensor` of shape `(batch_size, text_sequence_length, hidden_size)`):         Se...

[View in documentation](modeling_bridgetower.py_docs.md)

### `bert`

Occurrences: 10

Context: ...implemented")   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BridgeTow...

[View in documentation](modeling_bridgetower.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_bridgetower.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...eredDict(                 [                     ("c_fc", nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_bridgetower.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...u", QuickGELUActivation()),                     ("c_proj", nn.Linear(config.hidden_size * 4, config.hidden...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ations import ACT2FN, QuickGELUActivation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_bridgetower.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import can_return_tuple from .configuration_bridgetower import BridgeTowe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 6

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_bridgetower.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cls_features`

Occurrences: 3

Context: ...cross_text_features, cross_image_features         cls_features = self.get_cls_features(text_features, image_feat...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cls_features_image`

Occurrences: 2

Context: ...lf.cross_modal_text_pooler(text_features)         cls_features_image = self.cross_modal_image_pooler(image_features)  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cls_features_text`

Occurrences: 2

Context: ...res(self, text_features, image_features):         cls_features_text = self.cross_modal_text_pooler(text_features)    ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `collections`

Occurrences: 2

Context: ...he License. """PyTorch BridgeTower Model"""  from collections import OrderedDict from collections.abc import Ca...

[View in documentation](modeling_bridgetower.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...odel"""  from collections import OrderedDict from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_bridgetower.py_docs.md)

### `configuration_bridgetower`

Occurrences: 1

Context: ...om ...utils.generic import can_return_tuple from .configuration_bridgetower import BridgeTowerConfig, BridgeTowerTextConfig, ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `contrastive_hidden_size`

Occurrences: 3

Context: ...geTowerContrastiveHead(config.hidden_size, config.contrastive_hidden_size)         self.itc_image_head = BridgeTowerContras...

[View in documentation](modeling_bridgetower.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ... EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_bridgetower.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bridgetower.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_bridgetower.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)          if inpu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_attention_output`

Occurrences: 4

Context: ...attention_output = self_attention_output          cross_attention_output, cross_attn_weights = self.crossattention(       ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_attn_weights`

Occurrences: 4

Context: ...attention_output          cross_attention_output, cross_attn_weights = self.crossattention(             attention_outp...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_embeds`

Occurrences: 9

Context: ...ng the projection layer to the pooler_output.     cross_embeds (`torch.FloatTensor)`, *optional*, returned when ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_entropy`

Occurrences: 3

Context: ...e)             text_to_image_loss = nn.functional.cross_entropy(logits_text_to_image, labels)             text_to...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_image_features`

Occurrences: 6

Context: ...t_attentions=output_attentions,         )         cross_image_features = layer_outputs_image[0]          if output_hidde...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_image_features_`

Occurrences: 3

Context: ...     extend_text_masks,             )             cross_image_features_ = image_link_tower(image_embeds_with_ln, cross_im...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_hidden_states`

Occurrences: 4

Context: ...plemented")      def forward(self, hidden_states, cross_modal_hidden_states, attention_mask):         if self.link_tower_type...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image`

Occurrences: 5

Context: ...eds_with_ln + image_token_type_embeddings         cross_modal_image = self.cross_modal_image_layernorm(image_embeds_w...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image_hidden_states`

Occurrences: 1

Context: ...`cross_modal_text_hidden_states` and             `cross_modal_image_hidden_states` of each brdige layer.         labels (`torch.Lon...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image_layernorm`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.cross_modal_image_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image_layers`

Occurrences: 3

Context: ...sion_model.visual.ln_post.bias.data          self.cross_modal_image_layers = nn.ModuleList(             [BridgeTowerBertCros...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image_link_tower`

Occurrences: 3

Context: ...r = BridgeTowerLinkTower(config)             self.cross_modal_image_link_tower = BridgeTowerLinkTower(config)         else:     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image_pooler`

Occurrences: 2

Context: ...     # Class token => Linear => Tanh         self.cross_modal_image_pooler = BridgeTowerPooler(config)         self.cross_mo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_image_transform`

Occurrences: 5

Context: ...hidden_size, config.hidden_size)             self.cross_modal_image_transform = nn.Linear(vision_config.hidden_size, config.hid...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_ln_separate`

Occurrences: 1

Context: ...r:             for ln in self.vision_model.visual.cross_modal_ln_separate:                 ln.weight.data = self.vision_mod...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text`

Occurrences: 6

Context: ...ave the output from the cross-encoder yet         cross_modal_text = self.cross_modal_text_transform(text_embeds)   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text_hidden_states`

Occurrences: 1

Context: ...ates_cross_modal` is a list of tuples containing `cross_modal_text_hidden_states` and             `cross_modal_image_hidden_states...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text_layernorm`

Occurrences: 2

Context: ... # Initialize BridgeTower Components         self.cross_modal_text_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text_layers`

Occurrences: 3

Context: ...config.num_hidden_layers)]         )         self.cross_modal_text_layers = nn.ModuleList(             [BridgeTowerBertCros...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text_link_tower`

Occurrences: 3

Context: ... config.share_link_tower_layers:             self.cross_modal_text_link_tower = BridgeTowerLinkTower(config)             self.c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text_pooler`

Occurrences: 2

Context: ...e_pooler = BridgeTowerPooler(config)         self.cross_modal_text_pooler = BridgeTowerPooler(config)          # Initialize...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_modal_text_transform`

Occurrences: 4

Context: ..._cross_modal_transformer_layers:             self.cross_modal_text_transform = nn.Linear(text_config.hidden_size, config.hidde...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_text_features`

Occurrences: 6

Context: ...t_attentions=output_attentions,         )         cross_text_features = layer_outputs_text[0]          layer_outputs_im...

[View in documentation](modeling_bridgetower.py_docs.md)

### `cross_text_features_`

Occurrences: 3

Context: ...ayers for textual and visual encoders             cross_text_features_ = text_link_tower(                 self.cross_mod...

[View in documentation](modeling_bridgetower.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...bertaTokenizer"   @dataclass @auto_docstring(     custom_intro="""     Output type of [`BridgeTowerModel`].     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...redDict from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_bridgetower.py_docs.md)

### `dtype`

Occurrences: 19

Context: ...e:             attention_mask = attention_mask.to(dtype=torch.bool, device=hidden_state.device)         s...

[View in documentation](modeling_bridgetower.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bridgetower.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_bridgetower.py_docs.md)

### `embed_size`

Occurrences: 2

Context: ...d(nn.Module):     def __init__(self, hidden_size, embed_size):         super().__init__()         self.fc = nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_bridgetower.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `encoder_attention_mask`

Occurrences: 25

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_bridgetower.py_docs.md)

### `encoder_hidden_states`

Occurrences: 25

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_bridgetower.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...pe=torch.long, device=input_ids.device)         ).expand_as(cross_modal_text)          cross_modal_text = sel...

[View in documentation](modeling_bridgetower.py_docs.md)

### `extend_image_masks`

Occurrences: 6

Context: ...       device=input_ids.device,         )         extend_image_masks = self.text_model.get_extended_attention_mask(pix...

[View in documentation](modeling_bridgetower.py_docs.md)

### `extend_text_masks`

Occurrences: 8

Context: ...type=torch.long, device=input_ids.device)         extend_text_masks = self.text_model.get_extended_attention_mask(att...

[View in documentation](modeling_bridgetower.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ...n_std = self.config.hidden_size**-0.5             fc_std = (2 * self.config.hidden_size) ** -0.5          ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `feed_forward_chunk`

Occurrences: 4

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_bridgetower.py_docs.md)

### `forward`

Occurrences: 31

Context: ...adding_mask=attention_mask,         )[0]      def forward(self, hidden_state: torch.Tensor, attention_mask:...

[View in documentation](modeling_bridgetower.py_docs.md)

### `forward_post`

Occurrences: 4

Context: ...te(1, 0, 2)         return hidden_states      def forward_post(self, hidden_state: torch.Tensor):         visual...

[View in documentation](modeling_bridgetower.py_docs.md)

### `forward_pre`

Occurrences: 2

Context: ...ack, dim=0)         return hidden_states      def forward_pre(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_bridgetower.py_docs.md)

### `from`

Occurrences: 47

Context: ...der the License. """PyTorch BridgeTower Model"""  from collections import OrderedDict from collections.a...

[View in documentation](modeling_bridgetower.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...rld"         >>> processor = BridgeTowerProcessor.from_pretrained("BridgeTower/bridgetower-base")         >>> model...

[View in documentation](modeling_bridgetower.py_docs.md)

### `get_cls_features`

Occurrences: 2

Context: ... cross_image_features         cls_features = self.get_cls_features(text_features, image_features)          if output...

[View in documentation](modeling_bridgetower.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ...vice)         extend_text_masks = self.text_model.get_extended_attention_mask(attention_mask, input_shape).to(             inpu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_bridgetower.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onfig, BridgeTowerVisionConfig   logger = logging.get_logger(__name__)  _TOKENIZER_FOR_DOC = "RobertaTokenizer...

[View in documentation](modeling_bridgetower.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.mlm_score.decoder     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_bridgetower.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = BridgeTowerTex...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_size`

Occurrences: 77

Context: ...sor` of shape `(batch_size, text_sequence_length, hidden_size)`):         Sequence of hidden-states at the text...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_state`

Occurrences: 23

Context: ...   self.attn_mask = None      def attention(self, hidden_state: torch.Tensor, attention_mask: torch.Tensor):    ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states`

Occurrences: 99

Context: ...er_output: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states_cross_modal`

Occurrences: 3

Context: ...den_states_text, hidden_states_image,             hidden_states_cross_modal)` where each element is a list of the hidden stat...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states_image`

Occurrences: 1

Context: ...mponents respectively. i.e. `(hidden_states_text, hidden_states_image,             hidden_states_cross_modal)` where ea...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states_img`

Occurrences: 2

Context: ...n_dict else outputs[2]         hidden_states_txt, hidden_states_img, hidden_states_cross_modal = (             output...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states_stack`

Occurrences: 3

Context: ....ln_post(hidden_states)         else:             hidden_states_stack = []             for hidden_states, ln in zip(hid...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states_text`

Occurrences: 1

Context: ...      cross-modal components respectively. i.e. `(hidden_states_text, hidden_states_image,             hidden_states_c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `hidden_states_txt`

Occurrences: 3

Context: ...tates of the corresponding             modality. `hidden_states_txt/img` are a list of tensors corresponding to unimo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_embeds`

Occurrences: 40

Context: ...ng the projection layer to the pooler_output.     image_embeds (`torch.FloatTensor)`, *optional*, returned when ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_embeds_with_ln`

Occurrences: 12

Context: ...l_hidden_states_image += (image_embeds,)          image_embeds_with_ln = self.vision_model.visual.forward_post(image_emb...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_features`

Occurrences: 10

Context: ...e text output of the last layer of the model.     image_features (`torch.FloatTensor` of shape `(batch_size, image...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_link_tower`

Occurrences: 2

Context: ...dal_text_link_tower[link_layer_index]             image_link_tower = self.cross_modal_image_link_tower[link_layer_in...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ...edding.weight.dtype      def forward(self, image, image_mask=None, interpolate_pos_encoding=False):         re...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_sequence_length`

Occurrences: 1

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, image_sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_to_cross_loss`

Occurrences: 2

Context: ...entropy(logits_text_to_cross, labels)             image_to_cross_loss = nn.functional.cross_entropy(logits_image_to_cro...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_token_type_embeddings`

Occurrences: 5

Context: ...dal_image_transform(image_embeds_with_ln)         image_token_type_embeddings = self.token_type_embeddings(             torch.f...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_token_type_idx`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         image_token_type_idx: Optional[int] = None,         output_attentions:...

[View in documentation](modeling_bridgetower.py_docs.md)

### `image_urls`

Occurrences: 2

Context: ...mport Image         >>> import torch          >>> image_urls = [         ...     "https://farm4.staticflickr.c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_bridgetower.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...std * std)                 init.zeros_(block.attn.in_proj_bias)                 init.normal_(block.attn.out_proj...

[View in documentation](modeling_bridgetower.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...esblocks:                 init.normal_(block.attn.in_proj_weight, std=attn_std * std)                 init.zeros_(...

[View in documentation](modeling_bridgetower.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_bridgetower.py_docs.md)

### `init_layernorm_from_vision_encoder`

Occurrences: 1

Context: ...  if not vision_config.share_layernorm and config.init_layernorm_from_vision_encoder:             for ln in self.vision_model.visual.c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN, QuickG...

[View in documentation](modeling_bridgetower.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...lf, module: nn.Module):         std = self.config.initializer_factor         if isinstance(module, BridgeTowerVisionTr...

[View in documentation](modeling_bridgetower.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_bridgetower.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_bridgetower.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...rConfig     base_model_prefix = "bridgetower"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `input_shape`

Occurrences: 17

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_bridgetower.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_bridgetower.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_bridgetower.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `intermediate_output`

Occurrences: 4

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_bridgetower.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 15

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_bridgetower.py_docs.md)

### `is_causal`

Occurrences: 13

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_bridgetower.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_bridgetower.py_docs.md)

### `is_decoder`

Occurrences: 13

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `itc_cross_modal_head`

Occurrences: 2

Context: ...ize, config.contrastive_hidden_size)         self.itc_cross_modal_head = BridgeTowerContrastiveHead(config.hidden_size *...

[View in documentation](modeling_bridgetower.py_docs.md)

### `itc_image_head`

Occurrences: 2

Context: ...ize, config.contrastive_hidden_size)         self.itc_image_head = BridgeTowerContrastiveHead(config.hidden_size, ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `itc_loss`

Occurrences: 5

Context: ..._embeds, cross_embeds.t()) * logit_scale          itc_loss = None          if return_loss:             label...

[View in documentation](modeling_bridgetower.py_docs.md)

### `itc_text_head`

Occurrences: 2

Context: ...dgetower = BridgeTowerModel(config)          self.itc_text_head = BridgeTowerContrastiveHead(config.hidden_size, ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `itm_loss`

Occurrences: 5

Context: ...  logits = self.itm_score(pooler_output)          itm_loss = None         if labels is not None:            ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `itm_score`

Occurrences: 4

Context: ...idden_size, 2)      def forward(self, x):         itm_score = self.fc(x)         return itm_score   @auto_doc...

[View in documentation](modeling_bridgetower.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_bridgetower.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_bridgetower.py_docs.md)

### `key_padding_mask`

Occurrences: 1

Context: ...            attn_mask=self.attn_mask,             key_padding_mask=attention_mask,         )[0]      def forward(sel...

[View in documentation](modeling_bridgetower.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_idx`

Occurrences: 26

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...fig.add_cross_attention else None          for i, layer_module in enumerate(self.layer):             layer_outpu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_norm_eps`

Occurrences: 12

Context: ...n_1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.mlp = nn.ModuleDict(             Or...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...ayer_module in enumerate(self.layer):             layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_outputs_image`

Occurrences: 6

Context: ...ss_text_features = layer_outputs_text[0]          layer_outputs_image = self.cross_modal_image_layers[0](             c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `layer_outputs_text`

Occurrences: 6

Context: ...(             input_ids.device         )          layer_outputs_text = self.cross_modal_text_layers[0](             cr...

[View in documentation](modeling_bridgetower.py_docs.md)

### `link_layer_index`

Occurrences: 6

Context: ...tputs_text[1], layer_outputs_image[1]),)          link_layer_index = 0          #  Each of the top 6 layers of the v...

[View in documentation](modeling_bridgetower.py_docs.md)

### `link_tower_type`

Occurrences: 12

Context: ... config):         super().__init__()         self.link_tower_type = config.link_tower_type         self.hidden_size...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ln_post`

Occurrences: 5

Context: ...mer = BridgeTowerTransformer(config)         self.ln_post = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ln_pre`

Occurrences: 3

Context: ... BridgeTowerVisionEmbeddings(config)         self.ln_pre = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_bridgetower.py_docs.md)

### `ln_separate`

Occurrences: 2

Context: ...  if not config.share_layernorm:             self.ln_separate = nn.ModuleList(                 [nn.LayerNorm(co...

[View in documentation](modeling_bridgetower.py_docs.md)

### `logit_scale`

Occurrences: 7

Context: ...stiveLearning):             init.constant_(module.logit_scale, self.config.logit_scale_init_value)          if ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `logit_scale_init_value`

Occurrences: 2

Context: ...   init.constant_(module.logit_scale, self.config.logit_scale_init_value)          if isinstance(module, (nn.Linear, Bridg...

[View in documentation](modeling_bridgetower.py_docs.md)

### `logits_image_to_cross`

Occurrences: 2

Context: ...t_embeds, cross_embeds.t()) * logit_scale         logits_image_to_cross = torch.matmul(image_embeds, cross_embeds.t()) * ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `logits_text_to_cross`

Occurrences: 2

Context: ...t_embeds, image_embeds.t()) * logit_scale         logits_text_to_cross = torch.matmul(text_embeds, cross_embeds.t()) * l...

[View in documentation](modeling_bridgetower.py_docs.md)

### `logits_text_to_image`

Occurrences: 2

Context: ...scale.exp().to(device=text_embeds.device)         logits_text_to_image = torch.matmul(text_embeds, image_embeds.t()) * l...

[View in documentation](modeling_bridgetower.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_bridgetower.py_docs.md)

### `loss_swapped`

Occurrences: 2

Context: ...], padding=True, return_tensors="pt")         >>> loss_swapped = model(**inputs, return_loss=True).loss         ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ..._features if return_dict else outputs[0])         masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_bridgetower.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `mlm_logits`

Occurrences: 5

Context: ...      return_dict=return_dict,         )          mlm_logits = self.mlm_score(outputs.text_features if return_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `mlm_score`

Occurrences: 9

Context: ...eight = weight      def forward(self, x):         mlm_score = self.transform(x)         mlm_score = self.deco...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_bert`

Occurrences: 9

Context: ...mented")   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BridgeTower class Bridg...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...n_states   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->BridgeTower class...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_roberta`

Occurrences: 4

Context: ...ights   # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfAttention with Roberta->BridgeTower cl...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...elOutput,     SequenceClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_bridgetower.py_docs.md)

### `modeling_vilt`

Occurrences: 1

Context: ... dim=-1)   # Copied from transformers.models.vilt.modeling_vilt.ViltPredictionHeadTransform with Vilt->BridgeTowe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `need_weights`

Occurrences: 1

Context: ...dden_state,             hidden_state,             need_weights=False,             attn_mask=self.attn_mask,     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...core.decoder      def set_output_embeddings(self, new_embeddings):         self.mlm_score.decoder = new_embeddings...

[View in documentation](modeling_bridgetower.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_bridgetower.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_bridgetower.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._device_placement = "past_key_values"      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_bridgetower.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `num_hidden_layers`

Occurrences: 17

Context: ...elf.hidden_size = config.hidden_size         self.num_hidden_layers = config.num_hidden_layers         if config.remo...

[View in documentation](modeling_bridgetower.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `odict_keys`

Occurrences: 1

Context: ...odel(**inputs)         >>> outputs.keys()         odict_keys(['text_features', 'image_features', 'pooler_outpu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_bridgetower.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...roj_bias)                 init.normal_(block.attn.out_proj.weight, std=proj_std * std)                 init....

[View in documentation](modeling_bridgetower.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_bridgetower.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_bridgetower.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `past_key_values_length`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if posit...

[View in documentation](modeling_bridgetower.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_bridgetower.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_bridgetower.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_bridgetower.py_docs.md)

### `pixel_mask`

Occurrences: 13

Context: ...lues: Optional[torch.FloatTensor] = None,         pixel_mask: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_bridgetower.py_docs.md)

### `pixel_values`

Occurrences: 26

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_bridgetower.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_bridgetower.py_docs.md)

### `pooler_output`

Occurrences: 14

Context: ... image output of the last layer of the model.     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_bridgetower.py_docs.md)

### `position_embedding`

Occurrences: 9

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_bridgetower.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_bridgetower.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_bridgetower.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_bridgetower.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `proj_std`

Occurrences: 3

Context: ...odule, BridgeTowerVisionTransformer):             proj_std = (self.config.hidden_size**-0.5) * ((2 * self.co...

[View in documentation](modeling_bridgetower.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_bridgetower.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_bridgetower.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_bridgetower.py_docs.md)

### `remove_last_layer`

Occurrences: 1

Context: ...yers = config.num_hidden_layers         if config.remove_last_layer:             self.resblocks = nn.ModuleList(     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `requests`

Occurrences: 8

Context: ...     >>> from PIL import Image         >>> import requests          >>> # prepare image and text         >>>...

[View in documentation](modeling_bridgetower.py_docs.md)

### `residual_state`

Occurrences: 3

Context: ...ion_mask: Optional[torch.Tensor] = None):         residual_state = hidden_state + self.attention(self.ln_1(hidden_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         labels: Optional[...

[View in documentation](modeling_bridgetower.py_docs.md)

### `return_loss`

Occurrences: 6

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Image-text contrastive loss....

[View in documentation](modeling_bridgetower.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...se")          >>> inputs = processor(image, text, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `scaled_add`

Occurrences: 3

Context: ...ize         if config.link_tower_type in ["add", "scaled_add", "interpolate"]:             if config.link_towe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `scaled_factor`

Occurrences: 2

Context: ..._tower_type == "scaled_add":                 self.scaled_factor = nn.Parameter(torch.tensor(1.0))             eli...

[View in documentation](modeling_bridgetower.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `self_attention_output`

Occurrences: 5

Context: ...wargs: Unpack[TransformersKwargs],     ):         self_attention_output, self_attn_weights = self.attention(             ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ...ersKwargs],     ):         self_attention_output, self_attn_weights = self.attention(             hidden_states,     ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `seq_len_dim`

Occurrences: 4

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = BridgeTowerAttention...

[View in documentation](modeling_bridgetower.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the token_type_i...

[View in documentation](modeling_bridgetower.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_bridgetower.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_bridgetower.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...):         return self.mlm_score.decoder      def set_output_embeddings(self, new_embeddings):         self.mlm_score.dec...

[View in documentation](modeling_bridgetower.py_docs.md)

### `share_cross_modal_transformer_layers`

Occurrences: 1

Context: ...xt_config = config.text_config          if config.share_cross_modal_transformer_layers:             self.cross_modal_text_transform = nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `share_layernorm`

Occurrences: 5

Context: ...den_size, eps=config.layer_norm_eps)         self.share_layernorm = config.share_layernorm         if not config.sh...

[View in documentation](modeling_bridgetower.py_docs.md)

### `share_link_tower_layers`

Occurrences: 1

Context: ...ze, eps=config.layer_norm_eps)          if config.share_link_tower_layers:             self.cross_modal_text_link_tower = B...

[View in documentation](modeling_bridgetower.py_docs.md)

### `split_index`

Occurrences: 8

Context: ...        input_ids.device         )          # The split_index determines how many layers of the uni-modal encod...

[View in documentation](modeling_bridgetower.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_bridgetower.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_bridgetower.py_docs.md)

### `stop_gradient`

Occurrences: 3

Context: ...lf.num_hidden_layers)]             )         self.stop_gradient = config.stop_gradient      def forward(self, hid...

[View in documentation](modeling_bridgetower.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...wer"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = False     _no_split_modules = ["BridgeTowerSelf...

[View in documentation](modeling_bridgetower.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...     vision_config = config.vision_config         text_config = config.text_config          if config.share_cro...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_embeds`

Occurrences: 24

Context: ...es for each vocabulary token before SoftMax).     text_embeds (`torch.FloatTensor)`, *optional*, returned when ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_features`

Occurrences: 11

Context: ...BridgeTowerModelOutput(ModelOutput):     r"""     text_features (`torch.FloatTensor` of shape `(batch_size, text_...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_link_tower`

Occurrences: 2

Context: ..._token_type_embeddings             )              text_link_tower = self.cross_modal_text_link_tower[link_layer_ind...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_model`

Occurrences: 11

Context: ...idgeTowerVisionModel(vision_config)          self.text_model = BridgeTowerTextModel(text_config)          if n...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_sequence_length`

Occurrences: 1

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, text_sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_to_cross_loss`

Occurrences: 2

Context: ...entropy(logits_text_to_image, labels)             text_to_cross_loss = nn.functional.cross_entropy(logits_text_to_cros...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_to_image_loss`

Occurrences: 2

Context: ...ge(len(logits), device=logits.device)             text_to_image_loss = nn.functional.cross_entropy(logits_text_to_imag...

[View in documentation](modeling_bridgetower.py_docs.md)

### `text_token_type_embeddings`

Occurrences: 3

Context: ....cross_modal_text_transform(text_embeds)          text_token_type_embeddings = self.token_type_embeddings(             torch.z...

[View in documentation](modeling_bridgetower.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_bridgetower.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `token_type_embeddings`

Occurrences: 9

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_bridgetower.py_docs.md)

### `token_type_ids`

Occurrences: 23

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_bridgetower.py_docs.md)

### `torch`

Occurrences: 181

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_bridgetower.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...port TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import can_return_tuple fro...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers`

Occurrences: 19

Context: ...ate)         return hidden_states   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings wi...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertAttention with Bert->BridgeTower,BERT->BRIDGE_TOWER class B...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->BridgeTower class BridgeTowerIntermedi...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLayer.forward`

Occurrences: 1

Context: ...ut = BridgeTowerOutput(config)      # copied from transformers.models.bert.modeling_bert.BertLayer.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...ts.cross_attentions,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel.forward`

Occurrences: 1

Context: ... but stay close to the original     # copied from transformers.models.bert.modeling_bert.BertModel.forward     def forward(         self,         input_ids:...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->BridgeTower class BridgeTowerOutput(nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->BridgeTower class BridgeTowerPooler(nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ..._tower_type} is not implemented")   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BridgeTower class BridgeTowerSelfOutpu...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings`

Occurrences: 1

Context: ...ate)         return hidden_states   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->BridgeTower class BridgeTowerVisionEmb...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaCrossAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.roberta.modeling_roberta.RobertaCrossAttention with Roberta->BridgeTower class BridgeTowerCrossA...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings`

Occurrences: 1

Context: ...s=all_cross_attentions,         )   # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->BridgeTowerText class BridgeTowerTe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # copied from transformers.models.roberta.modeling_roberta.RobertaEncoder with Roberta->BridgeTowerText class BridgeTowerTe...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfAttention with Roberta->BridgeTower class BridgeTowerSelfAt...

[View in documentation](modeling_bridgetower.py_docs.md)

### `transformers.models.vilt.modeling_vilt.ViltPredictionHeadTransform`

Occurrences: 1

Context: ...ext, cls_features_image], dim=-1)   # Copied from transformers.models.vilt.modeling_vilt.ViltPredictionHeadTransform with Vilt->BridgeTower class BridgeTowerPredictio...

[View in documentation](modeling_bridgetower.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_bridgetower.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_bridgetower.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_bridgetower.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_bridgetower.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict         image_token_type_idx = image_token_type_i...

[View in documentation](modeling_bridgetower.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_bridgetower.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...it__(config)         self.config = config         vision_config = config.vision_config         text_config = conf...

[View in documentation](modeling_bridgetower.py_docs.md)

### `vision_model`

Occurrences: 13

Context: ...nn.Embedding(2, config.hidden_size)          self.vision_model = BridgeTowerVisionModel(vision_config)          ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_bridgetower.py_docs.md)

### `visual_output_post`

Occurrences: 4

Context: ...d_post(self, hidden_state: torch.Tensor):         visual_output_post = hidden_state.permute(1, 0, 2)         visual_ou...

[View in documentation](modeling_bridgetower.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_bridgetower.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_bridgetower.py_docs.md)

### `with_projection`

Occurrences: 3

Context: ...tional*, returned when model is initialized with `with_projection=True`):         The text embeddings obtained by a...

[View in documentation](modeling_bridgetower.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_bridgetower.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_bridgetower.py_docs.md)

