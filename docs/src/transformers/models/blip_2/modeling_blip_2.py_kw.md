# Keywords: modeling_blip_2.py

**File**: `src/transformers/models/blip_2/modeling_blip_2.py`
**Keywords extracted**: 357

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...generation import GenerationMixin from .....

[View in documentation](modeling_blip_2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ... Seq2SeqLMOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_blip_2.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 3

Context: ...utRecorder, check_model_inputs from ..auto import AutoModelForCausalLM, AutoModelForSeq2SeqLM from .configuration_blip_2...

[View in documentation](modeling_blip_2.py_docs.md)

### `AutoProcessor`

Occurrences: 9

Context: ...import torch         >>> from transformers import AutoProcessor, Blip2Model         >>> from transformers.image_u...

[View in documentation](modeling_blip_2.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_blip_2.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPooling,     BaseModelOut...

[View in documentation](modeling_blip_2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 10

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_blip_2.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 5

Context: ...ssAttentions,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithPast,     Seq2SeqLMOutput,...

[View in documentation](modeling_blip_2.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Blip2QFormer class Blip2QFormerInterme...

[View in documentation](modeling_blip_2.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)             attention_scores ...

[View in documentation](modeling_blip_2.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->Blip2QFormer class Blip2QFormerOutput(...

[View in documentation](modeling_blip_2.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Blip2QFormer class Blip2QFormerSelfOut...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2Attention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class Blip2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2Config`

Occurrences: 12

Context: ...delForSeq2SeqLM from .configuration_blip_2 import Blip2Config, Blip2QFormerConfig, Blip2VisionConfig   logger =...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2Encoder`

Occurrences: 3

Context: ....modeling_blip.BlipEncoder with Blip->Blip2 class Blip2Encoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2EncoderLayer`

Occurrences: 5

Context: ...ling_blip.BlipEncoderLayer with Blip->Blip2 class Blip2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2ForConditionalGeneration`

Occurrences: 7

Context: ...tom_intro="""     Class defining the outputs of [`Blip2ForConditionalGeneration`].     """ ) class Blip2ForConditionalGenerationM...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2ForConditionalGenerationModelOutput`

Occurrences: 5

Context: ...`Blip2ForConditionalGeneration`].     """ ) class Blip2ForConditionalGenerationModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2ForImageTextRetrieval`

Occurrences: 5

Context: ...   Blip2ForConditionalGeneration,                 Blip2ForImageTextRetrieval,             ),         ):             init.zeros...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2ImageTextMatchingModelOutput`

Occurrences: 3

Context: ...ys()         )   @dataclass @auto_docstring class Blip2ImageTextMatchingModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2MLP`

Occurrences: 2

Context: ...nsformers.models.blip.modeling_blip.BlipMLP class Blip2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2Model`

Occurrences: 11

Context: ...            module,             (                 Blip2Model,                 Blip2TextModelWithProjection,   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2PreTrainedModel`

Occurrences: 9

Context: ...     return hidden_states   @auto_docstring class Blip2PreTrainedModel(PreTrainedModel):     config: Blip2Config     bas...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2Processor`

Occurrences: 9

Context: ..._utils import load_image          >>> processor = Blip2Processor.from_pretrained("Salesforce/blip2-opt-2.7b")     ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class Blip2QFormerAttention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class Blip2QFormerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerIntermediate`

Occurrences: 3

Context: ...rt.BertIntermediate with Bert->Blip2QFormer class Blip2QFormerIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class Blip2QFormerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerModel`

Occurrences: 9

Context: ...lOutputWithPooling`):         The output of the [`Blip2QFormerModel`].     vision_model_output (`BaseModelOutputWithP...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerMultiHeadAttention`

Occurrences: 5

Context: ...it_modules = [         "Blip2Attention",         "Blip2QFormerMultiHeadAttention",         "Blip2EncoderLayer",         "Blip2Text...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerOutput`

Occurrences: 3

Context: ...ing_bert.BertOutput with Bert->Blip2QFormer class Blip2QFormerOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2QFormerSelfOutput`

Occurrences: 2

Context: ...bert.BertSelfOutput with Bert->Blip2QFormer class Blip2QFormerSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2TextEmbeddings`

Occurrences: 4

Context: ...Attention",         "Blip2EncoderLayer",         "Blip2TextEmbeddings",         "T5Block",         "OPTDecoderLayer",  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2TextModelOutput`

Occurrences: 3

Context: ...g_clip.CLIPTextModelOutput with CLIP->Blip2 class Blip2TextModelOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2TextModelWithProjection`

Occurrences: 5

Context: ...    (                 Blip2Model,                 Blip2TextModelWithProjection,                 Blip2VisionModelWithProjection, ...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2VisionEmbeddings`

Occurrences: 3

Context: ..._blip.BlipVisionEmbeddings with Blip->Blip2 class Blip2VisionEmbeddings(nn.Module):     def __init__(self, config: Blip2V...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2VisionModel`

Occurrences: 7

Context: ...lOutputWithPooling`):         The output of the [`Blip2VisionModel`].     """      loss: Optional[torch.FloatTensor]...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2VisionModelOutput`

Occurrences: 3

Context: ...clip.CLIPVisionModelOutput with CLIP->Blip2 class Blip2VisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_blip_2.py_docs.md)

### `Blip2VisionModelWithProjection`

Occurrences: 5

Context: ...    Blip2TextModelWithProjection,                 Blip2VisionModelWithProjection,                 Blip2ForConditionalGeneration,  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `BlipEncoder`

Occurrences: 1

Context: ...opied from transformers.models.blip.modeling_blip.BlipEncoder with Blip->Blip2 class Blip2Encoder(nn.Module):  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `BlipEncoderLayer`

Occurrences: 1

Context: ...opied from transformers.models.blip.modeling_blip.BlipEncoderLayer with Blip->Blip2 class Blip2EncoderLayer(Gradient...

[View in documentation](modeling_blip_2.py_docs.md)

### `BlipVisionEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.blip.modeling_blip.BlipVisionEmbeddings with Blip->Blip2 class Blip2VisionEmbeddings(nn.M...

[View in documentation](modeling_blip_2.py_docs.md)

### `BlipVisionModel`

Occurrences: 1

Context: ...opied from transformers.models.blip.modeling_blip.BlipVisionModel with Blip->Blip2, BLIP->BLIP_2 class Blip2VisionM...

[View in documentation](modeling_blip_2.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...training).         decoder_attention_mask (`torch.BoolTensor` of shape `(batch_size, target_sequence_length)`,...

[View in documentation](modeling_blip_2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_blip_2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_blip_2.py_docs.md)

### `FloatTensor`

Occurrences: 63

Context: ...delOutput(ModelOutput):     r"""     loss (`torch.FloatTensor`, *optional*, returned when `labels` is provided,...

[View in documentation](modeling_blip_2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...tivations import ACT2FN from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_blip_2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_blip_2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2023 The Salesforce Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_blip_2.py_docs.md)

### `Image`

Occurrences: 8

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_blip_2.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...p2Attention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_blip_2.py_docs.md)

### `LongTensor`

Occurrences: 22

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         query_embeds: Optional[torch.Flo...

[View in documentation](modeling_blip_2.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...ly_chunking_to_forward from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_blip_2.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    self.config = config         self.layers = nn.ModuleList([Blip2EncoderLayer(config) for _ in range(config....

[View in documentation](modeling_blip_2.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...ng,     torch_int, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..auto import AutoModelF...

[View in documentation](modeling_blip_2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_blip_2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_blip_2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BLIP-2 model."""  import math from collections.ab...

[View in documentation](modeling_blip_2.py_docs.md)

### `TimDettmers`

Occurrences: 1

Context: ...pported through [bitsandbytes](https://github.com/TimDettmers/bitsandbytes).         This greatly reduces the a...

[View in documentation](modeling_blip_2.py_docs.md)

### `TransformersKwargs`

Occurrences: 13

Context: ...rward from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modeling_blip_2.py_docs.md)

### `Unpack`

Occurrences: 13

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_blip_2.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_blip_2.py_docs.md)

### `__init__`

Occurrences: 40

Context: ...2 class Blip2VisionEmbeddings(nn.Module):     def __init__(self, config: Blip2VisionConfig):         super()...

[View in documentation](modeling_blip_2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...= "past_key_values"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_blip_2.py_docs.md)

### `_preprocess_accelerate`

Occurrences: 2

Context: ...return self.language_model.get_decoder()      def _preprocess_accelerate(self):         r"""         Some pre-processing h...

[View in documentation](modeling_blip_2.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_blip_2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_blip_2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_blip_2.py_docs.md)

### `all_head_size`

Occurrences: 7

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_blip_2.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 4

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...*-0.5         self.is_causal = False         self.attention_dropout = config.attention_dropout          # small tweak...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...mixed_qkv[0], mixed_qkv[1], mixed_qkv[2]          attention_interface: Callable = eager_attention_forward          if s...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_map`

Occurrences: 4

Context: ....attn_gradients      def save_attention_map(self, attention_map):         self.attention_map = attention_map     ...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_mask`

Occurrences: 70

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_output`

Occurrences: 13

Context: ...ion_mask,             **kwargs,         )         attention_output = self.output(attn_output, hidden_states)        ...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          i...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.save_attention = False      def sav...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_probs_dropped`

Occurrences: 2

Context: ...aken from the original Transformer paper.         attention_probs_dropped = self.dropout(attention_probs)          context_...

[View in documentation](modeling_blip_2.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_blip_2.py_docs.md)

### `attn_gradients`

Occurrences: 4

Context: ...ention = False      def save_attn_gradients(self, attn_gradients):         self.attn_gradients = attn_gradients   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_blip_2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_blip_2.py_docs.md)

### `auto_docstring`

Occurrences: 25

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modeling_blip_2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: Blip2Config     base_model_prefix = "blip"     input_modalities = ["image", "text"]...

[View in documentation](modeling_blip_2.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...(**inputs)         >>> generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0].strip...

[View in documentation](modeling_blip_2.py_docs.md)

### `batch_size`

Occurrences: 31

Context: ...model.     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_blip_2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._tokens = image_tokens + [self.config.text_config.bos_token_id]                 input_ids = torch.tensor([start_...

[View in documentation](modeling_blip_2.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging...

[View in documentation](modeling_blip_2.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...t, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..auto import AutoModelForCausalLM, AutoMode...

[View in documentation](modeling_blip_2.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 5

Context: ...yer_idx):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_blip_2.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(1, 1, self.embed_dim))...

[View in documentation](modeling_blip_2.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ...= patch_embeds.flatten(2).transpose(1, 2)         class_embeds = self.class_embedding.expand(batch_size, 1, -1)....

[View in documentation](modeling_blip_2.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...          return self.position_embedding          class_pos_embed = self.position_embedding[:, :1]         patch_po...

[View in documentation](modeling_blip_2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch BLIP-2 model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_blip_2.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ..._dropped = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs_dropped, value_lay...

[View in documentation](modeling_blip_2.py_docs.md)

### `cross_attention_frequency`

Occurrences: 1

Context: ...er_idx = layer_idx          if layer_idx % config.cross_attention_frequency == 0:             self.crossattention = Blip2QFor...

[View in documentation](modeling_blip_2.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...=1, layer_name=".attention"),         ],         "cross_attentions": [             OutputRecorder(Blip2QFormerMultiH...

[View in documentation](modeling_blip_2.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Class defining the outputs of [`Blip2ForC...

[View in documentation](modeling_blip_2.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_blip_2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_blip_2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 12

Context: ...input_ids: Optional[torch.Tensor] = None,         decoder_attention_mask: Optional[torch.Tensor] = None,         labels: O...

[View in documentation](modeling_blip_2.py_docs.md)

### `decoder_input_ids`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         decoder_input_ids: Optional[torch.Tensor] = None,         decoder_a...

[View in documentation](modeling_blip_2.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...nguage_model" not in hf_device_map and torch.cuda.device_count() > 1:             # warn users about unexpected ...

[View in documentation](modeling_blip_2.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...g `accelerate`."                 " Please pass a `device_map` that contains `language_model` to remove this wa...

[View in documentation](modeling_blip_2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward -> BLIP doesn't cast attn weights to fp32 def eag...

[View in documentation](modeling_blip_2.py_docs.md)

### `embed_dim`

Occurrences: 23

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_blip_2.py_docs.md)

### `embedding_output`

Occurrences: 6

Context: ...ry_embeds.to(self.layernorm.weight.dtype)         embedding_output = self.layernorm(query_embeds)         embedding_...

[View in documentation](modeling_blip_2.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 26

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         **kwargs: Unpack[TransformersKwargs...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_batch_size`

Occurrences: 3

Context: ...nce(encoder_hidden_states, list):                 encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 5

Context: ...ce(encoder_attention_mask, list):                 encoder_extended_attention_mask = [self.invert_attention_mask(mask) for mask in e...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_hidden_size`

Occurrences: 2

Context: ...ttention:             self.key = nn.Linear(config.encoder_hidden_size, self.all_head_size)             self.value = nn....

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 33

Context: ...dden_states,         attention_mask=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...e_pos_encoding=interpolate_pos_encoding)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_blip_2.py_docs.md)

### `encoder_sequence_length`

Occurrences: 3

Context: ...tates, list):                 encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states[0].size()             ...

[View in documentation](modeling_blip_2.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         r...

[View in documentation](modeling_blip_2.py_docs.md)

### `extended_attention_mask`

Occurrences: 9

Context: ...        if attention_mask.dim() == 3:             extended_attention_mask = attention_mask[:, None, :, :]         elif atte...

[View in documentation](modeling_blip_2.py_docs.md)

### `feed_forward_chunk`

Occurrences: 3

Context: ...ply_chunking_to_forward(                     self.feed_forward_chunk,                     self.chunk_size_feed_forward...

[View in documentation](modeling_blip_2.py_docs.md)

### `feed_forward_chunk_query`

Occurrences: 2

Context: ...= apply_chunking_to_forward(                 self.feed_forward_chunk_query,                 self.chunk_size_feed_forward,   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 4

Context: ...gs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging,     torch_int, ) from ...utils.gene...

[View in documentation](modeling_blip_2.py_docs.md)

### `forward`

Occurrences: 26

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_blip_2.py_docs.md)

### `from`

Occurrences: 51

Context: ...License. """PyTorch BLIP-2 model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_blip_2.py_docs.md)

### `from_config`

Occurrences: 4

Context: ...            language_model = AutoModelForCausalLM.from_config(config.text_config)         else:             lan...

[View in documentation](modeling_blip_2.py_docs.md)

### `from_pretrained`

Occurrences: 17

Context: ...nizer, Blip2Model          >>> model = Blip2Model.from_pretrained("Salesforce/blip2-opt-2.7b")         >>> tokenize...

[View in documentation](modeling_blip_2.py_docs.md)

### `from_seq_length`

Occurrences: 2

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_blip_2.py_docs.md)

### `generate`

Occurrences: 10

Context: ...gth)`, *optional*):             Default behavior: generate a tensor that ignores pad tokens in `decoder_inpu...

[View in documentation](modeling_blip_2.py_docs.md)

### `generate_kwargs`

Occurrences: 2

Context: ...interpolate_pos_encoding: bool = False,         **generate_kwargs,     ) -> torch.LongTensor:         """         O...

[View in documentation](modeling_blip_2.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...sors="pt").to(device, torch.float16)          >>> generated_ids = model.generate(**inputs)         >>> generated_...

[View in documentation](modeling_blip_2.py_docs.md)

### `generated_text`

Occurrences: 6

Context: ...erated_ids = model.generate(**inputs)         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_attention_map`

Occurrences: 1

Context: ...      self.attention_map = attention_map      def get_attention_map(self):         return self.attention_map      def...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_attn_gradients`

Occurrences: 1

Context: ...    self.attn_gradients = attn_gradients      def get_attn_gradients(self):         return self.attn_gradients      de...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_decoder`

Occurrences: 4

Context: ...return self.language_model.get_encoder()      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_encoder`

Occurrences: 4

Context: ...f.language_model.get_output_embeddings()      def get_encoder(self):         return self.language_model.get_enc...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ... self.embeddings.word_embeddings = value      def get_extended_attention_mask(         self,         attention_mask: torch.Tens...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_input_embeddings`

Occurrences: 16

Context: ...  pooler_output=pooled_output,         )      def get_input_embeddings(self):         return self.embeddings   class Bli...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ormerConfig, Blip2VisionConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_output_embeddings`

Occurrences: 4

Context: ...el.set_output_embeddings(new_embeddings)      def get_output_embeddings(self) -> nn.Module:         return self.language_...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 4

Context: ...  return query_outputs.last_hidden_state      def get_placeholder_mask(self, input_ids: torch.LongTensor, inputs_embeds:...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_qformer_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_qformer_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_blip_2.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @auto_docstring     def forward(    ...

[View in documentation](modeling_blip_2.py_docs.md)

### `has_cross_attention`

Occurrences: 3

Context: ...config, is_cross_attention=True)             self.has_cross_attention = True         else:             self.has_cross_a...

[View in documentation](modeling_blip_2.py_docs.md)

### `has_query`

Occurrences: 1

Context: ...tuple[int],         device: torch.device,         has_query: bool = False,     ) -> torch.Tensor:         """...

[View in documentation](modeling_blip_2.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_blip_2.py_docs.md)

### `hf_device_map`

Occurrences: 6

Context: .../pull/21707 for more details.         """         hf_device_map = self.hf_device_map          if len(hf_device_ma...

[View in documentation](modeling_blip_2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_blip_2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_blip_2.py_docs.md)

### `hidden_size`

Occurrences: 39

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.image_size = config.image_size      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `hidden_states`

Occurrences: 80

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_attention_mask`

Occurrences: 13

Context: ... the image embeddings for cross-attention         image_attention_mask = torch.ones(image_embeds.size()[:-1], dtype=torc...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_embeds`

Occurrences: 57

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_outputs`

Occurrences: 1

Context: ... >>> with torch.inference_mode():         ...     image_outputs = model.get_image_features(**inputs)         ```"...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_size`

Occurrences: 5

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_text_hidden_size`

Occurrences: 4

Context: ....Linear(config.qformer_config.hidden_size, config.image_text_hidden_size)          # Initialize weights and apply final pr...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_token_index`

Occurrences: 3

Context: ...None:                 image_tokens = [self.config.image_token_index] * self.config.num_query_tokens                 s...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ...            if input_ids is None:                 image_tokens = [self.config.image_token_index] * self.config.n...

[View in documentation](modeling_blip_2.py_docs.md)

### `image_utils`

Occurrences: 3

Context: ...ocessor, Blip2Model         >>> from transformers.image_utils import load_image          >>> model = Blip2Model...

[View in documentation](modeling_blip_2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=3, out_channels=self.embed_dim, kernel_size=self....

[View in documentation](modeling_blip_2.py_docs.md)

### `inference_mode`

Occurrences: 4

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_blip_2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_blip_2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, Blip2VisionEmbeddin...

[View in documentation](modeling_blip_2.py_docs.md)

### `input_ids`

Occurrences: 55

Context: ...        )      def forward(         self,         input_ids: Optional[torch.FloatTensor] = None,         posi...

[View in documentation](modeling_blip_2.py_docs.md)

### `input_modalities`

Occurrences: 4

Context: ...g: Blip2Config     base_model_prefix = "blip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_blip_2.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...lf,         attention_mask: torch.Tensor,         input_shape: tuple[int],         device: torch.device,       ...

[View in documentation](modeling_blip_2.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_blip_2.py_docs.md)

### `inputs_embeds`

Occurrences: 56

Context: ..._docstring     def forward(         self,         inputs_embeds,         **kwargs: Unpack[TransformersKwargs],   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_blip_2.py_docs.md)

### `intermediate_output`

Occurrences: 4

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_blip_2.py_docs.md)

### `intermediate_query`

Occurrences: 2

Context: ...output = Blip2QFormerOutput(config)          self.intermediate_query = Blip2QFormerIntermediate(config)         self.o...

[View in documentation](modeling_blip_2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_blip_2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 26

Context: ...(1, self.num_positions, self.embed_dim))      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_blip_2.py_docs.md)

### `invert_attention_mask`

Occurrences: 3

Context: ...          encoder_extended_attention_mask = [self.invert_attention_mask(mask) for mask in encoder_attention_mask]        ...

[View in documentation](modeling_blip_2.py_docs.md)

### `io_same_device`

Occurrences: 1

Context: ..._hook"):             self.language_model._hf_hook.io_same_device = True  # For `generate` compatibility      def g...

[View in documentation](modeling_blip_2.py_docs.md)

### `is_available`

Occurrences: 5

Context: ... torch          >>> device = "cuda" if torch.cuda.is_available() else "cpu"          >>> processor = Blip2Proces...

[View in documentation](modeling_blip_2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...    self.scale = self.head_dim**-0.5         self.is_causal = False         self.attention_dropout = config.a...

[View in documentation](modeling_blip_2.py_docs.md)

### `is_cross_attention`

Occurrences: 8

Context: ...ention(nn.Module):     def __init__(self, config, is_cross_attention=False):         super().__init__()         self.c...

[View in documentation](modeling_blip_2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...n_mask}         if not self.language_model.config.is_encoder_decoder:             inputs["input_ids"] = input_ids     ...

[View in documentation](modeling_blip_2.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_blip_2.py_docs.md)

### `itc_out`

Occurrences: 2

Context: ...nsors="pt").to(device, torch.float16)         >>> itc_out = model(**inputs, use_image_text_matching_head=Fa...

[View in documentation](modeling_blip_2.py_docs.md)

### `itm_head`

Occurrences: 3

Context: ...          # image text matching head         self.itm_head = nn.Linear(config.qformer_config.hidden_size, 2)...

[View in documentation](modeling_blip_2.py_docs.md)

### `itm_out`

Occurrences: 2

Context: ...nsors="pt").to(device, torch.float16)         >>> itm_out = model(**inputs, use_image_text_matching_head=Tr...

[View in documentation](modeling_blip_2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...      in_channels=3, out_channels=self.embed_dim, kernel_size=self.patch_size, stride=self.patch_size         )...

[View in documentation](modeling_blip_2.py_docs.md)

### `key_layer`

Occurrences: 3

Context: ... None          if is_cross_attention:             key_layer = self.transpose_for_scores(self.key(encoder_hidd...

[View in documentation](modeling_blip_2.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...    2, 0, 3, 1, 4         )         query_states, key_states, value_states = mixed_qkv[0], mixed_qkv[1], mixed...

[View in documentation](modeling_blip_2.py_docs.md)

### `language_model`

Occurrences: 35

Context: ...nfig.use_decoder_only_language_model:             language_model = AutoModelForCausalLM.from_config(config.text_co...

[View in documentation](modeling_blip_2.py_docs.md)

### `language_model_inputs`

Occurrences: 17

Context: ...ioned on the query outputs and the prompt         language_model_inputs = self.language_projection(query_output)         ...

[View in documentation](modeling_blip_2.py_docs.md)

### `language_model_outputs`

Occurrences: 5

Context: ...tputs of the Q-Former (Querying Transformer).     language_model_outputs (`CausalLMOutputWithPast` or `Seq2SeqLMOutput`): ...

[View in documentation](modeling_blip_2.py_docs.md)

### `language_projection`

Occurrences: 5

Context: ..._from_config(config.qformer_config)          self.language_projection = nn.Linear(config.qformer_config.hidden_size, co...

[View in documentation](modeling_blip_2.py_docs.md)

### `last_hidden_state`

Occurrences: 24

Context: ...xt_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_blip_2.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...eckpointingLayer):     def __init__(self, config, layer_idx):         super().__init__()         self.chunk_s...

[View in documentation](modeling_blip_2.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...range(self.config.num_hidden_layers):             layer_module = self.layer[i]              hidden_states = laye...

[View in documentation](modeling_blip_2.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...Recorder(Blip2QFormerMultiHeadAttention, index=1, layer_name=".attention"),         ],         "cross_attentio...

[View in documentation](modeling_blip_2.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = Blip2MLP(config)         self...

[View in documentation](modeling_blip_2.py_docs.md)

### `layer_output`

Occurrences: 9

Context: ...         **kwargs,                 )              layer_output = apply_chunking_to_forward(                 self...

[View in documentation](modeling_blip_2.py_docs.md)

### `layer_output_text`

Occurrences: 2

Context: ...n_output.shape[1] > query_length:                 layer_output_text = apply_chunking_to_forward(                     ...

[View in documentation](modeling_blip_2.py_docs.md)

### `load_image`

Occurrences: 6

Context: ...         >>> from transformers.image_utils import load_image          >>> model = Blip2Model.from_pretrained("...

[View in documentation](modeling_blip_2.py_docs.md)

### `logits_per_image`

Occurrences: 17

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_blip_2.py_docs.md)

### `logits_per_text`

Occurrences: 7

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_blip_2.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...             # Flatten the tokens                 loss_fct = CrossEntropyLoss(reduction="mean")             ...

[View in documentation](modeling_blip_2.py_docs.md)

### `main_input_name`

Occurrences: 5

Context: ...class Blip2VisionModel(Blip2PreTrainedModel):     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `masked_scatter`

Occurrences: 3

Context: ... = inputs_embeds.to(language_model_inputs.device).masked_scatter(             special_image_mask, language_model_i...

[View in documentation](modeling_blip_2.py_docs.md)

### `math`

Occurrences: 2

Context: ... the License. """PyTorch BLIP-2 model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_blip_2.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)          # position_ids (1, ...

[View in documentation](modeling_blip_2.py_docs.md)

### `mixed_qkv`

Occurrences: 6

Context: ...gt_len, embed_dim = hidden_states.size()          mixed_qkv = self.qkv(hidden_states)          mixed_qkv = mi...

[View in documentation](modeling_blip_2.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...se_for_scores(self.value(hidden_states))          mixed_query_layer = self.query(hidden_states)          query_layer ...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ...       )   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Blip2QFormer class Blip...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_blip`

Occurrences: 5

Context: ...] = None   # Copied from transformers.models.blip.modeling_blip.BlipVisionEmbeddings with Blip->Blip2 class Blip2...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_clip`

Occurrences: 2

Context: ...     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Blip2 class Blip2T...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...dings   # Adapted from transformers.models.siglip.modeling_siglip.eager_attention_forward -> BLIP doesn't cast attn...

[View in documentation](modeling_blip_2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lLMOutputWithPast,     Seq2SeqLMOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_blip_2.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_blip_2.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...dings(value)      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modeling_blip_2.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_blip_2.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_blip_2.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...p      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_blip_2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._device_placement = "past_key_values"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_captions`

Occurrences: 1

Context: ... (list): A list of strings of length batch_size * num_captions.         """         if hasattr(self, "hf_device_...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Bli...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...e, stride=self.patch_size         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_positions`

Occurrences: 5

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1          self.position_emb...

[View in documentation](modeling_blip_2.py_docs.md)

### `num_query_tokens`

Occurrences: 9

Context: ...query_tokens = nn.Parameter(torch.zeros(1, config.num_query_tokens, config.qformer_config.hidden_size))         self...

[View in documentation](modeling_blip_2.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ..._mask is None:             attention_mask = torch.ones_like(input_ids)          language_model_inputs = langu...

[View in documentation](modeling_blip_2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...embedding = nn.Conv2d(             in_channels=3, out_channels=self.embed_dim, kernel_size=self.patch_size, stri...

[View in documentation](modeling_blip_2.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...xt_matching_head: Optional[bool] = False,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_blip_2.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_blip_2.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_blip_2.py_docs.md)

### `output_query`

Occurrences: 2

Context: ...y = Blip2QFormerIntermediate(config)         self.output_query = Blip2QFormerOutput(config)      def forward(   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_blip_2.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_blip_2.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...rLayer",     ]     _skip_keys_device_placement = "past_key_values"      @torch.no_grad()     def _init_weights(self...

[View in documentation](modeling_blip_2.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...(torch.randn(1, 1, self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=3, out_chann...

[View in documentation](modeling_blip_2.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_blip_2.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...os_embed = self.position_embedding[:, :1]         patch_pos_embed = self.position_embedding[:, 1:]          dim = e...

[View in documentation](modeling_blip_2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_blip_2.py_docs.md)

### `pixel_values`

Occurrences: 37

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding: boo...

[View in documentation](modeling_blip_2.py_docs.md)

### `pooled_output`

Occurrences: 15

Context: ...= self.post_layernorm(last_hidden_state)          pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modeling_blip_2.py_docs.md)

### `pooler_output`

Occurrences: 5

Context: ... obtained by applying the projection layer to the pooler_output.     """      text_embeds: Optional[torch.FloatTe...

[View in documentation](modeling_blip_2.py_docs.md)

### `position_embedding`

Occurrences: 10

Context: ...um_positions = self.num_patches + 1          self.position_embedding = nn.Parameter(torch.randn(1, self.num_positions,...

[View in documentation](modeling_blip_2.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_blip_2.py_docs.md)

### `position_ids`

Occurrences: 10

Context: ...sition_embeddings, config.hidden_size)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_blip_2.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...bed_dim, eps=config.layer_norm_eps)          self.post_init()      @check_model_inputs(tie_last_hidden_states...

[View in documentation](modeling_blip_2.py_docs.md)

### `post_layernorm`

Occurrences: 3

Context: ... self.encoder = Blip2Encoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_blip_2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_blip_2.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_blip_2.py_docs.md)

### `q_bias`

Occurrences: 4

Context: ...s=False)          if config.qkv_bias:             q_bias = nn.Parameter(torch.zeros(self.embed_dim))      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `qformer_config`

Occurrences: 19

Context: ...er(torch.zeros(1, config.num_query_tokens, config.qformer_config.hidden_size))         self.qformer = Blip2QFormer...

[View in documentation](modeling_blip_2.py_docs.md)

### `qformer_outputs`

Occurrences: 7

Context: ...ing`):         Outputs of the vision encoder.     qformer_outputs (`BaseModelOutputWithPoolingAndCrossAttentions`):...

[View in documentation](modeling_blip_2.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ... * self.embed_dim, bias=False)          if config.qkv_bias:             q_bias = nn.Parameter(torch.zeros(se...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_attention_mask`

Occurrences: 2

Context: ...query_tokens :]             else:                 query_attention_mask = torch.ones(                     query_tokens.si...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_attention_output`

Occurrences: 4

Context: ...      )          if query_length > 0:             query_attention_output = attention_output[:, :query_length, :]          ...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_embeds`

Occurrences: 34

Context: ...n_ids: Optional[torch.LongTensor] = None,         query_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._query_layer = self.query(hidden_states)          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_length`

Occurrences: 19

Context: ...one,         encoder_attention_mask=None,         query_length=0,         **kwargs: Unpack[TransformersKwargs], ...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_output`

Occurrences: 15

Context: ...ion_mask,             **kwargs,         )         query_output = query_outputs[0]          # Qformer is kept in ...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_outputs`

Occurrences: 17

Context: ...ens.expand(image_embeds.shape[0], -1, -1)         query_outputs: BaseModelOutputWithPoolingAndCrossAttentions = s...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...mute(             2, 0, 3, 1, 4         )         query_states, key_states, value_states = mixed_qkv[0], mixed_q...

[View in documentation](modeling_blip_2.py_docs.md)

### `query_tokens`

Occurrences: 36

Context: ...     ),         ):             init.zeros_(module.query_tokens)   # Copied from transformers.models.blip.modelin...

[View in documentation](modeling_blip_2.py_docs.md)

### `question_embeds`

Occurrences: 4

Context: ...eturn_dict=return_dict,             )             question_embeds = text_outputs[0] if not return_dict else text_ou...

[View in documentation](modeling_blip_2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_blip_2.py_docs.md)

### `register_hook`

Occurrences: 1

Context: ..._map(attention_probs)             attention_probs.register_hook(self.save_attn_gradients)          # This is actu...

[View in documentation](modeling_blip_2.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import Blip2Process...

[View in documentation](modeling_blip_2.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...ias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))             self.qkv.bias = nn.P...

[View in documentation](modeling_blip_2.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...   attention_mask=attention_mask,                 return_dict=True,             )         else:             inp...

[View in documentation](modeling_blip_2.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_blip_2.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...s = tokenizer(["a photo of a cat"], padding=True, return_tensors="pt")         >>> with torch.inference_mode():   ...

[View in documentation](modeling_blip_2.py_docs.md)

### `save_attention`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.save_attention = False      def save_attn_gradients(self, attn_g...

[View in documentation](modeling_blip_2.py_docs.md)

### `save_attention_map`

Occurrences: 2

Context: ...elf):         return self.attn_gradients      def save_attention_map(self, attention_map):         self.attention_map ...

[View in documentation](modeling_blip_2.py_docs.md)

### `save_attn_gradients`

Occurrences: 2

Context: ...rob)         self.save_attention = False      def save_attn_gradients(self, attn_gradients):         self.attn_gradient...

[View in documentation](modeling_blip_2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = Blip2Attention(config)         self.layer_norm1...

[View in documentation](modeling_blip_2.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ..._dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modeling_blip_2.py_docs.md)

### `seq_len_dim`

Occurrences: 4

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = Blip2QFormerAttentio...

[View in documentation](modeling_blip_2.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...or:         if input_ids is not None:             seq_length = input_ids.size()[1]         else:             s...

[View in documentation](modeling_blip_2.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_blip_2.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...y_length,             **kwargs,         )         sequence_output = encoder_outputs.last_hidden_state         poole...

[View in documentation](modeling_blip_2.py_docs.md)

### `set_input_embeddings`

Occurrences: 7

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_blip_2.py_docs.md)

### `set_output_embeddings`

Occurrences: 4

Context: ...nguage_model.set_input_embeddings(value)      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modeling_blip_2.py_docs.md)

### `shift_labels`

Occurrences: 4

Context: ... logits[..., :-1, :].contiguous()                 shift_labels = labels[..., 1:].contiguous().to(logits.device) ...

[View in documentation](modeling_blip_2.py_docs.md)

### `shift_logits`

Occurrences: 4

Context: ...hift so that tokens < n predict n                 shift_logits = logits[..., :-1, :].contiguous()               ...

[View in documentation](modeling_blip_2.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0].strip()         >>> print(generated_text...

[View in documentation](modeling_blip_2.py_docs.md)

### `special_image_mask`

Occurrences: 25

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_blip_2.py_docs.md)

### `start_tokens`

Occurrences: 2

Context: ...x] * self.config.num_query_tokens                 start_tokens = image_tokens + [self.config.text_config.bos_tok...

[View in documentation](modeling_blip_2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _supports_attention_backend = True    ...

[View in documentation](modeling_blip_2.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...ze, _, height, width = pixel_values.shape         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_blip_2.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_config`

Occurrences: 9

Context: ....Linear(config.qformer_config.hidden_size, config.text_config.hidden_size)         if config.use_decoder_only_l...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_embeds`

Occurrences: 23

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_features`

Occurrences: 1

Context: ... >>> with torch.inference_mode():         ...     text_features = model.get_text_features(**inputs)         ```""...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...ng the projection layer to the pooled output.     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_outputs`

Occurrences: 17

Context: ...be used by default.          Returns:             text_outputs (``torch.FloatTensor`):                 The langu...

[View in documentation](modeling_blip_2.py_docs.md)

### `text_projection`

Occurrences: 6

Context: ...ig)          # text projection layer         self.text_projection = nn.Linear(config.qformer_config.hidden_size, co...

[View in documentation](modeling_blip_2.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...ut shape: Batch x Time x Channel"""          bsz, tgt_len, embed_dim = hidden_states.size()          mixed_...

[View in documentation](modeling_blip_2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...        self.post_init()      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_blip_2.py_docs.md)

### `to_tuple`

Occurrences: 4

Context: ...ptional[tuple[torch.FloatTensor]] = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_blip_2.py_docs.md)

### `torch`

Occurrences: 219

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_blip_2.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_blip_2.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...filter_out_non_signature_kwargs,     logging,     torch_int, ) from ...utils.generic import OutputRecorder, c...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers`

Occurrences: 23

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput wit...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.image_utils`

Occurrences: 3

Context: ...import AutoProcessor, Blip2Model         >>> from transformers.image_utils import load_image          >>> model = Blip2Model...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...)         return attention_output   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Blip2QFormer class Blip2QFormerInterme...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->Blip2QFormer class Blip2QFormerOutput(...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...       attention_probs,         )   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Blip2QFormer class Blip2QFormerSelfOut...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.blip.modeling_blip.BlipEncoder`

Occurrences: 1

Context: ... init.zeros_(module.query_tokens)   # Copied from transformers.models.blip.modeling_blip.BlipEncoder with Blip->Blip2 class Blip2Encoder(nn.Module):  ...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.blip.modeling_blip.BlipEncoderLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.blip.modeling_blip.BlipEncoderLayer with Blip->Blip2 class Blip2EncoderLayer(Gradient...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.blip.modeling_blip.BlipMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.blip.modeling_blip.BlipMLP class Blip2MLP(nn.Module):     def __init__(self,...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.blip.modeling_blip.BlipVisionEmbeddings`

Occurrences: 1

Context: ...e[torch.FloatTensor, ...]] = None   # Copied from transformers.models.blip.modeling_blip.BlipVisionEmbeddings with Blip->Blip2 class Blip2VisionEmbeddings(nn.M...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.blip.modeling_blip.BlipVisionModel`

Occurrences: 1

Context: ...te=hidden_states)   @auto_docstring # Copied from transformers.models.blip.modeling_blip.BlipVisionModel with Blip->Blip2, BLIP->BLIP_2 class Blip2VisionM...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Blip2 class Blip2TextModelOutput(Model...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Blip2 class Blip2VisionModelOutput(Mod...

[View in documentation](modeling_blip_2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...dtype)         return embeddings   # Adapted from transformers.models.siglip.modeling_siglip.eager_attention_forward -> BLIP doesn't cast attn weights to fp32 def eag...

[View in documentation](modeling_blip_2.py_docs.md)

### `transpose_for_scores`

Occurrences: 6

Context: ...self):         return self.attention_map      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_blip_2.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...(module, Blip2VisionEmbeddings):             init.trunc_normal_(module.position_embedding, mean=0.0, std=std)    ...

[View in documentation](modeling_blip_2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_blip_2.py_docs.md)

### `use_decoder_only_language_model`

Occurrences: 5

Context: ...config.text_config.hidden_size)         if config.use_decoder_only_language_model:             language_model = AutoModelForCausalL...

[View in documentation](modeling_blip_2.py_docs.md)

### `use_image_text_matching_head`

Occurrences: 5

Context: ..._mask: Optional[torch.LongTensor] = None,         use_image_text_matching_head: Optional[bool] = False,         output_attention...

[View in documentation](modeling_blip_2.py_docs.md)

### `use_qformer_text_input`

Occurrences: 1

Context: ...lf.has_cross_attention = False          if config.use_qformer_text_input:             self.intermediate = Blip2QFormerInte...

[View in documentation](modeling_blip_2.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_attentions = output_attentions if ...

[View in documentation](modeling_blip_2.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...arameter(torch.zeros(self.embed_dim))             v_bias = nn.Parameter(torch.zeros(self.embed_dim))      ...

[View in documentation](modeling_blip_2.py_docs.md)

### `value_layer`

Occurrences: 3

Context: ...ores(self.key(encoder_hidden_states))             value_layer = self.transpose_for_scores(self.value(encoder_hi...

[View in documentation](modeling_blip_2.py_docs.md)

### `value_states`

Occurrences: 2

Context: ... 1, 4         )         query_states, key_states, value_states = mixed_qkv[0], mixed_qkv[1], mixed_qkv[2]       ...

[View in documentation](modeling_blip_2.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...sion_model = Blip2VisionModel._from_config(config.vision_config)          self.query_tokens = nn.Parameter(torch....

[View in documentation](modeling_blip_2.py_docs.md)

### `vision_model`

Occurrences: 12

Context: ...):         super().__init__(config)          self.vision_model = Blip2VisionModel._from_config(config.vision_con...

[View in documentation](modeling_blip_2.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...     The output of the [`Blip2QFormerModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_blip_2.py_docs.md)

### `vision_outputs`

Occurrences: 27

Context: ...language modeling head of the language model.     vision_outputs (`BaseModelOutputWithPooling`):         Outputs o...

[View in documentation](modeling_blip_2.py_docs.md)

### `vision_projection`

Occurrences: 6

Context: ...)          # vision projection layer         self.vision_projection = nn.Linear(config.qformer_config.hidden_size, co...

[View in documentation](modeling_blip_2.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_blip_2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_blip_2.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The text embeddings obtained by a...

[View in documentation](modeling_blip_2.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word and position embeddings."""      def __init__(sel...

[View in documentation](modeling_blip_2.py_docs.md)

### `word_embeddings`

Occurrences: 9

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_blip_2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...:             qkv_bias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))           ...

[View in documentation](modeling_blip_2.py_docs.md)

