# Keywords: modeling_blip.py

**File**: `src/transformers/models/blip/modeling_blip.py`
**Keywords extracted**: 244

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...generation import GenerationMixin from .....

[View in documentation](modeling_blip.py_docs.md)

### `AutoProcessor`

Occurrences: 18

Context: ...   ```python         >>> from transformers import AutoProcessor, BlipModel          >>> model = BlipModel.from_pr...

[View in documentation](modeling_blip.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_blip.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 7

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_blip.py_docs.md)

### `BlipAttention`

Occurrences: 3

Context: ...ion_embeddings          return embeddings   class BlipAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_blip.py_docs.md)

### `BlipConfig`

Occurrences: 13

Context: ...heck_model_inputs from .configuration_blip import BlipConfig, BlipTextConfig, BlipVisionConfig from .modeling_...

[View in documentation](modeling_blip.py_docs.md)

### `BlipEncoder`

Occurrences: 3

Context: ...odule.class_embedding, mean=0.0, std=std)   class BlipEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_blip.py_docs.md)

### `BlipEncoderLayer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class BlipEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_blip.py_docs.md)

### `BlipForConditionalGeneration`

Occurrences: 8

Context: ... to be deprecated in future versions. Please use `BlipForConditionalGeneration`, `BlipForQuestionAnswering` or `BlipForImageText...

[View in documentation](modeling_blip.py_docs.md)

### `BlipForConditionalGenerationModelOutput`

Occurrences: 3

Context: ... loss term from the text decoder.     """ ) class BlipForConditionalGenerationModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_blip.py_docs.md)

### `BlipForImageTextRetrieval`

Occurrences: 6

Context: ...tionalGeneration`, `BlipForQuestionAnswering` or `BlipForImageTextRetrieval` depending on your usecase.     """ ) class BlipM...

[View in documentation](modeling_blip.py_docs.md)

### `BlipForQuestionAnswering`

Occurrences: 9

Context: ...ions. Please use `BlipForConditionalGeneration`, `BlipForQuestionAnswering` or `BlipForImageTextRetrieval` depending on your...

[View in documentation](modeling_blip.py_docs.md)

### `BlipImageTextMatchingModelOutput`

Occurrences: 2

Context: ...image-text similarity     scores.     """ ) class BlipImageTextMatchingModelOutput(ModelOutput):     r"""     itm_score (`torch.Floa...

[View in documentation](modeling_blip.py_docs.md)

### `BlipMLP`

Occurrences: 2

Context: ....clip.modeling_clip.CLIPMLP with CLIP->Blip class BlipMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip.py_docs.md)

### `BlipModel`

Occurrences: 11

Context: ...ieval` depending on your usecase.     """ ) class BlipModel(BlipPreTrainedModel):     config: BlipConfig     ...

[View in documentation](modeling_blip.py_docs.md)

### `BlipOutput`

Occurrences: 3

Context: ...ensor]] = None   @dataclass @auto_docstring class BlipOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_blip.py_docs.md)

### `BlipPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class BlipPreTrainedModel(PreTrainedModel):     config: BlipConfig     base...

[View in documentation](modeling_blip.py_docs.md)

### `BlipTextConfig`

Occurrences: 4

Context: ...nputs from .configuration_blip import BlipConfig, BlipTextConfig, BlipVisionConfig from .modeling_blip_text import...

[View in documentation](modeling_blip.py_docs.md)

### `BlipTextEmbeddings`

Occurrences: 2

