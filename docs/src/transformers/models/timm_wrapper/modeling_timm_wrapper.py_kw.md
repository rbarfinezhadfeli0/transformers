# Keywords: modeling_timm_wrapper.py

**File**: `src/transformers/models/timm_wrapper/modeling_timm_wrapper.py`
**Keywords extracted**: 89

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...imm models will have the method but will raise an AssertionError when called so in this case we return False.     ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...n         >>> from transformers import AutoModel, AutoImageProcessor          >>> # Load image         >>> image = Ima...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...port urlopen         >>> from transformers import AutoModel, AutoImageProcessor          >>> # Load image    ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...port urlopen         >>> from transformers import AutoModelForImageClassification, AutoImageProcessor          >>> # Load image    ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor`):         The last hidden state of the model, ou...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> from urllib.request import urlopen   ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...alization as init from ...modeling_outputs import ImageClassifierOutput, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...neral check for unknown models.             raise ImportError(                 f"The model architecture '{confi...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ......modeling_outputs import ImageClassifierOutput, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Output, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_timm_avai...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...kwargs,         )         return model     except RuntimeError as e:         if "Unknown model" in str(e):      ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `Tensor`

Occurrences: 3

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 5

Context: ..._backends from .configuration_timm_wrapper import TimmWrapperConfig   if is_timm_available():     import timm   @data...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `TimmWrapperForImageClassification`

Occurrences: 4

Context: ...   hidden_states=hidden_states,         )   class TimmWrapperForImageClassification(TimmWrapperPreTrainedModel):     """     Wrapper ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `TimmWrapperModel`

Occurrences: 5

Context: ...     custom_intro="""     Output class for models TimmWrapperModel, containing the last hidden states, an optional p...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `TimmWrapperModelOutput`

Occurrences: 3

Context: ...,     and optional hidden states.     """ ) class TimmWrapperModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `TimmWrapperPreTrainedModel`

Occurrences: 4

Context: ... ) from e         raise e   @auto_docstring class TimmWrapperPreTrainedModel(PreTrainedModel):     base_model_prefix = "timm_m...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...          if output_attentions:             raise ValueError("Cannot set `output_attentions` for timm models."...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... forward     accepts_loss_kwargs = False      def __init__(self, *args, **kwargs):         requires_backends...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `_create_timm_model_with_error_handling`

Occurrences: 3

Context: ...ional[tuple[torch.FloatTensor, ...]] = None   def _create_timm_model_with_error_handling(config: "TimmWrapperConfig", **model_kwargs):    ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `_fix_state_dict_key_on_load`

Occurrences: 2

Context: ...   super().post_init()      @staticmethod     def _fix_state_dict_key_on_load(key) -> tuple[str, bool]:         """         Ove...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `_fix_state_dict_key_on_save`

Occurrences: 1

Context: ...l.{key}", True         return key, False      def _fix_state_dict_key_on_save(self, key):         """         Overrides origina...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...t, *args, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         """         Initialize wei...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `_set_gradient_checkpointing`

Occurrences: 1

Context: ...cept Exception:             return False      def _set_gradient_checkpointing(self, enable: bool = True, *args, **kwargs):     ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `_timm_model_supports_gradient_checkpointing`

Occurrences: 2

Context: ...      self.supports_gradient_checkpointing = self._timm_model_supports_gradient_checkpointing()         super().post_init()      @staticmethod ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ... avoid passing `loss_kwargs` to model forward     accepts_loss_kwargs = False      def __init__(self, *args, **kwargs):...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_timm_available, requires_backends from .confi...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... TimmWrapperPreTrainedModel(PreTrainedModel):     base_model_prefix = "timm_model"     main_input_name = "pixel_value...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `checkpoint`

Occurrences: 10

Context: ...fix from state_dict keys.         Makes the saved checkpoint compatible with the `timm` library.         """  ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `configuration_timm_wrapper`

Occurrences: 1

Context: ...tring, is_timm_available, requires_backends from .configuration_timm_wrapper import TimmWrapperConfig   if is_timm_available()...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...ary update.     """     try:         model = timm.create_model(             config.architecture,             pre...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...    import timm   @dataclass @auto_docstring(     custom_intro="""     Output class for models TimmWrapperModel,...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `do_pooling`

Occurrences: 8

Context: ...      return_dict: Optional[bool] = None,         do_pooling: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `extra_init_kwargs`

Occurrences: 5

Context: ...s=0 to avoid creating classification head         extra_init_kwargs = config.model_args or {}         self.features_o...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `features_only`

Occurrences: 3

Context: ...nit_kwargs = config.model_args or {}         self.features_only = extra_init_kwargs.get("features_only", False)  ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `forward`

Occurrences: 5

