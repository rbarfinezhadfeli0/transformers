# Keywords: test_modeling_vision_encoder_decoder.py

**File**: `tests/models/vision_encoder_decoder/test_modeling_vision_encoder_decoder.py`
**Keywords extracted**: 263

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         BartForCausalLM,         BertLMHeadModel...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `BartModelTester`

Occurrences: 2

Context: ...ention_mask from ..bart.test_modeling_bart import BartModelTester from ..bert.test_modeling_bert import BertModelTe...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...  )     from transformers.modeling_outputs import BaseModelOutput   if is_vision_available():     import PIL     fr...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `BertModelTester`

Occurrences: 3

Context: ...ModelTester from ..bert.test_modeling_bert import BertModelTester from ..deit.test_modeling_deit import DeiTModelTe...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `DeiT2RobertaModelTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class DeiT2RobertaModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `DeiTModelTester`

Occurrences: 2

Context: ...ModelTester from ..deit.test_modeling_deit import DeiTModelTester from ..donut.test_modeling_donut_swin import Donu...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `Donut2GPT2Test`

Occurrences: 1

Context: ...rained(self):         pass   @require_torch class Donut2GPT2Test(EncoderDecoderMixin, unittest.TestCase):     supp...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `DonutModelIntegrationTest`

Occurrences: 1

Context: ...ision @require_torch @require_sentencepiece class DonutModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `DonutProcessor`

Occurrences: 4

Context: ...ackaging import version  from transformers import DonutProcessor, NougatProcessor, TrOCRProcessor from transformer...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `DonutSwinModel`

Occurrences: 2

Context: ...      BertLMHeadModel,         DeiTModel,         DonutSwinModel,         GPT2LMHeadModel,         LayoutLMv3Model...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `DonutSwinModelTester`

Occurrences: 2

Context: ...ster from ..donut.test_modeling_donut_swin import DonutSwinModelTester from ..gpt2.test_modeling_gpt2 import GPT2ModelTe...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `EncoderDecoderMixin`

Occurrences: 8

Context: ...s import ViTImageProcessor   @require_torch class EncoderDecoderMixin:     supports_sdpa = False      def get_encoder_d...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `GPT2ModelTester`

Occurrences: 3

Context: ...ModelTester from ..gpt2.test_modeling_gpt2 import GPT2ModelTester from ..layoutlmv3.test_modeling_layoutlmv3 import...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `GitHub`

Occurrences: 4

Context: ...t the authors recently updated the numbers on the GitHub page https://github.com/allenai/s2orc\n\n###### A...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `Image`

Occurrences: 3

Context: ...n_available():     import PIL     from PIL import Image      from transformers import ViTImageProcessor  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `LayoutLMv32TrOCR`

Occurrences: 1

Context: ...rained(self):         pass   @require_torch class LayoutLMv32TrOCR(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `LayoutLMv3ModelTester`

Occurrences: 2

Context: ...from ..layoutlmv3.test_modeling_layoutlmv3 import LayoutLMv3ModelTester from ..swin.test_modeling_swin import SwinModelTe...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `NougatModelIntegrationTest`

Occurrences: 1

Context: ...e_nltk @require_torch @require_vision @slow class NougatModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `NougatProcessor`

Occurrences: 2

Context: ...version  from transformers import DonutProcessor, NougatProcessor, TrOCRProcessor from transformers.testing_utils i...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ... submodule.__class__.__name__                 if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                     raise ValueEr...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `Swin2BartModelTest`

Occurrences: 1

Context: ...er_token_labels,         }   @require_torch class Swin2BartModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `SwinModel`

Occurrences: 2

Context: ...GPT2LMHeadModel,         LayoutLMv3Model,         SwinModel,         TrOCRForCausalLM,         VisionEncoderD...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `SwinModelTester`

Occurrences: 2

Context: ...ModelTester from ..swin.test_modeling_swin import SwinModelTester from ..trocr.test_modeling_trocr import TrOCRStan...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `TemporaryDirectory`

Occurrences: 5

Context: ...2[np.isnan(out_2)] = 0              with tempfile.TemporaryDirectory() as tmpdirname:                 enc_dec_model.sa...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `TestCase`

Occurrences: 11

Context: ...iT2RobertaModelTest(EncoderDecoderMixin, unittest.TestCase):     def get_pretrained_model_and_inputs(self): ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `TrOCRModelIntegrationTest`

Occurrences: 1

Context: ...      pass   @require_vision @require_torch class TrOCRModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `TrOCRStandaloneDecoderModelTester`

Occurrences: 3

Context: ...delTester from ..trocr.test_modeling_trocr import TrOCRStandaloneDecoderModelTester from ..vit.test_modeling_vit import ViTModelTeste...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `VIT2GPT2Test`

Occurrences: 1

Context: ...rained(self):         pass   @require_torch class VIT2GPT2Test(EncoderDecoderMixin, unittest.TestCase):     supp...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     else:                 with self.assertRaises(ValueError):                     model_sdpa_explicit = Visio...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ViT2BertModelTest`

