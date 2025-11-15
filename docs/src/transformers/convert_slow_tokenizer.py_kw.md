# Keywords: convert_slow_tokenizer.py

**File**: `src/transformers/convert_slow_tokenizer.py`
**Keywords extracted**: 241

---

## Keyword Index

### `.utils`

Occurrences: 2

Context: ...sion.parse("4.0.0"):             from transformers.utils import sentencepiece_model_pb2         else:     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `AddedToken`

Occurrences: 6

Context: ...m packaging import version from tokenizers import AddedToken, Regex, Tokenizer, decoders, normalizers, pre_tok...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `AddedTokens`

Occurrences: 2

Context: ...re not         # both user and control tokens are AddedTokens         # Add user defined symbols (type == 4) fr...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `AlbertConverter`

Occurrences: 4

Context: ... post_processor          return tokenizer   class AlbertConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `AlbertTokenizer`

Occurrences: 1

Context: ...turn tokenizer   SLOW_TO_FAST_CONVERTERS = {     "AlbertTokenizer": AlbertConverter,     "BartTokenizer": RobertaCo...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BartTokenizer`

Occurrences: 1

Context: ... = {     "AlbertTokenizer": AlbertConverter,     "BartTokenizer": RobertaConverter,     "BarthezTokenizer": Barth...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BarthezConverter`

Occurrences: 2

Context: ...o_ids("[SEP]")),             ],         )   class BarthezConverter(SpmConverter):     def unk_id(self, proto):      ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BarthezTokenizer`

Occurrences: 1

Context: ...rter,     "BartTokenizer": RobertaConverter,     "BarthezTokenizer": BarthezConverter,     "BertTokenizer": BertConv...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BertConverter`

Occurrences: 15

Context: ...izer:         raise NotImplementedError()   class BertConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BertGenerationConverter`

Occurrences: 1

Context: ...o_ids("[SEP]")),             ],         )   class BertGenerationConverter(SpmConverter):     pass   class PegasusConverter(...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BertNormalizer`

Occurrences: 8

Context: ..._case          tokenizer.normalizer = normalizers.BertNormalizer(             clean_text=True,             handle_...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BertPreTokenizer`

Occurrences: 7

Context: ...         tokenizer.pre_tokenizer = pre_tokenizers.BertPreTokenizer()          cls = str(self.original_tokenizer.cls_...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BertProcessing`

Occurrences: 1

Context: ...ix)         tokenizer.post_processor = processors.BertProcessing(             sep=(self.original_tokenizer.sep_tok...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BertTokenizer`

Occurrences: 1

Context: ...r,     "BarthezTokenizer": BarthezConverter,     "BertTokenizer": BertConverter,     "BigBirdTokenizer": BigBirdC...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BigBirdConverter`

Occurrences: 2

Context: ...   ],         )          return tokenizer   class BigBirdConverter(SpmConverter):     def post_processor(self):     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BigBirdTokenizer`

Occurrences: 1

Context: ...nverter,     "BertTokenizer": BertConverter,     "BigBirdTokenizer": BigBirdConverter,     "BlenderbotTokenizer": Bl...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BlenderbotConverter`

Occurrences: 2

Context: ...ce(prefix="##")          return tokenizer   class BlenderbotConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `BlenderbotTokenizer`

Occurrences: 1

Context: ...r,     "BigBirdTokenizer": BigBirdConverter,     "BlenderbotTokenizer": BlenderbotConverter,     "CamembertTokenizer": ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ByteFallback`

Occurrences: 4

Context: ...oders.Replace("▁", " "),                 decoders.ByteFallback(),                 decoders.Fuse(),             ]...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ByteLevel`

Occurrences: 22

Context: ...         tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=add_prefix_space)         tokeni...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `CLIPConverter`

Occurrences: 2

Context: ...o_ids("[SEP]")),             ],         )   class CLIPConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `CamembertConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class CamembertConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `CamembertTokenizer`

Occurrences: 1

Context: ... "BlenderbotTokenizer": BlenderbotConverter,     "CamembertTokenizer": CamembertConverter,     "CLIPTokenizer": CLIPCo...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `CodeGenTokenizer`

Occurrences: 1

Context: ...nverter,     "CLIPTokenizer": CLIPConverter,     "CodeGenTokenizer": GPT2Converter,     "ConvBertTokenizer": BertCon...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `CodeLlamaTokenizer`

Occurrences: 1

Context: ...erter,     "LlamaTokenizer": LlamaConverter,     "CodeLlamaTokenizer": LlamaConverter,     "GemmaTokenizer": GemmaConv...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ConvBertTokenizer`

Occurrences: 1

Context: ...rter,     "CodeGenTokenizer": GPT2Converter,     "ConvBertTokenizer": BertConverter,     "DebertaTokenizer": DebertaC...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `Converter`

Occurrences: 21

