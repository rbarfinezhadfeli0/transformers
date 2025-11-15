# Keywords: executorch.py

**File**: `src/transformers/integrations/executorch.py`
**Keywords extracted**: 177

---

## Keyword Index

### `AssertionError`

Occurrences: 7

Context: ...no error is raised).          Raises:             AssertionError: If the pretrained model does not have caching en...

[View in documentation](executorch.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 1

Context: ...         # Returned the `last_hidden_state` from `BaseModelOutputWithPast`             return outs.last_hidden_state      @...

[View in documentation](executorch.py_docs.md)

### `DynamicCache`

Occurrences: 14

Context: ...al  import torch  from ..cache_utils import (     DynamicCache,     DynamicLayer,     DynamicSlidingWindowLayer,...

[View in documentation](executorch.py_docs.md)

### `DynamicLayer`

Occurrences: 2

Context: ...from ..cache_utils import (     DynamicCache,     DynamicLayer,     DynamicSlidingWindowLayer,     EncoderDecode...

[View in documentation](executorch.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 2

Context: ... import (     DynamicCache,     DynamicLayer,     DynamicSlidingWindowLayer,     EncoderDecoderCache,     StaticCache, ) from...

[View in documentation](executorch.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ... DynamicLayer,     DynamicSlidingWindowLayer,     EncoderDecoderCache,     StaticCache, ) from ..generation.configurati...

[View in documentation](executorch.py_docs.md)

### `ExecuTorch`

Occurrences: 15

Context: ...g Vision-Language Models (VLMs) like SmolVLM2 for ExecuTorch.      This class handles the export of three main...

[View in documentation](executorch.py_docs.md)

### `ExportedProgram`

Occurrences: 8

Context: ...ict: Optional[bool] = None,     ) -> torch.export.ExportedProgram:         """         Export the wrapped module us...

[View in documentation](executorch.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...e, ) from ..generation.configuration_utils import GenerationConfig from ..modeling_utils import PreTrainedModel from...

[View in documentation](executorch.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...is_torch_greater_or_equal_than_2_3:         raise ImportError("torch >= 2.3 is required.")      import torch.ex...

[View in documentation](executorch.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.Te...

[View in documentation](executorch.py_docs.md)

### `Optional`

Occurrences: 48

Context: ...r the License.  import logging from typing import Optional  import torch  from ..cache_utils import (     Dy...

[View in documentation](executorch.py_docs.md)

### `PreTrainedModel`

Occurrences: 15

Context: ...ort GenerationConfig from ..modeling_utils import PreTrainedModel from ..pytorch_utils import (     is_torch_greate...

[View in documentation](executorch.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...Layer)) for layer in cache.layers):         raise RuntimeError("This pytree flattening function should only be a...

[View in documentation](executorch.py_docs.md)

### `Seq2SeqLMDecoderExportableModuleWithStaticCache`

Occurrences: 2

Context: ...er(input_ids=input_ids).last_hidden_state   class Seq2SeqLMDecoderExportableModuleWithStaticCache(torch.nn.Module):     """     A wrapper module de...

[View in documentation](executorch.py_docs.md)

### `Seq2SeqLMEncoderExportableModule`

Occurrences: 2

Context: ...        )         return exported_program   class Seq2SeqLMEncoderExportableModule(torch.nn.Module):     """     A wrapper module de...

[View in documentation](executorch.py_docs.md)

### `Seq2SeqLMExportableModule`

Occurrences: 1

Context: ...ead(outputs[0])          return lm_logits   class Seq2SeqLMExportableModule(torch.nn.Module):     def __init__(         self,...

[View in documentation](executorch.py_docs.md)

### `StaticCache`

Occurrences: 9

Context: ...cSlidingWindowLayer,     EncoderDecoderCache,     StaticCache, ) from ..generation.configuration_utils import G...

[View in documentation](executorch.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 3

Context: ...le wrapper         self.exportable_text_decoder = TorchExportableModuleForDecoderOnlyLM(model=self.text_decoder)          # Use the exist...

[View in documentation](executorch.py_docs.md)

### `TorchExportableModuleForVLM`

Occurrences: 1

Context: ...    is_torch_greater_or_equal_than_2_6, )   class TorchExportableModuleForVLM:     """     A wrapper class for exporting Vision...

[View in documentation](executorch.py_docs.md)

### `TorchExportableModuleWithHybridCache`

Occurrences: 2

Context: ...dow", None) is not None:             self.model = TorchExportableModuleWithHybridCache(model, batch_size, max_cache_len, device)        ...

[View in documentation](executorch.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 4

Context: ...e config."             )             self.model = TorchExportableModuleWithStaticCache(model, batch_size, max_cache_len, device)      de...

[View in documentation](executorch.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...ained model to wrap.          Raises:             ValueError: If the model is configured with a unsupported ca...

[View in documentation](executorch.py_docs.md)

### `__init__`

Occurrences: 13

Context: ...combined visual and text tokens)     """      def __init__(self, model, max_batch_size: int = 1, max_cache_l...

[View in documentation](executorch.py_docs.md)

### `_export_decoder`

Occurrences: 2

Context: ...      )          return exported_encoder      def _export_decoder(self, decoder_input_ids, encoder_hidden_states, c...

[View in documentation](executorch.py_docs.md)

### `_export_encoder`

Occurrences: 2

Context: ...one         self.exported_decoder = None      def _export_encoder(self, encoder_input_ids):         wrapped_encoder...

[View in documentation](executorch.py_docs.md)

### `_get_cache_dict`

Occurrences: 4

Context: ... dynamic_cache: torch.utils._pytree._dict_flatten(_get_cache_dict(dynamic_cache)),             _unflatten_dynamic_c...

[View in documentation](executorch.py_docs.md)

### `_unflatten_dynamic_cache`

Occurrences: 2

Context: ...tten(_get_cache_dict(dynamic_cache)),             _unflatten_dynamic_cache,             serialized_type_name=f"{DynamicCache...

[View in documentation](executorch.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...       cache_position=cache_position,             attention_mask=None,             past_key_values=past_key_values...

[View in documentation](executorch.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...inputs_embeds.")          if hasattr(self.model, "base_model_prefix"):             base = getattr(self.model, self.mo...

[View in documentation](executorch.py_docs.md)

### `batch_size`

Occurrences: 36

Context: ...r.eval()          # Vision encoder output shape: [batch_size, num_patches, vision_hidden_size]         vision_...

[View in documentation](executorch.py_docs.md)

### `buffer_name`

Occurrences: 2

Context: ...h = prompt_token_len + max_new_tokens         for buffer_name, buffer in exported_program.named_buffers():     ...

[View in documentation](executorch.py_docs.md)

### `cache_config`

Occurrences: 26

Context: ...an be found                 in `generation_config.cache_config` and otherwise we raise a ValueError.            ...

[View in documentation](executorch.py_docs.md)

### `cache_implementation`

Occurrences: 5

Context: ...rue`."             )         if generation_config.cache_implementation != "static":             raise AssertionError(   ...

[View in documentation](executorch.py_docs.md)

### `cache_position`

Occurrences: 50

Context: ....zeros((1, seq_length), dtype=torch.long)         cache_position = torch.arange(seq_length, dtype=torch.long)     ...

[View in documentation](executorch.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...from typing import Optional  import torch  from ..cache_utils import (     DynamicCache,     DynamicLayer,     ...

[View in documentation](executorch.py_docs.md)

### `combined`

Occurrences: 1

Context: ...ace)         3. Text decoder (generates text from combined visual and text tokens)     """      def __init__...

[View in documentation](executorch.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ecoderCache,     StaticCache, ) from ..generation.configuration_utils import GenerationConfig from ..modeling_utils imp...

[View in documentation](executorch.py_docs.md)

### `convert_and_export_with_cache`

Occurrences: 3

Context: ...fy the export         return outputs.logits   def convert_and_export_with_cache(     model: PreTrainedModel,     example_input_id...

[View in documentation](executorch.py_docs.md)

### `cumulative_probs`

Occurrences: 2

Context: ...sort(logits, descending=True)                     cumulative_probs = torch.cumsum(torch.softmax(sorted_logits, dim=-...

[View in documentation](executorch.py_docs.md)

### `curr_cache_position`

Occurrences: 4

Context: ...r_input_ids = input_ids[:, i : i + 1]             curr_cache_position = torch.tensor([curr_position], dtype=torch.long,...

[View in documentation](executorch.py_docs.md)

### `curr_input_ids`

Occurrences: 4

Context: ...        # Process one token at a time             curr_input_ids = input_ids[:, i : i + 1]             curr_cache_...

[View in documentation](executorch.py_docs.md)

### `curr_position`

Occurrences: 5

Context: ...        # Process the prompt tokens first         curr_position = 0         for i in range(input_ids.shape[1]):  ...

[View in documentation](executorch.py_docs.md)

### `current_token`

Occurrences: 5

Context: ...d(prompt_token_ids[0][input_pos].item())          current_token = torch.argmax(result[:, -1, :], dim=-1).item()  ...

[View in documentation](executorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...g.cache_config.get("batch_size"), 10, self.config.d_model),                 dtype=torch.float32,           ...

[View in documentation](executorch.py_docs.md)

### `decoder`

Occurrences: 17

Context: ...features to text embedding space)         3. Text decoder (generates text from combined visual and text tok...

[View in documentation](executorch.py_docs.md)

### `decoder_input_ids`

Occurrences: 13

Context: ....values, persistent=False)      def forward(self, decoder_input_ids, encoder_hidden_states, cache_position):         ...

[View in documentation](executorch.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...l_values=None, input_ids=None, max_new_tokens=50, do_sample=False, temperature=1.0, **kwargs     ):         "...

[View in documentation](executorch.py_docs.md)

### `dynamic_cache`

Occurrences: 4

Context: ...ode(             DynamicCache,             lambda dynamic_cache: torch.utils._pytree._dict_flatten(_get_cache_dic...

[View in documentation](executorch.py_docs.md)

### `dynamic_shapes`

Occurrences: 20

Context: ...float32)          # Define dynamic shapes         dynamic_shapes = {             "pixel_values": {                ...

[View in documentation](executorch.py_docs.md)

### `early_initialization`

Occurrences: 3

Context: ...hich is not exportable)         self.static_cache.early_initialization(batch_size, num_heads, head_dim, dtype, device)  ...

[View in documentation](executorch.py_docs.md)

### `encoder_hidden_seq_length`

Occurrences: 1

Context: ...h         encoder_seq_len_dim = torch.export.Dim("encoder_hidden_seq_length", max=self.max_hidden_seq_length)          # Expo...

[View in documentation](executorch.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...=False)      def forward(self, decoder_input_ids, encoder_hidden_states, cache_position):         # Get outputs from deco...

[View in documentation](executorch.py_docs.md)

### `encoder_input_ids`

Occurrences: 5

Context: ...ted_decoder = None      def _export_encoder(self, encoder_input_ids):         wrapped_encoder = Seq2SeqLMEncoderExpor...

[View in documentation](executorch.py_docs.md)

### `encoder_model`

Occurrences: 2

Context: ... with ExecuTorch.     """      def __init__(self, encoder_model):         super().__init__()         self.encoder...

[View in documentation](executorch.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...el_device)              # Run encoder             encoder_output = self.exported_encoder.module()(prompt_token_ids...

[View in documentation](executorch.py_docs.md)

### `encoder_seq_len_dim`

Occurrences: 2

Context: ...ension for encoder output sequence length         encoder_seq_len_dim = torch.export.Dim("encoder_hidden_seq_length", m...

[View in documentation](executorch.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...r encoder         seq_len_dim = torch.export.Dim("encoder_seq_length", max=self.max_hidden_seq_length)          # Expo...

[View in documentation](executorch.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...             if next_token_id.item() == tokenizer.eos_token_id:                 break          # Decode the gene...

[View in documentation](executorch.py_docs.md)

### `example_attention_mask`

Occurrences: 3

Context: ...ple_input_ids: Optional[torch.Tensor] = None,     example_attention_mask: Optional[torch.Tensor] = None, ):     """     Ex...

[View in documentation](executorch.py_docs.md)

### `example_cache_position`

Occurrences: 9

Context: ...ple_input_ids: Optional[torch.Tensor] = None,     example_cache_position: Optional[torch.Tensor] = None,     dynamic_shape...

[View in documentation](executorch.py_docs.md)

### `example_decoder_input_ids`

Occurrences: 2

Context: ...type=torch.long, device=device)         )         example_decoder_input_ids = (             decoder_input_ids             if ...

[View in documentation](executorch.py_docs.md)

### `example_encoder_hidden_states`

Occurrences: 2

Context: ...type=torch.long, device=device)         )         example_encoder_hidden_states = (             encoder_hidden_states            ...

[View in documentation](executorch.py_docs.md)

### `example_encoder_input_ids`

Occurrences: 2

Context: ...:         device = self.full_model.device         example_encoder_input_ids = (             encoder_input_ids             if ...

[View in documentation](executorch.py_docs.md)

### `example_input_ids`

Occurrences: 10

Context: ...xport_with_cache(     model: PreTrainedModel,     example_input_ids: Optional[torch.Tensor] = None,     example_cache...

[View in documentation](executorch.py_docs.md)

### `export`

Occurrences: 69

Context: ...lVLM2 for ExecuTorch.      This class handles the export of three main components:         1. Vision encod...

[View in documentation](executorch.py_docs.md)

### `export_connector`

Occurrences: 2

Context: ...     return self.exported_vision_encoder      def export_connector(self):         """Export the connector component....

[View in documentation](executorch.py_docs.md)

### `export_text_decoder`

Occurrences: 2

Context: ...          return self.exported_connector      def export_text_decoder(self):         """Export the text decoder compone...

[View in documentation](executorch.py_docs.md)

### `export_vision_encoder`

Occurrences: 2

Context: ...       self.exported_text_decoder = None      def export_vision_encoder(self):         """Export the vision encoder compo...

[View in documentation](executorch.py_docs.md)

### `export_with_dynamic_cache`

Occurrences: 1

Context: ...    break              return generated_ids   def export_with_dynamic_cache(     model: PreTrainedModel,     example_input_id...

[View in documentation](executorch.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...ice)              # Export             exported = exportable_module.export(                 input_ids=input_ids,     ...

[View in documentation](executorch.py_docs.md)

### `exportable_text_decoder`

Occurrences: 2

Context: ...eate text decoder exportable wrapper         self.exportable_text_decoder = TorchExportableModuleForDecoderOnlyLM(model=sel...

[View in documentation](executorch.py_docs.md)

### `exported_connector`

Occurrences: 4

Context: ... self.exported_vision_encoder = None         self.exported_connector = None         self.exported_text_decoder = None ...

[View in documentation](executorch.py_docs.md)

### `exported_decoder`

Occurrences: 5

Context: ...        self.exported_encoder = None         self.exported_decoder = None      def _export_encoder(self, encoder_inp...

[View in documentation](executorch.py_docs.md)

### `exported_encoder`

Occurrences: 5

Context: ...che_length,             },         )         self.exported_encoder = None         self.exported_decoder = None      ...

[View in documentation](executorch.py_docs.md)

### `exported_module`

Occurrences: 3

Context: ... Get the module from the exported program         exported_module = exported_program.module()          # Tokenize t...

[View in documentation](executorch.py_docs.md)

### `exported_program`

Occurrences: 15

Context: ...ong, device=model_device),             }          exported_program = torch.export.export(             self.model,   ...

[View in documentation](executorch.py_docs.md)

### `exported_text_decoder`

Occurrences: 4

Context: ...      self.exported_connector = None         self.exported_text_decoder = None      def export_vision_encoder(self):     ...

[View in documentation](executorch.py_docs.md)

### `exported_vision_encoder`

Occurrences: 4

Context: ...l          # Store exported programs         self.exported_vision_encoder = None         self.exported_connector = None    ...

[View in documentation](executorch.py_docs.md)

### `flatten_with_keys_fn`

Occurrences: 1

Context: ...__module__}.{DynamicCache.__name__}",             flatten_with_keys_fn=lambda dynamic_cache: torch.utils._pytree._dict_f...

[View in documentation](executorch.py_docs.md)

### `forward`

Occurrences: 12

Context: ...": self.exported_text_decoder,         }      def forward(self, pixel_values, input_ids, cache_position):  ...

[View in documentation](executorch.py_docs.md)

### `full_model`

Occurrences: 6

Context: ...4     ):         super().__init__()          self.full_model = model         self.encoder = model.get_encoder(...

[View in documentation](executorch.py_docs.md)

### `generate`

Occurrences: 13

Context: ...h logits for text generation         """      def generate(         self, pixel_values=None, input_ids=None,...

[View in documentation](executorch.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...ce)          # Initialize with the prompt         generated_ids = input_ids.clone()          # Process the prompt...

[View in documentation](executorch.py_docs.md)

### `generation_config`

Occurrences: 25

Context: ...check if a value can be found                 in `generation_config.cache_config` and otherwise we raise a ValueError...

[View in documentation](executorch.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...he decoder component         self.decoder = model.get_decoder()         self.lm_head = model.lm_head         se...

[View in documentation](executorch.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...f.full_model = model         self.encoder = model.get_encoder()         self.config = model.config         self...

[View in documentation](executorch.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...super().__init__()          config = model.config.get_text_config()          if not hasattr(config, "use_cache") or...

[View in documentation](executorch.py_docs.md)

### `handles`

Occurrences: 1

Context: ...Ms) like SmolVLM2 for ExecuTorch.      This class handles the export of three main components:         1. V...

[View in documentation](executorch.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...x_cache_len=max_cache_len, config=config)         head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](executorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...   vision_hidden_size = self.config.vision_config.hidden_size         image_size = self.config.vision_config.im...

[View in documentation](executorch.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...tches = patches_per_dim * patches_per_dim         image_hidden_states = torch.randn(1, num_patches, vision_hidden_size,...

[View in documentation](executorch.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...e = self.config.vision_config.hidden_size         image_size = self.config.vision_config.image_size         pa...

[View in documentation](executorch.py_docs.md)

### `indices_to_remove`

Occurrences: 4

Context: ...                if top_k > 0:                     indices_to_remove = logits < torch.topk(logits, top_k)[0][..., -1, ...

[View in documentation](executorch.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ...exportable wrapper         seq_length = 3         input_ids = torch.zeros((1, seq_length), dtype=torch.long) ...

[View in documentation](executorch.py_docs.md)

### `input_kwargs`

Occurrences: 3

Context: ... )          if input_ids is not None:             input_kwargs = {                 "input_ids": input_ids,      ...

[View in documentation](executorch.py_docs.md)

### `input_pos`

Occurrences: 5

Context: ...  break          response_tokens = []         for input_pos in range(min(max_generation_length, prompt_token_...

[View in documentation](executorch.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ...input_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         cache_pos...

[View in documentation](executorch.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...PreTrainedModel from ..pytorch_utils import (     is_torch_greater_or_equal,     is_torch_greater_or_equal_than_2_3,     is_t...

[View in documentation](executorch.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...buffers():             if buffer_name.startswith("key_cache"):                 max_cache_len = buffer.shape[2...

[View in documentation](executorch.py_docs.md)

### `key_cache_`

Occurrences: 3

Context: ...tatic_cache)):             self.register_buffer(f"key_cache_{i}", self.static_cache.layers[i].keys, persistent...

[View in documentation](executorch.py_docs.md)

### `key_list`

Occurrences: 4

Context: ...Reconstruct layers from keys and values lists     key_list = dictionary.get("key_cache", [])     value_list ...

[View in documentation](executorch.py_docs.md)

### `keys`

Occurrences: 6

Context: ...fer(f"key_cache_{i}", self.static_cache.layers[i].keys, persistent=False)             self.register_buff...

[View in documentation](executorch.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ....logits         else:             # Returned the `last_hidden_state` from `BaseModelOutputWithPast`             retur...

[View in documentation](executorch.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ... to be performant.")          if hasattr(config, "layer_types") and getattr(config, "sliding_window", None) is ...

[View in documentation](executorch.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...  self.decoder = model.get_decoder()         self.lm_head = model.lm_head         self.config = model.confi...

[View in documentation](executorch.py_docs.md)

### `lm_logits`

Occurrences: 2

Context: ...   )          # Apply language model head         lm_logits = self.lm_head(outputs[0])          return lm_log...

[View in documentation](executorch.py_docs.md)

### `logging`

Occurrences: 6

Context: ...ssions and limitations under the License.  import logging from typing import Optional  import torch  from ....

[View in documentation](executorch.py_docs.md)

### `max_batch_size`

Occurrences: 4

Context: ...xt tokens)     """      def __init__(self, model, max_batch_size: int = 1, max_cache_len: int = 1024):         """...

[View in documentation](executorch.py_docs.md)

### `max_cache_len`

Occurrences: 35

Context: ...ef __init__(self, model, max_batch_size: int = 1, max_cache_len: int = 1024):         """         Initialize the ...

[View in documentation](executorch.py_docs.md)

### `max_cache_length`

Occurrences: 3

Context: ...n_seq_length=4096, cache_implementation="static", max_cache_length=1024     ):         super().__init__()          s...

[View in documentation](executorch.py_docs.md)

### `max_generation_length`

Occurrences: 5

Context: ...pt_token_len = prompt_token_ids.shape[-1]         max_generation_length = prompt_token_len + max_new_tokens         for b...

[View in documentation](executorch.py_docs.md)

### `max_hidden_seq_length`

Occurrences: 5

Context: ... def __init__(         self, model, batch_size=1, max_hidden_seq_length=4096, cache_implementation="static", max_cache_le...

[View in documentation](executorch.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...onConfig(             use_cache=True,             max_length=max_cache_length,             cache_implementatio...

[View in documentation](executorch.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ...         self, pixel_values=None, input_ids=None, max_new_tokens=50, do_sample=False, temperature=1.0, **kwargs   ...

[View in documentation](executorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...= min(self.max_cache_len, self.config.text_config.max_position_embeddings)         seq_len_dim = torch.export.Dim("seq_leng...

[View in documentation](executorch.py_docs.md)

### `max_seq_length`

Occurrences: 2

Context: ...orch.arange(seq_length, dtype=torch.long)         max_seq_length = min(self.max_cache_len, self.config.text_config...

[View in documentation](executorch.py_docs.md)

### `max_static_cache_length`

Occurrences: 3

Context: ...xecuTorch.     """      def __init__(self, model, max_static_cache_length, batch_size):         super().__init__()         ...

[View in documentation](executorch.py_docs.md)

### `model_device`

Occurrences: 13

Context: ....model.base_model_prefix, self.model)             model_device = base.device         elif hasattr(self.model, "m...

[View in documentation](executorch.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfiguration_utils import GenerationConfig from ..modeling_utils import PreTrainedModel from ..pytorch_utils impor...

[View in documentation](executorch.py_docs.md)

### `named_buffers`

Occurrences: 1

Context: ...      for buffer_name, buffer in exported_program.named_buffers():             if buffer_name.startswith("key_cac...

[View in documentation](executorch.py_docs.md)

### `next_token`

Occurrences: 4

Context: ...                 # Get next token                 next_token = torch.argmax(logits[:, -1, :], dim=-1).item()  ...

[View in documentation](executorch.py_docs.md)

### `next_token_id`

Occurrences: 8

Context: ...s = torch.softmax(logits, dim=-1)                 next_token_id = torch.multinomial(probs, num_samples=1)        ...

[View in documentation](executorch.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...)      import torch.export._trace      with torch.no_grad():         # TODO: The default inputs only work f...

[View in documentation](executorch.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...(config, "head_dim", config.hidden_size // config.num_attention_heads)         num_heads = getattr(config, "num_key_val...

[View in documentation](executorch.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...idden_size // config.num_attention_heads)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](executorch.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...ntion_heads)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         dtype = sel...

[View in documentation](executorch.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...      # Vision encoder output shape: [batch_size, num_patches, vision_hidden_size]         vision_hidden_size =...

[View in documentation](executorch.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...         next_token_id = torch.multinomial(probs, num_samples=1)             else:                 # Greedy dec...

[View in documentation](executorch.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ... `ExecuTorch` out-of-the-box.         """         past_key_values = self.static_cache          outs = self.model(  ...

[View in documentation](executorch.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...ze = self.config.vision_config.image_size         patch_size = self.config.vision_config.patch_size         pa...

[View in documentation](executorch.py_docs.md)

### `patches_per_dim`

Occurrences: 3

Context: ...ze = self.config.vision_config.patch_size         patches_per_dim = image_size // patch_size         num_patches = ...

[View in documentation](executorch.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...er.eval()          # Create example input         pixel_values = torch.randn(1, 3, 384, 384, dtype=torch.float32...

[View in documentation](executorch.py_docs.md)

### `pre_dispatch`

Occurrences: 2

Context: ...h to use an internal             # export API and pre_dispatch=False. Switch to use the public API once the issu...

[View in documentation](executorch.py_docs.md)

### `prompt_token_ids`

Occurrences: 11

Context: ...ed_program: torch.export.ExportedProgram,         prompt_token_ids: torch.Tensor,         max_new_tokens: int,     )...

[View in documentation](executorch.py_docs.md)

### `prompt_token_len`

Occurrences: 3

Context: ...         device = prompt_token_ids.device         prompt_token_len = prompt_token_ids.shape[-1]         max_generati...

[View in documentation](executorch.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...om ..modeling_utils import PreTrainedModel from ..pytorch_utils import (     is_torch_greater_or_equal,     is_to...

[View in documentation](executorch.py_docs.md)

### `register_buffer`

Occurrences: 6

Context: ...n range(len(self.static_cache)):             self.register_buffer(f"key_cache_{i}", self.static_cache.layers[i].key...

[View in documentation](executorch.py_docs.md)

### `register_dynamic_cache_export_support`

Occurrences: 3

Context: ...cache, DynamicCache(config=self.config))          register_dynamic_cache_export_support()          # Register cache buffers to make them ...

[View in documentation](executorch.py_docs.md)

### `register_pytree_flatten_spec`

Occurrences: 1

Context: ... be needed in torch 2.7.         torch.fx._pytree.register_pytree_flatten_spec(             DynamicCache,             lambda cac...

[View in documentation](executorch.py_docs.md)

### `register_pytree_node`

Occurrences: 1

Context: ...ort     """      try:         torch.utils._pytree.register_pytree_node(             DynamicCache,             lambda dyn...

[View in documentation](executorch.py_docs.md)

### `response_tokens`

Occurrences: 7

Context: ...th, max_cache_len)                 break          response_tokens = []         for input_pos in range(min(max_gener...

[View in documentation](executorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... the prompt         input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to(device)          # Initialize ...

[View in documentation](executorch.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...tional)             input_ids: Text token IDs [1, seq_len] (required - won't be None)             cache_pos...

[View in documentation](executorch.py_docs.md)

### `seq_len_dim`

Occurrences: 5

Context: ...nfig.text_config.max_position_embeddings)         seq_len_dim = torch.export.Dim("seq_length_dim", max=max_seq_...

[View in documentation](executorch.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ... existing text decoder exportable wrapper         seq_length = 3         input_ids = torch.zeros((1, seq_lengt...

[View in documentation](executorch.py_docs.md)

### `seq_length_dim`

Occurrences: 1

Context: ...beddings)         seq_len_dim = torch.export.Dim("seq_length_dim", max=max_seq_length - 1)          dynamic_shapes...

[View in documentation](executorch.py_docs.md)

### `serialized_type_name`

Occurrences: 1

Context: ...            _unflatten_dynamic_cache,             serialized_type_name=f"{DynamicCache.__module__}.{DynamicCache.__name_...

[View in documentation](executorch.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        return tokenizer.decode(generated_ids[0], skip_special_tokens=True)   class TorchExportableModuleWithStaticCach...

[View in documentation](executorch.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...sattr(config, "layer_types") and getattr(config, "sliding_window", None) is not None:             self.model = Tor...

[View in documentation](executorch.py_docs.md)

### `sorted_indices`

Occurrences: 2

Context: ...f top_p < 1.0:                     sorted_logits, sorted_indices = torch.sort(logits, descending=True)            ...

[View in documentation](executorch.py_docs.md)

### `sorted_indices_to_remove`

Occurrences: 6

Context: ...obability above the threshold                     sorted_indices_to_remove = cumulative_probs > top_p                     # ...

[View in documentation](executorch.py_docs.md)

### `sorted_logits`

Occurrences: 2

Context: ...              if top_p < 1.0:                     sorted_logits, sorted_indices = torch.sort(logits, descending=T...

[View in documentation](executorch.py_docs.md)

### `static_cache`

Occurrences: 12

Context: ...tic cache         self.model = model         self.static_cache = StaticCache(max_cache_len=max_cache_len, config...

[View in documentation](executorch.py_docs.md)

### `target_device`

Occurrences: 5

Context: ..., encoder_hidden_states, cache_position):         target_device = self.full_model.device         wrapped_decoder ...

[View in documentation](executorch.py_docs.md)

### `text_config`

Occurrences: 1

Context: ..._seq_length = min(self.max_cache_len, self.config.text_config.max_position_embeddings)         seq_len_dim = to...

[View in documentation](executorch.py_docs.md)

### `text_decoder`

Occurrences: 3

Context: ...lf.connector = model.model.connector         self.text_decoder = model.model.text_model          # Store exporte...

[View in documentation](executorch.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...connector         self.text_decoder = model.model.text_model          # Store exported programs         self.e...

[View in documentation](executorch.py_docs.md)

### `top_k`

Occurrences: 4

Context: ... False,         temperature: float = 1.0,         top_k: int = 50,         top_p: float = 1.0,         de...

[View in documentation](executorch.py_docs.md)

### `top_p`

Occurrences: 4

Context: ...re: float = 1.0,         top_k: int = 50,         top_p: float = 1.0,         device: str = "cpu",     ) ...

[View in documentation](executorch.py_docs.md)

### `torch`

Occurrences: 178

Context: ...mport logging from typing import Optional  import torch  from ..cache_utils import (     DynamicCache,   ...

[View in documentation](executorch.py_docs.md)

### `torch.export._trace`

Occurrences: 2

Context: ...ortError("torch >= 2.3 is required.")      import torch.export._trace      with torch.no_grad():         # TODO: The de...

[View in documentation](executorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mitations under the License.  import logging from typing import Optional  import torch  from ..cache_utils...

[View in documentation](executorch.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...et_text_config()          if not hasattr(config, "use_cache") or config.use_cache is False:             raise...

[View in documentation](executorch.py_docs.md)

### `value_cache`

Occurrences: 2

Context: ...cache.layers if layer.keys is not None],         "value_cache": [layer.values for layer in cache.layers if laye...

[View in documentation](executorch.py_docs.md)

### `value_cache_`

Occurrences: 3

Context: ...sistent=False)             self.register_buffer(f"value_cache_{i}", self.static_cache.layers[i].values, persiste...

[View in documentation](executorch.py_docs.md)

### `value_list`

Occurrences: 4

Context: ...   key_list = dictionary.get("key_cache", [])     value_list = dictionary.get("value_cache", [])     for idx i...

[View in documentation](executorch.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...en_size]         vision_hidden_size = self.config.vision_config.hidden_size         image_size = self.config.visi...

[View in documentation](executorch.py_docs.md)

### `vision_encoder`

Occurrences: 4

Context: ...     # Extract individual components         self.vision_encoder = model.model.vision_model         self.connector...

[View in documentation](executorch.py_docs.md)

### `vision_hidden_size`

Occurrences: 3

Context: ...n encoder output shape: [batch_size, num_patches, vision_hidden_size]         vision_hidden_size = self.config.vision_...

[View in documentation](executorch.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...ponents         self.vision_encoder = model.model.vision_model         self.connector = model.model.connector   ...

[View in documentation](executorch.py_docs.md)

### `wrapped_decoder`

Occurrences: 2

Context: ...   target_device = self.full_model.device         wrapped_decoder = (             Seq2SeqLMDecoderExportableModuleW...

[View in documentation](executorch.py_docs.md)

### `wrapped_encoder`

Occurrences: 2

Context: ..._export_encoder(self, encoder_input_ids):         wrapped_encoder = Seq2SeqLMEncoderExportableModule(self.encoder)....

[View in documentation](executorch.py_docs.md)