Occurrences: 1

Context: ...er_token_labels,         }   @require_torch class ViT2BertModelTest(EncoderDecoderMixin, unittest.TestCase):     supp...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ViT2GPT2ModelIntegrationTest`

Occurrences: 1

Context: ...atol=1e-4)   @require_vision @require_torch class ViT2GPT2ModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ViT2TrOCR`

Occurrences: 1

Context: ...rained(self):         pass   @require_torch class ViT2TrOCR(EncoderDecoderMixin, unittest.TestCase):     supp...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ViTImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ViTImageProcessor   @require_torch class EncoderDecoderMixin:     s...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ViTModelTester`

Occurrences: 4

Context: ...erModelTester from ..vit.test_modeling_vit import ViTModelTester   if is_torch_available():     import numpy as np...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `VisionEncoderDecoderConfig`

Occurrences: 3

Context: ...     SwinModel,         TrOCRForCausalLM,         VisionEncoderDecoderConfig,         VisionEncoderDecoderModel,         ViTMo...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 34

Context: ...alLM,         VisionEncoderDecoderConfig,         VisionEncoderDecoderModel,         ViTModel,     )     from transformers.mo...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `add_cross_attention`

Occurrences: 8

Context: ...     self.assertTrue(enc_dec_model.config.decoder.add_cross_attention)         self.assertTrue(enc_dec_model.config.is_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `add_special_tokens`

Occurrences: 6

Context: ... = processor.tokenizer(             "<s_docvqa>", add_special_tokens=False, return_tensors="pt"         ).input_ids.to...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `after_outputs`

Occurrences: 6

Context: ...  enc_dec_model.to(torch_device)                  after_outputs = enc_dec_model(                     pixel_values...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...        ).to(torch_device)          torch.testing.assert_close(logits[0, 0, :10], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...onEncoderDecoderModel.from_pretrained(tmpdirname, attn_implementation="sdpa")                 model_sdpa_explicit = mod...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `bad_words_ids`

Occurrences: 4

Context: ..._cache=True,             num_beams=1,             bad_words_ids=[[processor.tokenizer.unk_token_id]],            ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ...= outputs.sequences             preds = tokenizer.batch_decode(output_ids, skip_special_tokens=True)            ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...al-testing/tiny-random-roberta"         )         batch_size = 13         pixel_values = floats_tensor(       ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `bert_model_tester`

Occurrences: 4

Context: ...     def prepare_config_and_inputs(self):         bert_model_tester = BertModelTester(self)         deit_model_tester...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...coder_start_token_id=enc_dec_model.config.decoder.bos_token_id,             max_length=decoder_config.max_length...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `cached_property`

Occurrences: 5

Context: ...rt tempfile import unittest from functools import cached_property  from datasets import load_dataset from huggingfa...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model`

Occurrences: 2

