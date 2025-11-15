# Keywords: run_generation.py

**File**: `examples/pytorch/text-generation/run_generation.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...es, beam_idx)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_type"...

[View in documentation](run_generation.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...s import set_seed  from transformers import (     AutoTokenizer,     BloomForCausalLM,     BloomTokenizerFast,   ...

[View in documentation](run_generation.py_docs.md)

### `BloomTokenizerFast`

Occurrences: 2

Context: ...rt (     AutoTokenizer,     BloomForCausalLM,     BloomTokenizerFast,     CTRLLMHeadModel,     CTRLTokenizer,     Gene...

[View in documentation](run_generation.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...izer, ) from transformers.modeling_outputs import CausalLMOutputWithPast   logging.basicConfig(     format="%(asctime)s - ...

[View in documentation](run_generation.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...Fast,     CTRLLMHeadModel,     CTRLTokenizer,     GenerationMixin,     GPT2LMHeadModel,     GPT2Tokenizer,     GPTJ...

[View in documentation](run_generation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](run_generation.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...class = MODEL_CLASSES[args.model_type]     except KeyError:         raise KeyError("the model {} you specifi...

[View in documentation](run_generation.py_docs.md)

### `PartialState`

Occurrences: 2

Context: ...port logging  import torch from accelerate import PartialState from accelerate.utils import set_seed  from trans...

[View in documentation](run_generation.py_docs.md)

### `PretrainedModel`

Occurrences: 2

Context: ...sed to re-order the `past_key_values` cache if [`~PretrainedModel.beam_search`] or         [`~PretrainedModel.beam_...

