# Keywords: modular_ijepa.py

**File**: `src/transformers/models/ijepa/modular_ijepa.py`
**Keywords extracted**: 67

---

## Keyword Index

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...alization as init from ...modeling_outputs import BaseModelOutputWithPooling, ImageClassifierOutput from ...processing_utils i...

[View in documentation](modular_ijepa.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modular_ijepa.py_docs.md)

### `IJepaConfig`

Occurrences: 4

Context: ...nsformers.models.ijepa.configuration_ijepa import IJepaConfig  from ... import initialization as init from ...m...

[View in documentation](modular_ijepa.py_docs.md)

### `IJepaEmbeddings`

Occurrences: 4

Context: ...ssification, ViTModel, ViTPreTrainedModel   class IJepaEmbeddings(ViTEmbeddings):     def __init__(self, config: IJ...

[View in documentation](modular_ijepa.py_docs.md)

### `IJepaForImageClassification`

Occurrences: 2

Context: ...he higher resolution.      </Tip>     """ ) class IJepaForImageClassification(IJepaPreTrainedModel, ViTForImageClassification):...

[View in documentation](modular_ijepa.py_docs.md)

### `IJepaModel`

Occurrences: 3

Context: ...           init.zeros_(module.mask_token)   class IJepaModel(IJepaPreTrainedModel, ViTModel):     def __init__...

[View in documentation](modular_ijepa.py_docs.md)

### `IJepaPreTrainedModel`

Occurrences: 4

Context: ...        return embeddings   @auto_docstring class IJepaPreTrainedModel(ViTPreTrainedModel):     @torch.no_grad()     def...

[View in documentation](modular_ijepa.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...deling_outputs import BaseModelOutputWithPooling, ImageClassifierOutput from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_ijepa.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...r on top of the final hidden states)     e.g. for ImageNet.      <Tip>          Note that it's possible to f...

[View in documentation](modular_ijepa.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...ghts(self, module: Union[nn.Linear, nn.Conv2d, nn.LayerNorm]) -> None:         """Initialize the weights"""  ...

[View in documentation](modular_ijepa.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sifierOutput:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modular_ijepa.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_ijepa.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, torch_int from ..vit.modeling_vi...

[View in documentation](modular_ijepa.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...eClassifierOutput from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_ijepa.py_docs.md)

### `ViTEmbeddings`

Occurrences: 2

Context: ...cstring, torch_int from ..vit.modeling_vit import ViTEmbeddings, ViTForImageClassification, ViTModel, ViTPreTrain...

[View in documentation](modular_ijepa.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l   class IJepaEmbeddings(ViTEmbeddings):     def __init__(self, config: IJepaConfig, use_mask_token: bool =...

[View in documentation](modular_ijepa.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ViTPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modular_ijepa.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...del):     def __init__(self, config: IJepaConfig, add_pooling_layer: bool = False, use_mask_token: bool = False):    ...

[View in documentation](modular_ijepa.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modular_ijepa.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, torch_int from ..vit.modeling_vit import ViTEmbe...

[View in documentation](modular_ijepa.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...ing: bool = False,     ) -> torch.Tensor:         batch_size, _, height, width = pixel_values.shape         em...

[View in documentation](modular_ijepa.py_docs.md)

### `bool_masked_pos`

Occurrences: 3

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         inter...

[View in documentation](modular_ijepa.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...__init__(config, use_mask_token)         # Remove cls_token from IJepaEmbeddings, as it is not used in the mo...

[View in documentation](modular_ijepa.py_docs.md)

### `configuration_ijepa`

Occurrences: 1

Context: ...rt torch.nn as nn  from transformers.models.ijepa.configuration_ijepa import IJepaConfig  from ... import initializatio...

[View in documentation](modular_ijepa.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...mask_token=use_mask_token)   @auto_docstring(     custom_intro="""     IJepa Model transformer with an image cla...

[View in documentation](modular_ijepa.py_docs.md)

### `forward`

Occurrences: 3

Context: ...-1, dim)          return patch_pos_embed      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modular_ijepa.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...= nn.Parameter(torch.randn(1, num_patches, config.hidden_size))      def interpolate_pos_encoding(self, embeddi...

[View in documentation](modular_ijepa.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...loss=loss,             logits=logits,             hidden_states=outputs.hidden_states,             attentions=out...

[View in documentation](modular_ijepa.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...uration_ijepa import IJepaConfig  from ... import initialization as init from ...modeling_outputs import BaseModel...

[View in documentation](modular_ijepa.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modular_ijepa.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 10

Context: ...ndn(1, num_patches, config.hidden_size))      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modular_ijepa.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modular_ijepa.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...args,         )         sequence_output = outputs.last_hidden_state         logits = self.classifier(sequence_output....

[View in documentation](modular_ijepa.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modular_ijepa.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...mbeddings.shape[1]             mask_tokens = self.mask_token.expand(batch_size, seq_length, -1)             # ...

[View in documentation](modular_ijepa.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...     seq_length = embeddings.shape[1]             mask_tokens = self.mask_token.expand(batch_size, seq_length, ...

[View in documentation](modular_ijepa.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...g  from ... import initialization as init from ...modeling_outputs import BaseModelOutputWithPooling, ImageClassifie...

[View in documentation](modular_ijepa.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...rmersKwargs, auto_docstring, torch_int from ..vit.modeling_vit import ViTEmbeddings, ViTForImageClassification, ...

[View in documentation](modular_ijepa.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...ings          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modular_ijepa.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modular_ijepa.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...paPreTrainedModel(ViTPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modular_ijepa.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modular_ijepa.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...d in the model         del self.cls_token         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modular_ijepa.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...        num_patches = embeddings.shape[1]         num_positions = self.position_embeddings.shape[1]          # al...

[View in documentation](modular_ijepa.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...    del self.cls_token         num_patches = self.patch_embeddings.num_patches         self.position_embeddings = nn...

[View in documentation](modular_ijepa.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...         return self.position_embeddings          patch_pos_embed = self.position_embeddings          dim = embeddi...

[View in documentation](modular_ijepa.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...gs.shape[-1]          new_height = height // self.patch_size         new_width = width // self.patch_size     ...

[View in documentation](modular_ijepa.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...pos_embed      def forward(         self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modular_ijepa.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.randn(1, num_patches, config...

[View in documentation](modular_ijepa.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...del(config, add_pooling_layer=False)         self.post_init()      def forward(         self,         pixel_v...

[View in documentation](modular_ijepa.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_ijepa.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...      if bool_masked_pos is not None:             seq_length = embeddings.shape[1]             mask_tokens = s...

[View in documentation](modular_ijepa.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...encoding,             **kwargs,         )         sequence_output = outputs.last_hidden_state         logits = self...

[View in documentation](modular_ijepa.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modular_ijepa.py_docs.md)

### `torch`

Occurrences: 14

Context: ...from typing import Optional, Union  import torch import torch.nn as nn  from transformers.models.i...

[View in documentation](modular_ijepa.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from transformers.models.ijepa.configurati...

[View in documentation](modular_ijepa.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, torch_int from ..vit.modeling_vit import ViTEmbeddings, ViT...

[View in documentation](modular_ijepa.py_docs.md)

### `transformers.models.ijepa.configuration_ijepa`

Occurrences: 1

Context: ..., Union  import torch import torch.nn as nn  from transformers.models.ijepa.configuration_ijepa import IJepaConfig  from ... import initializatio...

[View in documentation](modular_ijepa.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modular_ijepa.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modular_ijepa.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional, Union  import torch import torch...

[View in documentation](modular_ijepa.py_docs.md)

### `use_mask_token`

Occurrences: 6

Context: ...ngs):     def __init__(self, config: IJepaConfig, use_mask_token: bool = False) -> None:         super().__init__(...

[View in documentation](modular_ijepa.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modular_ijepa.py_docs.md)