Context: ... (decoder_config.vocab_size,))         )      def check_encoder_decoder_model(         self, config, decoder_config, decoder_in...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained`

Occurrences: 3

Context: ... (decoder_config.vocab_size,))         )      def check_encoder_decoder_model_from_pretrained(         self,         config,         decoder_co...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained_configs`

Occurrences: 2

Context: ...ned_model_and_inputs(self):         pass      def check_encoder_decoder_model_from_pretrained_configs(         self, config, decoder_config, decoder_in...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_generate`

Occurrences: 5

Context: ...ntion_input_seq_len, seq_len),         )      def check_encoder_decoder_model_generate(self, config, decoder_config, pixel_values=None, ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_output_attentions`

Occurrences: 7

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_encoder_decoder_model_output_attentions(         self,         config,         decoder_co...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_save_and_load`

Occurrences: 2

Context: ... (decoder_config.vocab_size,))         )      def check_save_and_load(         self, config, decoder_config, decoder_in...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `check_save_and_load_encoder_decoder_model`

Occurrences: 2

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_save_and_load_encoder_decoder_model(         self, config, decoder_config, decoder_in...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...e in model_eager.named_modules():                 class_name = submodule.__class__.__name__                 if...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `cross_attention_input_seq_len`

Occurrences: 12

Context: ...n(cross_attentions), num_decoder_layers)          cross_attention_input_seq_len = decoder_input_ids.shape[-1]         self.assert...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `cross_attentions`

Occurrences: 24

Context: ... decoder_input_ids.shape[-1]),         )          cross_attentions = outputs_encoder_decoder["cross_attentions"]    ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...oderModelTester(             self, batch_size=13, d_model=32, max_position_embeddings=512         )        ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset from huggingface_hub import h...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_attention_mask`

Occurrences: 71

Context: ... self, config, decoder_config, decoder_input_ids, decoder_attention_mask, pixel_values=None, **kwargs     ):         encod...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_attentions`

Occurrences: 24

Context: ....num_attention_heads, seq_len, seq_len))          decoder_attentions = outputs_encoder_decoder["decoder_attentions"]  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_attn`

Occurrences: 3

Context: ...l.encoder._supports_sdpa else "eager"             decoder_attn = "sdpa" if model.decoder._supports_sdpa else "ea...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_choice_labels`

Occurrences: 6

Context: ...ls,             decoder_token_labels,             decoder_choice_labels,             encoder_attention_mask,             ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_config`

Occurrences: 131

Context: ...      def get_encoder_decoder_model(self, config, decoder_config):         pass      def prepare_config_and_inputs...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_config_and_inputs`

Occurrences: 14

Context: ..._model_tester.prepare_config_and_inputs()         decoder_config_and_inputs = bert_model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_input_ids`

Occurrences: 139

Context: ...ed_configs(         self, config, decoder_config, decoder_input_ids, decoder_attention_mask, pixel_values=None, **kwa...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_input_mask`

Occurrences: 4

Context: ...,             decoder_token_type_ids,             decoder_input_mask,             decoder_sequence_labels,            ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_inputs_dict`

Occurrences: 4

Context: ...encoder_config_and_inputs         decoder_config, decoder_inputs_dict = decoder_config_and_inputs         decoder_input...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_model`

Occurrences: 45

Context: ...lues=None, **kwargs     ):         encoder_model, decoder_model = self.get_encoder_decoder_model(config, decoder_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_pretrained_model_name_or_path`

Occurrences: 1

Context: ..._or_path=encoder_tmp_dirname,                     decoder_pretrained_model_name_or_path=decoder_tmp_dirname,                 )           ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_sequence_labels`

Occurrences: 6

Context: ..._ids,             decoder_input_mask,             decoder_sequence_labels,             decoder_token_labels,             de...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_start_token_id`

Occurrences: 8

Context: ...c_model.generate(             inputs,             decoder_start_token_id=enc_dec_model.config.decoder.pad_token_id,       ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_tmp_dirname`

Occurrences: 3

Context: ...                 tempfile.TemporaryDirectory() as decoder_tmp_dirname,             ):                 enc_dec_model.enc...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_token_labels`

Occurrences: 8

Context: ...             decoder_sequence_labels,             decoder_token_labels,             decoder_choice_labels,             e...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `decoder_token_type_ids`

Occurrences: 6

Context: ...onfig,             decoder_input_ids,             decoder_token_type_ids,             decoder_input_mask,             deco...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `default_image`

Occurrences: 3

Context: ...").to(torch_device)      @cached_property     def default_image(self):         filepath = hf_hub_download(       ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `default_model`

Occurrences: 3

Context: ...ailable() else None      @cached_property     def default_model(self):         return VisionEncoderDecoderModel.f...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `default_processor`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return TrOCRProcessor.from_pretrai...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `deit_model_tester`

Occurrences: 2

Context: ...bert_model_tester = BertModelTester(self)         deit_model_tester = DeiTModelTester(self)         encoder_config_an...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `early_stopping`

Occurrences: 3

Context: ...coder.config.max_position_embeddings,             early_stopping=True,             pad_token_id=processor.tokenize...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...er_encoder = SwinModelTester(self, batch_size=13, embed_dim=32)         model_tester_decoder = BartModelTeste...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `enc_dec_model`

Occurrences: 92

Context: ...coder_decoder_config.decoder.is_decoder)          enc_dec_model = VisionEncoderDecoderModel(encoder_decoder_confi...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_attention_mask`

Occurrences: 2

Context: ...s,             decoder_choice_labels,             encoder_attention_mask,             _,         ) = decoder_config_and_in...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_attentions`

Occurrences: 21

Context: ...       output_attentions=True,         )          encoder_attentions = outputs_encoder_decoder["encoder_attentions"]  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...below that `SDPA` layers are present)             encoder_attn = "sdpa" if model.encoder._supports_sdpa else "ea...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_config`

Occurrences: 3

Context: ...s_dict = self.prepare_config_and_inputs()         encoder_config, decoder_config = inputs_dict["config"], inputs_d...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_config_and_inputs`

Occurrences: 14

Context: ...deit_model_tester = DeiTModelTester(self)         encoder_config_and_inputs = deit_model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_decoder_config`

Occurrences: 3