Context: ...ing_clip.CLIPTextEmbeddings with CLIP->Blip class BlipTextEmbeddings(nn.Module):     def __init__(self, config: BlipTe...

[View in documentation](modeling_blip.py_docs.md)

### `BlipTextLMHeadModel`

Occurrences: 3

Context: ... BlipVisionConfig from .modeling_blip_text import BlipTextLMHeadModel, BlipTextModel   logger = logging.get_logger(__na...

[View in documentation](modeling_blip.py_docs.md)

### `BlipTextModel`

Occurrences: 8

Context: ...m .modeling_blip_text import BlipTextLMHeadModel, BlipTextModel   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_blip.py_docs.md)

### `BlipTextVisionModelOutput`

Occurrences: 4

Context: ... loss term from the text decoder.     """ ) class BlipTextVisionModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_blip.py_docs.md)

### `BlipVisionConfig`

Occurrences: 6

Context: ...iguration_blip import BlipConfig, BlipTextConfig, BlipVisionConfig from .modeling_blip_text import BlipTextLMHeadMod...

[View in documentation](modeling_blip.py_docs.md)

### `BlipVisionEmbeddings`

Occurrences: 3

Context: ...           for k in self.keys()         )   class BlipVisionEmbeddings(nn.Module):     def __init__(self, config: BlipVi...

[View in documentation](modeling_blip.py_docs.md)

### `BlipVisionModel`

Occurrences: 9

Context: ...ng the projection layer to the pooled output of [`BlipVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_blip.py_docs.md)

### `FloatTensor`

Occurrences: 64

Context: ...delOutput(ModelOutput):     r"""     loss (`torch.FloatTensor`, *optional*, returned when `labels` is provided,...

[View in documentation](modeling_blip.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ... retrieve the final output instead.",             FutureWarning,         )         return self.logits   @dataclas...

[View in documentation](modeling_blip.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...tivations import ACT2FN from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_blip.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_blip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2022 The Salesforce Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_blip.py_docs.md)

### `Image`

Occurrences: 16

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_blip.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...ipAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_blip.py_docs.md)

### `LongTensor`

Occurrences: 28

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_blip.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_blip.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([BlipEncoderLayer(config) for _ in range(config.n...

[View in documentation](modeling_blip.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_blip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BLIP model."""  import warnings from dataclasses ...

[View in documentation](modeling_blip.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging, torch...

[View in documentation](modeling_blip.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...g.text_config, BlipTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_blip.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_blip.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ength > max_position_embedding:             raise ValueError(                 f"Sequence length must be less t...

[View in documentation](modeling_blip.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...   class BlipVisionEmbeddings(nn.Module):     def __init__(self, config: BlipVisionConfig):         super()....

[View in documentation](modeling_blip.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...["past_key_values"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_blip.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_blip.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_blip.py_docs.md)

### `add_pooling_layer`

Occurrences: 2

Context: ....text_encoder = BlipTextModel(config.text_config, add_pooling_layer=False)         self.text_decoder = BlipTextLMHead...

[View in documentation](modeling_blip.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_blip.py_docs.md)

### `also`

Occurrences: 7

Context: ...om the base class for vision model's outputs that also contains image embeddings of the pooling of the  ...

[View in documentation](modeling_blip.py_docs.md)

### `answer_output`

Occurrences: 2

Context: ...    question_embeds = question_embeds[0]          answer_output = self.text_decoder(             input_ids=decode...

[View in documentation](modeling_blip.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...im**-0.5         self.dropout = nn.Dropout(config.attention_dropout)          self.qkv = nn.Linear(self.embed_dim, 3 ...

[View in documentation](modeling_blip.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...input_ids: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_blip.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_blip.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_blip.py_docs.md)

### `auto_docstring`

Occurrences: 20

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from ...uti...

[View in documentation](modeling_blip.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: BlipConfig     base_model_prefix = "blip"     input_modalities = ["image", "text"]...

[View in documentation](modeling_blip.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...coder.     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`, *optional*...

[View in documentation](modeling_blip.py_docs.md)

### `blip_loss`

Occurrences: 2

Context: ....clip.modeling_clip.clip_loss with clip->blip def blip_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_blip.py_docs.md)

### `bos_ids`

Occurrences: 2

Context: ... device=question_embeds.device         )          bos_ids = torch.full(             (question_embeds.size(0...

[View in documentation](modeling_blip.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...      self.decoder_input_ids = config.text_config.bos_token_id         self.decoder_pad_token_id = config.text_c...

[View in documentation](modeling_blip.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_blip.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_blip.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import check_model_inputs from .configuration_blip import BlipConfig, BlipT...

[View in documentation](modeling_blip.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(1, 1, self.embed_dim))...

[View in documentation](modeling_blip.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ...= patch_embeds.flatten(2).transpose(1, 2)         class_embeds = self.class_embedding.expand(batch_size, 1, -1)....

[View in documentation](modeling_blip.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...          return self.position_embedding          class_pos_embed = self.position_embedding[:, :1]         patch_po...

[View in documentation](modeling_blip.py_docs.md)

### `clip_loss`

Occurrences: 1

Context: ...opied from transformers.models.clip.modeling_clip.clip_loss with clip->blip def blip_loss(similarity: torch.T...

[View in documentation](modeling_blip.py_docs.md)

### `configuration_blip`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_blip import BlipConfig, BlipTextConfig, BlipVisionConf...

[View in documentation](modeling_blip.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_states).per...

[View in documentation](modeling_blip.py_docs.md)

### `contrastive_loss`

Occurrences: 4

Context: ...opied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: torch.Tensor) -> tor...

[View in documentation](modeling_blip.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_blip.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...age_loss) / 2.0   @dataclass @auto_docstring(     custom_intro="""     Adapted from the base class for vision mo...

[View in documentation](modeling_blip.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...odel."""  import warnings from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_blip.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: .... """PyTorch BLIP model."""  import warnings from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_blip.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_blip.py_docs.md)

### `decoder_input_ids`

Occurrences: 9

Context: ...TextLMHeadModel(config.text_config)          self.decoder_input_ids = config.text_config.bos_token_id         self.de...

[View in documentation](modeling_blip.py_docs.md)

### `decoder_logits`

Occurrences: 2

Context: ....FloatTensor, ...]] = None      @property     def decoder_logits(self):         warnings.warn(             "`decod...

[View in documentation](modeling_blip.py_docs.md)

### `decoder_loss`

Occurrences: 3

Context: ...    )          if labels is not None:             decoder_loss = answer_output.loss.mean()         else:        ...

[View in documentation](modeling_blip.py_docs.md)

### `decoder_pad_token_id`

Occurrences: 5

Context: ...ds = config.text_config.bos_token_id         self.decoder_pad_token_id = config.text_config.pad_token_id          # Init...

[View in documentation](modeling_blip.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...id = config.text_config.pad_token_id         self.decoder_start_token_id = config.text_config.bos_token_id          # Init...

[View in documentation](modeling_blip.py_docs.md)

### `embed_dim`

Occurrences: 25

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_blip.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...  encoder_hidden_states=image_embeds,             encoder_attention_mask=image_atts,         )          pooled_output = te...

[View in documentation](modeling_blip.py_docs.md)

### `encoder_hidden_states`

Occurrences: 8

Context: ...       attention_mask=attention_mask,             encoder_hidden_states=image_embeds,             encoder_attention_mask=...

[View in documentation](modeling_blip.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_blip.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...e_pos_encoding=interpolate_pos_encoding)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_blip.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...[[self.decoder_input_ids, self.config.text_config.eos_token_id]])                 .repeat(batch_size, 1)        ...

[View in documentation](modeling_blip.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...h.full(             (question_embeds.size(0), 1), fill_value=self.decoder_start_token_id, device=question_embe...

[View in documentation](modeling_blip.py_docs.md)

### `forward`

Occurrences: 12

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_blip.py_docs.md)

### `from`

Occurrences: 50

Context: ...cense. """PyTorch BLIP model."""  import warnings from dataclasses import dataclass from typing import A...

[View in documentation](modeling_blip.py_docs.md)

### `from_pretrained`

Occurrences: 18

Context: ...ocessor, BlipModel          >>> model = BlipModel.from_pretrained("Salesforce/blip-image-captioning-base")         ...

[View in documentation](modeling_blip.py_docs.md)

### `generate`

Occurrences: 11

Context: ...tentions,         )      @torch.no_grad()     def generate(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_blip.py_docs.md)

### `generate_kwargs`

Occurrences: 5

Context: ...interpolate_pos_encoding: bool = False,         **generate_kwargs,     ) -> torch.LongTensor:         r"""         ...

[View in documentation](modeling_blip.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...return text_features      @auto_docstring     def get_image_features(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_blip.py_docs.md)

### `get_input_embeddings`

Occurrences: 9

Context: ...  pooler_output=pooled_output,         )      def get_input_embeddings(self):         return self.embeddings   @auto_doc...

[View in documentation](modeling_blip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...TextLMHeadModel, BlipTextModel   logger = logging.get_logger(__name__)   # Copied from transformers.models.cli...

[View in documentation](modeling_blip.py_docs.md)

### `get_multimodal_features`

Occurrences: 2

Context: ...eturn image_features      @auto_docstring     def get_multimodal_features(         self,         input_ids: Optional[torch....

[View in documentation](modeling_blip.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...ut_embeddings(value)      @auto_docstring     def get_text_features(         self,         input_ids: Optional[torch....

[View in documentation](modeling_blip.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @auto_docstring     def forward(    ...

[View in documentation](modeling_blip.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_blip.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_blip.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...ch layer) of shape `(batch_size, sequence_length, hidden_size)`.          Hidden-states of the model at the out...

[View in documentation](modeling_blip.py_docs.md)

### `hidden_states`

Occurrences: 45

Context: ... Vision Transformer model to the input image.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_blip.py_docs.md)

### `image_attention_mask`

Occurrences: 6

Context: ...        image_embeds = vision_outputs[0]          image_attention_mask = torch.ones(image_embeds.size()[:-1], dtype=torc...

[View in documentation](modeling_blip.py_docs.md)

### `image_atts`

Occurrences: 4

Context: ...         image_embeds = vision_outputs[0]         image_atts = torch.ones(image_embeds.size()[:-1], dtype=torc...

[View in documentation](modeling_blip.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_blip.py_docs.md)

### `image_embeds`

Occurrences: 46

Context: ...uage modeling head of the text decoder model.     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_blip.py_docs.md)

### `image_feat`

Occurrences: 2

Context: ... = question_embeds.last_hidden_state              image_feat = normalize(self.vision_proj(image_embeds[:, 0, :...

[View in documentation](modeling_blip.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_blip.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...FloatTensor* of shape *(batch_size, num_channels, image_height, image_width)*:                 Input image to be...

[View in documentation](modeling_blip.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_blip.py_docs.md)

### `image_size`

Occurrences: 3

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_blip.py_docs.md)

### `image_text_hidden_size`

Occurrences: 2

Context: ...n.Linear(config.vision_config.hidden_size, config.image_text_hidden_size)          # text projection layer         self.te...

[View in documentation](modeling_blip.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...f shape *(batch_size, num_channels, image_height, image_width)*:                 Input image to be processed   ...

[View in documentation](modeling_blip.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=3, out_channels=self.embed_dim, kernel_size=self....

[View in documentation](modeling_blip.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...h.nn.functional import normalize  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_blip.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, BlipVisionEmbedding...

[View in documentation](modeling_blip.py_docs.md)

### `input_ids`

Occurrences: 45

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_blip.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...ig: BlipConfig     base_model_prefix = "blip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_blip.py_docs.md)

### `inputs_embeds`

Occurrences: 8

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_blip.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_blip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 31

Context: ...(1, self.num_positions, self.embed_dim))      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_blip.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_blip.py_docs.md)

### `itm_head`

Occurrences: 2

Context: ...          # image text matching head         self.itm_head = nn.Linear(config.text_config.hidden_size, 2)   ...

[View in documentation](modeling_blip.py_docs.md)

### `itm_score`

Occurrences: 3

Context: ...extMatchingModelOutput(ModelOutput):     r"""     itm_score (`torch.FloatTensor`):         The image-text sim...

[View in documentation](modeling_blip.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...      in_channels=3, out_channels=self.embed_dim, kernel_size=self.patch_size, stride=self.patch_size         )...

[View in documentation](modeling_blip.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...te(2, 0, 3, 1, 4)         )         query_states, key_states, value_states = mixed_qkv[0], mixed_qkv[1], mixed...

[View in documentation](modeling_blip.py_docs.md)

### `last_hidden_state`

Occurrences: 22

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_blip.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = BlipMLP(config)         self....

[View in documentation](modeling_blip.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_blip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          logger.warning(             "`BlipMode...

[View in documentation](modeling_blip.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_blip.py_docs.md)

### `logits_per_text`

Occurrences: 7

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_blip.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...  interpolate_pos_encoding: bool = False,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_blip.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...  class BlipVisionModel(BlipPreTrainedModel):     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_blip.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_blip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_blip.py_docs.md)

### `mixed_qkv`

Occurrences: 4

Context: ...gt_len, embed_dim = hidden_states.size()          mixed_qkv = (             self.qkv(hidden_states)          ...

[View in documentation](modeling_blip.py_docs.md)

### `modeling_blip_text`

Occurrences: 1

Context: ...lipConfig, BlipTextConfig, BlipVisionConfig from .modeling_blip_text import BlipTextLMHeadModel, BlipTextModel   logge...

[View in documentation](modeling_blip.py_docs.md)

### `modeling_clip`

Occurrences: 4

Context: ..._name__)   # Copied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: tor...

[View in documentation](modeling_blip.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_blip.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_blip.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_blip.py_docs.md)

### `multimodal_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             multimodal_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_blip.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...probs, value_states).permute(0, 2, 1, 3)          new_context_layer_shape = context_layer.size()[:-2] + (self.embed_dim,)  ...

[View in documentation](modeling_blip.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_blip.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_blip.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...evice_placement = ["past_key_values"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_blip.py_docs.md)

### `normalize`

Occurrences: 3

Context: ...m torch import nn from torch.nn.functional import normalize  from ... import initialization as init from ...a...

[View in documentation](modeling_blip.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_blip.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...alues (*torch.FloatTensor* of shape *(batch_size, num_channels, image_height, image_width)*:                 Inp...

[View in documentation](modeling_blip.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_blip.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Bli...

[View in documentation](modeling_blip.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...e, stride=self.patch_size         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_blip.py_docs.md)

### `num_positions`

Occurrences: 5

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1          self.position_emb...

[View in documentation](modeling_blip.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...embedding = nn.Conv2d(             in_channels=3, out_channels=self.embed_dim, kernel_size=self.patch_size, stri...

[View in documentation](modeling_blip.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed):         Tuple of `torch.FloatTe...

[View in documentation](modeling_blip.py_docs.md)

### `output_dim`

Occurrences: 8

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)`, *optional*):         The image embeddings obta...

[View in documentation](modeling_blip.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True`):         Tuple of `torch.FloatTensor` (one...

[View in documentation](modeling_blip.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...   self.decoder_pad_token_id = config.text_config.pad_token_id          # Initialize weights and apply final pro...

[View in documentation](modeling_blip.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...tEmbeddings"]     _skip_keys_device_placement = ["past_key_values"]      @torch.no_grad()     def _init_weights(sel...

[View in documentation](modeling_blip.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...(torch.randn(1, 1, self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=3, out_chann...

[View in documentation](modeling_blip.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_blip.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...os_embed = self.position_embedding[:, :1]         patch_pos_embed = self.position_embedding[:, 1:]          dim = e...

[View in documentation](modeling_blip.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_blip.py_docs.md)

### `pixel_values`

Occurrences: 36

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding: boo...

[View in documentation](modeling_blip.py_docs.md)

### `pooled_output`

Occurrences: 12

Context: ...= self.post_layernorm(last_hidden_state)          pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modeling_blip.py_docs.md)

### `pooler_output`

Occurrences: 5

Context: ... obtained by applying the projection layer to the pooler_output.     """      loss: Optional[torch.FloatTensor] =...

[View in documentation](modeling_blip.py_docs.md)

### `position_embedding`

Occurrences: 13

Context: ...um_positions = self.num_patches + 1          self.position_embedding = nn.Parameter(torch.randn(1, self.num_positions,...

[View in documentation](modeling_blip.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_blip.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...ig.max_position_embeddings, embed_dim)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_blip.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...bed_dim, eps=config.layer_norm_eps)          self.post_init()      @check_model_inputs(tie_last_hidden_states...

[View in documentation](modeling_blip.py_docs.md)

### `post_layernorm`

Occurrences: 3

Context: ...  self.encoder = BlipEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_blip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_blip.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ision_config = config.vision_config          self.projection_dim = config.projection_dim         self.text_embed_d...

[View in documentation](modeling_blip.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...        .permute(2, 0, 3, 1, 4)         )         query_states, key_states, value_states = mixed_qkv[0], mixed_q...

[View in documentation](modeling_blip.py_docs.md)

### `question_attention_mask`

Occurrences: 2

Context: ...   question_embeds = question_outputs[0]          question_attention_mask = torch.ones(             question_embeds.size()[...

[View in documentation](modeling_blip.py_docs.md)

### `question_embeds`

Occurrences: 22

Context: ...ision of the vision-only branch of the model.     question_embeds (`torch.FloatTensor`):         The question embed...

[View in documentation](modeling_blip.py_docs.md)

### `question_outputs`

Occurrences: 2

Context: ... input_ids = torch.LongTensor(input_ids)          question_outputs = self.text_encoder(             input_ids=input_...

[View in documentation](modeling_blip.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_blip.py_docs.md)

### `requests`

Occurrences: 16

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_blip.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ..._attention_mask=image_attention_mask,             return_dict=False,         )          question_embeds = quest...

[View in documentation](modeling_blip.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_blip.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")         >>> text_features = model.get_text_...

[View in documentation](modeling_blip.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = BlipAttention(config)         self.layer_norm1 ...

[View in documentation](modeling_blip.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...             eos_token_id=self.config.text_config.sep_token_id,             pad_token_id=self.config.text_config...

[View in documentation](modeling_blip.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ..._dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modeling_blip.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_blip.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`, *optional*):         Predic...

[View in documentation](modeling_blip.py_docs.md)

### `set_input_embeddings`

Occurrences: 8

Context: ...n self.text_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.text_model.set_input_e...

[View in documentation](modeling_blip.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...s)         >>> print(processor.decode(outputs[0], skip_special_tokens=True))         two cats sleeping on a couch      ...

[View in documentation](modeling_blip.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_blip.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["BlipEncoderLayer...

[View in documentation](modeling_blip.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...ze, _, height, width = pixel_values.shape         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_blip.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_blip.py_docs.md)

### `text_config`

Occurrences: 25

Context: ..._init__(config)          if not isinstance(config.text_config, BlipTextConfig):             raise TypeError(   ...

[View in documentation](modeling_blip.py_docs.md)

### `text_decoder`

Occurrences: 16

Context: ...pixel_values"     _tied_weights_keys = {         "text_decoder.cls.predictions.decoder.bias": "text_decoder.cls....

[View in documentation](modeling_blip.py_docs.md)

### `text_embed_dim`

Occurrences: 2

Context: ...ojection_dim = config.projection_dim         self.text_embed_dim = text_config.hidden_size         self.vision_emb...

[View in documentation](modeling_blip.py_docs.md)

### `text_embeds`

Occurrences: 16

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_blip.py_docs.md)

### `text_encoder`

Occurrences: 10

Context: ...ipVisionModel(config.vision_config)          self.text_encoder = BlipTextModel(config.text_config, add_pooling_l...

[View in documentation](modeling_blip.py_docs.md)

### `text_feat`

Occurrences: 2

Context: ..._proj(image_embeds[:, 0, :]), dim=-1)             text_feat = normalize(self.text_proj(question_embeds[:, 0, ...

[View in documentation](modeling_blip.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_blip.py_docs.md)

### `text_model`

Occurrences: 6

Context: ...bed_dim = vision_config.hidden_size          self.text_model = BlipTextModel(text_config)         self.vision_...

[View in documentation](modeling_blip.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ... to the pooled output of [`BlipVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_blip.py_docs.md)

### `text_outputs`

Occurrences: 7

Context: ...et_text_features(**inputs)         ```"""         text_outputs = self.text_model(             input_ids=input_id...

[View in documentation](modeling_blip.py_docs.md)

### `text_proj`

Occurrences: 2

Context: ...ze)          # text projection layer         self.text_proj = nn.Linear(config.text_config.hidden_size, confi...

[View in documentation](modeling_blip.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...im, self.projection_dim, bias=False)         self.text_projection = nn.Linear(self.text_embed_dim, self.projection_...

[View in documentation](modeling_blip.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...ut shape: Batch x Time x Channel"""          bsz, tgt_len, embed_dim = hidden_states.size()          mixed_...

[View in documentation](modeling_blip.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...        self.post_init()      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_blip.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_blip.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_blip.py_docs.md)

### `torch`

Occurrences: 144

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn from torch.nn.functional imp...

[View in documentation](modeling_blip.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn.functional import normalize  from ... import initialization ...

[View in documentation](modeling_blip.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...wargs, auto_docstring, can_return_tuple, logging, torch_int from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_blip.py_docs.md)

### `transformers`

Occurrences: 14

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.clip.modeling_clip.contrastive_loss def co...

[View in documentation](modeling_blip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ...   return output, attention_probs   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->Blip class BlipMLP(nn.Module):     def...

[View in documentation](modeling_blip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextEmbeddings`

Occurrences: 1

Context: ..._dtype)         return embeddings   # Copied from transformers.models.clip.modeling_clip.CLIPTextEmbeddings with CLIP->Blip class BlipTextEmbeddings(nn.Modul...

[View in documentation](modeling_blip.py_docs.md)

### `transformers.models.clip.modeling_clip.clip_loss`

Occurrences: 1

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->blip def blip_loss(similarity: torch.T...

[View in documentation](modeling_blip.py_docs.md)

### `transformers.models.clip.modeling_clip.contrastive_loss`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: torch.Tensor) -> tor...

[View in documentation](modeling_blip.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ....vision_config.initializer_range             init.trunc_normal_(module.position_embedding, mean=0.0, std=std)    ...

[View in documentation](modeling_blip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_blip.py_docs.md)

### `use_itm_head`

Occurrences: 3

Context: ...         pixel_values: torch.FloatTensor,         use_itm_head: Optional[bool] = True,         attention_mask: O...

[View in documentation](modeling_blip.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...1, 4)         )         query_states, key_states, value_states = mixed_qkv[0], mixed_qkv[1], mixed_qkv[2]       ...

[View in documentation](modeling_blip.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...Embeddings):             if hasattr(self.config, "vision_config"):                 std = self.config.vision_confi...

[View in documentation](modeling_blip.py_docs.md)

### `vision_embed_dim`

Occurrences: 2

Context: ..._embed_dim = text_config.hidden_size         self.vision_embed_dim = vision_config.hidden_size          self.text_mo...

[View in documentation](modeling_blip.py_docs.md)

### `vision_model`

Occurrences: 12

Context: ...t_model = BlipTextModel(text_config)         self.vision_model = BlipVisionModel(vision_config)          self.vi...

[View in documentation](modeling_blip.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...         The output of the [`BlipTextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_blip.py_docs.md)

### `vision_outputs`

Occurrences: 26

Context: ..._image_features(**inputs)         ```"""          vision_outputs = self.vision_model(             pixel_values=pix...

[View in documentation](modeling_blip.py_docs.md)

### `vision_pooler_output`

Occurrences: 2

Context: ...ng the projection layer to the pooler_output.     vision_pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_blip.py_docs.md)

### `vision_proj`

Occurrences: 2

Context: ...)          # vision projection layer         self.vision_proj = nn.Linear(config.vision_config.hidden_size, con...

[View in documentation](modeling_blip.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_blip.py_docs.md)

### `visual_projection`

Occurrences: 3

Context: ...el = BlipVisionModel(vision_config)          self.visual_projection = nn.Linear(self.vision_embed_dim, self.projectio...

[View in documentation](modeling_blip.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`, *optional*):         Prediction scores of the ...

[View in documentation](modeling_blip.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...er the License. """PyTorch BLIP model."""  import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_blip.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_blip.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...ns.decoder.weight": "text_decoder.bert.embeddings.word_embeddings.weight",     }  # TODO @arthurzucker check why we...

[View in documentation](modeling_blip.py_docs.md)