Context: ...n Trainer to avoid passing `loss_kwargs` to model forward     accepts_loss_kwargs = False      def __init__...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `forward_features`

Occurrences: 1

Context: ...              last_hidden_state = self.timm_model.forward_features(pixel_values, **kwargs)                 hidden_st...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `forward_head`

Occurrences: 2

Context: ...y                 pooler_output = self.timm_model.forward_head(last_hidden_state)             else:             ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `forward_intermediates`

Occurrences: 6

Context: ...t_hidden_states and not hasattr(self.timm_model, "forward_intermediates"):             raise ValueError(                 ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `from`

Occurrences: 21

Context: ...permissions and # limitations under the License.  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...hen weights are loaded         without using the `from_pretrained` method (e.g., in Trainer to resume from checkpoi...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `hidden_states`

Occurrences: 13

Context: ...ed from the last hidden state, if applicable.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ... checkpoint = "timm/resnet50.a1_in1k"         >>> image_processor = AutoImageProcessor.from_pretrained(checkpoint) ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...modeling_outputs import ImageClas...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...m_model"     main_input_name = "pixel_values"     input_modalities = "image"     config: TimmWrapperConfig     _no_s...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, is_timm_available, requires_backends from .configuration_timm_wrapp...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `last_hidden_state`

Occurrences: 15

Context: ...TimmWrapperModelOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor`):         The last hidden st...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...urn key.replace("timm_model.", ""), True      def load_state_dict(self, state_dict, *args, **kwargs):         """  ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `loss_kwargs`

Occurrences: 1

Context: ...["timm"]      # used in Trainer to avoid passing `loss_kwargs` to model forward     accepts_loss_kwargs = False...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...dModel):     base_model_prefix = "timm_model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `model_args`

Occurrences: 2

Context: ...ification head         extra_init_kwargs = config.model_args or {}         self.features_only = extra_init_kwa...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...ith_error_handling(config: "TimmWrapperConfig", **model_kwargs):     """     Creates a timm model and provides a...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `model_tags`

Occurrences: 1

Context: ... TimmWrapperConfig     _no_split_modules = []     model_tags = ["timm"]      # used in Trainer to avoid passin...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_outputs import ImageClassifierOutput, ModelOutput from .....

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import ImageClassifierOutput, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ate_dict(state_dict, *args, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...         super().__init__(config)         # using num_classes=0 to avoid creating classification head         e...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...      super().__init__(config)          if config.num_labels == 0:             raise ValueError(              ...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `output_attentions`

Occurrences: 18

Context: ...ple(torch.FloatTensor)`, *optional*, returned if `output_attentions=True` is set or if `config.output_attentions=True...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...ple(torch.FloatTensor)`, *optional*, returned if `output_hidden_states=True` is set or if `config.output_hidden_states=T...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...odel_prefix = "timm_model"     main_input_name = "pixel_values"     input_modalities = "image"     config: TimmW...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `pooled_output`

Occurrences: 1

Context: ...uts)          >>> # Get pooled output         >>> pooled_output = outputs.pooler_output          >>> # Get last h...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `pooler_output`

Occurrences: 9

Context: ...tput before applying the classification head.     pooler_output (`torch.FloatTensor`, *optional*):         The po...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...       super().__init__(*args, **kwargs)      def post_init(self):         self.supports_gradient_checkpointi...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: .....utils import auto_docstring, is_timm_available, requires_backends from .configuration_timm_wrapper import TimmWrapp...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ... Optional[Union[bool, list[int]]] = None,         return_dict: Optional[bool] = None,         do_pooling: Optio...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `set_grad_checkpointing`

Occurrences: 5

Context: ...pports gradient checkpointing by checking if the `set_grad_checkpointing` method is available.         Some timm models wi...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...iginal method to remove "timm_model." prefix from state_dict keys.         Makes the saved checkpoint compatib...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... **kwargs)      def post_init(self):         self.supports_gradient_checkpointing = self._timm_model_supports_gradient_checkpointin...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `timm`

Occurrences: 33

Context: ...rapperConfig   if is_timm_available():     import timm   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `timm_model`

Occurrences: 21

Context: ...dModel(PreTrainedModel):     base_model_prefix = "timm_model"     main_input_name = "pixel_values"     input_m...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `torch`

Occurrences: 20

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `transformers`

Occurrences: 4

Context: ..."     Wrapper class for timm models to be used in transformers.     """      def __init__(self, config: TimmWrap...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `urllib.request`

Occurrences: 2

Context: ...       >>> from PIL import Image         >>> from urllib.request import urlopen         >>> from transformers impo...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `urlopen`

Occurrences: 4

Context: ...port Image         >>> from urllib.request import urlopen         >>> from transformers import AutoModel, A...

[View in documentation](modeling_timm_wrapper.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_timm_wrapper.py_docs.md)