Context: ...ece[-1] != "," or not piece[-2].isdigit()   class Converter:     def __init__(self, original_tokenizer):     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `DebertaConverter`

Occurrences: 2

Context: ...ce(prefix="##")          return tokenizer   class DebertaConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `DebertaTokenizer`

Occurrences: 1

Context: ...ter,     "ConvBertTokenizer": BertConverter,     "DebertaTokenizer": DebertaConverter,     "DebertaV2Tokenizer": Deb...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `DebertaV2Converter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class DebertaV2Converter(SpmConverter):     def pre_tokenizer(self, replac...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `DistilBertTokenizer`

Occurrences: 1

Context: ...   "DebertaV2Tokenizer": DebertaV2Converter,     "DistilBertTokenizer": BertConverter,     "DPRReaderTokenizer": BertCo...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ElectraTokenizer`

Occurrences: 1

Context: ..."DPRContextEncoderTokenizer": BertConverter,     "ElectraTokenizer": BertConverter,     "FNetTokenizer": AlbertConve...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `FunnelConverter`

Occurrences: 2

Context: ...ce(prefix="##")          return tokenizer   class FunnelConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `FunnelTokenizer`

Occurrences: 1

Context: ...erter,     "FNetTokenizer": AlbertConverter,     "FunnelTokenizer": FunnelConverter,     "GPT2Tokenizer": GPT2Conve...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `GPT2Converter`

Occurrences: 3

Context: ...(suffix="</w>")          return tokenizer   class GPT2Converter(Converter):     def converted(         self, voca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `GemmaConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class GemmaConverter(SpmConverter):     handle_byte_fallback = True   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `GemmaSentencePieceExtractor`

Occurrences: 2

Context: ...cab_scores)          return vocab, merges   class GemmaSentencePieceExtractor(SentencePieceExtractor):     def extract(self, vo...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `GemmaTokenizer`

Occurrences: 1

Context: ...r,     "CodeLlamaTokenizer": LlamaConverter,     "GemmaTokenizer": GemmaConverter,     "Phi3Tokenizer": LlamaConve...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `GetPieceSize`

Occurrences: 2

Context: ...p.id_to_piece(index): index for index in range(sp.GetPieceSize())}          merges = generate_merges(vocab, voca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `HeliumConverter`

Occurrences: 1

Context: ...epend_scheme=prepend_scheme, split=False)   class HeliumConverter(SpmConverter):     handle_byte_fallback = True   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `HerbertConverter`

Occurrences: 2

Context: ...m_offsets=False)         return tokenizer   class HerbertConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `HerbertTokenizer`

Occurrences: 1

Context: ...nverter,     "GPT2Tokenizer": GPT2Converter,     "HerbertTokenizer": HerbertConverter,     "LayoutLMTokenizer": Bert...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...n sentencepiece_model_pb2     else:         raise ImportError(PROTOBUF_IMPORT_ERROR.format(error_message))   de...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `JiebaPreTokenizer`

Occurrences: 2

Context: ...  from .models.roformer.tokenization_utils import JiebaPreTokenizer          vocab = self.original_tokenizer.vocab   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `LayoutLMv2Converter`

Occurrences: 1

Context: ...False,         )         return tokenizer   class LayoutLMv2Converter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `LlamaConverter`

Occurrences: 4

Context: ... decoders.Fuse(),             ]         )   class LlamaConverter(SpmConverter):     handle_byte_fallback = True   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `LlamaTokenizer`

Occurrences: 1

Context: ...nverter,     "XGLMTokenizer": XGLMConverter,     "LlamaTokenizer": LlamaConverter,     "CodeLlamaTokenizer": Llama...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 1

Context: ...(self):         # the processor is defined in the LlamaTokenizerFast class.         return None   class MarkupLMConver...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `LongformerTokenizer`

Occurrences: 1

Context: ...  "LayoutXLMTokenizer": XLMRobertaConverter,     "LongformerTokenizer": RobertaConverter,     "LEDTokenizer": RobertaCo...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `LxmertTokenizer`

Occurrences: 1

Context: ...erter,     "LEDTokenizer": RobertaConverter,     "LxmertTokenizer": BertConverter,     "MarkupLMTokenizer": MarkupL...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MBart50Converter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class MBart50Converter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MBartConverter`

Occurrences: 2

Context: ...o_ids("[SEP]")),             ],         )   class MBartConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MPNetConverter`

Occurrences: 2

Context: ...ce(prefix="##")          return tokenizer   class MPNetConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MarkupLMConverter`

Occurrences: 2

Context: ...aTokenizerFast class.         return None   class MarkupLMConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MobileBertTokenizer`

Occurrences: 1

Context: ...erter,     "MPNetTokenizer": MPNetConverter,     "MobileBertTokenizer": BertConverter,     "MvpTokenizer": RobertaConve...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ModelProto`

Occurrences: 4

