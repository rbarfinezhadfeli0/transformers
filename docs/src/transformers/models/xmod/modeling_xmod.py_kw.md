# Keywords: modeling_xmod.py

**File**: `src/transformers/models/xmod/modeling_xmod.py`
**Keywords extracted**: 290

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN, gelu from ...cache_utils import Cache, DynamicCa...

[View in documentation](modeling_xmod.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_xmod.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ansformers import AutoTokenizer, XmodForCausalLM, AutoConfig         >>> import torch          >>> tokenizer =...

[View in documentation](modeling_xmod.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, XmodForCausalLM, AutoConfig         >>> import t...

[View in documentation](modeling_xmod.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_xmod.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_xmod.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_xmod.py_docs.md)

### `BertCrossAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->Xmod class XmodCrossAttention(nn.Modul...

[View in documentation](modeling_xmod.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention...

[View in documentation](modeling_xmod.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ns import ACT2FN, gelu from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_xmod.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...orch X-MOD model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_xmod.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_xmod.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...rt ACT2FN, gelu from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_xmod.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...u from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_xmod.py_docs.md)

### `FloatTensor`

Occurrences: 35

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_xmod.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_xmod.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_xmod.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2023 Meta AI Team and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_xmod.py_docs.md)

### `LayerNorm`

Occurrences: 17

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_xmod.py_docs.md)

### `LongTensor`

Occurrences: 50

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_xmod.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...euse_layer_norm         self.adapter_modules = nn.ModuleDict({})         for language in config.languages:    ...

[View in documentation](modeling_xmod.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([XmodLayer(config, layer_idx=i) for i in range(co...

[View in documentation](modeling_xmod.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_xmod.py_docs.md)

### `Optional`

Occurrences: 90

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_xmod.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_xmod.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_xmod.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch X-MOD model."""  from collections.abc import Call...

[View in documentation](modeling_xmod.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaClassificationHead class XmodClassificationHead(nn.Module):     """H...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->Xmod class XmodEmbeddings(nn.Module...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaForMultipleChoice`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForMultipleChoice.__init__ with Roberta->Xmod     def __init__(self...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaForQuestionAnswering`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForQuestionAnswering.__init__ with Roberta->Xmod     def __init__(self...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaForSequenceClassification`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__ with Roberta->Xmod     def __init__(self...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaForTokenClassification`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForTokenClassification.__init__ with Roberta->Xmod     def __init__(self...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaIntermediate`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaIntermediate class XmodIntermediate(nn.Module):     def __init...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaModel`

Occurrences: 2

Context: ...from transformers.models.roberta.modeling_roberta.RobertaModel.get_input_embeddings     def get_input_embeddings...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaPooler`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaPooler class XmodPooler(nn.Module):     def __init__(sel...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaSelfAttention`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaSelfAttention with Roberta->Xmod class XmodSelfAttention(nn.Mod...

[View in documentation](modeling_xmod.py_docs.md)

### `RobertaSelfOutput`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaSelfOutput.__init__     def __init__(self, config):         ...

[View in documentation](modeling_xmod.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_xmod.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_xmod.py_docs.md)

### `TransformersKwargs`

Occurrences: 14

Context: ...rt apply_chunking_to_forward from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_xmod.py_docs.md)

### `Unpack`

Occurrences: 14

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_xmod.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodAdapter`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class XmodAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodAttention`

Occurrences: 3

Context: ...input_tensor         return hidden_states   class XmodAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = XmodClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodConfig`

Occurrences: 2

Context: ...heck_model_inputs from .configuration_xmod import XmodConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodCrossAttention`

Occurrences: 4

Context: ...ing_bert.BertCrossAttention with Bert->Xmod class XmodCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodEmbeddings`

Occurrences: 3

Context: ...oberta.RobertaEmbeddings with Roberta->Xmod class XmodEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodEncoder`

Occurrences: 2

Context: ...eturn self.intermediate(attention_output)   class XmodEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodForCausalLM`

Occurrences: 4

Context: ... head on top for CLM fine-tuning.     """ ) class XmodForCausalLM(XmodPreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodForMaskedLM`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class XmodForMaskedLM(XmodPreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XmodForMultipleChoice(XmodPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodForQuestionAnswering`

Occurrences: 2

Context: ..._proj(x)         return x   @auto_docstring class XmodForQuestionAnswering(XmodPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class XmodForSequenceClassification(XmodPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XmodForTokenClassification(XmodPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodIntermediate`

Occurrences: 2

Context: ...oberta.modeling_roberta.RobertaIntermediate class XmodIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodLMHead`

Occurrences: 4

Context: ...nit_weights(module)         if isinstance(module, XmodLMHead):             init.zeros_(module.bias)      def s...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodLayer`

Occurrences: 3

Context: ... += residual         return hidden_states   class XmodLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodModel`

Occurrences: 8

Context: .../huggingface.co/papers/1706.03762     """ ) class XmodModel(XmodPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class XmodOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodPooler`

Occurrences: 2

Context: ...dels.roberta.modeling_roberta.RobertaPooler class XmodPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodPreTrainedModel`

Occurrences: 10

Context: ...     return pooled_output   @auto_docstring class XmodPreTrainedModel(PreTrainedModel):     config_class = XmodConfig  ...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodSelfAttention`

Occurrences: 4

Context: ...rta.RobertaSelfAttention with Roberta->Xmod class XmodSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_xmod.py_docs.md)

### `XmodSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class XmodSelfOutput(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_xmod.py_docs.md)

### `__init__`

Occurrences: 47

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_xmod.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_xmod.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_xmod.py_docs.md)

### `adapter_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.adapter_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_xmod.py_docs.md)

### `adapter_languages`

Occurrences: 2

Context: ...rainedModel.set_default_language()`")             adapter_languages = list(self.encoder.layer[0].output.adapter_modul...

[View in documentation](modeling_xmod.py_docs.md)

### `adapter_layer_norm`

Occurrences: 7

Context: ...out(config.hidden_dropout_prob)         if config.adapter_layer_norm:             self.adapter_layer_norm = nn.LayerNo...

[View in documentation](modeling_xmod.py_docs.md)

### `adapter_modules`

Occurrences: 6

Context: ...rm = config.adapter_reuse_layer_norm         self.adapter_modules = nn.ModuleDict({})         for language in confi...

[View in documentation](modeling_xmod.py_docs.md)

### `adapter_reduction_factor`

Occurrences: 1

Context: ...lf.bottleneck_size = config.hidden_size // config.adapter_reduction_factor         self.dense1 = nn.Linear(config.hidden_siz...

[View in documentation](modeling_xmod.py_docs.md)

### `adapter_reuse_layer_norm`

Occurrences: 3

Context: ...      self.adapter_layer_norm = None         self.adapter_reuse_layer_norm = config.adapter_reuse_layer_norm         self.ad...

[View in documentation](modeling_xmod.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_xmod.py_docs.md)

### `add_pooling_layer`

Occurrences: 8

Context: ...dPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_xmod.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_xmod.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_xmod.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = XmodCrossAttention if is_cross_attention else X...

[View in documentation](modeling_xmod.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_xmod.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_xmod.py_docs.md)

### `attention_mask`

Occurrences: 54

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_xmod.py_docs.md)

### `attention_output`

Occurrences: 15

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_xmod.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_xmod.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_xmod.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_xmod.py_docs.md)

### `auto_docstring`

Occurrences: 16

Context: ..._forward from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_xmod.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config_class = XmodConfig     base_model_prefix = "roberta"     supports_gradient_checkpointing =...

[View in documentation](modeling_xmod.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the ...

[View in documentation](modeling_xmod.py_docs.md)

### `bottleneck_size`

Occurrences: 3

Context: ... config):         super().__init__()         self.bottleneck_size = config.hidden_size // config.adapter_reduction_...

[View in documentation](modeling_xmod.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_xmod.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_xmod.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...t from ...activations import ACT2FN, gelu from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_xmod.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_xmod impo...

[View in documentation](modeling_xmod.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_xmod import XmodConfig   logg...

[View in documentation](modeling_xmod.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_xmod.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...modModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_xmod.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...der the License. """PyTorch X-MOD model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_xmod.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...g class XmodPreTrainedModel(PreTrainedModel):     config_class = XmodConfig     base_model_prefix = "roberta"   ...

[View in documentation](modeling_xmod.py_docs.md)

### `configuration_xmod`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_xmod import XmodConfig   logger = logging.get_logger(_...

[View in documentation](modeling_xmod.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_xmod.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_xmod.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_xmod.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)          if inpu...

[View in documentation](modeling_xmod.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_xmod.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 attenti...

[View in documentation](modeling_xmod.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_xmod.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_xmod.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...eter.requires_grad = False   @auto_docstring(     custom_intro="""     The model can behave as an encoder (with ...

[View in documentation](modeling_xmod.py_docs.md)

### `default_lang_id`

Occurrences: 2

Context: ...yer[0].output.adapter_modules.keys())             default_lang_id = adapter_languages.index(self.config.default_lan...

[View in documentation](modeling_xmod.py_docs.md)

### `default_language`

Occurrences: 10

Context: ...ig.languages)}"             )         self.config.default_language = language      def freeze_embeddings_and_languag...

[View in documentation](modeling_xmod.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_xmod.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ... * torch.ones(batch_size, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_xmod.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_xmod.py_docs.md)

### `encoder_attention_mask`

Occurrences: 23

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_xmod.py_docs.md)

### `encoder_hidden_states`

Occurrences: 29

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_xmod.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_xmod.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_xmod.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_xmod.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_xmod.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_xmod.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk,             self.chunk_size_feed_forward,       ...

[View in documentation](modeling_xmod.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_xmod.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_xmod.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_xmod.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_xmod.py_docs.md)

### `flat_lang_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_lang_ids = lang_ids.repeat(input_ids.size(0) * input_ids.s...

[View in documentation](modeling_xmod.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...ize(1)) if lang_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modeling_xmod.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_xmod.py_docs.md)

### `forward`

Occurrences: 21

Context: ..., padding_idx=self.padding_idx         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_xmod.py_docs.md)

### `freeze_embeddings_and_language_adapters`

Occurrences: 1

Context: ... self.config.default_language = language      def freeze_embeddings_and_language_adapters(self):         """         Freeze the embeddings ...

[View in documentation](modeling_xmod.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("FacebookAI/xlm-roberta-base")         >>> config...

[View in documentation](modeling_xmod.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...mers.models.roberta.modeling_roberta.RobertaModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_xmod.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_xmod import XmodConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.rob...

[View in documentation](modeling_xmod.py_docs.md)

### `get_output_embeddings`

Occurrences: 4

Context: ...odels.roberta.modeling_roberta.RobertaForCausalLM.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_xmod.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_xmod.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = XmodEmbeddings...

[View in documentation](modeling_xmod.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_xmod.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_xmod.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_xmod.py_docs.md)

### `hidden_size`

Occurrences: 40

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.to...

[View in documentation](modeling_xmod.py_docs.md)

### `hidden_states`

Occurrences: 83

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_xmod.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_xmod.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_xmod.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_xmod.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, gelu f...

[View in documentation](modeling_xmod.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_xmod.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_xmod.py_docs.md)

### `input_shape`

Occurrences: 14

Context: ...x)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_xmod.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_xmod.py_docs.md)

### `inputs_embeds`

Occurrences: 41

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_xmod.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_xmod.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...= self.output.LayerNorm(attention_output)         intermediate_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_xmod.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_xmod.py_docs.md)

### `is_causal`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_xmod.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_xmod.py_docs.md)

### `is_decoder`

Occurrences: 16

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_xmod.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_xmod.py_docs.md)

### `is_pre_norm`

Occurrences: 3

Context: ...in range(config.num_hidden_layers)])         self.is_pre_norm = config.pre_norm         if self.is_pre_norm:   ...

[View in documentation](modeling_xmod.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_xmod.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_xmod.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_xmod.py_docs.md)

### `lang_adapter`

Occurrences: 2

Context: ...tates + input_tensor         hidden_states = self.lang_adapter(lang_ids, hidden_states)         return hidden_st...

[View in documentation](modeling_xmod.py_docs.md)

### `lang_id`

Occurrences: 3

Context: ...       # Process subsequent samples with the same lang_id in parallel         lang_ids, lang_lengths = torc...

[View in documentation](modeling_xmod.py_docs.md)

### `lang_ids`

Occurrences: 41

Context: ...states: torch.Tensor, input_tensor: torch.Tensor, lang_ids: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_xmod.py_docs.md)

### `lang_lengths`

Occurrences: 2

Context: ...th the same lang_id in parallel         lang_ids, lang_lengths = torch.unique_consecutive(lang_ids, return_count...

[View in documentation](modeling_xmod.py_docs.md)

### `lang_wise_outputs`

Occurrences: 3

Context: ...(hidden_states, lang_lengths.tolist(), 0)         lang_wise_outputs = []         for i, (lang_id, split_hidden_state)...

[View in documentation](modeling_xmod.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_xmod.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_xmod.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_xmod.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_xmod.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_xmod.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...,             attention_output,         )         layer_output = self.output(intermediate_output, residual, lang...

[View in documentation](modeling_xmod.py_docs.md)

### `lm_head`

Occurrences: 14

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.decoder.weight": "roberta.embeddings.word_embeddi...

[View in documentation](modeling_xmod.py_docs.md)

### `ln_before_adapter`

Occurrences: 4

Context: ...den_size, eps=config.layer_norm_eps)         self.ln_before_adapter = config.ln_before_adapter         self.dropout =...

[View in documentation](modeling_xmod.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_xmod.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_xmod.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_xmod.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_xmod.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_xmod.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_xmod.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_xmod.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ...ding_idx   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_xmod.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_xmod.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_xmod.py_docs.md)

### `modeling_roberta`

Occurrences: 19

Context: ...me__)   # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->Xmod class XmodEm...

[View in documentation](modeling_xmod.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_xmod.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_xmod.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...ut_embeddings     def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_xmod.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ttentions": XmodCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_xmod.py_docs.md)

### `no_split_modules`

Occurrences: 1

Context: ...a"     supports_gradient_checkpointing = True     no_split_modules = ["XmodEmbeddings", "XmodSelfAttention", "XmodCr...

[View in documentation](modeling_xmod.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_xmod.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_xmod.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...dLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.is_pre_norm = config.pre_norm    ...

[View in documentation](modeling_xmod.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_xmod.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_xmod.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_xmod.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embe...

[View in documentation](modeling_xmod.py_docs.md)

### `past_key_values`

Occurrences: 45

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_xmod.py_docs.md)

### `past_key_values_length`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if posit...

[View in documentation](modeling_xmod.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_xmod.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_xmod.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_xmod.py_docs.md)

### `position_ids`

Occurrences: 39

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_xmod.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.roberta....

[View in documentation](modeling_xmod.py_docs.md)

### `pre_norm`

Occurrences: 9

Context: ...elf.output = XmodSelfOutput(config)          self.pre_norm = config.pre_norm      def forward(         self,...

[View in documentation](modeling_xmod.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modeling_xmod.py_docs.md)

### `prediction_scores`

Occurrences: 3

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modeling_xmod.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_xmod.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_xmod.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_xmod.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_xmod.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_xmod.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_xmod.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_xmod.py_docs.md)

### `requires_grad`

Occurrences: 3

Context: ...ta.embeddings.parameters():             parameter.requires_grad = False         logger.info("Freezing adapters") ...

[View in documentation](modeling_xmod.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_xmod.py_docs.md)

### `return_counts`

Occurrences: 1

Context: ...lang_lengths = torch.unique_consecutive(lang_ids, return_counts=True)          if not self.ln_before_adapter:    ...

[View in documentation](modeling_xmod.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...       cache_position=cache_position,             return_dict=True,             **kwargs,         )          hi...

[View in documentation](modeling_xmod.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_xmod.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_xmod.py_docs.md)

### `self_attention_output`

Occurrences: 2

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_xmod.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = XmodAttention(config...

[View in documentation](modeling_xmod.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the token_type_i...

[View in documentation](modeling_xmod.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_xmod.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_xmod.py_docs.md)

### `set_default_language`

Occurrences: 3

Context: ...d):             init.zeros_(module.bias)      def set_default_language(self, language: str):         """         Set the...

[View in documentation](modeling_xmod.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...mers.models.roberta.modeling_roberta.RobertaModel.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_xmod.py_docs.md)

### `set_output_embeddings`

Occurrences: 4

Context: ...odels.roberta.modeling_roberta.RobertaForCausalLM.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_xmod.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_xmod.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_xmod.py_docs.md)

### `split_hidden_state`

Occurrences: 2

Context: ...  lang_wise_outputs = []         for i, (lang_id, split_hidden_state) in enumerate(zip(lang_ids, split_hidden_states))...

[View in documentation](modeling_xmod.py_docs.md)

### `split_hidden_states`

Occurrences: 2

Context: ...er:             residual = hidden_states          split_hidden_states = torch.split(hidden_states, lang_lengths.tolist(...

[View in documentation](modeling_xmod.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_xmod.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_xmod.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_xmod.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_xmod.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... XmodConfig     base_model_prefix = "roberta"     supports_gradient_checkpointing = True     no_split_modules = ["XmodEmbeddings", ...

[View in documentation](modeling_xmod.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_xmod.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_xmod.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_xmod.py_docs.md)

### `token_type_ids`

Occurrences: 34

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_xmod.py_docs.md)

### `torch`

Occurrences: 167

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_xmod.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_xmod.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers`

Occurrences: 23

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.bert.modeling_bert.BertCrossAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->Xmod class XmodCrossAttention(nn.Modul...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...uts.past_key_values,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaClassificationHead`

Occurrences: 1

Context: ...ons=outputs.attentions,         )   # Copied from transformers.models.roberta.modeling_roberta.RobertaClassificationHead class XmodClassificationHead(nn.Module):     """H...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->Xmod class XmodEmbeddings(nn.Module...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForCausalLM.__init__`

Occurrences: 1

Context: ...r.bias": "lm_head.bias",     }      # Copied from transformers.models.roberta.modeling_roberta.RobertaForCausalLM.__init__ with Roberta->Xmod     def __init__(self, config)...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForCausalLM.get_output_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.roberta.modeling_roberta.RobertaForCausalLM.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForCausalLM.set_output_embeddings`

Occurrences: 1

Context: ...   return self.lm_head.decoder      # Copied from transformers.models.roberta.modeling_roberta.RobertaForCausalLM.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForMaskedLM.__init__`

Occurrences: 1

Context: ...r.bias": "lm_head.bias",     }      # Copied from transformers.models.roberta.modeling_roberta.RobertaForMaskedLM.__init__ with Roberta->Xmod     def __init__(self, config)...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForMaskedLM.get_output_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.roberta.modeling_roberta.RobertaForMaskedLM.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForMaskedLM.set_output_embeddings`

Occurrences: 1

Context: ...   return self.lm_head.decoder      # Copied from transformers.models.roberta.modeling_roberta.RobertaForMaskedLM.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForMultipleChoice.__init__`

Occurrences: 1

Context: ...pleChoice(XmodPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForMultipleChoice.__init__ with Roberta->Xmod     def __init__(self, config)...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForQuestionAnswering.__init__`

Occurrences: 1

Context: ...Answering(XmodPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForQuestionAnswering.__init__ with Roberta->Xmod     def __init__(self, config)...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__`

Occurrences: 1

Context: ...ification(XmodPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__ with Roberta->Xmod     def __init__(self, config)...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForTokenClassification.__init__`

Occurrences: 1

Context: ...ification(XmodPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForTokenClassification.__init__ with Roberta->Xmod     def __init__(self, config)...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaIntermediate`

Occurrences: 1

Context: ...rn attention_output, attn_weights   # Copied from transformers.models.roberta.modeling_roberta.RobertaIntermediate class XmodIntermediate(nn.Module):     def __init...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaLMHead`

Occurrences: 1

Context: ...ons=outputs.attentions,         )   # Copied from transformers.models.roberta.modeling_roberta.RobertaLMHead class XmodLMHead(nn.Module):     """Roberta Head ...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaModel.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.roberta.modeling_roberta.RobertaModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaModel.set_input_embeddings`

Occurrences: 1

Context: ...elf.embeddings.word_embeddings      # Copied from transformers.models.roberta.modeling_roberta.RobertaModel.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaPooler`

Occurrences: 1

Context: ...if use_cache else None,         )   # Copied from transformers.models.roberta.modeling_roberta.RobertaPooler class XmodPooler(nn.Module):     def __init__(sel...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfAttention with Roberta->Xmod class XmodSelfAttention(nn.Mod...

[View in documentation](modeling_xmod.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaSelfOutput.__init__`

Occurrences: 1

Context: ...lass XmodSelfOutput(nn.Module):     # Copied from transformers.models.roberta.modeling_roberta.RobertaSelfOutput.__init__     def __init__(self, config):         super()._...

[View in documentation](modeling_xmod.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_xmod.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_xmod.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_xmod.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...n parallel         lang_ids, lang_lengths = torch.unique_consecutive(lang_ids, return_counts=True)          if not sel...

[View in documentation](modeling_xmod.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ...[tuple[tuple[torch.FloatTensor]]] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_xmod.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_xmod.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_xmod.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_xmod.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_xmod.py_docs.md)

