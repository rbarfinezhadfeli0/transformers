# Keywords: test_auto_docstring.py

**File**: `tests/utils/test_auto_docstring.py`
**Keywords extracted**: 104

---

## Keyword Index

### `AutoDocstringTest`

Occurrences: 1

Context: ...t\n                  initialization.\n"""   class AutoDocstringTest(unittest.TestCase):     pass     # def test_model...

[View in documentation](test_auto_docstring.py_docs.md)

### `AutoTokenizer`

Occurrences: 9

Context: ...\n                Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and\n      ...

[View in documentation](test_auto_docstring.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...rns:\n            [`transformers.modeling_outputs.BaseModelOutputWithPast`] or `tuple(torch.FloatTensor)`: A [`transformers...

[View in documentation](test_auto_docstring.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...     `<class \'transformers.image_processing_base.BatchFeature\'>`:\n                - **data** (`dict`) -- Dict...

[View in documentation](test_auto_docstring.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ...tensors.\n    data_format (`Optional[~image_utils.ChannelDimension]`, defaults to `ChannelDimension.FIRST`):\n      ...

[View in documentation](test_auto_docstring.py_docs.md)

### `FlashAttentionKwrargs`

Occurrences: 2

Context: ...nput_ids (some):     #         flash_attn_kwargs (FlashAttentionKwrargs):     #             parameters that are completel...

[View in documentation](test_auto_docstring.py_docs.md)

### `FloatTensor`

Occurrences: 38

Context: ...he);\n                    - Tuple of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple ha...

[View in documentation](test_auto_docstring.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_auto_docstring.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ... int.\n    resample (`Union[PILImageResampling, F.InterpolationMode, NoneType]`, defaults to `2`):\n        Resamplin...

[View in documentation](test_auto_docstring.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...       elements depending on the configuration ([`LlamaConfig`]) and inputs.\n\n            - **loss** (`torch....

[View in documentation](test_auto_docstring.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...    heads.\n"""  LLAMA_DECODER = """        The [`LlamaDecoderLayer`] forward method, overrides the `__call__` specia...

[View in documentation](test_auto_docstring.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 8

Context: ...OR_SEQUENCE_CLASSIFICATION_DOC = """        The [`LlamaForSequenceClassification`] forward method, overrides the `__call__` specia...

[View in documentation](test_auto_docstring.py_docs.md)

### `LlamaModel`

Occurrences: 3

Context: ... ```"""  LLAMA_MODEL_DOCSTRING = """        The [`LlamaModel`] forward method, overrides the `__call__` specia...

[View in documentation](test_auto_docstring.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...    Args:\n            input_ids (`Optional[torch.LongTensor]`)of shape `(batch_size, sequence_length)`):\n   ...

[View in documentation](test_auto_docstring.py_docs.md)

### `MyModel`

Occurrences: 2

Context: ...   """      #     @auto_docstring     #     class MyModel:     #         @auto_docstring     #         def ...

[View in documentation](test_auto_docstring.py_docs.md)

### `NoneType`

Occurrences: 18

Context: ... (`Union[PILImageResampling, F.InterpolationMode, NoneType]`, defaults to `2`):\n        Resampling filter t...

[View in documentation](test_auto_docstring.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and\n                [`PreTrainedTokeniz...