Context: ...el_pb2 = import_protobuf()          m = model_pb2.ModelProto()         with open(self.original_tokenizer.vocab...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MoshiConverter`

Occurrences: 1

Context: ...   ],         )          return tokenizer   class MoshiConverter(SpmConverter):     handle_byte_fallback = True   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `MvpTokenizer`

Occurrences: 1

Context: ...r,     "MobileBertTokenizer": BertConverter,     "MvpTokenizer": RobertaConverter,     "NllbTokenizer": NllbConv...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `NllbConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class NllbConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `NllbTokenizer`

Occurrences: 1

Context: ...erter,     "MvpTokenizer": RobertaConverter,     "NllbTokenizer": NllbConverter,     "OpenAIGPTTokenizer": OpenAI...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...  def converted(self) -> Tokenizer:         raise NotImplementedError()   class BertConverter(Converter):     def conve...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `OpenAIGPTConverter`

Occurrences: 2

Context: ...ce(prefix="##")          return tokenizer   class OpenAIGPTConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...optional. """  import warnings from typing import Optional  from packaging import version from tokenizers im...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `PROTOBUF_IMPORT_ERROR`

Occurrences: 2

Context: ...requires_backends from .utils.import_utils import PROTOBUF_IMPORT_ERROR   logger = logging.get_logger(__name__)   def imp...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ParakeetConverter`

Occurrences: 1

Context: ...     ("<s>", 1),             ],         )   class ParakeetConverter(SpmConverter):     handle_byte_fallback = True   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ParseFromString`

Occurrences: 4

Context: ...l_tokenizer.vocab_file, "rb") as f:             m.ParseFromString(f.read())         self.proto = m          if self...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `PegasusConverter`

Occurrences: 2

Context: ...nerationConverter(SpmConverter):     pass   class PegasusConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `PegasusTokenizer`

Occurrences: 1

Context: ...   "OpenAIGPTTokenizer": OpenAIGPTConverter,     "PegasusTokenizer": PegasusConverter,     "Qwen2Tokenizer": Qwen2Co...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `PreTokenizer`

Occurrences: 1

Context: ...         tokenizer.pre_tokenizer = pre_tokenizers.PreTokenizer.custom(JiebaPreTokenizer(vocab))          cls = s...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...transformer_tokenizer ([`~tokenization_utils_base.PreTrainedTokenizer`]):             Instance of a slow tokenizer to c...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...enizer for             [`~tokenization_utils_base.PreTrainedTokenizerFast`].        from_tiktoken (bool, optional): Whether...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `Qwen2Converter`

Occurrences: 2

Context: ..._id),         )          return tokenizer   class Qwen2Converter(Converter):     def converted(         self, voca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RealmTokenizer`

Occurrences: 1

Context: ...erter,     "Qwen2Tokenizer": Qwen2Converter,     "RealmTokenizer": BertConverter,     "ReformerTokenizer": Reforme...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ReformerConverter`

Occurrences: 2

Context: ...o_ids("<cls>")),             ],         )   class ReformerConverter(SpmConverter):     pass   class RemBertConverter(...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ReformerTokenizer`

Occurrences: 1

Context: ...verter,     "RealmTokenizer": BertConverter,     "ReformerTokenizer": ReformerConverter,     "RemBertTokenizer": RemB...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RemBertConverter`

Occurrences: 2

Context: ...ReformerConverter(SpmConverter):     pass   class RemBertConverter(SpmConverter):     # Inspired from AlbertConverte...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RemBertTokenizer`

Occurrences: 1

Context: ...     "ReformerTokenizer": ReformerConverter,     "RemBertTokenizer": RemBertConverter,     "RetriBertTokenizer": Ber...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RetriBertTokenizer`

Occurrences: 1

Context: ...r,     "RemBertTokenizer": RemBertConverter,     "RetriBertTokenizer": BertConverter,     "RobertaTokenizer": RobertaC...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RoFormerConverter`

Occurrences: 2

Context: ...ical)         )          return tokenizer   class RoFormerConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RoFormerTokenizer`

Occurrences: 1

Context: ...r,     "RobertaTokenizer": RobertaConverter,     "RoFormerTokenizer": RoFormerConverter,     "SeamlessM4TTokenizer": ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RobertaConverter`

Occurrences: 7

Context: ..._offsets=False)          return tokenizer   class RobertaConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RobertaProcessing`

Occurrences: 2

Context: ...l()         tokenizer.post_processor = processors.RobertaProcessing(             sep=(ot.sep_token, ot.sep_token_id),...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...er,     "RetriBertTokenizer": BertConverter,     "RobertaTokenizer": RobertaConverter,     "RoFormerTokenizer": RoFo...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SeamlessM4TConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class SeamlessM4TConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SentencePiece`

Occurrences: 7

Context: ....  All the conversions are grouped here to gather SentencePiece dependencies outside of the fast tokenizers files...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SentencePieceExtractor`

Occurrences: 3

Context: ...[1]) for val in merges]     return merges   class SentencePieceExtractor:     """     Extractor implementation for Sentenc...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 2

Context: ...sentencepiece")         from sentencepiece import SentencePieceProcessor          self.sp = SentencePieceProcessor()      ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SplinterConverter`

Occurrences: 2

Context: ...ce(prefix="##")          return tokenizer   class SplinterConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SplinterTokenizer`

Occurrences: 1

Context: ...erter,     "XLNetTokenizer": XLNetConverter,     "SplinterTokenizer": SplinterConverter,     "XGLMTokenizer": XGLMCon...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SpmConverter`

Occurrences: 24

Context: ...   ],         )          return tokenizer   class SpmConverter(Converter):     handle_byte_fallback = False     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SpmExtractor`

Occurrences: 4

Context: ...(Converter):     handle_byte_fallback = False     SpmExtractor = SentencePieceExtractor     special_tokens = {} ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `SqueezeBertTokenizer`

Occurrences: 1

Context: ...SeamlessM4TTokenizer": SeamlessM4TConverter,     "SqueezeBertTokenizer": BertConverter,     "T5Tokenizer": T5Converter, ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `StripAccents`

Occurrences: 3

Context: ...)             list_normalizers.append(normalizers.StripAccents())         if self.original_tokenizer.do_lower_ca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `T5Converter`

Occurrences: 2

Context: ...$B", eos], special_tokens=special_tokens)   class T5Converter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `TemplaceProcessor`

Occurrences: 1

Context: ...teLevel()          # Hack to have a ByteLevel and TemplaceProcessor         tokenizer.post_processor = processors.Rob...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `TemplateProcessing`

Occurrences: 28

Context: ...id          tokenizer.post_processor = processors.TemplateProcessing(             single=f"{cls}:0 $A:0 {sep}:0",     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ...for n in cs]     return dict(zip(bs, cs))   class TikTokenConverter:     """     A general tiktoken converter.     ""...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `Tiktoken`

Occurrences: 2

Context: ...    try:             logger.info("Converting from Tiktoken")             return TikTokenConverter(          ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `UdopConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class UdopConverter(SpmConverter):     def post_processor(self):     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `UdopTokenizer`