[View in documentation](run_generation.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... num_head is None or num_head == 0:         raise ValueError("Check the model config")      num_embedding_size...

[View in documentation](run_generation.py_docs.md)

### `_ModelFallbackWrapper`

Occurrences: 2

Context: ...         -1,     )     return dummy_input   class _ModelFallbackWrapper(GenerationMixin):     __slots__ = ("_optimized", ...

[View in documentation](run_generation.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...ptimized         self._default = default      def __call__(self, *args, **kwargs):         if kwargs["past_k...

[View in documentation](run_generation.py_docs.md)

### `__getattr__`

Occurrences: 1

Context: ...e,         )         return fixed_output      def __getattr__(self, item):         return getattr(self._default...

[View in documentation](run_generation.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  __slots__ = ("_optimized", "_default")      def __init__(self, optimized, default):         self._optimize...

[View in documentation](run_generation.py_docs.md)

### `_reorder_cache`

Occurrences: 2

Context: ... use_cache=use_cache, **kwargs         )      def _reorder_cache(         self, past_key_values: tuple[tuple[torch...

[View in documentation](run_generation.py_docs.md)

### `accelerate`

Occurrences: 4

Context: .../github.com/huggingface/transformers.git", #     "accelerate >= 0.21.0", #     "sentencepiece != 0.1.92", #   ...

[View in documentation](run_generation.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...rt torch from accelerate import PartialState from accelerate.utils import set_seed  from transformers import (     A...

[View in documentation](run_generation.py_docs.md)

### `add_argument`

Occurrences: 17

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_type",         default=None,   ...

[View in documentation](run_generation.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...   encoded_prompt = tokenizer.encode(prompt_text, add_special_tokens=False)     if not any(encoded_prompt[0] == x for ...

[View in documentation](run_generation.py_docs.md)

### `adjust_length_to_model`

Occurrences: 2

Context: ...   "transfo-xl": prepare_transfoxl_input, }   def adjust_length_to_model(length, max_sequence_length):     if length < 0 a...

[View in documentation](run_generation.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... (GPT/GPT-2/CTRL/Transformer-XL/XLNet)"""  import argparse import inspect import logging  import torch from ...

[View in documentation](run_generation.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...key_values(model, batch_size, 1)     dummy_input["attention_mask"] = torch.cat(         [             torch.zeros(...

[View in documentation](run_generation.py_docs.md)

### `available_languages`

Occurrences: 4

Context: ...odel.config, "lang2id") and use_lang_emb:         available_languages = model.config.lang2id.keys()         if args.xlm...

[View in documentation](run_generation.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...ch_size = len(inputs)     dummy_input = tokenizer.batch_encode_plus(inputs, return_tensors="pt")     dummy_input = du...

[View in documentation](run_generation.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...ze_per_head   def generate_past_key_values(model, batch_size, seq_len):     num_block_layers, num_attention_he...

[View in documentation](run_generation.py_docs.md)

### `beam_idx`

Occurrences: 3

Context: ...elf, past_key_values: tuple[tuple[torch.Tensor]], beam_idx: torch.Tensor     ) -> tuple[tuple[torch.Tensor]]...

[View in documentation](run_generation.py_docs.md)

### `beam_sample`

Occurrences: 1

Context: ...Model.beam_search`] or         [`~PretrainedModel.beam_sample`] is called. This is required to match `past_key_...

[View in documentation](run_generation.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ...the `past_key_values` cache if [`~PretrainedModel.beam_search`] or         [`~PretrainedModel.beam_sample`] is ...

[View in documentation](run_generation.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...      text = tokenizer.decode(generated_sequence, clean_up_tokenization_spaces=True)          # Remove all text after the stop t...

[View in documentation](run_generation.py_docs.md)

### `control_codes`

Occurrences: 1

Context: ...not any(encoded_prompt[0] == x for x in tokenizer.control_codes.values()):         logger.info("WARNING! You are ...

[View in documentation](run_generation.py_docs.md)

### `distributed_state`

Occurrences: 4

Context: ...gs()      # Initialize the distributed state.     distributed_state = PartialState(cpu=args.use_cpu)      logger.warn...

[View in documentation](run_generation.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...petition_penalty=args.repetition_penalty,         do_sample=True,         num_return_sequences=args.num_retur...

[View in documentation](run_generation.py_docs.md)

### `dummy_input`

Occurrences: 9

Context: ...del, tokenizer):     batch_size = len(inputs)     dummy_input = tokenizer.batch_encode_plus(inputs, return_tens...

[View in documentation](run_generation.py_docs.md)

### `embedding_size`

Occurrences: 6

Context: ...ngth   def sparse_model_config(model_config):     embedding_size = None     if hasattr(model_config, "hidden_size"...

[View in documentation](run_generation.py_docs.md)

### `encoded_prompt`

Occurrences: 10

Context: ...with lower temperatures (and lower top_k).")      encoded_prompt = tokenizer.encode(prompt_text, add_special_token...

[View in documentation](run_generation.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ... is None:         tokenizer.pad_token = tokenizer.eos_token     model = model_class.from_pretrained(args.mode...

[View in documentation](run_generation.py_docs.md)

### `fixed_output`

Occurrences: 2

Context: ...s[0]         past_key_values = outputs[1]         fixed_output = CausalLMOutputWithPast(             loss=None, ...

[View in documentation](run_generation.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...d open a PR :)")      tokenizer = tokenizer_class.from_pretrained(args.model_name_or_path)     if tokenizer.pad_tok...

[View in documentation](run_generation.py_docs.md)

### `generate_past_key_values`

Occurrences: 3

Context: ...ayer, num_head, num_embedding_size_per_head   def generate_past_key_values(model, batch_size, seq_len):     num_block_layers...

[View in documentation](run_generation.py_docs.md)

### `generated_sequence`

Occurrences: 4

Context: ...d_sequences = []      for generated_sequence_idx, generated_sequence in enumerate(output_sequences):         print(f"=...

[View in documentation](run_generation.py_docs.md)

### `generated_sequence_idx`

Occurrences: 2

Context: ...squeeze_()      generated_sequences = []      for generated_sequence_idx, generated_sequence in enumerate(output_sequences...

[View in documentation](run_generation.py_docs.md)

### `generated_sequences`

Occurrences: 3

Context: ...pe) > 2:         output_sequences.squeeze_()      generated_sequences = []      for generated_sequence_idx, generated_s...

[View in documentation](run_generation.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...bedding_size = None     if hasattr(model_config, "hidden_size"):         embedding_size = model_config.hidden_s...

[View in documentation](run_generation.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...     past_key_values=past_key_values,             hidden_states=None,             attentions=None,         )     ...

[View in documentation](run_generation.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...= generate_past_key_values(self._default, kwargs["input_ids"].shape[0], 0)         kwargs.pop("position_ids",...

[View in documentation](run_generation.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...n(         self, input_ids, past_key_values=None, inputs_embeds=None, use_cache=None, **kwargs     ):         ret...

[View in documentation](run_generation.py_docs.md)

### `inspect`

Occurrences: 3

Context: .../Transformer-XL/XLNet)"""  import argparse import inspect import logging  import torch from accelerate impo...

[View in documentation](run_generation.py_docs.md)

### `is_xlm_mlm`

Occurrences: 2

Context: ...age modeling (MLM) models need masked token     # is_xlm_mlm = "mlm" in args.model_name_or_path     # if is_xl...

[View in documentation](run_generation.py_docs.md)

### `jit_input_texts`

Occurrences: 2

Context: ...ut_ids = encoded_prompt      if args.jit:         jit_input_texts = ["enable jit"]         jit_inputs = prepare_jit...

[View in documentation](run_generation.py_docs.md)

### `jit_inputs`

Occurrences: 7

Context: ...         jit_input_texts = ["enable jit"]         jit_inputs = prepare_jit_inputs(jit_input_texts, model, toke...

[View in documentation](run_generation.py_docs.md)

### `lang_id`

Occurrences: 1

Context: ...able_languages)) + " >>> ")          model.config.lang_id = model.config.lang2id[language]         # kwargs...

[View in documentation](run_generation.py_docs.md)

### `lm_logits`

Occurrences: 2

Context: ...      outputs = self._optimized(**kwargs)         lm_logits = outputs[0]         past_key_values = outputs[1]...

[View in documentation](run_generation.py_docs.md)

### `logging`

Occurrences: 4

Context: .../XLNet)"""  import argparse import inspect import logging  import torch from accelerate import PartialState...

[View in documentation](run_generation.py_docs.md)

### `mask_token_id`

Occurrences: 4

Context: ... prompt_text):     # kwargs = {"language": None, "mask_token_id": None}      # Set the language     use_lang_emb ...

[View in documentation](run_generation.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...el.generate(         input_ids=input_ids,         max_length=args.length + len(encoded_prompt[0]),         tem...

[View in documentation](run_generation.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...alf()     max_seq_length = getattr(model.config, "max_position_embeddings", 0)     args.length = adjust_length_to_model(arg...

[View in documentation](run_generation.py_docs.md)

### `max_seq_length`

Occurrences: 2

Context: ...vice)      if args.fp16:         model.half()     max_seq_length = getattr(model.config, "max_position_embeddings"...

[View in documentation](run_generation.py_docs.md)

### `max_sequence_length`

Occurrences: 6

Context: ...oxl_input, }   def adjust_length_to_model(length, max_sequence_length):     if length < 0 and max_sequence_length > 0: ...

[View in documentation](run_generation.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...args.model_type = args.model_type.lower()         model_class, tokenizer_class = MODEL_CLASSES[args.model_type]...

[View in documentation](run_generation.py_docs.md)

### `model_config`

Occurrences: 15

Context: ... loop     return length   def sparse_model_config(model_config):     embedding_size = None     if hasattr(model_...

[View in documentation](run_generation.py_docs.md)

### `model_name_or_path`

Occurrences: 4

Context: ...eed masked token     # is_xlm_mlm = "mlm" in args.model_name_or_path     # if is_xlm_mlm:     #     kwargs["mask_token...

[View in documentation](run_generation.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...se_model_config(model.config)     if model.config.model_type == "bloom":         past_key_values = tuple(     ...

[View in documentation](run_generation.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...eadModel,     XLNetTokenizer, ) from transformers.modeling_outputs import CausalLMOutputWithPast   logging.basicConf...

[View in documentation](run_generation.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...el_config.n_embed     elif hasattr(model_config, "n_embd"):         embedding_size = model_config.n_embd  ...

[View in documentation](run_generation.py_docs.md)

### `n_embed`

Occurrences: 2

Context: ...onfig.hidden_size     elif hasattr(model_config, "n_embed"):         embedding_size = model_config.n_embed ...

[View in documentation](run_generation.py_docs.md)

### `n_head`

Occurrences: 2

Context: ...m_attention_heads     elif hasattr(model_config, "n_head"):         num_head = model_config.n_head      if...

[View in documentation](run_generation.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...ng_size / num_head)     if hasattr(model_config, "n_layer"):         num_layer = model_config.n_layer     e...

[View in documentation](run_generation.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...    num_head = None     if hasattr(model_config, "num_attention_heads"):         num_head = model_config.num_attention_...

[View in documentation](run_generation.py_docs.md)

### `num_block_layers`

Occurrences: 3

Context: ..._past_key_values(model, batch_size, seq_len):     num_block_layers, num_attention_heads, num_embedding_size_per_head...

[View in documentation](run_generation.py_docs.md)

### `num_embedding_size_per_head`

Occurrences: 7

Context: ...  raise ValueError("Check the model config")      num_embedding_size_per_head = int(embedding_size / num_head)     if hasattr(m...

[View in documentation](run_generation.py_docs.md)

### `num_head`

Occurrences: 7

Context: ...        embedding_size = model_config.n_embd      num_head = None     if hasattr(model_config, "num_attentio...

[View in documentation](run_generation.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...el_config.n_layer     elif hasattr(model_config, "num_hidden_layers"):         num_layer = model_config.num_hidden_la...

[View in documentation](run_generation.py_docs.md)

### `num_layer`

Occurrences: 3

Context: ...     if hasattr(model_config, "n_layer"):         num_layer = model_config.n_layer     elif hasattr(model_con...

[View in documentation](run_generation.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...e if available",     )     parser.add_argument("--num_return_sequences", type=int, default=1, help="The number of sample...

[View in documentation](run_generation.py_docs.md)

### `output_sequences`

Occurrences: 4

Context: ...= _ModelFallbackWrapper(traced_model, model)      output_sequences = model.generate(         input_ids=input_ids,   ...

[View in documentation](run_generation.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...trained(args.model_name_or_path)     if tokenizer.pad_token is None:         tokenizer.pad_token = tokenizer....

[View in documentation](run_generation.py_docs.md)

### `padding_text`

Occurrences: 6

Context: ...    prefix = args.prefix if args.prefix else args.padding_text if args.padding_text else PREFIX     prompt_text ...

[View in documentation](run_generation.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...trace to accelerate inference")     args = parser.parse_args()      # Initialize the distributed state.     di...

[View in documentation](run_generation.py_docs.md)

### `past_key_values`

Occurrences: 16

Context: ...   if model.config.model_type == "bloom":         past_key_values = tuple(             (                 torch.empt...

[View in documentation](run_generation.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...rgs["input_ids"].shape[0], 0)         kwargs.pop("position_ids", None)         for k in list(kwargs.keys()):    ...

[View in documentation](run_generation.py_docs.md)

### `prepare_ctrl_input`

Occurrences: 2

Context: ...   # # Functions to prepare models' input #   def prepare_ctrl_input(args, _, tokenizer, prompt_text):     if args.tem...

[View in documentation](run_generation.py_docs.md)

### `prepare_input`

Occurrences: 2

Context: ..._FUNCTIONS     if requires_preprocessing:         prepare_input = PREPROCESSING_FUNCTIONS.get(args.model_type)   ...

[View in documentation](run_generation.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...     return getattr(self._default, item)      def prepare_inputs_for_generation(         self, input_ids, past_key_values=None, i...

[View in documentation](run_generation.py_docs.md)

### `prepare_jit_inputs`

Occurrences: 2

Context: ...ayers)         )     return past_key_values   def prepare_jit_inputs(inputs, model, tokenizer):     batch_size = len(i...

[View in documentation](run_generation.py_docs.md)

### `prepare_transfoxl_input`

Occurrences: 2

Context: ...prefix + prompt_text     return prompt_text   def prepare_transfoxl_input(args, _, tokenizer, prompt_text):     prefix = ar...

[View in documentation](run_generation.py_docs.md)

### `prepare_xlm_input`

Occurrences: 2

Context: ...t get good results")     return prompt_text   def prepare_xlm_input(args, model, tokenizer, prompt_text):     # kwarg...

[View in documentation](run_generation.py_docs.md)

### `prepare_xlnet_input`

Occurrences: 2

Context: ...nizer.mask_token_id      return prompt_text   def prepare_xlnet_input(args, _, tokenizer, prompt_text):     prefix = ar...

[View in documentation](run_generation.py_docs.md)

### `preprocessed_prompt_text`

Occurrences: 2

Context: ...PROCESSING_FUNCTIONS.get(args.model_type)         preprocessed_prompt_text = prepare_input(args, model, tokenizer, prompt_te...

[View in documentation](run_generation.py_docs.md)

### `prompt_text`

Occurrences: 17

Context: ...ut #   def prepare_ctrl_input(args, _, tokenizer, prompt_text):     if args.temperature > 0.7:         logger.i...

[View in documentation](run_generation.py_docs.md)

### `repetition_penalty`

Occurrences: 3

Context: ...pling",     )     parser.add_argument(         "--repetition_penalty", type=float, default=1.0, help="primarily useful...

[View in documentation](run_generation.py_docs.md)

### `requires_preprocessing`

Occurrences: 2

Context: ...erent input formatting and/or extra arguments     requires_preprocessing = args.model_type in PREPROCESSING_FUNCTIONS     ...

[View in documentation](run_generation.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...t_texpr_fuser_enabled(False)         model.config.return_dict = False         if hasattr(model, "forward"):    ...

[View in documentation](run_generation.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...dummy_input = tokenizer.batch_encode_plus(inputs, return_tensors="pt")     dummy_input = dummy_input.to(model.devi...

[View in documentation](run_generation.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...  def generate_past_key_values(model, batch_size, seq_len):     num_block_layers, num_attention_heads, num_...

[View in documentation](run_generation.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ... import PartialState from accelerate.utils import set_seed  from transformers import (     AutoTokenizer,   ...

[View in documentation](run_generation.py_docs.md)

### `sparse_model_config`

Occurrences: 2

Context: ...TH  # avoid infinite loop     return length   def sparse_model_config(model_config):     embedding_size = None     if h...

[View in documentation](run_generation.py_docs.md)

### `stop_token`

Occurrences: 3

Context: ... type=int, default=20)     parser.add_argument("--stop_token", type=str, default=None, help="Token at which te...

[View in documentation](run_generation.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...dd_argument(         "--use_cpu",         action="store_true",         help="Whether or not to use cpu. If set...

[View in documentation](run_generation.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...pe = args.model_type.lower()         model_class, tokenizer_class = MODEL_CLASSES[args.model_type]     except KeyEr...

[View in documentation](run_generation.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 2

Context: ...put(args, model, tokenizer, prompt_text)          tokenizer_kwargs = {}          encoded_prompt = tokenizer.encode( ...

[View in documentation](run_generation.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...y works better with lower temperatures (and lower top_k).")      encoded_prompt = tokenizer.encode(prompt...

[View in documentation](run_generation.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...e=args.temperature,         top_k=args.k,         top_p=args.p,         repetition_penalty=args.repetitio...

[View in documentation](run_generation.py_docs.md)

### `torch`

Occurrences: 14

Context: ...entencepiece != 0.1.92", #     "protobuf", #     "torch >= 1.3", # ] # ///  """Conditional text generatio...

[View in documentation](run_generation.py_docs.md)

### `total_sequence`

Occurrences: 3

Context: ...ess text that was used for pre-processing         total_sequence = (             prompt_text + text[len(tokenizer....

[View in documentation](run_generation.py_docs.md)

### `traced_model`

Occurrences: 6

Context: ...if jit_inputs.get(key, None) is not None)         traced_model = torch.jit.trace(model, jit_inputs, strict=False...

[View in documentation](run_generation.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_generation.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...     XLNetLMHeadModel,     XLNetTokenizer, ) from transformers.modeling_outputs import CausalLMOutputWithPast   logging.basicConf...

[View in documentation](run_generation.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ... dummy_input.to(model.device)     if model.config.use_cache:         dummy_input["past_key_values"] = generat...

[View in documentation](run_generation.py_docs.md)

### `use_cpu`

Occurrences: 2

Context: ...tialization")     parser.add_argument(         "--use_cpu",         action="store_true",         help="Whet...

[View in documentation](run_generation.py_docs.md)

### `use_lang_emb`

Occurrences: 4

Context: ...mask_token_id": None}      # Set the language     use_lang_emb = hasattr(model.config, "use_lang_emb") and model...

[View in documentation](run_generation.py_docs.md)

### `xlm_language`

Occurrences: 3

Context: ...ges = model.config.lang2id.keys()         if args.xlm_language in available_languages:             language = ar...

[View in documentation](run_generation.py_docs.md)

