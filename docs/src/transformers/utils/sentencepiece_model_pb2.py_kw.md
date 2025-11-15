# Keywords: sentencepiece_model_pb2.py

**File**: `src/transformers/utils/sentencepiece_model_pb2.py`
**Keywords extracted**: 100

---

## Keyword Index

### `EnumDescriptor`

Occurrences: 2

Context: ...'     ), )   _TRAINERSPEC_MODELTYPE = _descriptor.EnumDescriptor(     name="ModelType",     full_name="sentencepie...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `EnumValueDescriptor`

Occurrences: 10

Context: ...rnal_create_key,     values=[         _descriptor.EnumValueDescriptor(             name="UNIGRAM",             index=0,...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `FieldDescriptor`

Occurrences: 57

Context: ...rnal_create_key,     fields=[         _descriptor.FieldDescriptor(             name="input",             full_name=...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `FileDescriptor`

Occurrences: 1

Context: ...bol_database.Default()   DESCRIPTOR = _descriptor.FileDescriptor(     name="sentencepiece_model.proto",     packag...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `GeneratedProtocolMessageType`

Occurrences: 6

Context: ...Descriptor(DESCRIPTOR)  TrainerSpec = _reflection.GeneratedProtocolMessageType(     "TrainerSpec",     (_message.Message,),     ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...: sentencepiece_model.proto  # Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `ModelProto`

Occurrences: 21

Context: ...\x18\x01'         b" \x03(\x0b\x32'.sentencepiece.ModelProto.SentencePiece\x12\x30\n\x0ctrainer_spec\x18\x02" ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `ModelType`

Occurrences: 3

Context: ...      b" \x01(\x0e\x32$.sentencepiece.TrainerSpec.ModelType:\x07UNIGRAM\x12\x18\n\nvocab_size\x18\x04"       ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `NormalizerSpec`

Occurrences: 15

Context: ...8\x03"         b" \x01(\x0b\x32\x1d.sentencepiece.NormalizerSpec\x12\x33\n\x0eself_test_data\x18\x04"         b" \...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `RegisterEnumDescriptor`

Occurrences: 2

Context: ...ed_start=1294,     serialized_end=1347, ) _sym_db.RegisterEnumDescriptor(_TRAINERSPEC_MODELTYPE)  _MODELPROTO_SENTENCEPIEC...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `RegisterFileDescriptor`

Occurrences: 1

Context: ...types_by_name["ModelProto"] = _MODELPROTO _sym_db.RegisterFileDescriptor(DESCRIPTOR)  TrainerSpec = _reflection.GeneratedP...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `RegisterMessage`

Occurrences: 6

Context: ...scope:sentencepiece.TrainerSpec)     }, ) _sym_db.RegisterMessage(TrainerSpec)  NormalizerSpec = _reflection.Genera...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `SelfTestData`

Occurrences: 15

Context: ...\x18\x01'         b' \x03(\x0b\x32".sentencepiece.SelfTestData.Sample\x1a)\n\x06Sample\x12\r\n\x05input\x18\x01'...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `SentencePiece`

Occurrences: 12

Context: ...       b" \x03(\x0b\x32'.sentencepiece.ModelProto.SentencePiece\x12\x30\n\x0ctrainer_spec\x18\x02"         b" \x0...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `TrainerSpec`

Occurrences: 50

Context: ...\x18\x03"         b" \x01(\x0e\x32$.sentencepiece.TrainerSpec.ModelType:\x07UNIGRAM\x12\x18\n\nvocab_size\x18\x...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `accept_language`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="accept_language",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `add_dummy_prefix`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="add_dummy_prefix",             full_name="sentencepiece.Normalizer...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `bos_id`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="bos_id",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `bos_piece`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="bos_piece",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `byte_fallback`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="byte_fallback",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `character_coverage`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="character_coverage",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `class_scope`

Occurrences: 6

Context: ...ce_model_pb2",         # @@protoc_insertion_point(class_scope:sentencepiece.TrainerSpec)     }, ) _sym_db.Regis...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `containing_type`

Occurrences: 69

Context: ...iptor._internal_create_key,         ),     ],     containing_type=None,     serialized_options=None,     serialized...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `control_symbols`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="control_symbols",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `cpp_type`

Occurrences: 57

Context: ...        number=1,             type=9,             cpp_type=9,             label=3,             has_default_v...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `create_key`

Occurrences: 76

Context: ...ax="proto2",     serialized_options=b"H\003",     create_key=_descriptor._internal_create_key,     serialized_...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `default_value`

Occurrences: 57

Context: ...             has_default_value=False,             default_value=[],             message_type=None,             en...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `denormalizer_spec`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="denormalizer_spec",             full_name="sentencepiece.ModelProto...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `descriptor`

Occurrences: 1

Context: ...ns under the License. from google.protobuf import descriptor as _descriptor from google.protobuf import messag...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `enum_type`

Occurrences: 59

Context: ...ue=[],             message_type=None,             enum_type=None,             containing_type=None,          ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `enum_types`

Occurrences: 6

Context: ...   ],     extensions=[],     nested_types=[],     enum_types=[         _TRAINERSPEC_MODELTYPE,     ],     seri...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `eos_id`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="eos_id",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `eos_piece`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="eos_piece",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `escape_whitespaces`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="escape_whitespaces",             full_name="sentencepiece.Normalizer...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `extension_ranges`

Occurrences: 6

Context: ...     is_extendable=True,     syntax="proto2",     extension_ranges=[         (200, 536870912),     ],     oneofs=[],...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `extension_scope`

Occurrences: 57

Context: ...None,             is_extension=False,             extension_scope=None,             serialized_options=None,       ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `fields_by_name`

Occurrences: 10

Context: ...rt=1696,     serialized_end=2206, )  _TRAINERSPEC.fields_by_name["model_type"].enum_type = _TRAINERSPEC_MODELTYPE ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `full_name`

Occurrences: 65

Context: ...criptor.EnumDescriptor(     name="ModelType",     full_name="sentencepiece.TrainerSpec.ModelType",     filena...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `google.protobuf`

Occurrences: 4

Context: ...issions and # limitations under the License. from google.protobuf import descriptor as _descriptor from google.prot...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `hard_vocab_limit`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="hard_vocab_limit",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `has_default_value`

Occurrences: 57

Context: ...     cpp_type=9,             label=3,             has_default_value=False,             default_value=[],             ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `input_format`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="input_format",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `input_sentence_size`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="input_sentence_size",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `is_extendable`

Occurrences: 6

Context: ...ODELTYPE,     ],     serialized_options=None,     is_extendable=True,     syntax="proto2",     extension_ranges=[...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `is_extension`

Occurrences: 57

Context: ...ne,             containing_type=None,             is_extension=False,             extension_scope=None,         ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `max_sentence_length`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="max_sentence_length",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `max_sentencepiece_length`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="max_sentencepiece_length",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `message`

Occurrences: 1

Context: ...riptor as _descriptor from google.protobuf import message as _message from google.protobuf import reflectio...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `message_type`

Occurrences: 63

Context: ...=False,             default_value=[],             message_type=None,             enum_type=None,             con...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `message_types_by_name`

Occurrences: 4

Context: ..._spec"].message_type = _NORMALIZERSPEC DESCRIPTOR.message_types_by_name["TrainerSpec"] = _TRAINERSPEC DESCRIPTOR.message_...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `mining_sentence_size`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="mining_sentence_size",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `model_prefix`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="model_prefix",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="model_type",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `module_scope`

Occurrences: 1

Context: ...size"]._options = None # @@protoc_insertion_point(module_scope) ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `nested_types`

Occurrences: 6

Context: ...ate_key,         ),     ],     extensions=[],     nested_types=[],     enum_types=[         _TRAINERSPEC_MODELTY...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `nmodel_type`

Occurrences: 1

Context: ...odel_prefix\x18\x02"         b" \x01(\t\x12\x41\n\nmodel_type\x18\x03"         b" \x01(\x0e\x32$.sentencepiece....

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `normalization_rule_tsv`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="normalization_rule_tsv",             full_name="sentencepiece.Normalizer...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `normalizer_spec`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="normalizer_spec",             full_name="sentencepiece.ModelProto...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `num_sub_iterations`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="num_sub_iterations",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `num_threads`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="num_threads",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `nvocab_size`

Occurrences: 1

Context: ...piece.TrainerSpec.ModelType:\x07UNIGRAM\x12\x18\n\nvocab_size\x18\x04"         b" \x01(\x05:\x04\x38\x30\x30\x3...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `pad_id`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="pad_id",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `pad_piece`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="pad_piece",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `precompiled_charsmap`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="precompiled_charsmap",             full_name="sentencepiece.Normalizer...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `protoc_insertion_point`

Occurrences: 8

Context: ... import symbol_database as _symbol_database   # @@protoc_insertion_point(imports)  _sym_db = _symbol_database.Default()   ...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `rbyte_fallback`

Occurrences: 1

Context: ...required_chars\x18$"         b" \x01(\t\x12\x1c\n\rbyte_fallback\x18# \x01(\x08:\x05\x66\x61lse\x12+\n\x1dvocabula...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `reflection`

Occurrences: 1

Context: ...t message as _message from google.protobuf import reflection as _reflection from google.protobuf import symbol...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `remove_extra_whitespaces`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="remove_extra_whitespaces",             full_name="sentencepiece.Normalizer...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `required_chars`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="required_chars",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `ruse_all_vocab`

Occurrences: 1

Context: ...ard_vocab_limit\x18! \x01(\x08:\x04true\x12\x1c\n\ruse_all_vocab\x18"'         b" \x01(\x08:\x05\x66\x61lse\x12\x1...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `seed_sentencepiece_size`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="seed_sentencepiece_size",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `self_test_data`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="self_test_data",             full_name="sentencepiece.ModelProto...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `self_test_sample_size`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="self_test_sample_size",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `sentencepiece_model`

Occurrences: 2

Context: ...protocol buffer compiler.  DO NOT EDIT! # source: sentencepiece_model.proto  # Copyright 2022 The HuggingFace Team. All...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `serialized_end`

Occurrences: 8

Context: ...ized_options=None,     serialized_start=1294,     serialized_end=1347, ) _sym_db.RegisterEnumDescriptor(_TRAINERSP...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `serialized_options`

Occurrences: 76

Context: ...package="sentencepiece",     syntax="proto2",     serialized_options=b"H\003",     create_key=_descriptor._internal_cr...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `serialized_pb`

Occurrences: 1

Context: ... create_key=_descriptor._internal_create_key,     serialized_pb=(         b'\n\x19sentencepiece_model.proto\x12\r...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `serialized_start`

Occurrences: 8

Context: ...ining_type=None,     serialized_options=None,     serialized_start=1294,     serialized_end=1347, ) _sym_db.Register...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `shrinking_factor`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="shrinking_factor",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `shuffle_input_sentence`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="shuffle_input_sentence",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `split_by_number`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="split_by_number",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `split_by_unicode_script`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="split_by_unicode_script",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `split_by_whitespace`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="split_by_whitespace",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `split_digits`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="split_digits",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `symbol_database`

Occurrences: 1

Context: ...ection as _reflection from google.protobuf import symbol_database as _symbol_database   # @@protoc_insertion_point(...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `tbos_piece`

Occurrences: 1

Context: ...x18\n\tunk_piece\x18- \x01(\t:\x05<unk>\x12\x16\n\tbos_piece\x18."         b" \x01(\t:\x03<s>\x12\x17\n\teos_p...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `teos_piece`

Occurrences: 1

Context: ..._piece\x18."         b" \x01(\t:\x03<s>\x12\x17\n\teos_piece\x18/ \x01(\t:\x04</s>\x12\x18\n\tpad_piece\x18\x3...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `tpad_piece`

Occurrences: 1

Context: ...\x17\n\teos_piece\x18/ \x01(\t:\x04</s>\x12\x18\n\tpad_piece\x18\x30"         b" \x01(\t:\x05<pad>\x12\x1a\n\x...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `train_extremely_large_corpus`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="train_extremely_large_corpus",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `trainer_spec`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="trainer_spec",             full_name="sentencepiece.ModelProto...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `training_sentence_size`

Occurrences: 3

Context: ...   _descriptor.FieldDescriptor(             name="training_sentence_size",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `treat_whitespace_as_suffix`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="treat_whitespace_as_suffix",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `tunk_piece`

Occurrences: 1

Context: ...ad_id\x18+"         b" \x01(\x05:\x02-1\x12\x18\n\tunk_piece\x18- \x01(\t:\x05<unk>\x12\x16\n\tbos_piece\x18."...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `unk_id`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="unk_id",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `unk_piece`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="unk_piece",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `unk_surface`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="unk_surface",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `use_all_vocab`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="use_all_vocab",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `user_defined_symbols`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="user_defined_symbols",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="vocab_size",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

### `vocabulary_output_piece_score`

Occurrences: 2

Context: ...   _descriptor.FieldDescriptor(             name="vocabulary_output_piece_score",             full_name="sentencepiece.TrainerSpe...

[View in documentation](sentencepiece_model_pb2.py_docs.md)