Occurrences: 1

Context: ...rtConverter,     "T5Tokenizer": T5Converter,     "UdopTokenizer": UdopConverter,     "WhisperTokenizer": WhisperC...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...n_bpe         except Exception:             raise ValueError(                 "`tiktoken` is required to read ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `WhisperConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class WhisperConverter(Converter):     def converted(self) -> Tokenizer:...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `WhisperTokenizer`

Occurrences: 1

Context: ...nverter,     "UdopTokenizer": UdopConverter,     "WhisperTokenizer": WhisperConverter,     "XLMRobertaTokenizer": XL...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `WhitespaceSplit`

Occurrences: 1

Context: ...nce(             [                 pre_tokenizers.WhitespaceSplit(),                 pre_tokenizers.Metaspace(repla...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `WordPiece`

Occurrences: 13

Context: ...ssors from tokenizers.models import BPE, Unigram, WordPiece  from .utils import is_protobuf_available, is_sen...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `XGLMConverter`

Occurrences: 2

Context: ...   ],         )          return tokenizer   class XGLMConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `XLMRobertaConverter`

Occurrences: 3

Context: ...to_ids("</s>")),             ],         )   class XLMRobertaConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `XLNetConverter`

Occurrences: 2

Context: ...to_ids("</s>")),             ],         )   class XLNetConverter(SpmConverter):     def vocab(self, proto):       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `__init__`

Occurrences: 11

Context: .../github.com/google/sentencepiece     """      def __init__(self, model: str):         requires_backends(self...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `_get_prepend_scheme`

Occurrences: 6

Context: ...ROTOBUF_IMPORT_ERROR.format(error_message))   def _get_prepend_scheme(add_prefix_space: bool, original_tokenizer) -> st...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...el()         if getattr(self.original_tokenizer, "add_bos_token", False):             bos = self.original_tokeniz...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `add_prefix_space`

Occurrences: 53

Context: ....format(error_message))   def _get_prepend_scheme(add_prefix_space: bool, original_tokenizer) -> str:     if add_pre...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tr(unk_token)) is not None:             tokenizer.add_special_tokens([str(unk_token)])          tokenizer.normalizer =...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `add_tokens`

Occurrences: 4

Context: ...  if p.type in [3, 4]         ]         tokenizer.add_tokens(             [                 AddedToken(token, ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `additional_special_tokens`

Occurrences: 8

Context: ...)|\s+""",         add_prefix_space=False,         additional_special_tokens=None,         **kwargs,     ):         self.vocab...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `allow_whitespace_only_pieces`

Occurrences: 1

Context: ...e: true     treat_whitespace_as_suffix: false     allow_whitespace_only_pieces: true     split_digits: true     byte_fallback: t...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `basic_tokenizer`