[View in documentation](test_auto_docstring.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...sor_type here to convert the lists of integers in PyTorch/Numpy Tensors at\n                  initializatio...

[View in documentation](test_auto_docstring.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 2

Context: ...rns:\n            [`transformers.modeling_outputs.SequenceClassifierOutputWithPast`] or `tuple(torch.FloatTensor)`: A [`transformers...

[View in documentation](test_auto_docstring.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).\n            - **past_key_values** (`tuple(tupl...

[View in documentation](test_auto_docstring.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ....\n    return_tensors (`Union[str, ~utils.generic.TensorType, NoneType]`, defaults to `None`):\n        Return...

[View in documentation](test_auto_docstring.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lization.\n"""   class AutoDocstringTest(unittest.TestCase):     pass     # def test_modeling_docstring(self...

[View in documentation](test_auto_docstring.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...:     #         @auto_docstring     #         def __init__(input_ids, flash_attn_kwargs=None, another_warg=T...

[View in documentation](test_auto_docstring.py_docs.md)

### `and_another_on`

Occurrences: 3

Context: ...other_warg (something): should pass     #         and_another_on (this time):     #             I want     #      ...

[View in documentation](test_auto_docstring.py_docs.md)

### `another_warg`

Occurrences: 3

Context: ...optional and that should be passed.     #         another_warg (something): should pass     #         and_anothe...

[View in documentation](test_auto_docstring.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...e input IDs?](../glossary#input-ids)\n            attention_mask (`Optional[torch.Tensor]`) of shape `(batch_size,...

[View in documentation](test_auto_docstring.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...>> import     #     ```     #     """      #     @auto_docstring     #     class MyModel:     #         @auto_docs...

[View in documentation](test_auto_docstring.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ....input_ids, max_length=30)\n        >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](test_auto_docstring.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...nput_ids (`Optional[torch.LongTensor]`)of shape `(batch_size, sequence_length)`):\n                Indices of ...

[View in documentation](test_auto_docstring.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...rs for\n                more detail.\n            cache_position (`Optional[torch.LongTensor]`):\n                ...

[View in documentation](test_auto_docstring.py_docs.md)

### `cache_utils`

Occurrences: 7

Context: ...ion-ids)\n            past_key_values (`Optional[~cache_utils.Cache]`):\n                Pre-computed hidden-st...

[View in documentation](test_auto_docstring.py_docs.md)

### `center_crop`

Occurrences: 3

Context: ...n        Size of the output image after applying `center_crop`.\n    do_rescale (`Optional[bool]`, defaults to ...

[View in documentation](test_auto_docstring.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...from the input image. Can be one of:\n        - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](test_auto_docstring.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...num_channels, height, width) format.\n        - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](test_auto_docstring.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]\n        "Hey, are you conscious? Can y...

[View in documentation](test_auto_docstring.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...:\n        Whether to center crop the image.\n    crop_size (`Optional[dict[str, int]]`, defaults to `None`):...

[View in documentation](test_auto_docstring.py_docs.md)

### `data_format`

Occurrences: 3

Context: ...to `pt, otherwise returns a list of tensors.\n    data_format (`Optional[~image_utils.ChannelDimension]`, defau...

[View in documentation](test_auto_docstring.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...s the maximum input dimensions to the model.\n    default_to_square (`Optional[bool]`, defaults to `True`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...s an effect if `do_resize` is set to `True`.\n    do_center_crop (`Optional[bool]`, defaults to `None`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...if `do_normalize` is set to\n        `True`.\n    do_convert_rgb (`Optional[bool]`, defaults to `None`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `do_normalize`

Occurrences: 9

Context: ...e image by if `do_rescale` is set to `True`.\n    do_normalize (`Optional[bool]`, defaults to `True`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `do_pan_and_scan`

Occurrences: 3

Context: ...he device is inferred from the input images.\n    do_pan_and_scan (`Optional[bool]`, defaults to `None`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `do_rescale`

Occurrences: 8

Context: ...e output image after applying `center_crop`.\n    do_rescale (`Optional[bool]`, defaults to `True`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ... fast Gemma3 image processor.\n\nParameters:\n    do_resize (`Optional[bool]`, defaults to `True`):\n        ...

[View in documentation](test_auto_docstring.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)            attention_mask (`Optional[torch.Tenso...

[View in documentation](test_auto_docstring.py_docs.md)

### `embed_size_per_head`

Occurrences: 7

Context: ...  shape `(batch_size, num_heads, sequence_length, embed_size_per_head)`). This is also known as the legacy\n           ...

[View in documentation](test_auto_docstring.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ... of shape `(batch_size, num_heads,\n              encoder_sequence_length, embed_size_per_head)`.\n\n              Contains...

[View in documentation](test_auto_docstring.py_docs.md)

### `flash_attn_kwargs`

Occurrences: 3

Context: ...gs:     #         input_ids (some):     #         flash_attn_kwargs (FlashAttentionKwrargs):     #             parame...

[View in documentation](test_auto_docstring.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...rCausalLM\n\n        >>> model = LlamaForCausalLM.from_pretrained("meta-llama/Llama-2-7b-hf")\n        >>> tokenize...

[View in documentation](test_auto_docstring.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...sors="pt")\n\n        >>> # Generate\n        >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](test_auto_docstring.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...tional embeddings of shape `(batch_size, seq_len, head_dim)`,\n                with `head_dim` being the emb...

[View in documentation](test_auto_docstring.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ch layer) of shape `(batch_size, sequence_length, hidden_size)`.\n\n              Hidden-states of the model at...

[View in documentation](test_auto_docstring.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors for\n                more...

[View in documentation](test_auto_docstring.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...`):\n        Whether to normalize the image.\n    image_mean (`Union[float, list[float], NoneType]`, defaults ...

[View in documentation](test_auto_docstring.py_docs.md)

### `image_processing_base`

Occurrences: 2

Context: ...     Returns:\n            `<class \'transformers.image_processing_base.BatchFeature\'>`:\n                - **data** (`d...

[View in documentation](test_auto_docstring.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...n effect if `do_normalize` is set to `True`.\n    image_std (`Union[float, list[float], NoneType]`, defaults ...

[View in documentation](test_auto_docstring.py_docs.md)

### `image_utils`

Occurrences: 6

Context: ...s a list of tensors.\n    data_format (`Optional[~image_utils.ChannelDimension]`, defaults to `ChannelDimension...

[View in documentation](test_auto_docstring.py_docs.md)

### `input_data_format`

Occurrences: 3

Context: ...dded for compatibility with slow processors.\n    input_data_format (`Union[str, ~image_utils.ChannelDimension, NoneT...

[View in documentation](test_auto_docstring.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ....\n\n        </Tip>\n\n        Args:\n            input_ids (`Optional[torch.LongTensor]`)of shape `(batch_si...

[View in documentation](test_auto_docstring.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ape `(batch_size, sequence_length)`.\n            inputs_embeds (`Optional[torch.FloatTensor]`):\n               ...

[View in documentation](test_auto_docstring.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ..._head)`) and optionally if\n              `config.is_encoder_decoder=True` 2 additional tensors of shape `(batch_size,...

[View in documentation](test_auto_docstring.py_docs.md)

### `kv_cache`

Occurrences: 3

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache);\n                    - Tuple of `tuple(torch.Fl...

[View in documentation](test_auto_docstring.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ... ([`LlamaConfig`]) and inputs.\n\n            - **last_hidden_state** (`torch.FloatTensor` of shape `(batch_size, seq...

[View in documentation](test_auto_docstring.py_docs.md)

### `llama_docstring`

Occurrences: 2

Context: ...   # def test_modeling_docstring(self):     #     llama_docstring = "        Args:\n            images (`Union[PIL....

[View in documentation](test_auto_docstring.py_docs.md)

### `logits_to_keep`

Occurrences: 2

Context: ...       the complete sequence length.\n            logits_to_keep (`Union[int, torch.Tensor]`, defaults to `0`):\n ...

[View in documentation](test_auto_docstring.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)\n        >>> tokenizer.batch_decode(generate_...

[View in documentation](test_auto_docstring.py_docs.md)

### `modeling_outputs`

Occurrences: 6

Context: ....\n\n        Returns:\n            [`transformers.modeling_outputs.CausalLMOutputWithPast`] or `tuple(torch.FloatTen...

[View in documentation](test_auto_docstring.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...trained("meta-llama/Llama-2-7b-hf", problem_type="multi_label_classification")\n\n        >>> inputs = tokenizer("Hello, my do...

[View in documentation](test_auto_docstring.py_docs.md)

### `n_layers`

Occurrences: 6

Context: ...e of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple having 2 tensors of\n          ...

[View in documentation](test_auto_docstring.py_docs.md)

### `n_positions`

Occurrences: 4

Context: ...ion embeddings. Selected in the range `[0, config.n_positions - 1]`.\n\n                [What are position IDs?...

[View in documentation](test_auto_docstring.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...", return_tensors="pt")\n\n        >>> with torch.no_grad():\n        ...     logits = model(**inputs).logi...

[View in documentation](test_auto_docstring.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.\n        - `"channels_las...

[View in documentation](test_auto_docstring.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...nal.one_hot(predicted_class_ids[None, :].clone(), num_classes=num_labels), dim=1\n        ... ).to(torch.float)...

[View in documentation](test_auto_docstring.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...nsors of\n                    shape `(batch_size, num_heads, sequence_length, embed_size_per_head)`). This is...

[View in documentation](test_auto_docstring.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...es should be in `[0, ...,\n                config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](test_auto_docstring.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...= torch.sum(\n        ...     torch.nn.functional.one_hot(predicted_class_ids[None, :].clone(), num_classes...

[View in documentation](test_auto_docstring.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ...n                `past_key_values`).\n            output_attentions (`Optional[bool]`):\n                Whether or n...

[View in documentation](test_auto_docstring.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...            tensors for more detail.\n            output_hidden_states (`Optional[bool]`):\n                Whether or n...

[View in documentation](test_auto_docstring.py_docs.md)

### `pan_and_scan`

Occurrences: 3

Context: ..., defaults to `None`):\n        Whether to apply `pan_and_scan` to images.\n    pan_and_scan_min_crop_size (`Opt...

[View in documentation](test_auto_docstring.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 3

Context: ...  Minimum size of each crop in pan and scan.\n    pan_and_scan_max_num_crops (`Optional[int]`, defaults to `None`):\n        M...

[View in documentation](test_auto_docstring.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 3

Context: ...  Whether to apply `pan_and_scan` to images.\n    pan_and_scan_min_crop_size (`Optional[int]`, defaults to `None`):\n        M...

[View in documentation](test_auto_docstring.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 3

Context: ...m number of crops per image in pan and scan.\n    pan_and_scan_min_ratio_to_activate (`Optional[float]`, defaults to `None`):\n       ...

[View in documentation](test_auto_docstring.py_docs.md)

### `past_key_values`

Occurrences: 29

Context: ...tion IDs?](../glossary#position-ids)\n            past_key_values (`Optional[~cache_utils.Cache]`):\n              ...

[View in documentation](test_auto_docstring.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...arrays/tensors returned by the __call__ method (\'pixel_values\', etc.).\n                - **tensor_type** (`Un...

[View in documentation](test_auto_docstring.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...       the complete sequence length.\n            position_embeddings (`Optional[Tuple[torch.Tensor, torch.Tensor]]`):\...

[View in documentation](test_auto_docstring.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ... masks?](../glossary#attention-mask)\n            position_ids (`Optional[torch.LongTensor]`):\n                ...

[View in documentation](test_auto_docstring.py_docs.md)

### `predicted_class_id`

Occurrences: 2

Context: ...   logits = model(**inputs).logits\n\n        >>> predicted_class_id = logits.argmax().item()\n        >>> model.confi...

[View in documentation](test_auto_docstring.py_docs.md)

### `predicted_class_ids`

Occurrences: 2

Context: ...   logits = model(**inputs).logits\n\n        >>> predicted_class_ids = torch.arange(0, logits.shape[-1])[torch.sigmoid...

[View in documentation](test_auto_docstring.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...ation.from_pretrained("meta-llama/Llama-2-7b-hf", problem_type="multi_label_classification")\n\n        >>> inpu...

[View in documentation](test_auto_docstring.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...ue`):\n        Whether to rescale the image.\n    rescale_factor (`Union[int, float, NoneType]`, defaults to `0.00...

[View in documentation](test_auto_docstring.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ... a tuple of\n            `torch.FloatTensor` (if `return_dict=False` is passed or when `config.return_dict=Fals...

[View in documentation](test_auto_docstring.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...k to me?"\n        >>> inputs = tokenizer(prompt, return_tensors="pt")\n\n        >>> # Generate\n        >>> gene...

[View in documentation](test_auto_docstring.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...ch.Tensor`): input to the layer of shape `(batch, seq_len, embed_dim)            attention_mask (`Optional[...

[View in documentation](test_auto_docstring.py_docs.md)

### `sequence_length`

Occurrences: 28

Context: ...ptional[torch.LongTensor]`)of shape `(batch_size, sequence_length)`):\n                Indices of input sequence to...

[View in documentation](test_auto_docstring.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...n        >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]\n   ...

[View in documentation](test_auto_docstring.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...od (\'pixel_values\', etc.).\n                - **tensor_type** (`Union[None, str, TensorType]`, *optional*) --...

[View in documentation](test_auto_docstring.py_docs.md)

### `test_auto_doc`

Occurrences: 1

Context: ...ImageProcessorFast.preprocess.__doc__)      # def test_auto_doc(self):     #     COOL_CLASS_DOC = """     #     A...

[View in documentation](test_auto_docstring.py_docs.md)

### `test_fast_image_processor_docstring`

Occurrences: 1

Context: ...equenceClassification.forward.__doc__)      # def test_fast_image_processor_docstring(self):     #     self.assertEqual(GEMMA3_IMAGE_PR...

[View in documentation](test_auto_docstring.py_docs.md)

### `test_modeling_docstring`

Occurrences: 1

Context: ...stringTest(unittest.TestCase):     pass     # def test_modeling_docstring(self):     #     llama_docstring = "        Args:...

[View in documentation](test_auto_docstring.py_docs.md)

### `torch`

Occurrences: 76

Context: ...\n        Args:\n            input_ids (`Optional[torch.LongTensor]`)of shape `(batch_size, sequence_leng...

[View in documentation](test_auto_docstring.py_docs.md)

### `transformers`

Occurrences: 14

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache);\n                    - Tuple of `tu...

[View in documentation](test_auto_docstring.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest   LLAMA_CLM_FORWARD = """        The [`LlamaForCa...

[View in documentation](test_auto_docstring.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ... the model at a previous stage of decoding, when `use_cache=True` or `config.use_cache=True`.\n\n            ...

[View in documentation](test_auto_docstring.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...ld either be in `[0, ...,\n                config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](test_auto_docstring.py_docs.md)

