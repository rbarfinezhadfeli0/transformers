# Keywords: modular_florence2.py

**File**: `src/transformers/models/florence2/modular_florence2.py`
**Keywords extracted**: 386

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ch.nn.functional as F  from ...activations import ACT2FN from ...cache_utils import Cache from ...configur...

[View in documentation](modular_florence2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ... Seq2SeqModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_florence2.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...lable, logging from ..auto import CONFIG_MAPPING, AutoConfig from ..bart.modeling_bart import eager_attention_...

[View in documentation](modular_florence2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...e2Processor`] offers all the functionalities of [`AutoImageProcessor`] and [`BartTokenizerFast`]. See the     [`~Flore...

[View in documentation](modular_florence2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Florence2ForConditionalGeneration          >>> m...

[View in documentation](modular_florence2.py_docs.md)

### `BartConfig`

Occurrences: 2

Context: ...nalGeneration, Florence2Config, CLIPVisionConfig, BartConfig      >>> # Initializing a clip-like vision config...

[View in documentation](modular_florence2.py_docs.md)

### `BartTokenizer`

Occurrences: 1

Context: ...or is a required input.         tokenizer (`Union[BartTokenizer, BartTokenizerFast]`, *optional*):             Th...

[View in documentation](modular_florence2.py_docs.md)

### `BartTokenizerFast`

Occurrences: 6

Context: ...e functionalities of [`AutoImageProcessor`] and [`BartTokenizerFast`]. See the     [`~Florence2Processor.__call__`] a...

[View in documentation](modular_florence2.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...nedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...mod...

[View in documentation](modular_florence2.py_docs.md)

### `BeitDropPath`

Occurrences: 2

Context: ...ift_tokens_right from ..beit.modeling_beit import BeitDropPath from ..llama4.modeling_llama4 import Llama4Vision...

[View in documentation](modular_florence2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...e, is_torch_available, logging from ..auto import CONFIG_MAPPING, AutoConfig from ..bart.modeling_bart import eage...

[View in documentation](modular_florence2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_florence2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...import math import re from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modular_florence2.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ...Output):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2Config`

Occurrences: 9

Context: ...ction          super().__init__(**kwargs)   class Florence2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2ForConditionalGeneration`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`Florence2ForConditionalGeneration`]. It is used to instantiate an     Florence-2 mo...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2Model`

Occurrences: 2

Context: ...ing, detection, and segmentation.     """ ) class Florence2Model(LlavaModel):     _checkpoint_conversion_mapping =...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2MultiModalProjector`

Occurrences: 1

Context: ...dden_states)         return hidden_states   class Florence2MultiModalProjector(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2PostProcessor`

Occurrences: 3

Context: ...0):             Task-specific parsing rules for [`Florence2PostProcessor`], e.g. regex patterns,             thresholds, o...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2PreTrainedModel`

Occurrences: 2

Context: ...FloatTensor, ...]] = None   @auto_docstring class Florence2PreTrainedModel(LlavaPreTrainedModel):     config_class = Florenc...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2Processor`

Occurrences: 5

Context: ...sorKwargs(LlavaProcessorKwargs):     pass   class Florence2Processor(ProcessorMixin):     r"""     Constructs a Floren...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2ProcessorKwargs`

Occurrences: 3

Context: ..._decoder,             **kwargs,         )   class Florence2ProcessorKwargs(LlavaProcessorKwargs):     pass   class Florence2...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2Seq2SeqLMOutput`

Occurrences: 3

Context: ...speed up sequential     decoding.     """ ) class Florence2Seq2SeqLMOutput(Seq2SeqLMOutput):     r"""     loss (`torch.Float...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2Seq2SeqModelOutput`

Occurrences: 3

Context: ...speed up sequential     decoding.     """ ) class Florence2Seq2SeqModelOutput(Seq2SeqModelOutput):     r"""     image_hidden_st...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionBackbone`

Occurrences: 3

Context: ..._compile_fullgraph = True   @auto_docstring class Florence2VisionBackbone(Florence2VisionPreTrainedModel):     def __init__...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionBlock`

Occurrences: 2

Context: ...ght, width)          return hidden_states   class Florence2VisionBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionChannelAttention`

Occurrences: 2

Context: ...(0, 3, 1, 2)         return hidden_states   class Florence2VisionChannelAttention(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionChannelBlock`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Florence2VisionChannelBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionConfig`

Occurrences: 18

Context: ...ch  logger = logging.get_logger(__name__)   class Florence2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionConvEmbed`

Occurrences: 2

Context: ....mlp_ratio), config.embed_dim[stage_idx])   class Florence2VisionConvEmbed(nn.Module):     """Image to Patch Embedding"""   ...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionDropPath`

Occurrences: 5

Context: ...t supported")          return parsed_dict   class Florence2VisionDropPath(BeitDropPath):     pass   class Florence2VisionLe...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionLearnedAbsolutePositionEmbedding2D`

Occurrences: 2

Context: ...ce2VisionDropPath(BeitDropPath):     pass   class Florence2VisionLearnedAbsolutePositionEmbedding2D(nn.Module):     """     This module learns positi...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionMLP`

Occurrences: 3

Context: ...d[0:len_seq, :]         return pos_embeds   class Florence2VisionMLP(Llama4VisionMLP):     def __init__(self, config: ...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionPositionalEmbeddingCosine1D`

Occurrences: 2

Context: ...ues.shape[0], 1, 1, 1)         return pos   class Florence2VisionPositionalEmbeddingCosine1D(nn.Module):     """     This module generates 1D ...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionPreTrainedModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class Florence2VisionPreTrainedModel(PreTrainedModel):     config_class = Florence2Vis...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionSpatialBlock`

Occurrences: 2

Context: ... embed_dim)          return hidden_states   class Florence2VisionSpatialBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_florence2.py_docs.md)

### `Florence2VisionWindowAttention`

Occurrences: 2

Context: ...ght, width)          return hidden_states   class Florence2VisionWindowAttention(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modular_florence2.py_docs.md)

### `FuyuForConditionalGeneration`

Occurrences: 1

Context: ...        """         Post-processes the output of `FuyuForConditionalGeneration` to only return the text output.          Args:  ...

[View in documentation](modular_florence2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Microsoft and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_florence2.py_docs.md)

### `Image`

Occurrences: 14

Context: ...ormation.          Args:             images (`PIL.Image.Image`, `np.ndarray`, `torch.Tensor`, `list[PIL.I...

[View in documentation](modular_florence2.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...modeling_outputs import Seq2SeqLMOutput, ...

[View in documentation](modular_florence2.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...e_norm else self.embed_dim         self.norm = nn.LayerNorm(dim_norm)      def forward(self, hidden_states: t...

[View in documentation](modular_florence2.py_docs.md)

### `Llama4VisionMLP`

Occurrences: 2

Context: ...BeitDropPath from ..llama4.modeling_llama4 import Llama4VisionMLP from ..llava.modeling_llava import LlavaForCondit...

[View in documentation](modular_florence2.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...lama4VisionMLP from ..llava.modeling_llava import LlavaForConditionalGeneration, LlavaModel, LlavaPreTrainedModel from ..llava.pr...

[View in documentation](modular_florence2.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...eling_llava import LlavaForConditionalGeneration, LlavaModel, LlavaPreTrainedModel from ..llava.processing_lla...

[View in documentation](modular_florence2.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...import LlavaForConditionalGeneration, LlavaModel, LlavaPreTrainedModel from ..llava.processing_llava import LlavaProcess...

[View in documentation](modular_florence2.py_docs.md)

### `LlavaProcessorKwargs`

Occurrences: 2

Context: ...TrainedModel from ..llava.processing_llava import LlavaProcessorKwargs   if is_torch_available():     import torch  logg...

[View in documentation](modular_florence2.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_florence2.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ... convs.append(conv_embed)              block = nn.ModuleList(                 Florence2VisionBlock(           ...

[View in documentation](modular_florence2.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import MultiModalData, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](modular_florence2.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_florence2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import TransformersKwarg...

[View in documentation](modular_florence2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_florence2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import MultiModalData, P...

[View in documentation](modular_florence2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...wards all its arguments to BartTokenizerFast's [`~PreTrainedTokenizer.batch_decode`]. Please         refer to the docst...

[View in documentation](modular_florence2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...l from ...processing_utils import MultiModalData, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](modular_florence2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](modular_florence2.py_docs.md)

### `Seq2SeqLMOutput`

Occurrences: 2

Context: ...import ImageInput from ...modeling_outputs import Seq2SeqLMOutput, Seq2SeqModelOutput from ...modeling_utils import...

[View in documentation](modular_florence2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     image_hidden_states (`torch.FloatTensor`, *...

[View in documentation](modular_florence2.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_florence2.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_florence2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_avail...

[View in documentation](modular_florence2.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ...ompt != task_token:                         raise ValueError(f"Task token {task_token} should be the only cont...

[View in documentation](modular_florence2.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...okenizerFast`]. See the     [`~Florence2Processor.__call__`] and [`~Florence2Processor.decode`] for more inf...

[View in documentation](modular_florence2.py_docs.md)

### `__init__`

Occurrences: 31

Context: ...`"""      model_type = "florence_vision"      def __init__(         self,         in_channels=3,         dep...

[View in documentation](modular_florence2.py_docs.md)

### `_construct_prompts`

Occurrences: 2

Context: ...__(image_processor, tokenizer, **kwargs)      def _construct_prompts(self, text: Union[str, list[str]]) -> list[str]: ...

[View in documentation](modular_florence2.py_docs.md)

### `_find_matched_token_indices`

Occurrences: 1

Context: ...name": phrase})         return instances      def _find_matched_token_indices(self, cur_span: tuple[int, int], token_spans: lis...

[View in documentation](modular_florence2.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...ut_names + image_processor_input_names))      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](modular_florence2.py_docs.md)

### `_prepare_encoder_decoder_kwargs_for_generation`

Occurrences: 2

Context: ... image_features=image_features         )      def _prepare_encoder_decoder_kwargs_for_generation(         self,         inputs_tensor: torch.Tenso...

[View in documentation](modular_florence2.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ..._dim[stage_idx] * config.mlp_ratio))         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modular_florence2.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ...dd a learnable bias to query, key, value.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_florence2.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...prompts         output_kwargs["text_kwargs"].pop("add_special_tokens", None)         return_tensors = output_kwargs["t...

[View in documentation](modular_florence2.py_docs.md)

### `all_special_tokens`

Occurrences: 3

Context: ...ned_grounding_tokens", [])         )         self.all_special_tokens = set(self.tokenizer.all_special_tokens)         ...

[View in documentation](modular_florence2.py_docs.md)

### `allow_empty_phrase`

Occurrences: 10

Context: ...str,         image_size: tuple[int, int],         allow_empty_phrase: bool = False,     ) -> list[dict[str, Any]]:    ...

[View in documentation](modular_florence2.py_docs.md)

### `area_threshold`

Occurrences: 5

Context: ...tern: Optional[str], image_size: tuple[int, int], area_threshold: float = 0.0     ) -> list[dict[str, Any]]:      ...

[View in documentation](modular_florence2.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](modular_florence2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...annel-to-channel attention within groups:         attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_florence2.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](modular_florence2.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...extInput from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_available, logging fr...

[View in documentation](modular_florence2.py_docs.md)

### `banned_grounding_tokens`

Occurrences: 3

Context: ...elf.parse_task_config = config or {}         self.banned_grounding_tokens = set(             self.parse_task_config.get("ph...

[View in documentation](modular_florence2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config_class = Florence2Config     base_model_prefix = "model"      _supports_attention_backend = Fals...

[View in documentation](modular_florence2.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ...ext_inputs}, tensor_type=return_tensors)      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](modular_florence2.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ... The output is expected to be a tensor of shape `(batch_size, sequence_length)`                 containing the...

[View in documentation](modular_florence2.py_docs.md)

### `bbox_bins`

Occurrences: 4

Context: ...xes_matches:                 continue             bbox_bins = [[int(m.group(j)) for j in range(1, 5)] for m i...

[View in documentation](modular_florence2.py_docs.md)

### `bboxes_labels`

Occurrences: 4

Context: ...or_polygons":             bboxes = []             bboxes_labels = []             polygons = []             polygo...

[View in documentation](modular_florence2.py_docs.md)

### `bins_h`

Occurrences: 7

Context: ...ocations as integers.         """         bins_w, bins_h = self.quantize_bins         size_w, size_h = siz...

[View in documentation](modular_florence2.py_docs.md)

### `bins_w`

Occurrences: 7

Context: ...ntized locations as integers.         """         bins_w, bins_h = self.quantize_bins         size_w, size...

[View in documentation](modular_florence2.py_docs.md)

### `block_idx`

Occurrences: 3

Context: ...        spatial_drop_path_rate=dpr[depth_offset + block_idx * 2],                     channel_drop_path_rate=...

[View in documentation](modular_florence2.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...image_tokens                     + self.tokenizer.bos_token                     + sample                     ...

[View in documentation](modular_florence2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...e = sequence[1:] if sequence[0] == self.tokenizer.bos_token_id else sequence  # Skip BOS if present             ...

[View in documentation](modular_florence2.py_docs.md)

### `box_pattern`

Occurrences: 6

Context: ...</od>|<box>|</box>|<bbox>|</bbox>|<loc_)"         box_pattern = r"<loc_(\d+)><loc_(\d+)><loc_(\d+)><loc_(\d+)>"...

[View in documentation](modular_florence2.py_docs.md)

### `boxes_matches`

Occurrences: 6

Context: ...ding_tokens:                 continue             boxes_matches = list(re.finditer(box_pattern, phrase_text))    ...

[View in documentation](modular_florence2.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modular_florence2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...l as F  from ...activations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_florence2.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_available, logging from ..auto import C...

[View in documentation](modular_florence2.py_docs.md)

### `cat_name`

Occurrences: 10

Context: ...] for inst in parsed]             labels = [inst["cat_name"] for inst in parsed]             final_answer = ...

[View in documentation](modular_florence2.py_docs.md)

### `channel_attn`

Occurrences: 2

Context: ...yerNorm(config.embed_dim[stage_idx])         self.channel_attn = Florence2VisionChannelAttention(config=config, ...

[View in documentation](modular_florence2.py_docs.md)

### `channel_block`

Occurrences: 2

Context: ...te=spatial_drop_path_rate,         )         self.channel_block = Florence2VisionChannelBlock(             config...

[View in documentation](modular_florence2.py_docs.md)

### `channel_drop_path_rate`

Occurrences: 3

Context: ...t,         spatial_drop_path_rate: float,         channel_drop_path_rate: float,     ):         super().__init__()        ...

[View in documentation](modular_florence2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "A green car parked in front of...

[View in documentation](modular_florence2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ons under the License. import math import re from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modular_florence2.py_docs.md)

### `column_embeddings`

Occurrences: 2

Context: ...bedding(num_pos, embedding_dim // 2)         self.column_embeddings = nn.Embedding(num_pos, embedding_dim - (embeddin...

[View in documentation](modular_florence2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...rence2VisionPreTrainedModel(PreTrainedModel):     config_class = Florence2VisionConfig     main_input_name = "pi...

[View in documentation](modular_florence2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...feature_extractio...

[View in documentation](modular_florence2.py_docs.md)

### `conv_embed`

Occurrences: 2

Context: ... stage_idx in range(self.num_stages):             conv_embed = Florence2VisionConvEmbed(                 confi...

[View in documentation](modular_florence2.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...     """         filtered_tokens = self.tokenizer.convert_ids_to_tokens(token_ids, skip_special_tokens=False)         tex...

[View in documentation](modular_florence2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...  else:                 sub_text = self.tokenizer.convert_tokens_to_string([token])             span = (len(text), len(text)...

[View in documentation](modular_florence2.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...ttentions=decoder_outputs.attentions,             cross_attentions=decoder_outputs.cross_attentions,             enc...

[View in documentation](modular_florence2.py_docs.md)

### `cur_span`

Occurrences: 3

Context: ...tances      def _find_matched_token_indices(self, cur_span: tuple[int, int], token_spans: list[tuple[int, in...

[View in documentation](modular_florence2.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ... image_features   @dataclass @auto_docstring(     custom_intro="""     Base class for Florence-2 base model's ou...

[View in documentation](modular_florence2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modular_florence2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...port re from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modular_florence2.py_docs.md)

### `decode`

Occurrences: 7

Context: ...ce2Processor.__call__`] and [`~Florence2Processor.decode`] for more information.      Args:         image_...

[View in documentation](modular_florence2.py_docs.md)

### `decode_with_spans`

Occurrences: 2

Context: ... be 2 or 4, got {locations.shape[-1]}.")      def decode_with_spans(self, token_ids: list[int]) -> tuple[str, list[tu...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ...tion_mask: Optional[torch.Tensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_outputs`

Occurrences: 6

Context: ...oder_input_ids *= decoder_start_token_id          decoder_outputs = self.language_model.decoder(             input_...

[View in documentation](modular_florence2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...        if decoder_input_ids is None:             decoder_start_token_id = self.config.text_config.decoder_start_token_id ...

[View in documentation](modular_florence2.py_docs.md)

### `depth_offset`

Occurrences: 4

Context: ...e, sum(config.depths) * 2, device="cpu")]         depth_offset = 0          convs = []         blocks = []      ...

[View in documentation](modular_florence2.py_docs.md)

### `dequantize`

Occurrences: 6

Context: ... be 2 or 4, got {locations.shape[-1]}.")      def dequantize(self, locations: "torch.Tensor", size: tuple[int,...

[View in documentation](modular_florence2.py_docs.md)

### `description_with_bboxes`

Occurrences: 5

Context: ...ILED_CAPTION>": "pure_text",             "<OD>": "description_with_bboxes",             "<DENSE_REGION_CAPTION>": "descript...

[View in documentation](modular_florence2.py_docs.md)

### `description_with_bboxes_or_polygons`

Occurrences: 4

Context: ...ons",             "<OPEN_VOCABULARY_DETECTION>": "description_with_bboxes_or_polygons",             "<REGION_TO_CATEGORY>": "pure_text"...

[View in documentation](modular_florence2.py_docs.md)

### `description_with_polygons`

Occurrences: 3

Context: ...labels": labels}         elif post_proc_type in ["description_with_polygons", "polygons"]:             polygons = [inst["poly...

[View in documentation](modular_florence2.py_docs.md)

### `dim_in`

Occurrences: 7

Context: ....__init__()          self.config = config         dim_in = config.embed_dim[stage_idx]          self.conv1...

[View in documentation](modular_florence2.py_docs.md)

### `dim_norm`

Occurrences: 2

Context: ...         padding=self.padding,         )          dim_norm = self.in_channels if self.pre_norm else self.emb...

[View in documentation](modular_florence2.py_docs.md)

### `dq_x`

Occurrences: 2

Context: ...    x, y = locations.split(1, dim=-1)             dq_x = (x + 0.5) * per_bin_w             dq_y = (y + 0...

[View in documentation](modular_florence2.py_docs.md)

### `dq_xmax`

Occurrences: 2

Context: ...   dq_ymin = (ymin + 0.5) * per_bin_h             dq_xmax = (xmax + 0.5) * per_bin_w             dq_ymax = ...

[View in documentation](modular_florence2.py_docs.md)

### `dq_xmin`

Occurrences: 2

Context: ...ax, ymax = locations.split(1, dim=-1)             dq_xmin = (xmin + 0.5) * per_bin_w             dq_ymin = ...

[View in documentation](modular_florence2.py_docs.md)

### `dq_y`

Occurrences: 2

Context: ...         dq_x = (x + 0.5) * per_bin_w             dq_y = (y + 0.5) * per_bin_h             return torch....

[View in documentation](modular_florence2.py_docs.md)

### `dq_ymax`

Occurrences: 2

Context: ...   dq_xmax = (xmax + 0.5) * per_bin_w             dq_ymax = (ymax + 0.5) * per_bin_h             return tor...

[View in documentation](modular_florence2.py_docs.md)

### `dq_ymin`

Occurrences: 2

Context: ...   dq_xmin = (xmin + 0.5) * per_bin_w             dq_ymin = (ymin + 0.5) * per_bin_h             dq_xmax = ...

[View in documentation](modular_florence2.py_docs.md)

### `drop_path_rate`

Occurrences: 17

Context: ...            The window size of the model.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_florence2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...PING, AutoConfig from ..bart.modeling_bart import eager_attention_forward, shift_tokens_right from ..beit.modeling_beit imp...

[View in documentation](modular_florence2.py_docs.md)

### `embed_dim`

Occurrences: 56

Context: ...ization before the patch embedding layer.         embed_dim (`Tuple[int]`, *optional*, defaults to `(128, 256...

[View in documentation](modular_florence2.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ...fig.vision_config.max_position_embeddings         embedding_dim = config.vision_config.embed_dim[-1]         self...

[View in documentation](modular_florence2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...der_hidden_states=encoder_outputs[0],             encoder_attention_mask=attention_mask,             past_key_values=past_...

[View in documentation](modular_florence2.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,             image_hid...

[View in documentation](modular_florence2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...ttention_mask=decoder_attention_mask,             encoder_hidden_states=encoder_outputs[0],             encoder_attention...

[View in documentation](modular_florence2.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modular_florence2.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ...beds: Optional[torch.FloatTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modular_florence2.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...    + sample                     + self.tokenizer.eos_token                 )                 expanded_image_...

[View in documentation](modular_florence2.py_docs.md)

### `expanded_image_prompts`

Occurrences: 3

Context: ...ith the expanded image token sequence             expanded_image_prompts = []             for sample in prompt_strings:   ...

[View in documentation](modular_florence2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_florence2.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ... (start, end) for each token.         """         filtered_tokens = self.tokenizer.convert_ids_to_tokens(token_ids,...

[View in documentation](modular_florence2.py_docs.md)

### `final_answer`

Occurrences: 8

Context: ...    if post_proc_type == "pure_text":             final_answer = parsed.replace("<s>", "").replace("</s>", "").s...

[View in documentation](modular_florence2.py_docs.md)

### `florence_vision`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "florence_vision"      def __init__(         self,         in_chan...

[View in documentation](modular_florence2.py_docs.md)

### `forward`

Occurrences: 12

Context: ...s, embedding_dim - (embedding_dim // 2))      def forward(self, pixel_values, pixel_mask=None):         hei...

[View in documentation](modular_florence2.py_docs.md)

### `from`

Occurrences: 29

Context: ...itations under the License. import math import re from collections.abc import Callable from dataclasses ...

[View in documentation](modular_florence2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...    >>> model = Florence2ForConditionalGeneration.from_pretrained("florence-community/Florence-2-large")         >>...

[View in documentation](modular_florence2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         projection_dim (`int`, *...

[View in documentation](modular_florence2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_length=100)       ...

[View in documentation](modular_florence2.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...a)      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=False, **kwargs):         ""...

[View in documentation](modular_florence2.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...         model_input_name: Optional[str],         generation_config,     ) -> dict[str, Any]:         # override to h...

[View in documentation](modular_florence2.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...return self.language_model.get_encoder()      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modular_florence2.py_docs.md)

### `get_encoder`

Occurrences: 4

Context: ...ionBackbone(config=config.vision_config)      def get_encoder(self):         return self.language_model.get_enc...

[View in documentation](modular_florence2.py_docs.md)

### `get_image_features`

Occurrences: 5

Context: ...return self.language_model.get_decoder()      def get_image_features(self, pixel_values: torch.Tensor, **kwargs):     ...

[View in documentation](modular_florence2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...eds is None:                 inputs_embeds = self.get_input_embeddings()(input_ids)              if pixel_values is not ...

[View in documentation](modular_florence2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class Florence2VisionConfig(PreTraine...

[View in documentation](modular_florence2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 4

Context: ....dtype)                 special_image_mask = self.get_placeholder_mask(                     input_ids, inputs_embeds=inp...

[View in documentation](modular_florence2.py_docs.md)

### `get_sinusoid_embeddings`

Occurrences: 2

Context: ...len, self.embed_dim))         sine, cosine = self.get_sinusoid_embeddings(             max_positions=self.max_seq_len,     ...

[View in documentation](modular_florence2.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ...ings(max_positions: int, embed_dim: int):         half_dim = embed_dim // 2         emb = math.log(10000) / ...

[View in documentation](modular_florence2.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...f.num_heads = config.num_heads[stage_idx]         head_dim = self.dim // self.num_heads         self.scale =...

[View in documentation](modular_florence2.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modular_florence2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s: torch.Tensor):         batch_size, num_tokens, hidden_size = hidden_states.shape          # Reshape for grou...

[View in documentation](modular_florence2.py_docs.md)

### `hidden_states`

Occurrences: 125

Context: ...m = nn.LayerNorm(dim_norm)      def forward(self, hidden_states: torch.Tensor):         if self.norm and self.pre...

[View in documentation](modular_florence2.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...self.vision_tower(pixel_values, **kwargs)         image_embeds = self.multi_modal_projector(image_features)     ...

[View in documentation](modular_florence2.py_docs.md)

### `image_features`

Occurrences: 28

Context: ...ingCosine1D(config=config)      def forward(self, image_features):         position_features = image_features + se...

[View in documentation](modular_florence2.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...2SeqModelOutput(Seq2SeqModelOutput):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_florence2.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ..._kwargs,             **kwargs,         )          image_inputs = {}         if images is not None:             i...

[View in documentation](modular_florence2.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_features...

[View in documentation](modular_florence2.py_docs.md)

### `image_position_embed`

Occurrences: 2

Context: ...ayerNorm(self.vision_projection_dim)         self.image_position_embed = Florence2VisionLearnedAbsolutePositionEmbedding...

[View in documentation](modular_florence2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor (`AutoImageProcessor`, *optional*):             T...

[View in documentation](modular_florence2.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](modular_florence2.py_docs.md)

### `image_proj_norm`

Occurrences: 2

Context: ...f.vision_projection_dim, bias=False)         self.image_proj_norm = nn.LayerNorm(self.vision_projection_dim)       ...

[View in documentation](modular_florence2.py_docs.md)

### `image_projection`

Occurrences: 2

Context: ... config.vision_config.projection_dim         self.image_projection = nn.Linear(self.vision_embedding_dim, self.visio...

[View in documentation](modular_florence2.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...          self.num_image_tokens = image_processor.image_seq_length         self.num_additional_image_tokens = num_ad...

[View in documentation](modular_florence2.py_docs.md)

### `image_size`

Occurrences: 36

Context: ...ration(self, text=None, sequence=None, task=None, image_size=None) -> dict[str, Any]:         """         Post...

[View in documentation](modular_florence2.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...names))      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](modular_florence2.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...ocessor_config, tokenizer=tokenizer)         self.image_token = tokenizer.image_token         self.image_token_...

[View in documentation](modular_florence2.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ... to initialize [`Florence2VisionConfig`].         image_token_id (`int`, *optional*, defaults to 51289):          ...

[View in documentation](modular_florence2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...modeling_outputs import...

[View in documentation](modular_florence2.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])          if text is None:             logger.w...

[View in documentation](modular_florence2.py_docs.md)

### `in_channels`

Occurrences: 8

Context: ...Config`] for more information.      Args:         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_florence2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_i...

[View in documentation](modular_florence2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...guration of the image position embedding.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_florence2.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](modular_florence2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...onConfig     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdpa = True     _supports...

[View in documentation](modular_florence2.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...     if task_token in prompt:                     input_text = prompt.replace(task_token, "").strip()         ...

[View in documentation](modular_florence2.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_florence2.py_docs.md)

### `inputs_tensor`

Occurrences: 3

Context: ...oder_kwargs_for_generation(         self,         inputs_tensor: torch.Tensor,         model_kwargs,         mode...

[View in documentation](modular_florence2.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...proj = nn.Linear(self.dim, self.dim)         self.is_causal = False      def forward(self, hidden_states: tor...

[View in documentation](modular_florence2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...e token index to encode the image prompt.         is_encoder_decoder (bool, optional, *optional*, defaults to `True`):...

[View in documentation](modular_florence2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_florence2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_available, logging from ..auto import CONFIG_MAPPING, AutoC...

[View in documentation](modular_florence2.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...channels,             self.embed_dim,             kernel_size=self.patch_size,             stride=self.stride, ...

[View in documentation](modular_florence2.py_docs.md)

### `language_model`

Occurrences: 5

Context: ...)      def get_encoder(self):         return self.language_model.get_encoder()      def get_decoder(self):        ...

[View in documentation](modular_florence2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...  return Florence2Seq2SeqModelOutput(             last_hidden_state=decoder_outputs.last_hidden_state,             pa...

[View in documentation](modular_florence2.py_docs.md)

### `len_seq`

Occurrences: 4

Context: ...eq_embeds: torch.Tensor) -> torch.Tensor:         len_seq = seq_embeds.size(1)         if len_seq > self.ma...

[View in documentation](modular_florence2.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ..._mapping = {}     _tied_weights_keys = {         "lm_head.weight": "model.language_model.shared.weight",   ...

[View in documentation](modular_florence2.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_florence2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_florence2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...el):     config_class = Florence2VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_florence2.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...  )                 inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)              ...

[View in documentation](modular_florence2.py_docs.md)

### `math`

Occurrences: 2

Context: ...sions and # limitations under the License. import math import re from collections.abc import Callable fr...

[View in documentation](modular_florence2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_length=100)         >>> processor.batch_decode(generate_...

[View in documentation](modular_florence2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...uration of the visual temporal embedding.         max_position_embeddings (`int`, *optional*, defaults to 50):             ...

[View in documentation](modular_florence2.py_docs.md)

### `max_positions`

Occurrences: 3

Context: ...osine = self.get_sinusoid_embeddings(             max_positions=self.max_seq_len,             embed_dim=self.embe...

[View in documentation](modular_florence2.py_docs.md)

### `max_seq_len`

Occurrences: 5

Context: ...= config.vision_config.embed_dim[-1]         self.max_seq_len = config.vision_config.max_temporal_embeddings   ...

[View in documentation](modular_florence2.py_docs.md)

### `max_temporal_embeddings`

Occurrences: 5

Context: ...   The dimension of the projection layer.         max_temporal_embeddings (`int`, *optional*, defaults to 100):            ...

[View in documentation](modular_florence2.py_docs.md)

### `mlp_ratio`

Occurrences: 6

Context: ... The dropout rate of the drop path layer.         mlp_ratio (`int`, *optional*, defaults to 4.0):            ...

[View in documentation](modular_florence2.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](modular_florence2.py_docs.md)

### `model_input_name`

Occurrences: 2

Context: ...nsor: torch.Tensor,         model_kwargs,         model_input_name: Optional[str],         generation_config,     ) ...

[View in documentation](modular_florence2.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](modular_florence2.py_docs.md)

### `model_kwargs`

Occurrences: 8

Context: ...elf,         inputs_tensor: torch.Tensor,         model_kwargs,         model_input_name: Optional[str],        ...

[View in documentation](modular_florence2.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "florence_vision"      def __init__(         se...

[View in documentation](modular_florence2.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...uto import CONFIG_MAPPING, AutoConfig from ..bart.modeling_bart import eager_attention_forward, shift_tokens_righ...

[View in documentation](modular_florence2.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ...attention_forward, shift_tokens_right from ..beit.modeling_beit import BeitDropPath from ..llama4.modeling_llama4...

[View in documentation](modular_florence2.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...deling_llama4 import Llama4VisionMLP from ..llava.modeling_llava import LlavaForConditionalGeneration, LlavaModel,...

[View in documentation](modular_florence2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...modeling_outputs import Seq2SeqLMOutput, Seq2SeqModelOutput from ....

[View in documentation](modular_florence2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...mport Seq2SeqLMOutput, Seq2SeqModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_florence2.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...xel_values, **kwargs)         image_embeds = self.multi_modal_projector(image_features)         return image_embeds      ...

[View in documentation](modular_florence2.py_docs.md)

### `num_additional_image_tokens`

Occurrences: 4

Context: ...       The tokenizer is a required input.         num_additional_image_tokens (`int`, *optional*, defaults to 0):             N...

[View in documentation](modular_florence2.py_docs.md)

### `num_groups`

Occurrences: 10

Context: ...           The number of attention heads.         num_groups (`Tuple[int]`, *optional*, defaults to `(4, 8, 16...

[View in documentation](modular_florence2.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...    The dimension of the embedding layer.         num_heads (`Tuple[int]`, *optional*, defaults to `(4, 8, 16...

[View in documentation](modular_florence2.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ....image_seq_length] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)              vision_data...

[View in documentation](modular_florence2.py_docs.md)

### `num_image_tokens`

Occurrences: 7

Context: ... in the region {input}?",         }          self.num_image_tokens = image_processor.image_seq_length         self.n...

[View in documentation](modular_florence2.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_florence2.py_docs.md)

### `num_pos`

Occurrences: 3

Context: ...rence2Config):         super().__init__()         num_pos = config.vision_config.max_position_embeddings   ...

[View in documentation](modular_florence2.py_docs.md)

### `num_stages`

Occurrences: 5

Context: ... self.num_groups = config.num_groups         self.num_stages = len(self.embed_dim)          if not (self.num_s...

[View in documentation](modular_florence2.py_docs.md)

### `num_tokens`

Occurrences: 4

Context: ...hidden_states: torch.Tensor):         batch_size, num_tokens, hidden_size = hidden_states.shape          # Res...

[View in documentation](modular_florence2.py_docs.md)

### `num_tokens_per_window`

Occurrences: 3

Context: ... V for each window         num_windows_per_batch, num_tokens_per_window, embed_dim = windowed_hidden_states.shape        ...

[View in documentation](modular_florence2.py_docs.md)

### `num_windows_per_batch`

Occurrences: 3

Context: ...       # Generate Q, K, V for each window         num_windows_per_batch, num_tokens_per_window, embed_dim = windowed_hidd...

[View in documentation](modular_florence2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch.nn as nn import torch.nn.funct...

[View in documentation](modular_florence2.py_docs.md)

### `output_attentions`

Occurrences: 16

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_florence2.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_florence2.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...fy at least one of `images` or `text`.")          output_kwargs = self._merge_kwargs(             Florence2Proces...

[View in documentation](modular_florence2.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modular_florence2.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...ape          # Pad the input if necessary         pad_left = pad_top = 0         pad_right = (self.window_si...

[View in documentation](modular_florence2.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ... necessary         pad_left = pad_top = 0         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modular_florence2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...                  labels, self.config.text_config.pad_token_id, self.config.text_config.decoder_start_token_id  ...

[View in documentation](modular_florence2.py_docs.md)

### `pad_top`

Occurrences: 2

Context: ...  # Pad the input if necessary         pad_left = pad_top = 0         pad_right = (self.window_size - width...

[View in documentation](modular_florence2.py_docs.md)

### `padded_height`

Occurrences: 4

Context: ...left, pad_right, pad_top, pad_bottom))         _, padded_height, padded_width, _ = hidden_states.shape          #...

[View in documentation](modular_florence2.py_docs.md)

### `padded_width`

Occurrences: 4

Context: ..., pad_top, pad_bottom))         _, padded_height, padded_width, _ = hidden_states.shape          # Partition inp...

[View in documentation](modular_florence2.py_docs.md)

### `parse_description_with_bboxes_from_text_and_spans`

Occurrences: 4

Context: ... cur_span[0] or span[0] >= cur_span[1])]      def parse_description_with_bboxes_from_text_and_spans(         self,         text: str,         image_s...

[View in documentation](modular_florence2.py_docs.md)

### `parse_description_with_polygons_from_text_and_spans`

Occurrences: 4

Context: ...pend(instance)          return instances      def parse_description_with_polygons_from_text_and_spans(         self,         text: str,         image_s...

[View in documentation](modular_florence2.py_docs.md)

### `parse_ocr_from_text_and_spans`

Occurrences: 2

Context: ....append(span)         return text, spans      def parse_ocr_from_text_and_spans(         self, text: str, pattern: Optional[str],...

[View in documentation](modular_florence2.py_docs.md)

### `parse_phrase_grounding_from_text_and_spans`

Occurrences: 2

Context: ...ntent.strip()})         return instances      def parse_phrase_grounding_from_text_and_spans(         self, text: str, image_size: tuple[int, ...

[View in documentation](modular_florence2.py_docs.md)

### `parse_task_config`

Occurrences: 5

Context: ...:         self.tokenizer = tokenizer         self.parse_task_config = config or {}         self.banned_grounding_toke...

[View in documentation](modular_florence2.py_docs.md)

### `parse_tasks`

Occurrences: 10

Context: ...e,             image_size=image_size,             parse_tasks=[post_proc_type],         )[post_proc_type]      ...

[View in documentation](modular_florence2.py_docs.md)

### `parsed_dict`

Occurrences: 10

Context: ...xt, _ = self.decode_with_spans(sequence)          parsed_dict = {"text": text}          tasks_to_parse = parse_...

[View in documentation](modular_florence2.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...Optional[list[torch.FloatTensor]] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_florence2.py_docs.md)

### `patch_padding`

Occurrences: 5

Context: ...           The patch stride of the image.         patch_padding (`Tuple[int]`, *optional*, defaults to `(3, 1, 1,...

[View in documentation](modular_florence2.py_docs.md)

### `patch_prenorm`

Occurrences: 5

Context: ...          The patch padding of the image.         patch_prenorm (`Tuple[bool]`, *optional*, defaults to `(False, ...

[View in documentation](modular_florence2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...1)`):             The depth of the model.         patch_size (`Tuple[int]`, *optional*, defaults to `(7, 3, 3,...

[View in documentation](modular_florence2.py_docs.md)

### `patch_stride`

Occurrences: 5

Context: ...             The patch size of the image.         patch_stride (`Tuple[int]`, *optional*, defaults to `(4, 2, 2,...

[View in documentation](modular_florence2.py_docs.md)

### `per_bin_h`

Occurrences: 8

Context: ... size         per_bin_w = size_w / bins_w         per_bin_h = size_h / bins_h          if locations.shape[-1]...

[View in documentation](modular_florence2.py_docs.md)

### `per_bin_w`

Occurrences: 8

Context: ...antize_bins         size_w, size_h = size         per_bin_w = size_w / bins_w         per_bin_h = size_h / bi...

[View in documentation](modular_florence2.py_docs.md)

### `phrase_grounding`

Occurrences: 5

Context: ...s",             "<CAPTION_TO_PHRASE_GROUNDING>": "phrase_grounding",             "<REFERRING_EXPRESSION_SEGMENTATION...

[View in documentation](modular_florence2.py_docs.md)

### `phrase_pattern`

Occurrences: 4

Context: ....replace("</s>", "").replace("<pad>", "")         phrase_pattern = r"([^<]+(?:<loc_\d+>){4,})"         phrases = r...

[View in documentation](modular_florence2.py_docs.md)

### `phrase_text`

Occurrences: 18

Context: ...><loc_(\d+)>"          instances = []         for phrase_text in phrases:             phrase_text = phrase_text...

[View in documentation](modular_florence2.py_docs.md)

### `phrase_text_strip`

Occurrences: 3

Context: ...]         for phrase_text in phrases:             phrase_text_strip = re.sub(r"^<loc_\d+>", "", phrase_text, count=1)...

[View in documentation](modular_florence2.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...g_dim // 2))      def forward(self, pixel_values, pixel_mask=None):         height, width = pixel_values.shape...

[View in documentation](modular_florence2.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](modular_florence2.py_docs.md)

### `poly_bins`

Occurrences: 9

Context: ...oly_str = poly_match.group(1)                     poly_bins = [int(m.group(1)) for m in re.finditer(r"<loc_(\...

[View in documentation](modular_florence2.py_docs.md)

### `poly_coords`

Occurrences: 2

Context: ...   poly_bins = poly_bins[:-1]                     poly_coords = (                         self.dequantize(torch...

[View in documentation](modular_florence2.py_docs.md)

### `poly_inst`

Occurrences: 2

Context: ...  poly_instances = [phrase_text]              for poly_inst in poly_instances:                 poly_matches =...

[View in documentation](modular_florence2.py_docs.md)

### `poly_instance_pattern`

Occurrences: 2

Context: ...box>|</box>|<bbox>|</bbox>|<loc_|<poly>)"         poly_instance_pattern = rf"{re.escape(polygon_start_token)}(.*?){re.esc...

[View in documentation](modular_florence2.py_docs.md)

### `poly_instances`

Occurrences: 3

Context: ...polygon_end_token in phrase_text:                 poly_instances = [m.group(1) for m in re.finditer(poly_instance_...

[View in documentation](modular_florence2.py_docs.md)

### `poly_match`

Occurrences: 2

Context: ...                polygons = []                 for poly_match in poly_matches:                     poly_str = p...

[View in documentation](modular_florence2.py_docs.md)

### `poly_matches`

Occurrences: 3

Context: ... for poly_inst in poly_instances:                 poly_matches = list(re.finditer(box_pattern, poly_inst))      ...

[View in documentation](modular_florence2.py_docs.md)

### `poly_str`

Occurrences: 2

Context: ...r poly_match in poly_matches:                     poly_str = poly_match.group(1)                     poly_bi...

[View in documentation](modular_florence2.py_docs.md)

### `polygon_end_token`

Occurrences: 6

Context: ...     polygon_start_token: str = "<poly>",         polygon_end_token: str = "</poly>",         with_box_at_start: bool...

[View in documentation](modular_florence2.py_docs.md)

### `polygon_sep_token`

Occurrences: 5

Context: ...        allow_empty_phrase: bool = False,         polygon_sep_token: str = "<sep>",         polygon_start_token: str ...

[View in documentation](modular_florence2.py_docs.md)

### `polygon_start_token`

Occurrences: 6

Context: ...        polygon_sep_token: str = "<sep>",         polygon_start_token: str = "<poly>",         polygon_end_token: str =...

[View in documentation](modular_florence2.py_docs.md)

### `polygons_labels`

Occurrences: 4

Context: ...labels = []             polygons = []             polygons_labels = []             for inst in parsed:             ...

[View in documentation](modular_florence2.py_docs.md)

### `pos_embeds`

Occurrences: 2

Context: ...ength {self.max_seq_len}, got {len_seq}")         pos_embeds = self.pos_idx_to_embed[0:len_seq, :]         ret...

[View in documentation](modular_florence2.py_docs.md)

### `pos_idx_to_embed`

Occurrences: 6

Context: ...fig.vision_config.max_temporal_embeddings         pos_idx_to_embed = torch.empty((self.max_seq_len, self.embed_dim))...

[View in documentation](modular_florence2.py_docs.md)

### `position_features`

Occurrences: 5

Context: ...)      def forward(self, image_features):         position_features = image_features + self.image_position_embed(imag...

[View in documentation](modular_florence2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def forward(self, hidden_states: torch.Ten...

[View in documentation](modular_florence2.py_docs.md)

### `post_proc_type`

Occurrences: 10

Context: ... must be provided for post-processing.")          post_proc_type = self.tasks_answer_post_processing_type.get(task...

[View in documentation](modular_florence2.py_docs.md)

### `post_process_generation`

Occurrences: 1

Context: ...al_tokens=skip_special_tokens, **kwargs)      def post_process_generation(self, text=None, sequence=None, task=None, image_...

[View in documentation](modular_florence2.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...    return MultiModalData(**vision_data)      def post_process_image_text_to_text(self, generated_outputs, skip_special_tokens=Fals...

[View in documentation](modular_florence2.py_docs.md)

### `post_processor`

Occurrences: 2

Context: ...essor_config = post_processor_config         self.post_processor = Florence2PostProcessor(config=post_processor_co...

[View in documentation](modular_florence2.py_docs.md)

### `post_processor_config`

Occurrences: 5

Context: ...tokens appended, no need to set this arg.         post_processor_config (`dict`,  *optional*, defaults to 0):            ...

[View in documentation](modular_florence2.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ...ng = config.patch_padding[stage_idx]         self.pre_norm = config.patch_prenorm[stage_idx]          self.c...

[View in documentation](modular_florence2.py_docs.md)

### `processing_llava`

Occurrences: 1

Context: ...on, LlavaModel, LlavaPreTrainedModel from ..llava.processing_llava import LlavaProcessorKwargs   if is_torch_availab...

[View in documentation](modular_florence2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import MultiModalData, ProcessorMixin, Unpack fro...

[View in documentation](modular_florence2.py_docs.md)

### `projection_dim`

Occurrences: 5

Context: ... `"silu"` and `"gelu_new"` are supported.         projection_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_florence2.py_docs.md)

### `prompt_strings`

Occurrences: 5

Context: ...t match number of texts ({len(text)}).")          prompt_strings = self._construct_prompts(text)          # Add im...

[View in documentation](modular_florence2.py_docs.md)

### `pure_text`

Occurrences: 11

Context: ...er_post_processing_type = {             "<OCR>": "pure_text",             "<OCR_WITH_REGION>": "ocr",        ...

[View in documentation](modular_florence2.py_docs.md)

### `q_xmax`

Occurrences: 2

Context: ...r_bin_h).floor().clamp(0, bins_h - 1)             q_xmax = (xmax / per_bin_w).floor().clamp(0, bins_w - 1)...

[View in documentation](modular_florence2.py_docs.md)

### `q_xmin`

Occurrences: 2

Context: ...ax, ymax = locations.split(1, dim=-1)             q_xmin = (xmin / per_bin_w).floor().clamp(0, bins_w - 1)...

[View in documentation](modular_florence2.py_docs.md)

### `q_ymax`

Occurrences: 2

Context: ...r_bin_w).floor().clamp(0, bins_w - 1)             q_ymax = (ymax / per_bin_h).floor().clamp(0, bins_h - 1)...

[View in documentation](modular_florence2.py_docs.md)

### `q_ymin`

Occurrences: 2

Context: ...r_bin_w).floor().clamp(0, bins_w - 1)             q_ymin = (ymin / per_bin_h).floor().clamp(0, bins_h - 1)...

[View in documentation](modular_florence2.py_docs.md)

### `qkv_bias`

Occurrences: 6

Context: ...Ratio of mlp hidden dim to embedding dim.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_florence2.py_docs.md)

### `quad_bins`

Occurrences: 2

Context: ...   for content, *quad_str in matches:             quad_bins = [int(i) for i in quad_str]             quad_box...

[View in documentation](modular_florence2.py_docs.md)

### `quad_box`

Occurrences: 7

Context: ...oc_type == "ocr":             quad_boxes = [inst["quad_box"] for inst in parsed]             labels = [inst[...

[View in documentation](modular_florence2.py_docs.md)

### `quad_boxes`

Occurrences: 3

Context: ...        elif post_proc_type == "ocr":             quad_boxes = [inst["quad_box"] for inst in parsed]          ...

[View in documentation](modular_florence2.py_docs.md)

### `quad_str`

Occurrences: 2

Context: ...width, height = image_size          for content, *quad_str in matches:             quad_bins = [int(i) for i...

[View in documentation](modular_florence2.py_docs.md)

### `quantize`

Occurrences: 1

Context: ...       self.quantize_bins = (1000, 1000)      def quantize(self, locations: "torch.Tensor", size: tuple[int,...

[View in documentation](modular_florence2.py_docs.md)

### `quantize_bins`

Occurrences: 3

Context: ...t(self.tokenizer.all_special_tokens)         self.quantize_bins = (1000, 1000)      def quantize(self, locations:...

[View in documentation](modular_florence2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...nal embeddings in a constant buffer.         self.register_buffer("pos_idx_to_embed", pos_idx_to_embed)      @stati...

[View in documentation](modular_florence2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_florence2.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_florence2.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_florence2.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 3

Context: ...text_kwargs"].pop("return_tensors", None)         return_mm_token_type_ids = output_kwargs["text_kwargs"].pop("return_mm_tok...

[View in documentation](modular_florence2.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](modular_florence2.py_docs.md)

### `row_embeddings`

Occurrences: 2

Context: ...= config.vision_config.embed_dim[-1]         self.row_embeddings = nn.Embedding(num_pos, embedding_dim // 2)      ...

[View in documentation](modular_florence2.py_docs.md)

### `seq_embeds`

Occurrences: 2

Context: ...h.sin(emb), torch.cos(emb)      def forward(self, seq_embeds: torch.Tensor) -> torch.Tensor:         len_seq =...

[View in documentation](modular_florence2.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 containing the token ids of the...

[View in documentation](modular_florence2.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...art.modeling_bart import eager_attention_forward, shift_tokens_right from ..beit.modeling_beit import BeitDropPath fro...

[View in documentation](modular_florence2.py_docs.md)

### `size_h`

Occurrences: 4

Context: ...ns_w, bins_h = self.quantize_bins         size_w, size_h = size         per_bin_w = size_w / bins_w       ...

[View in documentation](modular_florence2.py_docs.md)

### `size_w`

Occurrences: 4

Context: ...      bins_w, bins_h = self.quantize_bins         size_w, size_h = size         per_bin_w = size_w / bins_...

[View in documentation](modular_florence2.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...ocess_image_text_to_text(self, generated_outputs, skip_special_tokens=False, **kwargs):         """         Post-proces...

[View in documentation](modular_florence2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_florence2.py_docs.md)

### `spatial_block`

Occurrences: 2

Context: ...t,     ):         super().__init__()         self.spatial_block = Florence2VisionSpatialBlock(             config...

[View in documentation](modular_florence2.py_docs.md)

### `spatial_drop_path_rate`

Occurrences: 3

Context: ...nce2VisionConfig,         stage_idx: int,         spatial_drop_path_rate: float,         channel_drop_path_rate: float,   ...

[View in documentation](modular_florence2.py_docs.md)

### `spatial_image_features`

Occurrences: 2

Context: ...ures = visual_token_features.unsqueeze(1)         spatial_image_features = visual_token_features.mean(dim=2)         tempo...

[View in documentation](modular_florence2.py_docs.md)

### `special_image_mask`

Occurrences: 4

Context: ...beds.device, inputs_embeds.dtype)                 special_image_mask = self.get_placeholder_mask(                     ...

[View in documentation](modular_florence2.py_docs.md)

### `stage_idx`

Occurrences: 54

Context: ...def __init__(self, config: Florence2VisionConfig, stage_idx: int):         super().__init__(config)         s...

[View in documentation](modular_florence2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "florence2"     sub_configs = {         "text_config": AutoConfig,         "v...

[View in documentation](modular_florence2.py_docs.md)

### `sub_text`

Occurrences: 4

Context: ...token in self.all_special_tokens:                 sub_text = token             else:                 sub_tex...

[View in documentation](modular_florence2.py_docs.md)

### `task_prompt`

Occurrences: 4

Context: ... tasks without inputs             for task_token, task_prompt in self.task_prompts_without_inputs.items():     ...

[View in documentation](modular_florence2.py_docs.md)

### `task_prompts_with_input`

Occurrences: 2

Context: ...proposals in the image.",         }          self.task_prompts_with_input = {             "<CAPTION_TO_PHRASE_GROUNDING>": ...

[View in documentation](modular_florence2.py_docs.md)

### `task_prompts_without_inputs`

Occurrences: 2

Context: ...ION_PROPOSAL>": "bboxes",         }          self.task_prompts_without_inputs = {             "<OCR>": "What is the text in the...

[View in documentation](modular_florence2.py_docs.md)

### `task_token`

Occurrences: 7

Context: ... # Check for tasks without inputs             for task_token, task_prompt in self.task_prompts_without_inputs....

[View in documentation](modular_florence2.py_docs.md)

### `tasks_answer_post_processing_type`

Occurrences: 2

Context: ...ct] = None,         **kwargs,     ):         self.tasks_answer_post_processing_type = {             "<OCR>": "pure_text",            ...

[View in documentation](modular_florence2.py_docs.md)

### `tasks_to_parse`

Occurrences: 2

Context: ...e)          parsed_dict = {"text": text}          tasks_to_parse = parse_tasks or self.parse_task_config.keys()   ...

[View in documentation](modular_florence2.py_docs.md)

### `temporal_features`

Occurrences: 4

Context: ...ition_features.flatten(2).transpose(1, 2)         temporal_features = self.visual_temporal_embed(position_features[:,...

[View in documentation](modular_florence2.py_docs.md)

### `temporal_image_features`

Occurrences: 2

Context: ...tures = visual_token_features.mean(dim=2)         temporal_image_features = visual_token_features.mean(dim=1)         image...

[View in documentation](modular_florence2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**image_inputs, **text_inputs}, tensor_type=return_tensors)      def batch_decode(self, *args...

[View in documentation](modular_florence2.py_docs.md)

### `text_config`

Occurrences: 19

Context: ...Config`] for more information.      Args:         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_florence2.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(             prompt_strings, **o...

[View in documentation](modular_florence2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...truct and tokenize prompts         output_kwargs["text_kwargs"].pop("add_special_tokens", None)         return_...

[View in documentation](modular_florence2.py_docs.md)

### `text_pattern`

Occurrences: 4

Context: ...hrases = re.findall(phrase_pattern, text)         text_pattern = r"^\s*(.*?)(?=<od>|</od>|<box>|</box>|<bbox>|</...

[View in documentation](modular_florence2.py_docs.md)

### `token_ids`

Occurrences: 3

Context: ...ns.shape[-1]}.")      def decode_with_spans(self, token_ids: list[int]) -> tuple[str, list[tuple[int, int]]]:...

[View in documentation](modular_florence2.py_docs.md)

### `token_spans`

Occurrences: 2

Context: ...ed_token_indices(self, cur_span: tuple[int, int], token_spans: list[tuple[int, int]]) -> list[int]:         ret...

[View in documentation](modular_florence2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...rt MultiModalData, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_florence2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            Florence2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_florence2.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](modular_florence2.py_docs.md)

### `torch`

Occurrences: 88

Context: ...t Any, Optional, Union  import numpy as np import torch.nn as nn import torch.nn.functional as F  from .....

[View in documentation](modular_florence2.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...t Any, Optional, Union  import numpy as np import torch.nn as nn import torch.nn.functional as F  from ...ac...

[View in documentation](modular_florence2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...  import numpy as np import torch.nn as nn import torch.nn.functional as F  from ...activations import ACT2FN from ...c...

[View in documentation](modular_florence2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...atrices.     Example:      ```python     >>> from transformers import Florence2VisionConfig, Florence2VisionMode...

[View in documentation](modular_florence2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     Example...

[View in documentation](modular_florence2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modular_florence2.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_florence2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if encoder_outputs is None:             ...

[View in documentation](modular_florence2.py_docs.md)

### `vision_config`

Occurrences: 20

Context: ...ptions used to initialize [`AutoConfig`].         vision_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_florence2.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](modular_florence2.py_docs.md)

### `vision_embedding_dim`

Occurrences: 2

Context: ...2Config):         super().__init__()         self.vision_embedding_dim = config.vision_config.embed_dim[-1]         self...

[View in documentation](modular_florence2.py_docs.md)

### `vision_projection_dim`

Occurrences: 3

Context: ...= config.vision_config.embed_dim[-1]         self.vision_projection_dim = config.vision_config.projection_dim         sel...

[View in documentation](modular_florence2.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.vision_tower = Florence2VisionBackbone(config=config.vision_co...

[View in documentation](modular_florence2.py_docs.md)

### `visual_temporal_embed`

Occurrences: 2

Context: ...tePositionEmbedding2D(config=config)         self.visual_temporal_embed = Florence2VisionPositionalEmbeddingCosine1D(conf...

[View in documentation](modular_florence2.py_docs.md)

### `visual_token_features`

Occurrences: 5

Context: ...features = temporal_features.unsqueeze(1)         visual_token_features = position_features + temporal_features         v...

[View in documentation](modular_florence2.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modular_florence2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...s"])          if text is None:             logger.warning_once("You are using Florence-2 without a text prefix."...

[View in documentation](modular_florence2.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modular_florence2.py_docs.md)

### `window_attn`

Occurrences: 2

Context: ...yerNorm(config.embed_dim[stage_idx])         self.window_attn = Florence2VisionWindowAttention(config=config, s...

[View in documentation](modular_florence2.py_docs.md)

### `window_size`

Occurrences: 24

Context: ... 32)`):             The number of groups.         window_size (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_florence2.py_docs.md)

### `windowed_hidden_states`

Occurrences: 13

Context: ...ow_size,             embed_dim,         )         windowed_hidden_states = hidden_states.permute(0, 1, 3, 2, 4, 5).contigu...

[View in documentation](modular_florence2.py_docs.md)

### `with_box_at_start`

Occurrences: 3

Context: ...      polygon_end_token: str = "</poly>",         with_box_at_start: bool = False,     ) -> list[dict[str, Any]]:    ...

[View in documentation](modular_florence2.py_docs.md)

### `x_coords`

Occurrences: 3

Context: ...           if area_threshold > 0:                 x_coords = quad_box[0::2]                 y_coords = quad_...

[View in documentation](modular_florence2.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modular_florence2.py_docs.md)

### `y_coords`

Occurrences: 3

Context: ...        x_coords = quad_box[0::2]                 y_coords = quad_box[1::2]                 # Apply the Shoe...

[View in documentation](modular_florence2.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modular_florence2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](modular_florence2.py_docs.md)

