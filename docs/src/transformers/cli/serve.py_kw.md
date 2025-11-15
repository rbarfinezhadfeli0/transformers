# Keywords: serve.py

**File**: `src/transformers/cli/serve.py`
**Keywords extracted**: 353

---

## Keyword Index

### `Annotated`

Occurrences: 16

Context: ...O from threading import Thread from typing import Annotated, Optional, TypedDict, Union  import typer from hu...

[View in documentation](serve.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...     is_vision_available, )  from .. import (     AutoConfig,     LogitsProcessorList,     PreTrainedTokenizer...

[View in documentation](serve.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoProcessor,         BitsAndBytesConfig,         GenerationCo...

[View in documentation](serve.py_docs.md)

### `BaseModel`

Occurrences: 3

Context: ...nseCreateParamsStreaming     from pydantic import BaseModel, TypeAdapter, ValidationError      # Expand OpenA...

[View in documentation](serve.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 5

Context: ...nsformers import (         AutoProcessor,         BitsAndBytesConfig,         GenerationConfig,         PreTrainedMode...

[View in documentation](serve.py_docs.md)

### `BytesIO`

Occurrences: 3

Context: ...textlib import asynccontextmanager from io import BytesIO from threading import Thread from typing import A...

[View in documentation](serve.py_docs.md)

### `CORSMiddleware`

Occurrences: 2

Context: ...Exception     from fastapi.middleware.cors import CORSMiddleware     from fastapi.responses import JSONResponse, S...

[View in documentation](serve.py_docs.md)

### `CancelledError`

Occurrences: 2

Context: ...await asyncio.sleep(0)             except asyncio.CancelledError:                 self.running_continuous_batching...

[View in documentation](serve.py_docs.md)

### `ChatCompletion`

Occurrences: 5

Context: ...reateParamsBase     from openai.types.chat import ChatCompletion, ChatCompletionMessage, ChatCompletionMessagePara...

[View in documentation](serve.py_docs.md)

### `ChatCompletionChunk`

Occurrences: 5

Context: ...types.chat.chat_completion_chunk import (         ChatCompletionChunk,         ChoiceDelta,         ChoiceDeltaToolCall...

[View in documentation](serve.py_docs.md)

### `ChatCompletionMessage`

Occurrences: 3

Context: ...    from openai.types.chat import ChatCompletion, ChatCompletionMessage, ChatCompletionMessageParam     from openai.types...

[View in documentation](serve.py_docs.md)

### `ChatCompletionMessageParam`

Occurrences: 2

Context: ...hat import ChatCompletion, ChatCompletionMessage, ChatCompletionMessageParam     from openai.types.chat.chat_completion_chunk ...

[View in documentation](serve.py_docs.md)

### `Choice`

Occurrences: 4

Context: ...INE from openai.types.chat.chat_completion import Choice from tokenizers.decoders import DecodeStream  imp...

[View in documentation](serve.py_docs.md)

### `ChoiceChunk`

Occurrences: 2

Context: ....chat_completion_chunk import (         Choice as ChoiceChunk,     )     from openai.types.chat.completion_crea...

[View in documentation](serve.py_docs.md)

### `ChoiceDelta`

Occurrences: 2

Context: ...unk import (         ChatCompletionChunk,         ChoiceDelta,         ChoiceDeltaToolCall,         ChoiceDelta...

[View in documentation](serve.py_docs.md)

### `ChoiceDeltaToolCall`

Occurrences: 5

Context: ...ChatCompletionChunk,         ChoiceDelta,         ChoiceDeltaToolCall,         ChoiceDeltaToolCallFunction,     )     f...

[View in documentation](serve.py_docs.md)

### `ChoiceDeltaToolCallFunction`

Occurrences: 3

Context: ...ChoiceDelta,         ChoiceDeltaToolCall,         ChoiceDeltaToolCallFunction,     )     from openai.types.chat.chat_completion...

[View in documentation](serve.py_docs.md)

### `CompletionCreateParamsStreaming`

Occurrences: 3

Context: ...openai.types.chat.completion_create_params import CompletionCreateParamsStreaming     from openai.types.responses import (         ...

[View in documentation](serve.py_docs.md)

### `ContinuousBatchingManager`

Occurrences: 2

Context: ...     from ..generation.continuous_batching import ContinuousBatchingManager, RequestStatus  if is_librosa_available():     im...

[View in documentation](serve.py_docs.md)

### `DecodeStream`

Occurrences: 3

Context: ...ion import Choice from tokenizers.decoders import DecodeStream  import transformers from transformers.models.aut...

[View in documentation](serve.py_docs.md)

### `FastAPI`

Occurrences: 5

Context: ...lable:     import uvicorn     from fastapi import FastAPI, HTTPException     from fastapi.middleware.cors i...

[View in documentation](serve.py_docs.md)

### `GenerationConfig`

Occurrences: 8

Context: ...utoProcessor,         BitsAndBytesConfig,         GenerationConfig,         PreTrainedModel,     )      from ..gener...

[View in documentation](serve.py_docs.md)

### `Generator`

Occurrences: 7

Context: ...port time import uuid from collections.abc import Generator, Iterable from contextlib import asynccontextmana...

[View in documentation](serve.py_docs.md)

### `HF_HUB_OFFLINE`

Occurrences: 2

Context: ... model_info from huggingface_hub.constants import HF_HUB_OFFLINE from openai.types.chat.chat_completion import Cho...

[View in documentation](serve.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](serve.py_docs.md)

### `Image`

Occurrences: 2

Context: ...sa  if is_vision_available():     from PIL import Image  serve_dependencies_available = (     is_pydantic...

[View in documentation](serve.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...t serve_dependencies_available:             raise ImportError(                 "Missing dependencies for the se...

[View in documentation](serve.py_docs.md)

### `JSONResponse`

Occurrences: 8

Context: ... CORSMiddleware     from fastapi.responses import JSONResponse, StreamingResponse     from openai.types.audio.tr...

[View in documentation](serve.py_docs.md)

### `LogitsProcessorList`

Occurrences: 2

Context: ...vailable, )  from .. import (     AutoConfig,     LogitsProcessorList,     PreTrainedTokenizerFast,     ProcessorMixin,...

[View in documentation](serve.py_docs.md)

### `Modality`

Occurrences: 7

Context: ...NS.keys())  X_REQUEST_ID = "x-request-id"   class Modality(enum.Enum):     LLM = "LLM"     VLM = "VLM"     S...

[View in documentation](serve.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...                                  file = tempfile.NamedTemporaryFile(suffix=".png", delete=False)                     ...

[View in documentation](serve.py_docs.md)

### `PreTrainedModel`

Occurrences: 10

Context: ...AndBytesConfig,         GenerationConfig,         PreTrainedModel,     )      from ..generation.continuous_batching...

[View in documentation](serve.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 6

Context: ...rt (     AutoConfig,     LogitsProcessorList,     PreTrainedTokenizerFast,     ProcessorMixin,     TextIteratorStreamer, ) ...

[View in documentation](serve.py_docs.md)

### `ProcessorMixin`

Occurrences: 5

Context: ...tsProcessorList,     PreTrainedTokenizerFast,     ProcessorMixin,     TextIteratorStreamer, ) from ..utils import ...

[View in documentation](serve.py_docs.md)

### `Request`

Occurrences: 6

Context: ...ents."             )          from fastapi import Request          @app.post("/v1/chat/completions")       ...

[View in documentation](serve.py_docs.md)

### `RequestStatus`

Occurrences: 2

Context: ...inuous_batching import ContinuousBatchingManager, RequestStatus  if is_librosa_available():     import librosa  i...

[View in documentation](serve.py_docs.md)

### `ResponseCompletedEvent`

Occurrences: 2

Context: ...ypes.responses import (         Response,         ResponseCompletedEvent,         ResponseContentPartAddedEvent,         R...

[View in documentation](serve.py_docs.md)

### `ResponseContentPartAddedEvent`

Occurrences: 2

Context: ...Response,         ResponseCompletedEvent,         ResponseContentPartAddedEvent,         ResponseContentPartDoneEvent,         Re...

[View in documentation](serve.py_docs.md)

### `ResponseContentPartDoneEvent`

Occurrences: 2

Context: ...t,         ResponseContentPartAddedEvent,         ResponseContentPartDoneEvent,         ResponseCreatedEvent,         ResponseEr...

[View in documentation](serve.py_docs.md)

### `ResponseCreateParamsStreaming`

Occurrences: 3

Context: ...nai.types.responses.response_create_params import ResponseCreateParamsStreaming     from pydantic import BaseModel, TypeAdapter, ...

[View in documentation](serve.py_docs.md)

### `ResponseCreatedEvent`

Occurrences: 2

Context: ...nt,         ResponseContentPartDoneEvent,         ResponseCreatedEvent,         ResponseError,         ResponseErrorEven...

[View in documentation](serve.py_docs.md)

### `ResponseError`

Occurrences: 2

Context: ...tDoneEvent,         ResponseCreatedEvent,         ResponseError,         ResponseErrorEvent,         ResponseFail...

[View in documentation](serve.py_docs.md)

### `ResponseErrorEvent`

Occurrences: 2

Context: ...ponseCreatedEvent,         ResponseError,         ResponseErrorEvent,         ResponseFailedEvent,         ResponseInP...

[View in documentation](serve.py_docs.md)

### `ResponseFailedEvent`

Occurrences: 2

Context: ...esponseError,         ResponseErrorEvent,         ResponseFailedEvent,         ResponseInProgressEvent,         Respons...

[View in documentation](serve.py_docs.md)

### `ResponseInProgressEvent`

Occurrences: 2

Context: ...eErrorEvent,         ResponseFailedEvent,         ResponseInProgressEvent,         ResponseOutputItemAddedEvent,         Re...

[View in documentation](serve.py_docs.md)

### `ResponseOutputItemAddedEvent`

Occurrences: 2

Context: ...edEvent,         ResponseInProgressEvent,         ResponseOutputItemAddedEvent,         ResponseOutputItemDoneEvent,         Res...

[View in documentation](serve.py_docs.md)

### `ResponseOutputItemDoneEvent`

Occurrences: 2

Context: ...nt,         ResponseOutputItemAddedEvent,         ResponseOutputItemDoneEvent,         ResponseOutputMessage,         ResponseO...

[View in documentation](serve.py_docs.md)

### `ResponseOutputMessage`

Occurrences: 4

Context: ...ent,         ResponseOutputItemDoneEvent,         ResponseOutputMessage,         ResponseOutputText,         ResponseText...

[View in documentation](serve.py_docs.md)

### `ResponseOutputText`

Occurrences: 4

Context: ...DoneEvent,         ResponseOutputMessage,         ResponseOutputText,         ResponseTextDeltaEvent,         Response...

[View in documentation](serve.py_docs.md)

### `ResponseTextDeltaEvent`

Occurrences: 3

Context: ...utputMessage,         ResponseOutputText,         ResponseTextDeltaEvent,         ResponseTextDoneEvent,     )     from op...

[View in documentation](serve.py_docs.md)

### `ResponseTextDoneEvent`

Occurrences: 2

Context: ...tputText,         ResponseTextDeltaEvent,         ResponseTextDoneEvent,     )     from openai.types.responses.response_c...

[View in documentation](serve.py_docs.md)

### `Serve`

Occurrences: 3

Context: ...attr(self, "model") or self.model is None   class Serve:     # Defining a class to help with internal sta...

[View in documentation](serve.py_docs.md)

### `ServeCommand`

Occurrences: 2

Context: ...sor from the given model ID and revision into the ServeCommand instance.          Args:             model_id_and...

[View in documentation](serve.py_docs.md)

### `StreamingResponse`

Occurrences: 7

Context: ...e     from fastapi.responses import JSONResponse, StreamingResponse     from openai.types.audio.transcription import ...

[View in documentation](serve.py_docs.md)

### `TextIteratorStreamer`

Occurrences: 4

Context: ... PreTrainedTokenizerFast,     ProcessorMixin,     TextIteratorStreamer, ) from ..utils import is_torch_available, loggin...

[View in documentation](serve.py_docs.md)

### `Thread`

Occurrences: 4

Context: ...ager from io import BytesIO from threading import Thread from typing import Annotated, Optional, TypedDict...

[View in documentation](serve.py_docs.md)

### `TimedModel`

Occurrences: 4

Context: ...esting_level = 0         self.buffer = ""   class TimedModel:     """     A class that holds a PreTrainedModel...

[View in documentation](serve.py_docs.md)

### `ToolState`

Occurrences: 2

Context: ...eq["seed"])      return generation_config   class ToolState:     """Lightweight class to keep track of the to...

[View in documentation](serve.py_docs.md)

### `Transcription`

Occurrences: 3

Context: ...     from openai.types.audio.transcription import Transcription     from openai.types.audio.transcription_create_...

[View in documentation](serve.py_docs.md)

### `TranscriptionCreateParamsBase`

Occurrences: 3

Context: ...ai.types.audio.transcription_create_params import TranscriptionCreateParamsBase     from openai.types.chat import ChatCompletion,...

[View in documentation](serve.py_docs.md)

### `TransformersCompletionCreateParamsStreaming`

Occurrences: 3

Context: ...   """          generation_config: str      class TransformersCompletionCreateParamsStreaming(CompletionCreateParamsStreaming, total=False):   ...

[View in documentation](serve.py_docs.md)

### `TransformersResponseCreateParamsStreaming`

Occurrences: 3

Context: ...h an optional `generation_config` field     class TransformersResponseCreateParamsStreaming(ResponseCreateParamsStreaming, total=False):     ...

[View in documentation](serve.py_docs.md)

### `TransformersTranscriptionCreateParams`

Occurrences: 4

Context: ...   """          generation_config: str      class TransformersTranscriptionCreateParams(TranscriptionCreateParamsBase, total=False):     ...

[View in documentation](serve.py_docs.md)

### `TypeAdapter`

Occurrences: 6

Context: ...ramsStreaming     from pydantic import BaseModel, TypeAdapter, ValidationError      # Expand OpenAI's request i...

[View in documentation](serve.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...end(req["input"])         else:             raise TypeError("inputs should be a list, dict, or str")         ...

[View in documentation](serve.py_docs.md)

### `TypedDict`

Occurrences: 5

Context: ...rt Thread from typing import Annotated, Optional, TypedDict, Union  import typer from huggingface_hub import ...

[View in documentation](serve.py_docs.md)

### `ValidationError`

Occurrences: 2

Context: ...     from pydantic import BaseModel, TypeAdapter, ValidationError      # Expand OpenAI's request input types with a...

[View in documentation](serve.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...):         if not self._thread:             raise ValueError("The server cannot be killed as it was not launch...

[View in documentation](serve.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...to keep track of the tool call state."""      def __init__(self):         self.reset()      def reset(self):...

[View in documentation](serve.py_docs.md)

### `_generate_transcription`

Occurrences: 2

Context: ...n_dict_in_generate": True,         }          def _generate_transcription():             generated_ids = audio_model.genera...

[View in documentation](serve.py_docs.md)

### `_load_model_and_data_processor`

Occurrences: 3

Context: ...del_id         return f"{model_id}@main"      def _load_model_and_data_processor(self, model_id_and_revision: str):         """   ...

[View in documentation](serve.py_docs.md)

### `_run`

Occurrences: 2

Context: ...er.run()      def start_server(self):         def _run():             self._loop = asyncio.new_event_loo...

[View in documentation](serve.py_docs.md)

### `_validate_request`

Occurrences: 4

Context: ...            self._thread.join(timeout=2)      def _validate_request(         self,         request: dict,         sch...

[View in documentation](serve.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ...at_template(req["messages"], return_tensors="pt", add_generation_prompt=True).to(             model.device         )["inp...

[View in documentation](serve.py_docs.md)

### `add_middleware`

Occurrences: 1

Context: ...ault         if self.enable_cors:             app.add_middleware(                 CORSMiddleware,                 ...

[View in documentation](serve.py_docs.md)

### `add_request`

Occurrences: 1

Context: ...est_id = self.running_continuous_batching_manager.add_request(             inputs, request_id=request_id, max_n...

[View in documentation](serve.py_docs.md)

### `allow_credentials`

Occurrences: 1

Context: ...             allow_origins=["*"],                 allow_credentials=True,                 allow_methods=["*"],       ...

[View in documentation](serve.py_docs.md)

### `allow_headers`

Occurrences: 1

Context: ...             allow_methods=["*"],                 allow_headers=["*"],             )             logger.warning_o...

[View in documentation](serve.py_docs.md)

### `allow_methods`

Occurrences: 1

Context: ...          allow_credentials=True,                 allow_methods=["*"],                 allow_headers=["*"],      ...

[View in documentation](serve.py_docs.md)

### `allow_origins`

Occurrences: 1

Context: ...(                 CORSMiddleware,                 allow_origins=["*"],                 allow_credentials=True,   ...

[View in documentation](serve.py_docs.md)

### `apply_chat_template`

Occurrences: 4

Context: ...work with tool support         inputs = processor.apply_chat_template(req["messages"], return_tensors="pt", add_generat...

[View in documentation](serve.py_docs.md)

### `arg_nesting_level`

Occurrences: 4

Context: ...  self.has_tool_name_defined = False         self.arg_nesting_level = 0         self.buffer = ""   class TimedModel: ...

[View in documentation](serve.py_docs.md)

### `asynccontextmanager`

Occurrences: 2

Context: ...import Generator, Iterable from contextlib import asynccontextmanager from io import BytesIO from threading import Thre...

[View in documentation](serve.py_docs.md)

### `asyncio`

Occurrences: 6

Context: ...sions and # limitations under the License. import asyncio import base64 import copy import datetime import ...

[View in documentation](serve.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...gs = {             "inputs": inputs,             "attention_mask": torch.ones_like(inputs),             "streamer"...

[View in documentation](serve.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...hen loading a model.")         ] = False,         attn_implementation: Annotated[             Optional[str],           ...

[View in documentation](serve.py_docs.md)

### `audio.`

Occurrences: 2

Context: ...Response, StreamingResponse     from openai.types.audio.transcription import Transcription     from openai...

[View in documentation](serve.py_docs.md)

### `audio_array`

Occurrences: 2

Context: ...    audio_bytes = io.BytesIO(req["file"])         audio_array, _ = librosa.load(audio_bytes, sr=model_sampling_...

[View in documentation](serve.py_docs.md)

### `audio_bytes`

Occurrences: 2

Context: ...processor.feature_extractor.sampling_rate         audio_bytes = io.BytesIO(req["file"])         audio_array, _ ...

[View in documentation](serve.py_docs.md)

### `audio_inputs`

Occurrences: 4

Context: ...bytes, sr=model_sampling_rate, mono=True)         audio_inputs = audio_processor(audio_array, sampling_rate=mode...

[View in documentation](serve.py_docs.md)

### `audio_model`

Occurrences: 9

Context: ...n = self.process_model_name(req["model"])         audio_model, audio_processor = self.load_audio_model_and_proc...

[View in documentation](serve.py_docs.md)

### `audio_processor`

Occurrences: 9

Context: ...ess_model_name(req["model"])         audio_model, audio_processor = self.load_audio_model_and_processor(model_id_an...

[View in documentation](serve.py_docs.md)

### `audio_transcriptions`

Occurrences: 1

Context: ...ost("/v1/audio/transcriptions")         async def audio_transcriptions(request: Request):             # Parses the multi...

[View in documentation](serve.py_docs.md)

### `base64`

Occurrences: 4

Context: ...itations under the License. import asyncio import base64 import copy import datetime import enum import fu...

[View in documentation](serve.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... # Decode full text         full_text = processor.batch_decode(generate_output.sequences, skip_special_tokens=sk...

[View in documentation](serve.py_docs.md)

### `buffer_chat_completion`

Occurrences: 2

Context: ...eld f'data: {{"error": "{str(e)}"}}'          def buffer_chat_completion(_request_id):             result = None          ...

[View in documentation](serve.py_docs.md)

### `build_chat_completion_chunk`

Occurrences: 9

Context: ...s=UNUSED_TRANSCRIPTION_FIELDS,         )      def build_chat_completion_chunk(         self,         request_id: str = "",     ...

[View in documentation](serve.py_docs.md)

### `call_next`

Occurrences: 2

Context: ...async def get_or_set_request_id(request: Request, call_next):             request_id = request.headers.get(X_...

[View in documentation](serve.py_docs.md)

### `cancel_request`

Occurrences: 3

Context: ...         self.running_continuous_batching_manager.cancel_request(request_id)                 yield f'data: {{"erro...

[View in documentation](serve.py_docs.md)

### `cancellation_wrapper_buffer`

Occurrences: 2

Context: ...quest {_request_id} was cancelled.")          def cancellation_wrapper_buffer(_request_id):             # Enables cancellation ...

[View in documentation](serve.py_docs.md)

### `cancellation_wrapper_stream`

Occurrences: 2

Context: ... return chat_completion_result          async def cancellation_wrapper_stream(_request_id):             # Enables cancellation ...

[View in documentation](serve.py_docs.md)

### `cb_logger`

Occurrences: 2

Context: ...l(logging.log_levels[log_level.lower()])          cb_logger = logging.get_logger("transformers.generation.con...

[View in documentation](serve.py_docs.md)

### `chat_completion`

Occurrences: 2

Context: ...ants import HF_HUB_OFFLINE from openai.types.chat.chat_completion import Choice from tokenizers.decoders import Dec...

[View in documentation](serve.py_docs.md)

### `chat_completion_chunk`

Occurrences: 2

Context: ...CompletionMessageParam     from openai.types.chat.chat_completion_chunk import (         ChatCompletionChunk,         Cho...

[View in documentation](serve.py_docs.md)

### `chat_completion_result`

Occurrences: 4

Context: ...izer.decode(result.generated_tokens)              chat_completion_result = ChatCompletion(                 id=_request_id,...

[View in documentation](serve.py_docs.md)

### `chunk_to_sse_element`

Occurrences: 15

Context: ...          return chunk      @staticmethod     def chunk_to_sse_element(chunk: ChatCompletionChunk | BaseModel) -> str:  ...

[View in documentation](serve.py_docs.md)

### `chunking_strategy`

Occurrences: 1

Context: ...   }     UNUSED_TRANSCRIPTION_FIELDS = {         "chunking_strategy",         "include",         "language",         ...

[View in documentation](serve.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ile import threading import time import uuid from collections.abc import Generator, Iterable from contextlib import...

[View in documentation](serve.py_docs.md)

### `command`

Occurrences: 1

Context: ...look nice (Typer doesn't play well with the class command) Serve.__doc__ = """ Run a FastAPI server to serv...

[View in documentation](serve.py_docs.md)

### `completion_create_params`

Occurrences: 1

Context: ... as ChoiceChunk,     )     from openai.types.chat.completion_create_params import CompletionCreateParamsStreaming     from o...

[View in documentation](serve.py_docs.md)

### `completion_validator`

Occurrences: 2

Context: ...er(TransformersResponseCreateParamsStreaming)     completion_validator = TypeAdapter(TransformersCompletionCreateParamsS...

[View in documentation](serve.py_docs.md)

### `content_index`

Occurrences: 11

Context: ...mber = 0             output_index = 0             content_index = 0              try:                 thread.star...

[View in documentation](serve.py_docs.md)

### `content_part`

Occurrences: 2

Context: ...artAddedEvent(                     type="response.content_part.added",                     item_id=f"msg_{reques...

[View in documentation](serve.py_docs.md)

### `content_type`

Occurrences: 1

Context: ...{form['file'].filename}; MIME type: {form['file'].content_type}; "                     f"size: {form['file'].siz...

[View in documentation](serve.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...m collections.abc import Generator, Iterable from contextlib import asynccontextmanager from io import BytesIO...

[View in documentation](serve.py_docs.md)

### `continuous_batching`

Occurrences: 6

Context: ...    PreTrainedModel,     )      from ..generation.continuous_batching import ContinuousBatchingManager, RequestStatus  ...

[View in documentation](serve.py_docs.md)

### `continuous_batching_chat_completion`

Occurrences: 2

Context: ....continuous_batching:                 return self.continuous_batching_chat_completion(body, request.state.request_id)             else:...

[View in documentation](serve.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](serve.py_docs.md)

### `cot_trace_end`

Occurrences: 6

Context: ... field             filter_cot = False             cot_trace_end = None             if "gptoss" in model.config.ar...

[View in documentation](serve.py_docs.md)

### `create_generation_config_from_req`

Occurrences: 6

Context: ...VLM = "VLM"     STT = "STT"     TTS = "TTS"   def create_generation_config_from_req(     req: dict,     model_generation_config: "Gen...

[View in documentation](serve.py_docs.md)

### `created_at`

Occurrences: 13

Context: ...t": "model",                     "created": model.created_at.timestamp(),                     "owned_by": mode...

[View in documentation](serve.py_docs.md)

### `data_processor`

Occurrences: 2

Context: ...revision = model_id_and_revision, "main"          data_processor = AutoProcessor.from_pretrained(             mode...

[View in documentation](serve.py_docs.md)

### `datetime`

Occurrences: 3

Context: .... import asyncio import base64 import copy import datetime import enum import functools import gc import io ...

[View in documentation](serve.py_docs.md)

### `decode_stream`

Occurrences: 8

Context: ...onal[list["ChoiceDeltaToolCall"]] = None,         decode_stream: Optional[DecodeStream] = None,         tokenizer...

[View in documentation](serve.py_docs.md)

### `default_seed`

Occurrences: 5

Context: ...info' or 'warning'.")         ] = "info",         default_seed: Annotated[             Optional[int], typer.Opti...

[View in documentation](serve.py_docs.md)

### `delete_model`

Occurrences: 3

Context: ...out_reached)         self._timer.start()      def delete_model(self):         """Delete the wrapped model and pr...

[View in documentation](serve.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ntation,             "dtype": dtype,             "device_map": self.device,             "trust_remote_code": s...

[View in documentation](serve.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...perature"]) == 0.0:             generation_config.do_sample = False     if req.get("top_p") is not None:     ...

[View in documentation](serve.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ...h.cuda.is_available():                 torch.cuda.empty_cache()              # XXX: in case we manually delete ...

[View in documentation](serve.py_docs.md)

### `enable_cors`

Occurrences: 4

Context: ...should be an integer.")         ] = None,         enable_cors: Annotated[             bool,             typer.O...

[View in documentation](serve.py_docs.md)

### `enum`

Occurrences: 2

Context: ... import base64 import copy import datetime import enum import functools import gc import io import json ...

[View in documentation](serve.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...ation_config=model.generation_config,             eos_token_id=tokenizer.eos_token_id,             pad_token_id=...

[View in documentation](serve.py_docs.md)

### `error_event`

Occurrences: 2

Context: ...n response generation: {str(e)}")                 error_event = ResponseErrorEvent(                     type="e...

[View in documentation](serve.py_docs.md)

### `exclude_none`

Occurrences: 5

Context: ..."""         return f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"      @functools.cache     def get_gen...

[View in documentation](serve.py_docs.md)

### `external`

Occurrences: 2

Context: ...to enable CORS. Some apps that make requests from external domains (e.g. Cursor) require CORS to be enabled....

[View in documentation](serve.py_docs.md)

### `fastapi`

Occurrences: 4

Context: ...pendencies_available:     import uvicorn     from fastapi import FastAPI, HTTPException     from fastapi.mi...

[View in documentation](serve.py_docs.md)

### `fastapi.middleware.cors`

Occurrences: 1

Context: ...om fastapi import FastAPI, HTTPException     from fastapi.middleware.cors import CORSMiddleware     from fastapi.responses ...

[View in documentation](serve.py_docs.md)

### `fastapi.responses`

Occurrences: 1

Context: ...pi.middleware.cors import CORSMiddleware     from fastapi.responses import JSONResponse, StreamingResponse     from o...

[View in documentation](serve.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...osa         model_sampling_rate = audio_processor.feature_extractor.sampling_rate         audio_bytes = io.BytesIO(re...

[View in documentation](serve.py_docs.md)

### `filter_cot`

Occurrences: 8

Context: ... the reasoning trace into a new field             filter_cot = False             cot_trace_end = None         ...

[View in documentation](serve.py_docs.md)

### `finish_reason`

Occurrences: 15

Context: ...None,         role: Optional[str] = None,         finish_reason: Optional[str] = None,         tool_calls: Option...

[View in documentation](serve.py_docs.md)

### `force_model`

Occurrences: 11

Context: ...n on strict input validation.")] = False,         force_model: Annotated[             Optional[str],           ...

[View in documentation](serve.py_docs.md)

### `frequency_penalty`

Occurrences: 2

Context: ...w_tokens = int(req["max_tokens"])     if req.get("frequency_penalty") is not None:         generation_config.repetiti...

[View in documentation](serve.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...n, "main"          data_processor = AutoProcessor.from_pretrained(             model_id,             revision=revis...

[View in documentation](serve.py_docs.md)

### `full_text`

Occurrences: 2

Context: ...st_key_values          # Decode full text         full_text = processor.batch_decode(generate_output.sequence...

[View in documentation](serve.py_docs.md)

### `function_call`

Occurrences: 1

Context: ...T_COMPLETION_FIELDS = {         "audio",         "function_call",         "functions",         "logprobs",       ...

[View in documentation](serve.py_docs.md)

### `functools`

Occurrences: 2

Context: ...64 import copy import datetime import enum import functools import gc import io import json import re import ...

[View in documentation](serve.py_docs.md)

### `generate_chat_completion`

Occurrences: 2

Context: ...id)             else:                 return self.generate_chat_completion(body)          @app.post("/v1/responses")        ...

[View in documentation](serve.py_docs.md)

### `generate_output`

Occurrences: 7

Context: ...ef generate_with_cache(**kwargs):                 generate_output = model.generate(**kwargs)                 self.l...

[View in documentation](serve.py_docs.md)

### `generate_response`

Occurrences: 2

Context: ...Response(response_obj)              output = self.generate_response(request)             return StreamingResponse(out...

[View in documentation](serve.py_docs.md)

### `generate_response_non_streaming`

Occurrences: 2

Context: ...f not stream:                 response_obj = self.generate_response_non_streaming(request)                 return JSONResponse(resp...

[View in documentation](serve.py_docs.md)

### `generate_transcription`

Occurrences: 2

Context: ...equest=parsed_request)              output = self.generate_transcription(parsed_request)             return StreamingRespo...

[View in documentation](serve.py_docs.md)

### `generate_with_cache`

Occurrences: 4

Context: ...ave the KV cache after generation             def generate_with_cache(**kwargs):                 generate_output = mode...

[View in documentation](serve.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...       def _generate_transcription():             generated_ids = audio_model.generate(**audio_inputs, **generati...

[View in documentation](serve.py_docs.md)

### `generated_tokens`

Occurrences: 2

Context: ...st_id,                             content=result.generated_tokens[-1],                             model=model_id_a...

[View in documentation](serve.py_docs.md)

### `generation_config`

Occurrences: 45

Context: ...nd OpenAI's request input types with an optional `generation_config` field     class TransformersResponseCreateParams...

[View in documentation](serve.py_docs.md)

### `generation_kwargs`

Occurrences: 6

Context: ...      last_kv_cache = self.last_kv_cache          generation_kwargs = {             **inputs,             "streamer":...

[View in documentation](serve.py_docs.md)

### `generation_streamer`

Occurrences: 9

Context: ...             skip_special_tokens = False          generation_streamer = TextIteratorStreamer(             processor,   ...

[View in documentation](serve.py_docs.md)

### `get_all_models`

Occurrences: 1

Context: ...dels")         @app.get("/v1/models")         def get_all_models():             return JSONResponse({"object": "li...

[View in documentation](serve.py_docs.md)

### `get_gen_models`

Occurrences: 2

Context: ...turn JSONResponse({"object": "list", "data": self.get_gen_models()})          @app.get("/health")         def heal...

[View in documentation](serve.py_docs.md)

### `get_logger`

Occurrences: 3

Context: ...imestamp_granularities",     }   logger = logging.get_logger(__name__)  # Possible tokens that indicate the st...

[View in documentation](serve.py_docs.md)

### `get_model_modality`

Occurrences: 2

Context: ...pe="application/json")      @staticmethod     def get_model_modality(model: "PreTrainedModel") -> Modality:         mo...

[View in documentation](serve.py_docs.md)

### `get_or_set_request_id`

Occurrences: 1

Context: ...        @app.middleware("http")         async def get_or_set_request_id(request: Request, call_next):             request...

[View in documentation](serve.py_docs.md)

### `get_processor_inputs_from_inbound_messages`

Occurrences: 2

Context: ...       return modality      @staticmethod     def get_processor_inputs_from_inbound_messages(messages, modality: Modality):         processor_...

[View in documentation](serve.py_docs.md)

### `get_quantization_config`

Occurrences: 2

Context: ...      return req_continues_last_messages      def get_quantization_config(self) -> Optional["BitsAndBytesConfig"]:         ...

[View in documentation](serve.py_docs.md)

### `get_result`

Occurrences: 1

Context: ...result = self.running_continuous_batching_manager.get_result(request_id=_request_id, timeout=1)              c...

[View in documentation](serve.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...d_cache:             seq_len = self.last_kv_cache.get_seq_length()             if inputs["input_ids"].shape[-1] > ...

[View in documentation](serve.py_docs.md)

### `has_default_max_length`

Occurrences: 2

Context: ...rom_pretrained(model_id, **model_kwargs)          has_default_max_length = (             model.generation_config.max_new_t...

[View in documentation](serve.py_docs.md)

### `has_short_max_new_tokens`

Occurrences: 2

Context: ...eration_config.max_length == 20         )         has_short_max_new_tokens = (             model.generation_config.max_new_t...

[View in documentation](serve.py_docs.md)

### `has_tool_name_defined`

Occurrences: 3

Context: ...       self.inside_tool_call = False         self.has_tool_name_defined = False         self.arg_nesting_level = 0       ...

[View in documentation](serve.py_docs.md)

### `healthcheck`

Occurrences: 1

Context: ...dels()})          @app.get("/health")         def healthcheck():             return JSONResponse({"status": "ok...

[View in documentation](serve.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...ed, Optional, TypedDict, Union  import typer from huggingface_hub import model_info from huggingface_hub.constants ...

[View in documentation](serve.py_docs.md)

### `huggingface_hub.constants`

Occurrences: 1

Context: ...typer from huggingface_hub import model_info from huggingface_hub.constants import HF_HUB_OFFLINE from openai.types.chat.chat...

[View in documentation](serve.py_docs.md)

### `image_data`

Occurrences: 2

Context: ...age_url"]["url"]:                                 image_data = re.sub("^data:image/.+;base64,", "", content["i...

[View in documentation](serve.py_docs.md)

### `image_url`

Occurrences: 5

Context: ..." key (possible types: "text",                 # "image_url").                 # Output: `content` is a list ...

[View in documentation](serve.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ..._TO_TEXT_MAPPING_NAMES, ) from transformers.utils.import_utils import (     is_fastapi_available,     is_librosa...

[View in documentation](serve.py_docs.md)

### `in_progress`

Occurrences: 4

Context: ...ing it to                 # in progress (`status="in_progress"`)                 response_created = ResponseCre...

[View in documentation](serve.py_docs.md)

### `init_continuous_batching`

Occurrences: 1

Context: ... self.running_continuous_batching_manager = model.init_continuous_batching(                 generation_config=generation_con...

[View in documentation](serve.py_docs.md)

### `input_features`

Occurrences: 2

Context: ...udio_model.device         )         audio_inputs["input_features"] = audio_inputs["input_features"].to(audio_model...

[View in documentation](serve.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...mpt=True).to(             model.device         )["input_ids"][0]          def stream_chat_completion(request_...

[View in documentation](serve.py_docs.md)

### `input_keys`

Occurrences: 3

Context: ...esn't validate extra keys in the request.         input_keys = set(request.keys())         possible_keys = sch...

[View in documentation](serve.py_docs.md)

### `input_validation`

Occurrences: 4

Context: ...abled."             ),         ] = False,         input_validation: Annotated[bool, typer.Option(help="Whether to tu...

[View in documentation](serve.py_docs.md)

### `inside_tool_call`

Occurrences: 5

Context: ...sumes we're outside a tool call)."""         self.inside_tool_call = False         self.has_tool_name_defined = Fals...

[View in documentation](serve.py_docs.md)

### `is_alive`

Occurrences: 2

Context: ...a separate thread.")          if not self._thread.is_alive():             raise ValueError("The server is al...

[View in documentation](serve.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...CUDA cache if available             if torch.cuda.is_available():                 torch.cuda.empty_cache()      ...

[View in documentation](serve.py_docs.md)

### `is_continuation`

Occurrences: 4

Context: ...ig)          last_kv_cache = None         if self.is_continuation(req) and not must_discard_cache:             seq_...

[View in documentation](serve.py_docs.md)

### `is_deleted`

Occurrences: 3

Context: ...ds} seconds of inactivity"             )      def is_deleted(self):         """Check if the instances have bee...

[View in documentation](serve.py_docs.md)

### `is_fastapi_available`

Occurrences: 2

Context: ...from transformers.utils.import_utils import (     is_fastapi_available,     is_librosa_available,     is_openai_availabl...

[View in documentation](serve.py_docs.md)

### `is_librosa_available`

Occurrences: 3

Context: ...port_utils import (     is_fastapi_available,     is_librosa_available,     is_openai_available,     is_pydantic_availab...

[View in documentation](serve.py_docs.md)

### `is_openai_available`

Occurrences: 2

Context: ..._fastapi_available,     is_librosa_available,     is_openai_available,     is_pydantic_available,     is_uvicorn_availa...

[View in documentation](serve.py_docs.md)

### `is_pydantic_available`

Occurrences: 2

Context: ...s_librosa_available,     is_openai_available,     is_pydantic_available,     is_uvicorn_available,     is_vision_availabl...

[View in documentation](serve.py_docs.md)

### `is_running`

Occurrences: 1

Context: ...   while self.running_continuous_batching_manager.is_running() and result is None:                 result = se...

[View in documentation](serve.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...,     TextIteratorStreamer, ) from ..utils import is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](serve.py_docs.md)

### `is_uvicorn_available`

Occurrences: 2

Context: ..._openai_available,     is_pydantic_available,     is_uvicorn_available,     is_vision_available, )  from .. import (    ...

[View in documentation](serve.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...pydantic_available,     is_uvicorn_available,     is_vision_available, )  from .. import (     AutoConfig,     LogitsPr...

[View in documentation](serve.py_docs.md)

### `item_id`

Occurrences: 5

Context: ...response.content_part.added",                     item_id=f"msg_{request_id}",                     sequence...

[View in documentation](serve.py_docs.md)

### `json`

Occurrences: 10

Context: ... enum import functools import gc import io import json import re import tempfile import threading import...

[View in documentation](serve.py_docs.md)

### `json_chunk`

Occurrences: 2

Context: ...ncellation_wrapper_buffer(request_id)             json_chunk = chunk.model_dump_json(exclude_none=True)       ...

[View in documentation](serve.py_docs.md)

### `kill_server`

Occurrences: 1

Context: ...emon=False)         self._thread.start()      def kill_server(self):         if not self._thread:             r...

[View in documentation](serve.py_docs.md)

### `last_kv_cache`

Occurrences: 19

Context: ...ll         self.last_messages = None         self.last_kv_cache = None         self.last_model = None          if...

[View in documentation](serve.py_docs.md)

### `last_messages`

Occurrences: 6

Context: ...# cache and avoid re-running prefill         self.last_messages = None         self.last_kv_cache = None         ...

[View in documentation](serve.py_docs.md)

### `last_model`

Occurrences: 10

Context: ...ne         self.last_kv_cache = None         self.last_model = None          if self.model_timeout is None:   ...

[View in documentation](serve.py_docs.md)

### `librosa`

Occurrences: 5

Context: ...uestStatus  if is_librosa_available():     import librosa  if is_vision_available():     from PIL import Im...

[View in documentation](serve.py_docs.md)

### `lifespan`

Occurrences: 3

Context: ...)          @asynccontextmanager         async def lifespan(app: "FastAPI"):             yield             fo...

[View in documentation](serve.py_docs.md)

### `load_audio_model_and_processor`

Occurrences: 2

Context: ...el"])         audio_model, audio_processor = self.load_audio_model_and_processor(model_id_and_revision)          generation_stream...

[View in documentation](serve.py_docs.md)

### `load_model_and_processor`

Occurrences: 6

Context: ...st_model = model_id_and_revision             self.load_model_and_processor(model_id_and_revision)          @asynccontextmana...

[View in documentation](serve.py_docs.md)

### `loaded_models`

Occurrences: 14

Context: ...nt reloading the model unnecessarily         self.loaded_models: dict[str, TimedModel] = {}         self.running_...

[View in documentation](serve.py_docs.md)

### `log_level`

Occurrences: 7

Context: ...e removed from memory.")         ] = 300,         log_level: Annotated[             str, typer.Option(help="L...

[View in documentation](serve.py_docs.md)

### `log_levels`

Occurrences: 2

Context: ...rs")         transformers_logger.setLevel(logging.log_levels[log_level.lower()])          cb_logger = logging....

[View in documentation](serve.py_docs.md)

### `logit_bias`

Occurrences: 2

Context: ...= float(req["frequency_penalty"])     if req.get("logit_bias") is not None:         generation_config.sequence...

[View in documentation](serve.py_docs.md)

### `logit_processor`

Occurrences: 1

Context: ...         self.running_continuous_batching_manager.logit_processor = LogitsProcessorList()             self.running_...

[View in documentation](serve.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...    if req.get("seed") is not None:         torch.manual_seed(req["seed"])      return generation_config   clas...

[View in documentation](serve.py_docs.md)

### `max_completion_tokens`

Occurrences: 1

Context: ...        "functions",         "logprobs",         "max_completion_tokens",         "metadata",         "modalities",      ...

[View in documentation](serve.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ax_new_tokens is None and model.generation_config.max_length == 20         )         has_short_max_new_tokens ...

[View in documentation](serve.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...t_tokens") is not None:         generation_config.max_new_tokens = int(req["max_output_tokens"])      # Completion...

[View in documentation](serve.py_docs.md)

### `max_output_tokens`

Occurrences: 2

Context: ...   # Response-specific parameters     if req.get("max_output_tokens") is not None:         generation_config.max_new_...

[View in documentation](serve.py_docs.md)

### `max_tokens`

Occurrences: 2

Context: ... # Completion-specific parameters     if req.get("max_tokens") is not None:         generation_config.max_new_...

[View in documentation](serve.py_docs.md)

### `max_tool_calls`

Occurrences: 1

Context: ...        "background",         "include",         "max_tool_calls",         "previous_response_id",         "prompt...

[View in documentation](serve.py_docs.md)

### `media_type`

Occurrences: 6

Context: ...est)             return StreamingResponse(output, media_type="text/event-stream")          @app.post("/v1/audi...

[View in documentation](serve.py_docs.md)

### `memory`

Occurrences: 3

Context: ...          f"{self._name_or_path} was removed from memory after {self.timeout_seconds} seconds of inactivit...

[View in documentation](serve.py_docs.md)

### `model_classname`

Occurrences: 4

Context: ...ty(model: "PreTrainedModel") -> Modality:         model_classname = model.__class__.__name__         if model_class...

[View in documentation](serve.py_docs.md)

### `model_cls`

Occurrences: 1

Context: ...   The model ID and revision to load.             model_cls (`type[PreTrainedModel]`):                 The mo...

[View in documentation](serve.py_docs.md)

### `model_dump`

Occurrences: 2

Context: ...   )              result = chat_completion_result.model_dump(exclude_none=True)              return JSONRespon...

[View in documentation](serve.py_docs.md)

### `model_dump_json`

Occurrences: 3

Context: ...ayload.         """         return f"data: {chunk.model_dump_json(exclude_none=True)}\n\n"      @functools.cache   ...

[View in documentation](serve.py_docs.md)

### `model_generation_config`

Occurrences: 8

Context: ...te_generation_config_from_req(     req: dict,     model_generation_config: "GenerationConfig",     **kwargs, ) -> "Generati...

[View in documentation](serve.py_docs.md)

### `model_id`

Occurrences: 14

Context: ...tization_config      def process_model_name(self, model_id: str) -> str:         """         Applies the `fo...

[View in documentation](serve.py_docs.md)

### `model_id_and_revision`

Occurrences: 61

Context: ...lse 300          if self.force_model:             model_id_and_revision = self.process_model_name(self.force_model)      ...

[View in documentation](serve.py_docs.md)

### `model_info`

Occurrences: 2

Context: ..., Union  import typer from huggingface_hub import model_info from huggingface_hub.constants import HF_HUB_OFFL...

[View in documentation](serve.py_docs.md)

### `model_infos`

Occurrences: 2

Context: ...in models             ]         else:             model_infos = [model_info(model) for model in models]        ...

[View in documentation](serve.py_docs.md)

### `model_kwargs`

Occurrences: 3

Context: ..._config = self.get_quantization_config()          model_kwargs = {             "revision": revision,            ...

[View in documentation](serve.py_docs.md)

### `model_sampling_rate`

Occurrences: 3

Context: ... Read the binary audio file using librosa         model_sampling_rate = audio_processor.feature_extractor.sampling_rate...

[View in documentation](serve.py_docs.md)

### `model_timeout`

Occurrences: 7

Context: ...ort the server will listen to.")] = 8000,         model_timeout: Annotated[             int, typer.Option(help="T...

[View in documentation](serve.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...import transformers from transformers.models.auto.modeling_auto import (     MODEL_FOR_CAUSAL_LM_MAPPING_NAMES,  ...

[View in documentation](serve.py_docs.md)

### `must_discard_cache`

Occurrences: 8

Context: ...n = self.process_model_name(req["model"])         must_discard_cache = model_id_and_revision != self.last_model       ...

[View in documentation](serve.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...el = model         self._name_or_path = str(model.name_or_path)         self.processor = processor         self....

[View in documentation](serve.py_docs.md)

### `new_event_loop`

Occurrences: 1

Context: ...     def _run():             self._loop = asyncio.new_event_loop()             asyncio.set_event_loop(self._loop) ...

[View in documentation](serve.py_docs.md)

### `non_blocking`

Occurrences: 4

Context: ...equest."             ),         ] = None,         non_blocking: Annotated[             bool, typer.Option(hidden...

[View in documentation](serve.py_docs.md)

### `non_standard_kwargs`

Occurrences: 2

Context: ...fig = copy.deepcopy(model_generation_config)      non_standard_kwargs = generation_config.update(**kwargs)     # Set ex...

[View in documentation](serve.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...uts": inputs,             "attention_mask": torch.ones_like(inputs),             "streamer": generation_strea...

[View in documentation](serve.py_docs.md)

### `openai.types.audio.transcription`

Occurrences: 1

Context: ...s import JSONResponse, StreamingResponse     from openai.types.audio.transcription import Transcription     from openai.types.audio....

[View in documentation](serve.py_docs.md)

### `openai.types.audio.transcription_create_params`

Occurrences: 1

Context: ...audio.transcription import Transcription     from openai.types.audio.transcription_create_params import TranscriptionCreateParamsBase     from ope...

[View in documentation](serve.py_docs.md)

### `openai.types.chat`

Occurrences: 5

Context: ...gingface_hub.constants import HF_HUB_OFFLINE from openai.types.chat.chat_completion import Choice from tokenizers.dec...

[View in documentation](serve.py_docs.md)

### `openai.types.chat.chat_completion`

Occurrences: 1

Context: ...gingface_hub.constants import HF_HUB_OFFLINE from openai.types.chat.chat_completion import Choice from tokenizers.decoders import Dec...

[View in documentation](serve.py_docs.md)

### `openai.types.chat.chat_completion_chunk`

Occurrences: 2

Context: ...etionMessage, ChatCompletionMessageParam     from openai.types.chat.chat_completion_chunk import (         ChatCompletionChunk,         Cho...

[View in documentation](serve.py_docs.md)

### `openai.types.chat.completion_create_params`

Occurrences: 1

Context: ...t (         Choice as ChoiceChunk,     )     from openai.types.chat.completion_create_params import CompletionCreateParamsStreaming     from o...

[View in documentation](serve.py_docs.md)

### `openai.types.responses`

Occurrences: 2

Context: ...s import CompletionCreateParamsStreaming     from openai.types.responses import (         Response,         ResponseComple...

[View in documentation](serve.py_docs.md)

### `openai.types.responses.response_create_params`

Occurrences: 1

Context: ...nt,         ResponseTextDoneEvent,     )     from openai.types.responses.response_create_params import ResponseCreateParamsStreaming     from pyd...

[View in documentation](serve.py_docs.md)

### `output_index`

Occurrences: 16

Context: ...args)             sequence_number = 0             output_index = 0             content_index = 0              tr...

[View in documentation](serve.py_docs.md)

### `output_item`

Occurrences: 2

Context: ...temAddedEvent(                     type="response.output_item.added",                     sequence_number=seque...

[View in documentation](serve.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...                    part=ResponseOutputText(type="output_text", text="", annotations=[]),                 )    ...

[View in documentation](serve.py_docs.md)

### `owned_by`

Occurrences: 2

Context: ....datetime.now().timestamp(),                     "owned_by": model.split("/")[0],                 }         ...

[View in documentation](serve.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ... eos_token_id=tokenizer.eos_token_id,             pad_token_id=tokenizer.pad_token_id,             use_cache=Fal...

[View in documentation](serve.py_docs.md)

### `parallel_tool_calls`

Occurrences: 10

Context: ...ata",         "modalities",         "n",         "parallel_tool_calls",         "prediction",         "presence_penalty...

[View in documentation](serve.py_docs.md)

### `parsed_content`

Occurrences: 6

Context: ...nce(message["content"], str):                     parsed_content = message["content"]                 elif isinsta...

[View in documentation](serve.py_docs.md)

### `parsed_message`

Occurrences: 6

Context: ... []          for message in messages:             parsed_message = {"role": message["role"], "content": []}       ...

[View in documentation](serve.py_docs.md)

### `parsed_request`

Occurrences: 3

Context: ...sync with request.form() as form:                 parsed_request = TransformersTranscriptionCreateParams(         ...

[View in documentation](serve.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ...    "return_dict_in_generate": True,             "past_key_values": last_kv_cache,         }          def stream_ch...

[View in documentation](serve.py_docs.md)

### `possible_keys`

Occurrences: 2

Context: ...         input_keys = set(request.keys())         possible_keys = schema.__mutable_keys__         unexpected_keys...

[View in documentation](serve.py_docs.md)

### `presence_penalty`

Occurrences: 1

Context: ...allel_tool_calls",         "prediction",         "presence_penalty",         "reasoning_effort",         "response_f...

[View in documentation](serve.py_docs.md)

### `previous_response_id`

Occurrences: 3

Context: ...    "include",         "max_tool_calls",         "previous_response_id",         "prompt",         "reasoning",         ...

[View in documentation](serve.py_docs.md)

### `process_model_name`

Occurrences: 7

Context: ...e_model:             model_id_and_revision = self.process_model_name(self.force_model)             self.last_model = m...

[View in documentation](serve.py_docs.md)

### `processor_inputs`

Occurrences: 5

Context: ...d_messages(messages, modality: Modality):         processor_inputs = []          for message in messages:           ...

[View in documentation](serve.py_docs.md)

### `pydantic`

Occurrences: 2

Context: ...ams import ResponseCreateParamsStreaming     from pydantic import BaseModel, TypeAdapter, ValidationError   ...

[View in documentation](serve.py_docs.md)

### `quantization_config`

Occurrences: 9

Context: ...  if self.quantization == "bnb-4bit":             quantization_config = BitsAndBytesConfig(                 load_in_4bi...

[View in documentation](serve.py_docs.md)

### `reasoning_effort`

Occurrences: 1

Context: ...prediction",         "presence_penalty",         "reasoning_effort",         "response_format",         "service_tie...

[View in documentation](serve.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ..._penalty") is not None:         generation_config.repetition_penalty = float(req["frequency_penalty"])     if req.get(...

[View in documentation](serve.py_docs.md)

### `req_continues_last_messages`

Occurrences: 5

Context: ...letion and Response have different fields         req_continues_last_messages = True          # No cached messages: this is a n...

[View in documentation](serve.py_docs.md)

### `request_id`

Occurrences: 47

Context: ...eration config (as a json string) and passing the request_id         """          generation_config: str      ...

[View in documentation](serve.py_docs.md)

### `request_id_iter`

Occurrences: 1

Context: ...esult in self.running_continuous_batching_manager.request_id_iter(request_id):                     if result.status...

[View in documentation](serve.py_docs.md)

### `reset`

Occurrences: 6

Context: ...l state."""      def __init__(self):         self.reset()      def reset(self):         """Reset the tool...

[View in documentation](serve.py_docs.md)

### `reset_timer`

Occurrences: 3

Context: ...out_reached)         self._timer.start()      def reset_timer(self):         """Reset the timer for the deletio...

[View in documentation](serve.py_docs.md)

### `response_completed`

Occurrences: 4

Context: ...    # Finally, Complete the event                 response_completed = ResponseCompletedEvent(                     typ...

[View in documentation](serve.py_docs.md)

### `response_content_part_added`

Occurrences: 2

Context: ...art the content part of the event                 response_content_part_added = ResponseContentPartAddedEvent(                 ...

[View in documentation](serve.py_docs.md)

### `response_content_part_done`

Occurrences: 3

Context: ...      # Complete the content part                 response_content_part_done = ResponseContentPartDoneEvent(                  ...

[View in documentation](serve.py_docs.md)

### `response_create_params`

Occurrences: 1

Context: ...tDoneEvent,     )     from openai.types.responses.response_create_params import ResponseCreateParamsStreaming     from pyd...

[View in documentation](serve.py_docs.md)

### `response_created`

Occurrences: 2

Context: ...progress (`status="in_progress"`)                 response_created = ResponseCreatedEvent(                     type=...

[View in documentation](serve.py_docs.md)

### `response_failed`

Occurrences: 2

Context: ...hunk_to_sse_element(error_event)                  response_failed = ResponseFailedEvent(                     type="...

[View in documentation](serve.py_docs.md)

### `response_format`

Occurrences: 2

Context: ...ce_penalty",         "reasoning_effort",         "response_format",         "service_tier",         "stop",        ...

[View in documentation](serve.py_docs.md)

### `response_in_progress`

Occurrences: 2

Context: ...to_sse_element(response_created)                  response_in_progress = ResponseInProgressEvent(                     ty...

[View in documentation](serve.py_docs.md)

### `response_obj`

Occurrences: 2

Context: ... True)             if not stream:                 response_obj = self.generate_response_non_streaming(request)  ...

[View in documentation](serve.py_docs.md)

### `response_output_item`

Occurrences: 2

Context: ...ens)[0]          created_at = time.time()         response_output_item = ResponseOutputMessage(             id=f"msg_{re...

[View in documentation](serve.py_docs.md)

### `response_output_item_added`

Occurrences: 2

Context: ...              # as it is implicit                 response_output_item_added = ResponseOutputItemAddedEvent(                  ...

[View in documentation](serve.py_docs.md)

### `response_output_item_done`

Occurrences: 3

Context: ...       # Complete the output item                 response_output_item_done = ResponseOutputItemDoneEvent(                   ...

[View in documentation](serve.py_docs.md)

### `response_output_text_delta`

Occurrences: 4

Context: ...                else:                             response_output_text_delta = ResponseTextDeltaEvent(                        ...

[View in documentation](serve.py_docs.md)

### `response_output_text_done`

Occurrences: 3

Context: ...al the end of the text generation                 response_output_text_done = ResponseTextDoneEvent(                     type...

[View in documentation](serve.py_docs.md)

### `response_validator`

Occurrences: 2

Context: ...dDict`, which don't have built-in validation.     response_validator = TypeAdapter(TransformersResponseCreateParamsStr...

[View in documentation](serve.py_docs.md)

### `responses`

Occurrences: 7

Context: ...eware.cors import CORSMiddleware     from fastapi.responses import JSONResponse, StreamingResponse     from o...

[View in documentation](serve.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...s"),             return_tensors="pt",             return_dict=True,             tokenize=True,         )       ...

[View in documentation](serve.py_docs.md)

### `return_dict_in_generate`

Occurrences: 4

Context: ...neration_config": generation_config,             "return_dict_in_generate": True,             "past_key_values": last_kv_ca...

[View in documentation](serve.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... = processor.apply_chat_template(req["messages"], return_tensors="pt", add_generation_prompt=True).to(            ...

[View in documentation](serve.py_docs.md)

### `run_until_complete`

Occurrences: 1

Context: ...r.should_exit becomes True             self._loop.run_until_complete(self.server.serve())          self._thread = thre...

[View in documentation](serve.py_docs.md)

### `running_continuous_batching_manager`

Occurrences: 17

Context: ...d_models: dict[str, TimedModel] = {}         self.running_continuous_batching_manager: Optional[ContinuousBatchingManager] = None      ...

[View in documentation](serve.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...sampling_rate = audio_processor.feature_extractor.sampling_rate         audio_bytes = io.BytesIO(req["file"])    ...

[View in documentation](serve.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...tion(req) and not must_discard_cache:             seq_len = self.last_kv_cache.get_seq_length()            ...

[View in documentation](serve.py_docs.md)

### `sequence_bias`

Occurrences: 1

Context: ...git_bias") is not None:         generation_config.sequence_bias = req["logit_bias"]     if req.get("stop") is not...

[View in documentation](serve.py_docs.md)

### `sequence_number`

Occurrences: 37

Context: ...with_cache, kwargs=generation_kwargs)             sequence_number = 0             output_index = 0             cont...

[View in documentation](serve.py_docs.md)

### `serve_dependencies_available`

Occurrences: 3

Context: ...is_vision_available():     from PIL import Image  serve_dependencies_available = (     is_pydantic_available() and is_fastapi_av...

[View in documentation](serve.py_docs.md)

### `server_error`

Occurrences: 1

Context: ...=ResponseError(                             code="server_error",                             message=str(e),    ...

[View in documentation](serve.py_docs.md)

### `service_tier`

Occurrences: 2

Context: ...,         "prompt",         "reasoning",         "service_tier",         "store",         "text",         "tool_...

[View in documentation](serve.py_docs.md)

### `set_event_loop`

Occurrences: 1

Context: ...op = asyncio.new_event_loop()             asyncio.set_event_loop(self._loop)             # serve() is a coroutine;...

[View in documentation](serve.py_docs.md)

### `should_exit`

Occurrences: 2

Context: ...   # serve() is a coroutine; it exits when server.should_exit becomes True             self._loop.run_until_com...

[View in documentation](serve.py_docs.md)

### `skip_prompt`

Occurrences: 3

Context: ...p_special_tokens=skip_special_tokens,             skip_prompt=True,         )         generation_config = creat...

[View in documentation](serve.py_docs.md)

### `skip_special_tokens`

Occurrences: 14

Context: ...for GPTOSS 1: don't filter special tokens         skip_special_tokens = True         if "gptoss" in model.config.archit...

[View in documentation](serve.py_docs.md)

### `start_server`

Occurrences: 2

Context: ...)          if self.non_blocking:             self.start_server()         else:             self.server.run()    ...

[View in documentation](serve.py_docs.md)

### `status_code`

Occurrences: 3

Context: ...nexpected_keys}")             raise HTTPException(status_code=422, detail=f"Unexpected keys in the request: {un...

[View in documentation](serve.py_docs.md)

### `stop_strings`

Occurrences: 1

Context: ...et("stop") is not None:         generation_config.stop_strings = req["stop"]     if req.get("temperature") is no...

[View in documentation](serve.py_docs.md)

### `stream_chat_completion`

Occurrences: 5

Context: ...del.device         )["input_ids"][0]          def stream_chat_completion(request_id, decode_stream):             try:     ...

[View in documentation](serve.py_docs.md)

### `stream_options`

Occurrences: 1

Context: ..._tier",         "stop",         "store",         "stream_options",         "tool_choice",         "top_logprobs", ...

[View in documentation](serve.py_docs.md)

### `stream_response`

Occurrences: 2

Context: ...ey_values": last_kv_cache,         }          def stream_response(streamer, _request_id):             # Temporary h...

[View in documentation](serve.py_docs.md)

### `supported_model_families`

Occurrences: 3

Context: ...====         tool_model_family = None         for supported_model_families in _MODELS_WITH_TOOL_SUPPORT:             if supp...

[View in documentation](serve.py_docs.md)

### `system_fingerprint`

Occurrences: 1

Context: ...son,                 )             ],             system_fingerprint="",             object="chat.completion.chunk",  ...

[View in documentation](serve.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... import gc import io import json import re import tempfile import threading import time import uuid from col...

[View in documentation](serve.py_docs.md)

### `that`

Occurrences: 16

Context: ...riptionCreateParams)      # Define request fields that are not yet used in `transformers serve`. Receivi...

[View in documentation](serve.py_docs.md)

### `threading`

Occurrences: 5

Context: ...t io import json import re import tempfile import threading import time import uuid from collections.abc impo...

[View in documentation](serve.py_docs.md)

### `time`

Occurrences: 11

Context: ...import re import tempfile import threading import time import uuid from collections.abc import Generator...

[View in documentation](serve.py_docs.md)

### `timeout_reached`

Occurrences: 3

Context: ...imer = threading.Timer(self.timeout_seconds, self.timeout_reached)         self._timer.start()      def reset_timer...

[View in documentation](serve.py_docs.md)

### `timeout_seconds`

Occurrences: 9

Context: ...  self,         model: "PreTrainedModel",         timeout_seconds: int,         processor: Optional[Union["Processo...

[View in documentation](serve.py_docs.md)

### `timestamp_granularities`

Occurrences: 1

Context: ...    "prompt",         "response_format",         "timestamp_granularities",     }   logger = logging.get_logger(__name__)  ...

[View in documentation](serve.py_docs.md)

### `tokenizers.decoders`

Occurrences: 1

Context: ...nai.types.chat.chat_completion import Choice from tokenizers.decoders import DecodeStream  import transformers from tra...

[View in documentation](serve.py_docs.md)

### `tool_call`

Occurrences: 2

Context: ..._CALL_TOKENS = {     "qwen": {         "start": "<tool_call>",         "end": "</tool_call>",     }, } _MODEL...

[View in documentation](serve.py_docs.md)

### `tool_calls`

Occurrences: 6

Context: ...     finish_reason: Optional[str] = None,         tool_calls: Optional[list["ChoiceDeltaToolCall"]] = None,   ...

[View in documentation](serve.py_docs.md)

### `tool_choice`

Occurrences: 7

Context: ..._tier",         "store",         "text",         "tool_choice",         "top_logprobs",         "truncation",  ...

[View in documentation](serve.py_docs.md)

### `tool_model_family`

Occurrences: 5

Context: ... # ====== TOOL PREPROCESSING LOGIC ======         tool_model_family = None         for supported_model_families in _M...

[View in documentation](serve.py_docs.md)

### `tool_name`

Occurrences: 5

Context: ...ool_name_defined:                                 tool_name = re.search(r"\"name\": \"(.*?)\"", tool_state.bu...

[View in documentation](serve.py_docs.md)

### `tool_state`

Occurrences: 12

Context: ...y:                 thread.start()                 tool_state = ToolState()                  # Emit the assista...

[View in documentation](serve.py_docs.md)

### `top_logprobs`

Occurrences: 2

Context: ...,         "text",         "tool_choice",         "top_logprobs",         "truncation",         "user",     }    ...

[View in documentation](serve.py_docs.md)

### `top_p`

Occurrences: 3

Context: ...neration_config.do_sample = False     if req.get("top_p") is not None:         generation_config.top_p = ...

[View in documentation](serve.py_docs.md)

### `torch`

Occurrences: 10

Context: ...le, logging   if is_torch_available():     import torch      from transformers import (         AutoProce...

[View in documentation](serve.py_docs.md)

### `transcription_create_params`

Occurrences: 1

Context: ... import Transcription     from openai.types.audio.transcription_create_params import TranscriptionCreateParamsBase     from ope...

[View in documentation](serve.py_docs.md)

### `transcription_text`

Occurrences: 2

Context: ...(**audio_inputs, **generation_kwargs)             transcription_text = audio_processor.batch_decode(generated_ids.sequ...

[View in documentation](serve.py_docs.md)

### `transcription_validator`

Occurrences: 2

Context: ...(TransformersCompletionCreateParamsStreaming)     transcription_validator = TypeAdapter(TransformersTranscriptionCreatePara...

[View in documentation](serve.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...m tokenizers.decoders import DecodeStream  import transformers from transformers.models.auto.modeling_auto impor...

[View in documentation](serve.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...ers import DecodeStream  import transformers from transformers.models.auto.modeling_auto import (     MODEL_FOR_CAUSAL_LM_MAPPING_NAMES,  ...

[View in documentation](serve.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...ODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING_NAMES, ) from transformers.utils.import_utils import (     is_fastapi_available,     is_librosa...

[View in documentation](serve.py_docs.md)

### `transformers_logger`

Occurrences: 2

Context: ...d(default_seed)          # Set up logging         transformers_logger = logging.get_logger("transformers")         tran...

[View in documentation](serve.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ...ghts."             ),         ] = "auto",         trust_remote_code: Annotated[             bool, typer.Option(help="...

[View in documentation](serve.py_docs.md)

### `typer`

Occurrences: 16

Context: ...ort Annotated, Optional, TypedDict, Union  import typer from huggingface_hub import model_info from huggi...

[View in documentation](serve.py_docs.md)

### `typing`

Occurrences: 2

Context: ... import BytesIO from threading import Thread from typing import Annotated, Optional, TypedDict, Union  imp...

[View in documentation](serve.py_docs.md)

### `unexpected_keys`

Occurrences: 4

Context: ...  possible_keys = schema.__mutable_keys__         unexpected_keys = input_keys - possible_keys         if unexpecte...

[View in documentation](serve.py_docs.md)

### `unused_fields`

Occurrences: 6

Context: ...edDict,         validator: "TypeAdapter",         unused_fields: set,     ):         """         Validates the re...

[View in documentation](serve.py_docs.md)

### `unused_fields_in_request`

Occurrences: 4

Context: ...             # Validate unused fields             unused_fields_in_request = input_keys & unused_fields             if unuse...

[View in documentation](serve.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ... pad_token_id=tokenizer.pad_token_id,             use_cache=False,             do_sample=False,             s...

[View in documentation](serve.py_docs.md)

### `uuid`

Occurrences: 2

Context: ...port tempfile import threading import time import uuid from collections.abc import Generator, Iterable f...

[View in documentation](serve.py_docs.md)

### `uvicorn`

Occurrences: 4

Context: ...e() ) if serve_dependencies_available:     import uvicorn     from fastapi import FastAPI, HTTPException   ...

[View in documentation](serve.py_docs.md)

### `validate_chat_completion_request`

Occurrences: 2

Context: ...n(request: Request, body: dict):             self.validate_chat_completion_request(request=body)              if self.continuous_bat...

[View in documentation](serve.py_docs.md)

### `validate_python`

Occurrences: 1

Context: ...d keys             try:                 validator.validate_python(request)             except ValidationError as e:...

[View in documentation](serve.py_docs.md)

### `validate_response_request`

Occurrences: 2

Context: ...   def responses(request: dict):             self.validate_response_request(request=request)             # Support non-stream...

[View in documentation](serve.py_docs.md)

### `validate_transcription_request`

Occurrences: 2

Context: ...1024:.2f} KiB"                 )             self.validate_transcription_request(request=parsed_request)              output = sel...

[View in documentation](serve.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...w_headers=["*"],             )             logger.warning_once(                 "CORS allow origin is set to `*`...

[View in documentation](serve.py_docs.md)

### `web_search_options`

Occurrences: 1

Context: ...         "top_logprobs",         "user",         "web_search_options",     }     UNUSED_TRANSCRIPTION_FIELDS = {      ...

[View in documentation](serve.py_docs.md)