Occurrences: 23

Context: ...alse         if hasattr(self.original_tokenizer, "basic_tokenizer"):             tokenize_chinese_chars = self.orig...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...False):             bos = self.original_tokenizer.bos_token             bos_token_id = self.original_tokenize...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...s = self.original_tokenizer.bos_token             bos_token_id = self.original_tokenizer.bos_token_id           ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `bpe_ranks`

Occurrences: 17

Context: ...der         merges = list(self.original_tokenizer.bpe_ranks.keys())         unk_token = self.original_tokeniz...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `bpe_vocab`

Occurrences: 4

Context: ...zer.vocab_file).extract(vocab_scores)             bpe_vocab = {word: i for i, (word, score) in enumerate(voca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `byte_encoder`

Occurrences: 2

Context: ...e_ranks = load_tiktoken_bpe(tiktoken_url)         byte_encoder = bytes_to_unicode()          def token_bytes_to_...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `byte_fallback`

Occurrences: 7

Context: ...,                 fuse_unk=False,                 byte_fallback=False,             )         )          tokenizer...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ...d from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `check_number_comma`

Occurrences: 3

Context: ... vocab_scores)         return vocab, merges   def check_number_comma(piece: str) -> bool:     return len(piece) < 2 or...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `clean_text`

Occurrences: 6

Context: ...malizer = normalizers.BertNormalizer(             clean_text=True,             handle_chinese_chars=tokenize_c...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...izer()          cls = str(self.original_tokenizer.cls_token)         sep = str(self.original_tokenizer.sep_to...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `cls_token_id`

Occurrences: 23

Context: ... = str(self.original_tokenizer.sep_token)         cls_token_id = self.original_tokenizer.cls_token_id         se...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `continuing_subword_prefix`

Occurrences: 8

Context: ...es,                 dropout=None,                 continuing_subword_prefix="",                 end_of_word_suffix="",       ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...tokens         prefixes = self.original_tokenizer.convert_ids_to_tokens(prefix_token_ids)         eos = self.original_tok...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...ter,     "Phi3Tokenizer": LlamaConverter, }   def convert_slow_tokenizer(transformer_tokenizer, from_tiktoken=False) -> To...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 31

Context: ...id         dot_token_id = self.original_tokenizer.convert_tokens_to_ids(".")          if self.original_tokenizer.padding_...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `converted`

Occurrences: 22

Context: ....original_tokenizer = original_tokenizer      def converted(self) -> Tokenizer:         raise NotImplementedE...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `converter_class`

Occurrences: 2

Context: ...TO_FAST_CONVERTERS and not from_tiktoken:         converter_class = SLOW_TO_FAST_CONVERTERS[tokenizer_class_name]  ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `decoder`

Occurrences: 24

Context: ...n_id),             ],         )         tokenizer.decoder = decoders.WordPiece(prefix="##")          return...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `do_lower_case`

Occurrences: 28

Context: ...ars = False         strip_accents = False         do_lower_case = False         if hasattr(self.original_tokenize...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `dot_token_id`

Occurrences: 2

Context: ...self.original_tokenizer.question_token_id         dot_token_id = self.original_tokenizer.convert_tokens_to_ids("...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `enable_padding`

Occurrences: 1

Context: ...malized=False, special=False)])         tokenizer.enable_padding(pad_token="<pad>", pad_id=3)         return token...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `end_of_turn`

Occurrences: 1

Context: ...pecial     special_tokens = {"<start_of_turn>", "<end_of_turn>"}      """"     split_by_unicode_script: true   ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `end_of_word_suffix`

Occurrences: 10

Context: ...        unk_token=str(unk_token),                 end_of_word_suffix="</w>",                 fuse_unk=False,          ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `eos_token`

Occurrences: 7

Context: ...token, 0.0),             (self.original_tokenizer.eos_token, 0.0),         ]          if self.original_tokeni...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...ens = [             (eos, self.original_tokenizer.eos_token_id),         ]         return processors.TemplatePro...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `error_message`

Occurrences: 2

Context: ...ogging.get_logger(__name__)   def import_protobuf(error_message=""):     if is_sentencepiece_available():        ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `extra_id_`

Occurrences: 1

Context: ... for piece in proto.pieces]         vocab += [(f"<extra_id_{i}>", 0.0) for i in range(num_extra_ids - 1, -1, ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `extract`

Occurrences: 4

Context: ...eProcessor()         self.sp.Load(model)      def extract(self, vocab_scores=None) -> tuple[dict[str, int],...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `extract_vocab_merges_from_model`

Occurrences: 2

Context: ...else additional_special_tokens         )      def extract_vocab_merges_from_model(self, tiktoken_url: str):         try:           ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `from_tiktoken`

Occurrences: 3

Context: ...def convert_slow_tokenizer(transformer_tokenizer, from_tiktoken=False) -> Tokenizer:     """     Utilities to con...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `fuse_unk`