Context: ..._mask, pixel_values=None, **kwargs     ):         encoder_decoder_config = VisionEncoderDecoderConfig.from_encoder_decoder...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...lOutput(last_hidden_state=outputs_encoder_decoder.encoder_hidden_states[-1])         outputs_encoder_decoder = enc_dec_mo...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_model`

Occurrences: 56

Context: ..._mask, pixel_values=None, **kwargs     ):         encoder_model, decoder_model = self.get_encoder_decoder_model(c...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...+ (decoder_config.vocab_size,))         )         encoder_outputs = BaseModelOutput(last_hidden_state=outputs_encod...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_pretrained_model_name_or_path`

Occurrences: 1

Context: ...m_encoder_decoder_pretrained(                     encoder_pretrained_model_name_or_path=encoder_tmp_dirname,                     decoder_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_seq_len`

Occurrences: 2

Context: ...n(cross_attentions), num_decoder_layers)          encoder_seq_len = ((config.image_size // config.patch_size) ** 2)...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `encoder_tmp_dirname`

Occurrences: 3

Context: ...                 tempfile.TemporaryDirectory() as encoder_tmp_dirname,                 tempfile.TemporaryDirectory() as...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...  sequence = sequence.replace(processor.tokenizer.eos_token, "").replace(processor.tokenizer.pad_token, "")  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `eos_token_id`

Occurrences: 30

Context: ... length         if hasattr(enc_dec_model.config, "eos_token_id"):             enc_dec_model.config.eos_token_id ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `expected_generation`

Occurrences: 2

Context: ...generation(generated, fix_markdown=False)         expected_generation = "\n\n# Nougat: Neural Optical Understanding for...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `expected_raw_generation`

Occurrences: 2

Context: ...s.sequences, skip_special_tokens=True)[0]         expected_raw_generation = "# Nougat: Neural Optical Understanding for Aca...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `expected_sequence`

Occurrences: 2

Context: ...oken          # verify generated sequence         expected_sequence = "<s_menu><s_nm> CINNAMON SUGAR</s_nm><s_unitpri...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `expected_shape`

Occurrences: 14

Context: ...tputs.logits          # verify the logits         expected_shape = torch.Size((1, 1, model.decoder.config.vocab_si...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `expected_slice`

Occurrences: 13

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor(             [-1.4502, -4.6683, -0...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `extra_inputs`

Occurrences: 2

Context: ... = model_tester_decoder.prepare_config_and_inputs(extra_inputs=True)         config, pixel_values, labels = enco...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `fix_markdown`

Occurrences: 1

Context: ...ed = processor.post_process_generation(generated, fix_markdown=False)         expected_generation = "\n\n# Nouga...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...ownload(             repo_id="hf-internal-testing/fixtures_docvqa", filename="nougat_pdf.png", repo_type="dataset" ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `fixtures_ocr`

Occurrences: 2

Context: ...      dataset = load_dataset("hf-internal-testing/fixtures_ocr", split="train")         image = dataset[1]["imag...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...available, )  from ...test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bart.te...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `from_encoder_decoder_configs`

Occurrences: 2

Context: ...coder_decoder_config = VisionEncoderDecoderConfig.from_encoder_decoder_configs(config, decoder_config)         self.assertTrue(e...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 4

Context: ...        enc_dec_model = VisionEncoderDecoderModel.from_encoder_decoder_pretrained(**kwargs)         enc_dec_model.to(torch_device) ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 20

Context: ...        enc_dec_model = VisionEncoderDecoderModel.from_pretrained(tmpdirname)                 enc_dec_model.to(torc...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `functools`

Occurrences: 1

Context: ....  import re import tempfile import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `generate_step`

Occurrences: 2

Context: ...self.assertLessEqual(max_diff, 1e-4)          def generate_step(pixel_values):             outputs = model.genera...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `generated_output`

Occurrences: 8

Context: ...bos token id, so use pad_token_id instead         generated_output = enc_dec_model.generate(             inputs,    ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `generation_config`

Occurrences: 8

Context: ..._token_id = None         if hasattr(enc_dec_model.generation_config, "eos_token_id"):             enc_dec_model.gener...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `get_encoder_decoder_model`

Occurrences: 23

Context: ...rDecoderMixin:     supports_sdpa = False      def get_encoder_decoder_model(self, config, decoder_config):         pass      ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `get_pretrained_model_and_inputs`

Occurrences: 4

Context: ...re_config_and_inputs(self):         pass      def get_pretrained_model_and_inputs(self):         pass      def check_encoder_decode...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...torch_device)         model.train()         model.gradient_checkpointing_enable()         model.config.decoder_start_token_id = 0...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import hf_hub_download from packaging import version  from transformers ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...er_decoder = BartModelTester(self, batch_size=13, hidden_size=32, max_position_embeddings=512)         encoder_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ..._property  from datasets import load_dataset from huggingface_hub import hf_hub_download from packaging import vers...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rom ...test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bart.test_modeling_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...        loc = "ydshieh/vit-gpt2-coco-en"          image_processor = ViTImageProcessor.from_pretrained(loc)         ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...    text_seq_length = input_ids.shape[-1]         image_seq_length = (encoder_model.config.input_size // encoder_mod...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `image_size`

Occurrences: 16

Context: ...atches + 1 (we add 1 for the [CLS] token)         image_size = to_2tuple(encoder_model.config.image_size)     ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...nputs()         (             config,             input_ids,             bbox,             pixel_values,     ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `input_ids_dict`

Occurrences: 16

Context: ...    def test_encoder_decoder_model(self):         input_ids_dict = self.prepare_config_and_inputs()         self.c...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `input_mask`

Occurrences: 1

Context: ...l_values,             token_type_ids,             input_mask,             sequence_labels,             token_l...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `input_size`

Occurrences: 1

Context: ...         image_seq_length = (encoder_model.config.input_size // encoder_model.config.patch_size) ** 2 + 1     ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...st_training_gradient_checkpointing(self):         inputs_dict = self.prepare_config_and_inputs()         encode...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...   self.assertTrue(encoder_decoder_config.decoder.is_decoder)          enc_dec_model = VisionEncoderDecoderMod...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...l()          self.assertTrue(enc_dec_model.config.is_encoder_decoder)          outputs_encoder_decoder = enc_dec_model...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_modelin...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_modeling_common import floats_te...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      )         encoder_outputs = BaseModelOutput(last_hidden_state=outputs_encoder_decoder.encoder_hidden_states[-1]...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ...ools import cached_property  from datasets import load_dataset from huggingface_hub import hf_hub_download from ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `max_diff`

Occurrences: 10

Context: ...       out_1[np.isnan(out_1)] = 0                 max_diff = np.amax(np.abs(out_1 - out_2))                 ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `max_length`

Occurrences: 17

Context: ...ec_model.config.decoder.pad_token_id,             max_length=decoder_config.max_length,         )         self...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ...tModelTester(self, batch_size=13, hidden_size=32, max_position_embeddings=512)         encoder_config_and_inputs = model_te...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...l.generate(             pixel_values,             min_length=1,             max_length=3584,             bad_w...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...ntation="sdpa"                     )              model_eager = VisionEncoderDecoderModel.from_pretrained(     ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ... 0         model.config.pad_token_id = 0          model_inputs = {             "pixel_values": inputs_dict["pixe...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...    model.save_pretrained(tmpdirname)             model_sdpa = VisionEncoderDecoderModel.from_pretrained(tmpdi...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `model_sdpa_explicit`

Occurrences: 5

Context: ...sdpa" and decoder_attn == "sdpa":                 model_sdpa_explicit = VisionEncoderDecoderModel.from_pretrained(tmpdi...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `model_tester_decoder`

Occurrences: 10

Context: ...Tester(self, batch_size=13, embed_dim=32)         model_tester_decoder = BartModelTester(self, batch_size=13, hidden_siz...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `model_tester_encoder`

Occurrences: 10

Context: ...     def prepare_config_and_inputs(self):         model_tester_encoder = SwinModelTester(self, batch_size=13, embed_dim=...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...el,         ViTModel,     )     from transformers.modeling_outputs import BaseModelOutput   if is_vision_available()...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...)              for name, submodule in model_eager.named_modules():                 class_name = submodule.__class...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...)         enc_dec_model.eval()         with torch.no_grad():             outputs = enc_dec_model(          ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `nougat_pdf`

Occurrences: 1

Context: ...="hf-internal-testing/fixtures_docvqa", filename="nougat_pdf.png", repo_type="dataset"         )         image...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...rtEqual(encoder_attentions[0].shape[-3:], (config.num_attention_heads, seq_len, seq_len))          decoder_attentions =...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `num_beams`

Occurrences: 4

Context: ...ate(                 pixel_values, max_length=16, num_beams=4, return_dict_in_generate=True, output_scores=Tr...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ... batch_size,                 model.encoder.config.num_channels,                 model.encoder.config.image_size,...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `num_decoder_layers`

Occurrences: 30

Context: ...uts_encoder_decoder["decoder_attentions"]         num_decoder_layers = (             decoder_config.num_decoder_layers...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ... self.assertEqual(len(encoder_attentions), config.num_hidden_layers)          # in ViT, the seq_len equals the number...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...o_2tuple(encoder_model.config.patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `numpy`

Occurrences: 9

Context: ...ModelTester   if is_torch_available():     import numpy as np     import torch      from transformers imp...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...ttention_mask=decoder_attention_mask,             output_attentions=True,         )          encoder_attentions = out...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=decoder_attention_mask,             output_hidden_states=True,         )         self.assertEqual(        ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...rue, output_scores=True             )             output_ids = outputs.sequences             preds = tokenizer...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `output_scores`

Occurrences: 5

Context: ...th=16, num_beams=4, return_dict_in_generate=True, output_scores=True             )             output_ids = outpu...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `outputs_encoder_decoder`

Occurrences: 33

Context: ...enc_dec_model.config.is_encoder_decoder)          outputs_encoder_decoder = enc_dec_model(             pixel_values=pixel_v...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... from huggingface_hub import hf_hub_download from packaging import version  from transformers import DonutPro...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...enizer.eos_token, "").replace(processor.tokenizer.pad_token, "")         sequence = re.sub(r"<.*?>", "", sequ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...      # Bert does not have a bos token id, so use pad_token_id instead         generated_output = enc_dec_model....

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ...o_2tuple(encoder_model.config.image_size)         patch_size = to_2tuple(encoder_model.config.patch_size)     ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `pixel_values`

Occurrences: 116

Context: ...onfig, decoder_input_ids, decoder_attention_mask, pixel_values=None, **kwargs     ):         encoder_decoder_con...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `post_process_generation`

Occurrences: 1

Context: ...tprocessed sequence         generated = processor.post_process_generation(generated, fix_markdown=False)         expected_g...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 30

Context: ...f, config, decoder_config):         pass      def prepare_config_and_inputs(self):         pass      def get_pretrained_model...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 2

Context: ...    decoder_config_and_inputs = bert_model_tester.prepare_config_and_inputs_for_decoder()         config, pixel_values, _ = encoder_confi...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `random_attention_mask`

Occurrences: 3

Context: ...modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bart.test_modeling_bart import BartModelTe...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...:         filepath = hf_hub_download(             repo_id="hf-internal-testing/fixtures_docvqa", filename="...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ting/fixtures_docvqa", filename="nougat_pdf.png", repo_type="dataset"         )         image = Image.open(fi...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `require_levenshtein`

Occurrences: 2

Context: ...ssor from transformers.testing_utils import (     require_levenshtein,     require_nltk,     require_sentencepiece,    ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `require_nltk`

Occurrences: 2

Context: ...sting_utils import (     require_levenshtein,     require_nltk,     require_sentencepiece,     require_torch,   ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... (     require_levenshtein,     require_nltk,     require_sentencepiece,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `require_torch`

Occurrences: 13

Context: ...     require_nltk,     require_sentencepiece,     require_torch,     require_vision,     slow,     to_2tuple,    ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `require_vision`

Occurrences: 5

Context: ...    require_sentencepiece,     require_torch,     require_vision,     slow,     to_2tuple,     torch_device, ) fro...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...nput_ids,         decoder_attention_mask,         return_dict,         pixel_values=None,         **kwargs,    ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `return_dict_in_generate`

Occurrences: 5

Context: ...        pixel_values, max_length=16, num_beams=4, return_dict_in_generate=True, output_scores=True             )           ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...or         pixel_values = processor(images=image, return_tensors="pt").pixel_values.to(torch_device)          # fo...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_answer`

Occurrences: 3

Context: ... "<s_docvqa><s_question>{user_input}</s_question><s_answer>"         question = "When is the coffee break?" ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_cashprice`

Occurrences: 2

Context: ...l><s_total><s_total_price> 17,000</s_total_price><s_cashprice> 20,000</s_cashprice><s_changeprice> 3,000</s_cha...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_changeprice`

Occurrences: 2

Context: .../s_total_price><s_cashprice> 20,000</s_cashprice><s_changeprice> 3,000</s_changeprice></s_total>"  # noqa: E231  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_class`

Occurrences: 2

Context: ...ted sequence         self.assertEqual(sequence, "<s_class><advertisement/></s_class>")          # verify sc...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_cnt`

Occurrences: 2

Context: ...ON SUGAR</s_nm><s_unitprice> 17,000</s_unitprice><s_cnt> 1 x</s_cnt><s_price> 17,000</s_price></s_menu><s...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_cord`

Occurrences: 2

Context: ...er_input_ids = processor.tokenizer(             "<s_cord-v2>", add_special_tokens=False, return_tensors="p...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_docvqa`

Occurrences: 2

Context: ...er_input_ids = processor.tokenizer(             "<s_docvqa>", add_special_tokens=False, return_tensors="pt" ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_menu`

Occurrences: 2

Context: ... generated sequence         expected_sequence = "<s_menu><s_nm> CINNAMON SUGAR</s_nm><s_unitprice> 17,000<...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_nm`

Occurrences: 2

Context: ...ed sequence         expected_sequence = "<s_menu><s_nm> CINNAMON SUGAR</s_nm><s_unitprice> 17,000</s_uni...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_price`

Occurrences: 2

Context: ...nitprice> 17,000</s_unitprice><s_cnt> 1 x</s_cnt><s_price> 17,000</s_price></s_menu><s_sub_total><s_subtota...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_question`

Occurrences: 4

Context: ...p 2: generation         task_prompt = "<s_docvqa><s_question>{user_input}</s_question><s_answer>"         ques...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_rvlcdip`

Occurrences: 2

Context: ...er_input_ids = processor.tokenizer(             "<s_rvlcdip>", add_special_tokens=False, return_tensors="pt" ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_sub_total`

Occurrences: 2

Context: ...t> 1 x</s_cnt><s_price> 17,000</s_price></s_menu><s_sub_total><s_subtotal_price> 17,000</s_subtotal_price></s_s...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_subtotal_price`

Occurrences: 2

Context: ...><s_price> 17,000</s_price></s_menu><s_sub_total><s_subtotal_price> 17,000</s_subtotal_price></s_sub_total><s_total>...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_total`

Occurrences: 2

Context: ...al_price> 17,000</s_subtotal_price></s_sub_total><s_total><s_total_price> 17,000</s_total_price><s_cashpric...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_total_price`

Occurrences: 2

Context: ... 17,000</s_subtotal_price></s_sub_total><s_total><s_total_price> 17,000</s_total_price><s_cashprice> 20,000</s_ca...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `s_unitprice`

Occurrences: 2

Context: ..._sequence = "<s_menu><s_nm> CINNAMON SUGAR</s_nm><s_unitprice> 17,000</s_unitprice><s_cnt> 1 x</s_cnt><s_price>...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...ry() as tmpdirname:                 enc_dec_model.save_pretrained(tmpdirname)                 enc_dec_model = Visio...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `seq_len`

Occurrences: 20

Context: ... config.num_hidden_layers)          # in ViT, the seq_len equals the number of patches + 1 (we add 1 for th...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `sequence_labels`

Occurrences: 1

Context: ...ken_type_ids,             input_mask,             sequence_labels,             token_labels,         ) = encoder_co...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `sequences_scores`

Occurrences: 1

Context: ...pred in preds]              return preds, outputs.sequences_scores.detach().cpu().numpy()          preds, scores = g...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...       preds = tokenizer.batch_decode(output_ids, skip_special_tokens=True)             preds = [pred.strip() for pred ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `supports_sdpa`

Occurrences: 6

Context: ...r   @require_torch class EncoderDecoderMixin:     supports_sdpa = False      def get_encoder_decoder_model(self, ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `task_prompt`

Occurrences: 6

Context: ... atol=1e-4)          # step 2: generation         task_prompt = "<s_docvqa><s_question>{user_input}</s_question...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `tempfile`

Occurrences: 6

Context: ... limitations under the License.  import re import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model`

Occurrences: 1

Context: ...ape[0],) + (decoder_config.max_length,))      def test_encoder_decoder_model(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained`

Occurrences: 1

Context: ...rom_pretrained_configs(**input_ids_dict)      def test_encoder_decoder_model_from_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_configs`

Occurrences: 1

Context: ..._encoder_decoder_model(**input_ids_dict)      def test_encoder_decoder_model_from_pretrained_configs(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_return_dict`

Occurrences: 1

Context: ...ned(**input_ids_dict, return_dict=False)      def test_encoder_decoder_model_from_pretrained_return_dict(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_generate`

Occurrences: 1

Context: ...odel_output_attentions(**input_ids_dict)      def test_encoder_decoder_model_generate(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_output_attentions`

Occurrences: 1

Context: ..._encoder_decoder_model(**input_ids_dict)      def test_encoder_decoder_model_output_attentions(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_forward_pass`

Occurrences: 1

Context: ...ath).convert("RGB")         return image      def test_forward_pass(self):         processor = self.default_processor...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_generation(self):         processor = self.default_processor...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_inference_coco_en`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_coco_en(self):         loc = "ydshieh/vit-gpt2-coco-en"  ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_inference_cordv2`

Occurrences: 1

Context: ...l=1e-4             )         )      @slow     def test_inference_cordv2(self):         processor = DonutProcessor.from_pr...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_inference_docvqa`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_docvqa(self):         processor = DonutProcessor.from_pr...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_inference_handwritten`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_handwritten(self):         model = VisionEncoderDecoderModel....

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_inference_printed`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_printed(self):         model = VisionEncoderDecoderModel....

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_inference_rvlcdip`

Occurrences: 1

Context: ...l=1e-4             )         )      @slow     def test_inference_rvlcdip(self):         processor = DonutProcessor.from_pr...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_bart`

Occurrences: 1

Context: ...or, ids_tensor, random_attention_mask from ..bart.test_modeling_bart import BartModelTester from ..bert.test_modeling_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_bert`

Occurrences: 1

Context: ..._modeling_bart import BartModelTester from ..bert.test_modeling_bert import BertModelTester from ..deit.test_modeling_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_modeling_common import floats_tensor, ids_tensor, random_attentio...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_deit`

Occurrences: 1

Context: ..._modeling_bert import BertModelTester from ..deit.test_modeling_deit import DeiTModelTester from ..donut.test_modeling...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_donut_swin`

Occurrences: 1

Context: ...modeling_deit import DeiTModelTester from ..donut.test_modeling_donut_swin import DonutSwinModelTester from ..gpt2.test_mode...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_swin`

Occurrences: 1

Context: ...youtlmv3 import LayoutLMv3ModelTester from ..swin.test_modeling_swin import SwinModelTester from ..trocr.test_modeling...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_trocr`

Occurrences: 1

Context: ...modeling_swin import SwinModelTester from ..trocr.test_modeling_trocr import TrOCRStandaloneDecoderModelTester from ..v...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_modeling_vit`

Occurrences: 1

Context: ...port TrOCRStandaloneDecoderModelTester from ..vit.test_modeling_vit import ViTModelTester   if is_torch_available(): ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_real_model_save_load_from_pretrained`

Occurrences: 6

Context: ...).loss         loss.backward()      @slow     def test_real_model_save_load_from_pretrained(self):         model_2, inputs = self.get_pretrai...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_save_and_load_from_encoder_decoder_pretrained`

Occurrences: 1

Context: ...lf.check_save_and_load(**input_ids_dict)      def test_save_and_load_from_encoder_decoder_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_save_and_load_from_pretrained`

Occurrences: 1

Context: ...ined(**input_ids_dict, return_dict=True)      def test_save_and_load_from_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...p for now because I don't understand it")     def test_sdpa_can_dispatch_composite_models(self):         if not self.supports_sdpa:        ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...decoder_model_generate(**input_ids_dict)      def test_training_gradient_checkpointing(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...NougatProcessor, TrOCRProcessor from transformers.testing_utils import (     require_levenshtein,     require_nlt...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e cats         img = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         pixel_values = im...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `text_seq_length`

Occurrences: 2

Context: ... patches + 1 (we add 1 for the CLS token)         text_seq_length = input_ids.shape[-1]         image_seq_length = ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `tmp_dirname`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dirname:                 model_2.save_pretrained(tmp_dirn...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `token_labels`

Occurrences: 1

Context: ...ut_mask,             sequence_labels,             token_labels,         ) = encoder_config_and_inputs         (d...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...      bbox,             pixel_values,             token_type_ids,             input_mask,             sequence_lab...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `torch`

Occurrences: 39

Context: ...ch_available():     import numpy as np     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `torch_device`

Occurrences: 59

Context: ...     require_vision,     slow,     to_2tuple,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `transformers`

Occurrences: 7

Context: ..._hub_download from packaging import version  from transformers import DonutProcessor, NougatProcessor, TrOCRProc...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...derDecoderModel,         ViTModel,     )     from transformers.modeling_outputs import BaseModelOutput   if is_vision_available()...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...utProcessor, NougatProcessor, TrOCRProcessor from transformers.testing_utils import (     require_levenshtein,     require_nlt...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...    slow,     to_2tuple,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `unittest`

Occurrences: 18

Context: ...er the License.  import re import tempfile import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `unk_token_id`

Occurrences: 4

Context: ...,             bad_words_ids=[[processor.tokenizer.unk_token_id]],             output_scores=True,             re...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...  #  disable cache for now         decoder_config.use_cache = False         return {             "config": co...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `user_input`

Occurrences: 2

Context: ...ion         task_prompt = "<s_docvqa><s_question>{user_input}</s_question><s_answer>"         question = "When...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `version`

Occurrences: 3

Context: ..._hub import hf_hub_download from packaging import version  from transformers import DonutProcessor, NougatP...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `vit_model_tester`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         vit_model_tester = ViTModelTester(self)         bert_model_tester ...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...shape, (decoder_input_ids.shape + (decoder_config.vocab_size,))         )      def check_encoder_decoder_model...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...en equals:         seq_len = encoder_model.config.window_size**2         self.assertEqual(encoder_attentions[0]...

[View in documentation](test_modeling_vision_encoder_decoder.py_docs.md)