Occurrences: 12

Context: ...       end_of_word_suffix="</w>",                 fuse_unk=False,             )         )          if tokeni...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `generate_merges`

Occurrences: 3

Context: ..._scheme = "never"     return prepend_scheme   def generate_merges(vocab, vocab_scores):     reverse = vocab_scores ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s import PROTOBUF_IMPORT_ERROR   logger = logging.get_logger(__name__)   def import_protobuf(error_message="")...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `google.protobuf`

Occurrences: 2

Context: ...b2     if is_protobuf_available():         import google.protobuf          if version.parse(google.protobuf.__versi...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `handle_byte_fallback`

Occurrences: 11

Context: ...rn tokenizer   class SpmConverter(Converter):     handle_byte_fallback = False     SpmExtractor = SentencePieceExtractor...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `handle_chinese_chars`

Occurrences: 6

Context: ...malizer(             clean_text=True,             handle_chinese_chars=tokenize_chinese_chars,             strip_accents...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `id_to_piece`

Occurrences: 2

Context: ...     """         sp = self.sp         vocab = {sp.id_to_piece(index): index for index in range(sp.GetPieceSize(...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `ignore_merges`

Occurrences: 2

Context: ..._unk=False))         if hasattr(tokenizer.model, "ignore_merges"):             tokenizer.model.ignore_merges = Tr...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `import_protobuf`

Occurrences: 5

Context: ...ROR   logger = logging.get_logger(__name__)   def import_protobuf(error_message=""):     if is_sentencepiece_availa...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...available, logging, requires_backends from .utils.import_utils import PROTOBUF_IMPORT_ERROR   logger = logging.g...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `is_protobuf_available`

Occurrences: 2

Context: ...mport BPE, Unigram, WordPiece  from .utils import is_protobuf_available, is_sentencepiece_available, logging, requires_ba...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...dPiece  from .utils import is_protobuf_available, is_sentencepiece_available, logging, requires_backends from .utils.import_ut...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `keep_accents`

Occurrences: 3

Context: ...         ]         if not self.original_tokenizer.keep_accents:             list_normalizers.append(normalizers....

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `list_normalizers`

Occurrences: 26

Context: ...      ]      def normalizer(self, proto):         list_normalizers = [             normalizers.Replace("``", '"'),  ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `list_pretokenizers`

Occurrences: 4

Context: ...zer(self, replacement, add_prefix_space):         list_pretokenizers = []         if self.original_tokenizer.split_by_...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `load_tiktoken_bpe`

Occurrences: 2

Context: ...       try:             from tiktoken.load import load_tiktoken_bpe         except Exception:             raise Value...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...         if (             self.original_tokenizer.mask_token is not None             and self.original_tokeniz...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ... not None             and self.original_tokenizer.mask_token_id < self.original_tokenizer.offset         ):      ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `mask_token_sent`

Occurrences: 2

Context: ...0),         ]          if self.original_tokenizer.mask_token_sent is not None:             vocab += [(self.original...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `merged_with_previous`

Occurrences: 1

Context: ...space):         return pre_tokenizers.Split(" ", "merged_with_previous")      def unk_id(self, proto):         unk_id = ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...c.unk_id      def tokenizer(self, proto):         model_type = proto.trainer_spec.model_type         vocab_sco...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `normalizer`

Occurrences: 25

Context: ....basic_tokenizer.do_lower_case          tokenizer.normalizer = normalizers.BertNormalizer(             clean_t...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `normalizer_spec`

Occurrences: 6

Context: ...elf, proto):         precompiled_charsmap = proto.normalizer_spec.precompiled_charsmap         _normalizers = [    ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `num_extra_ids`

Occurrences: 2

Context: ...pmConverter):     def vocab(self, proto):         num_extra_ids = self.original_tokenizer._extra_ids         voca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `original_tokenizer`

Occurrences: 180

Context: ...  def _get_prepend_scheme(add_prefix_space: bool, original_tokenizer) -> str:     if add_prefix_space:         prepend...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `override_index`

Occurrences: 3

Context: ...not any(x[0] == "\t" for x in vocab):             override_index = next((i for i, x in enumerate(vocab) if x[0] ==...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...import warnings from typing import Optional  from packaging import version from tokenizers import AddedToken,...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `pad_id`

Occurrences: 1

Context: ...      tokenizer.enable_padding(pad_token="<pad>", pad_id=3)         return tokenizer      def vocab(self, ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...   vocab = [             (self.original_tokenizer.pad_token, 0.0),             (self.original_tokenizer.eos_t...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...s_to_ids(".")          if self.original_tokenizer.padding_side == "right":             pair = f"{cls}:0 $A:0 {qu...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `piece_l`

Occurrences: 7

Context: ...   for index in range(1, len(merge)):             piece_l, piece_r = merge[:index], merge[index:]          ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `piece_r`

Occurrences: 7

Context: ...dex in range(1, len(merge)):             piece_l, piece_r = merge[:index], merge[index:]             if pie...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `piece_score`

Occurrences: 2

Context: ...everse else vocab      merges = []     for merge, piece_score in vocab_scores.items():         local = []      ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `post_processor`

Occurrences: 42

Context: ...riginal_tokenizer.sep_token_id          tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `pre_tokenizer`

Occurrences: 29

Context: ...ercase=do_lower_case,         )         tokenizer.pre_tokenizer = pre_tokenizers.BertPreTokenizer()          cls ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `pre_tokenizers`

Occurrences: 36

Context: ...edToken, Regex, Tokenizer, decoders, normalizers, pre_tokenizers, processors from tokenizers.models import BPE, Un...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `precompiled_charsmap`

Occurrences: 24

Context: ...kenizer      def normalizer(self, proto):         precompiled_charsmap = proto.normalizer_spec.precompiled_charsmap     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `prefix_template`

Occurrences: 3

Context: ...id = self.original_tokenizer.eos_token_id         prefix_template = " ".join([f"{token}:0" for token in prefixes]) ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `prefix_token_ids`

Occurrences: 3

Context: ...tokenizer.decoder = decoders.ByteLevel()          prefix_token_ids = self.original_tokenizer.prefix_tokens         p...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...       prefix_token_ids = self.original_tokenizer.prefix_tokens         prefixes = self.original_tokenizer.conver...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `prepend_scheme`

Occurrences: 22

Context: ...kenizer) -> str:     if add_prefix_space:         prepend_scheme = "always"         if not getattr(original_tokeni...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `question_token`

Occurrences: 1

Context: ...n)         question = str(self.original_tokenizer.question_token)         dot = "."         cls_token_id = self.or...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `question_token_id`

Occurrences: 3

Context: ...id = self.original_tokenizer.sep_token_id         question_token_id = self.original_tokenizer.question_token_id      ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `requires_backends`

Occurrences: 6

Context: ...f_available, is_sentencepiece_available, logging, requires_backends from .utils.import_utils import PROTOBUF_IMPORT_E...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `sentencepiece`

Occurrences: 12

Context: ...    if is_sentencepiece_available():         from sentencepiece import sentencepiece_model_pb2          return se...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `sentencepiece_model`

Occurrences: 2

Context: ...blob/6225e08edb2577757163b3f5dbba4c0b670ef445/src/sentencepiece_model.proto#L299C29-L299C33)         spm_added_tokens =...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `sentencepiece_model_pb2`

Occurrences: 7

Context: ...ce_available():         from sentencepiece import sentencepiece_model_pb2          return sentencepiece_model_pb2     if is...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `sentencepiece_model_pb2_new`

Occurrences: 1

Context: ... else:             from transformers.utils import sentencepiece_model_pb2_new as sentencepiece_model_pb2         return sentenc...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ..._token)         sep = str(self.original_tokenizer.sep_token)         cls_token_id = self.original_tokenizer.c...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `sep_token_id`

Occurrences: 23

Context: ...id = self.original_tokenizer.cls_token_id         sep_token_id = self.original_tokenizer.sep_token_id          t...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `single_word`

Occurrences: 1

Context: ...edToken(token, normalized=False, special=special, single_word=True)                 for id, token, special in s...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `special_tokens`

Occurrences: 35

Context: ...f"{cls}:0 $A:0 {sep}:0 $B:1 {sep}:1",             special_tokens=[                 (cls, cls_token_id),           ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `split_by_number`

Occurrences: 1

Context: ...}      """"     split_by_unicode_script: true     split_by_number: true     split_by_whitespace: true     treat_whi...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `split_by_punct`

Occurrences: 1

Context: ...okenizers = []         if self.original_tokenizer.split_by_punct:             list_pretokenizers.append(pre_tokeni...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `split_by_unicode_script`

Occurrences: 1

Context: ..."<start_of_turn>", "<end_of_turn>"}      """"     split_by_unicode_script: true     split_by_number: true     split_by_whit...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `split_by_whitespace`

Occurrences: 1

Context: ...nicode_script: true     split_by_number: true     split_by_whitespace: true     treat_whitespace_as_suffix: false     a...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `split_digits`

Occurrences: 1

Context: ... false     allow_whitespace_only_pieces: true     split_digits: true     byte_fallback: true     """      def no...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `spm_added_tokens`

Occurrences: 6

Context: ...entencepiece_model.proto#L299C29-L299C33)         spm_added_tokens = [             (id, p.piece, p.type == 3 or p.pi...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `start_of_turn`

Occurrences: 1

Context: ...must be marked as special     special_tokens = {"<start_of_turn>", "<end_of_turn>"}      """"     split_by_unicod...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `strip_accents`

Occurrences: 31

Context: ...)          tokenize_chinese_chars = False         strip_accents = False         do_lower_case = False         if ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tiktoken.load`

Occurrences: 1

Context: ...tiktoken_url: str):         try:             from tiktoken.load import load_tiktoken_bpe         except Exception...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tiktoken_url`

Occurrences: 2

Context: ... )      def extract_vocab_merges_from_model(self, tiktoken_url: str):         try:             from tiktoken.loa...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `token_bytes_to_string`

Occurrences: 4

Context: ...   byte_encoder = bytes_to_unicode()          def token_bytes_to_string(b):             return "".join([byte_encoder[ord(...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `token_suffix`

Occurrences: 3

Context: ...         tokenizer_info_str = "#version:"         token_suffix = "</w>"          vocab = self.original_tokenizer...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `token_to_id`

Occurrences: 1

Context: ...se,             )         )          if tokenizer.token_to_id(str(unk_token)) is not None:             tokenize...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `token_type_id`

Occurrences: 1

Context: ...g(             single=f"{cls}:2 $A:0 {sep}:0",  # token_type_id is 2 for Funnel transformer             pair=f"{c...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...self) -> Tokenizer:         from .models.roformer.tokenization_utils import JiebaPreTokenizer          vocab = self.or...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...nce.      Args:         transformer_tokenizer ([`~tokenization_utils_base.PreTrainedTokenizer`]):             Instance of a...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 20

Context: ...str(self.original_tokenizer.unk_token)))          tokenize_chinese_chars = False         strip_accents = False         do_...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenizer`

Occurrences: 136

Context: ...    vocab = self.original_tokenizer.vocab         tokenizer = Tokenizer(WordPiece(vocab, unk_token=str(self.o...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenizer_class_name`

Occurrences: 3

Context: ...utils_base.PreTrainedTokenizerFast`]     """      tokenizer_class_name = transformer_tokenizer.__class__.__name__     if...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenizer_info_str`

Occurrences: 2

Context: ...r):     def converted(self) -> Tokenizer:         tokenizer_info_str = "#version:"         token_suffix = "</w>"      ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenizers`

Occurrences: 8

Context: ... under the License. """ Utilities to convert slow tokenizers in their fast tokenizers counterparts.  All the c...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `tokenizers.models`

Occurrences: 1

Context: ...ers, normalizers, pre_tokenizers, processors from tokenizers.models import BPE, Unigram, WordPiece  from .utils impor...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `trainer_spec`

Occurrences: 6

Context: ...())         self.proto = m          if self.proto.trainer_spec.byte_fallback and not self.handle_byte_fallback: ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `transformer_tokenizer`

Occurrences: 6

Context: ...": LlamaConverter, }   def convert_slow_tokenizer(transformer_tokenizer, from_tiktoken=False) -> Tokenizer:     """     U...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode`

Occurrences: 1

Context: ...      )          return tokenizer   # Copied from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...ion__) < version.parse("4.0.0"):             from transformers.utils import sentencepiece_model_pb2         else:     ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `treat_whitespace_as_suffix`

Occurrences: 1

Context: ...by_number: true     split_by_whitespace: true     treat_whitespace_as_suffix: false     allow_whitespace_only_pieces: true    ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `trim_offsets`

Occurrences: 6

Context: ... ],             )         else:             # XXX trim_offsets=False actually means this post_processor doesn't ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...SentencePiece optional. """  import warnings from typing import Optional  from packaging import version fr...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `unk_id`

Occurrences: 31

Context: ... piece.score) for piece in proto.pieces]      def unk_id(self, proto):         return proto.trainer_spec.u...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `unk_piece`

Occurrences: 2

Context: ...                     unk_token=proto.trainer_spec.unk_piece,                     fuse_unk=True,              ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `unk_token`

Occurrences: 29

Context: ...ab         tokenizer = Tokenizer(WordPiece(vocab, unk_token=str(self.original_tokenizer.unk_token)))         ...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...f, proto):         return self.original_tokenizer.unk_token_id      def post_processor(self):         return pro...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `use_regex`

Occurrences: 2

Context: ..., "add_prefix_space", False),                     use_regex=False,                 ),             ]         )...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `version`

Occurrences: 6

Context: ...rom typing import Optional  from packaging import version from tokenizers import AddedToken, Regex, Tokeniz...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `vocab`

Occurrences: 144

Context: ..."     return prepend_scheme   def generate_merges(vocab, vocab_scores):     reverse = vocab_scores is not...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `vocab_file`

Occurrences: 20

Context: ...Proto()         with open(self.original_tokenizer.vocab_file, "rb") as f:             m.ParseFromString(f.read...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `vocab_scores`

Occurrences: 22

Context: ...eturn prepend_scheme   def generate_merges(vocab, vocab_scores):     reverse = vocab_scores is not None     voca...

[View in documentation](convert_slow_tokenizer.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...dependency on SentencePiece optional. """  import warnings from typing import Optional  from packaging impor...

[View in documentation](convert_slow_tokenizer.py_docs.md)

