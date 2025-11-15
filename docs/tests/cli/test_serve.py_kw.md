# Keywords: test_serve.py

**File**: `tests/cli/test_serve.py`
**Keywords extracted**: 157

---

## Keyword Index

### `APIConnectionError`

Occurrences: 2

Context: ... if is_openai_available():     from openai import APIConnectionError, OpenAI     from openai.types.chat.chat_completio...

[View in documentation](test_serve.py_docs.md)

### `ChatCompletionStreamOutput`

Occurrences: 3

Context: ..., patch  import httpx from huggingface_hub import ChatCompletionStreamOutput, InferenceClient from parameterized import parame...

[View in documentation](test_serve.py_docs.md)

### `ChoiceDeltaToolCall`

Occurrences: 3

Context: ...om openai.types.chat.chat_completion_chunk import ChoiceDeltaToolCall, ChoiceDeltaToolCallFunction     from openai.type...

[View in documentation](test_serve.py_docs.md)

### `ChoiceDeltaToolCallFunction`

Occurrences: 2

Context: ...chat_completion_chunk import ChoiceDeltaToolCall, ChoiceDeltaToolCallFunction     from openai.types.responses import (         ...

[View in documentation](test_serve.py_docs.md)

### `ConfigMock`

Occurrences: 5

Context: ..."""     with (         patch("uvicorn.Config") as ConfigMock,         patch("uvicorn.Server") as ServerMock,  ...

[View in documentation](test_serve.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ed import parameterized  from transformers import GenerationConfig from transformers.cli.serve import Modality, Serv...

[View in documentation](test_serve.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_serve.py_docs.md)

### `InferenceClient`

Occurrences: 3

Context: ...uggingface_hub import ChatCompletionStreamOutput, InferenceClient from parameterized import parameterized  from tra...

[View in documentation](test_serve.py_docs.md)

### `Mock`

Occurrences: 3

Context: ...threading import Thread from unittest.mock import Mock, patch  import httpx from huggingface_hub import ...

[View in documentation](test_serve.py_docs.md)

### `Modality`

Occurrences: 4

Context: ...nerationConfig from transformers.cli.serve import Modality, Serve from transformers.testing_utils import req...

[View in documentation](test_serve.py_docs.md)

### `NetworkError`

Occurrences: 1

Context: ...}/health")             break         except httpx.NetworkError:             time.sleep(0.1)             retries ...

[View in documentation](test_serve.py_docs.md)

### `OpenAI`

Occurrences: 5

Context: ...ble():     from openai import APIConnectionError, OpenAI     from openai.types.chat.chat_completion_chunk ...

[View in documentation](test_serve.py_docs.md)

### `Response`

Occurrences: 7

Context: ...     from openai.types.responses import (         Response,         ResponseCompletedEvent,         Response...

[View in documentation](test_serve.py_docs.md)

### `ResponseCompletedEvent`

Occurrences: 2

Context: ...ypes.responses import (         Response,         ResponseCompletedEvent,         ResponseContentPartAddedEvent,         R...

[View in documentation](test_serve.py_docs.md)

### `ResponseContentPartAddedEvent`

Occurrences: 2

Context: ...Response,         ResponseCompletedEvent,         ResponseContentPartAddedEvent,         ResponseContentPartDoneEvent,         Re...

[View in documentation](test_serve.py_docs.md)

### `ResponseContentPartDoneEvent`

Occurrences: 2

Context: ...t,         ResponseContentPartAddedEvent,         ResponseContentPartDoneEvent,         ResponseCreatedEvent,         ResponseIn...

[View in documentation](test_serve.py_docs.md)

### `ResponseCreatedEvent`

Occurrences: 3

Context: ...nt,         ResponseContentPartDoneEvent,         ResponseCreatedEvent,         ResponseInProgressEvent,         Respons...

[View in documentation](test_serve.py_docs.md)

### `ResponseInProgressEvent`

Occurrences: 2

Context: ...tDoneEvent,         ResponseCreatedEvent,         ResponseInProgressEvent,         ResponseOutputItemAddedEvent,         Re...

[View in documentation](test_serve.py_docs.md)

### `ResponseOutputItemAddedEvent`

Occurrences: 2

Context: ...edEvent,         ResponseInProgressEvent,         ResponseOutputItemAddedEvent,         ResponseOutputItemDoneEvent,         Res...

[View in documentation](test_serve.py_docs.md)

### `ResponseOutputItemDoneEvent`

Occurrences: 2

Context: ...nt,         ResponseOutputItemAddedEvent,         ResponseOutputItemDoneEvent,         ResponseTextDeltaEvent,         Response...

[View in documentation](test_serve.py_docs.md)

### `ResponseTextDeltaEvent`

Occurrences: 3

Context: ...ent,         ResponseOutputItemDoneEvent,         ResponseTextDeltaEvent,         ResponseTextDoneEvent,     )   @require_...

[View in documentation](test_serve.py_docs.md)

### `ResponseTextDoneEvent`

Occurrences: 2

Context: ...oneEvent,         ResponseTextDeltaEvent,         ResponseTextDoneEvent,     )   @require_openai def test_help(cli):     ...

[View in documentation](test_serve.py_docs.md)

### `ServeCommand`

Occurrences: 1

Context: ...hing_manager", None)     assert cbm is not None, "ServeCommand has no running_continuous_batching_manager"     b...

[View in documentation](test_serve.py_docs.md)

### `ServeCompletionsContinuousBatchingIntegrationTest`

Occurrences: 1

Context: ...time is slow on our push CI @require_openai class ServeCompletionsContinuousBatchingIntegrationTest(ServeCompletionsMixin, unittest.TestCase):     ""...

[View in documentation](test_serve.py_docs.md)

### `ServeCompletionsGenerateIntegrationTest`

Occurrences: 1

Context: ...time is slow on our push CI @require_openai class ServeCompletionsGenerateIntegrationTest(ServeCompletionsMixin, unittest.TestCase):     ""...

[View in documentation](test_serve.py_docs.md)

### `ServeCompletionsGenerateMockTests`

Occurrences: 1

Context: ... that KV cache is working across requests   class ServeCompletionsGenerateMockTests(unittest.TestCase):     def test_processor_inputs...

[View in documentation](test_serve.py_docs.md)

### `ServeCompletionsMixin`

Occurrences: 3

Context: ...    time.sleep(delay)      return wrapper   class ServeCompletionsMixin:     """     Mixin class for the Completions API ...

[View in documentation](test_serve.py_docs.md)

### `ServeInfrastructureTest`

Occurrences: 1

Context: ...lf.assertIsInstance(first_part.text, str)   class ServeInfrastructureTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_serve.py_docs.md)

### `ServeResponsesIntegrationTest`

Occurrences: 1

Context: ...time is slow on our push CI @require_openai class ServeResponsesIntegrationTest(ServeResponsesMixin, unittest.TestCase):     """T...

[View in documentation](test_serve.py_docs.md)

### `ServeResponsesMixin`

Occurrences: 2

Context: ... propagation.",         )   @require_openai class ServeResponsesMixin:     """     Mixin class for the Completions API ...

[View in documentation](test_serve.py_docs.md)

### `ServerMock`

Occurrences: 5

Context: ...as ConfigMock,         patch("uvicorn.Server") as ServerMock,     ):         server_instance = Mock()         ...

[View in documentation](test_serve.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ... class ServeCompletionsGenerateMockTests(unittest.TestCase):     def test_processor_inputs_from_inbound_mess...

[View in documentation](test_serve.py_docs.md)

### `Thread`

Occurrences: 2

Context: ...import time import unittest from threading import Thread from unittest.mock import Mock, patch  import htt...

[View in documentation](test_serve.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...["url"]))             else:                 raise ValueError("VLMs should only receive content as lists.")   @...

[View in documentation](test_serve.py_docs.md)

### `_call_healthcheck`

Occurrences: 3

Context: ...rocessor has no scheduler"     return sched   def _call_healthcheck(base_url: str):     response = None     retries =...

[View in documentation](test_serve.py_docs.md)

### `_get_scheduler`

Occurrences: 2

Context: ...is None for reason in finish_reasons[:-1]))   def _get_scheduler(serve_command):     # Defensive navigation in cas...

[View in documentation](test_serve.py_docs.md)

### `_open_stream_and_cancel`

Occurrences: 2

Context: ...           retries -= 1     return response   def _open_stream_and_cancel(base_url: str, request_id: str):     with httpx.C...

[View in documentation](test_serve.py_docs.md)

### `all_payloads`

Occurrences: 31

Context: ...  }         request.update(request_flags)         all_payloads = self.run_server(request)          # If a reques...

[View in documentation](test_serve.py_docs.md)

### `answering`

Occurrences: 2

Context: ...I can assist you with a wide range of tasks, from answering questions to providing information on various spo...

[View in documentation](test_serve.py_docs.md)

### `api_key`

Occurrences: 2

Context: ...enAI(base_url=f"http://localhost:{self.port}/v1", api_key="<KEY>")         stream = client.responses.create...

[View in documentation](test_serve.py_docs.md)

### `assert_called_once`

Occurrences: 2

Context: ...figMock.return_value)         server_instance.run.assert_called_once()   @require_openai def test_host_port_non_blocki...

[View in documentation](test_serve.py_docs.md)

### `assert_called_once_with`

Occurrences: 1

Context: ...assert kwargs["port"] == 9000          ServerMock.assert_called_once_with(ConfigMock.return_value)         server_instance....

[View in documentation](test_serve.py_docs.md)

### `assert_not_called`

Occurrences: 1

Context: ....assert_called_once()         server_instance.run.assert_not_called()   @require_openai def test_build_chat_completio...

[View in documentation](test_serve.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         port=cls.port, continuous_batching=True, attn_implementation="sdpa", default_seed=42, non_blocking=True       ...

[View in documentation](test_serve.py_docs.md)

### `base_url`

Occurrences: 9

Context: ...heduler"     return sched   def _call_healthcheck(base_url: str):     response = None     retries = 10     w...

[View in documentation](test_serve.py_docs.md)

### `batch_processor`

Occurrences: 3

Context: ...ntinuous_batching_manager"     bp = getattr(cbm, "batch_processor", None)     assert bp is not None, "running_conti...

[View in documentation](test_serve.py_docs.md)

### `build_chat_completion_chunk`

Occurrences: 4

Context: ...ase 1: most fields are provided     chunk = dummy.build_chat_completion_chunk(         request_id="req0", content="hello", fini...

[View in documentation](test_serve.py_docs.md)

### `call_args`

Occurrences: 2

Context: ... "--port", "9000")         _, kwargs = ConfigMock.call_args          assert out.exit_code == 0         assert...

[View in documentation](test_serve.py_docs.md)

### `chat_completion`

Occurrences: 1

Context: ...port}") as client:             return list(client.chat_completion(**request))      @parameterized.expand(         [...

[View in documentation](test_serve.py_docs.md)

### `chat_completion_chunk`

Occurrences: 1

Context: ...onnectionError, OpenAI     from openai.types.chat.chat_completion_chunk import ChoiceDeltaToolCall, ChoiceDeltaToolCallFu...

[View in documentation](test_serve.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...            for i, _ in enumerate(resp.iter_bytes(chunk_size=None)):                 if i >= wait_for_n_chunks...

[View in documentation](test_serve.py_docs.md)

### `chunk_to_sse_element`

Occurrences: 5

Context: ... model="dummy_model@main"     )     chunk = dummy.chunk_to_sse_element(chunk)     for field in MANDATORY_FIELDS:        ...

[View in documentation](test_serve.py_docs.md)

### `continuous_batching`

Occurrences: 4

Context: ... the two versions of the API     (`generate` and `continuous_batching`).     """      @retry     def run_server(self, r...

[View in documentation](test_serve.py_docs.md)

### `created_at`

Occurrences: 1

Context: ...se=Response(             id="resp_0",             created_at=time.time(),             status="queued",        ...

[View in documentation](test_serve.py_docs.md)

### `default_request`

Occurrences: 1

Context: ...   @parameterized.expand(         [             ("default_request", {}),             ("one_token", {"max_tokens": 1...

[View in documentation](test_serve.py_docs.md)

### `default_seed`

Occurrences: 2

Context: ...inuous_batching=True, attn_implementation="sdpa", default_seed=42, non_blocking=True         )      @classmethod...

[View in documentation](test_serve.py_docs.md)

### `different_model`

Occurrences: 1

Context: ...  ("one_token", {"max_tokens": 1}),             ("different_model", {"model": "HuggingFaceTB/SmolLM2-135M-Instruct"...

[View in documentation](test_serve.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...."""         generation_config = GenerationConfig(do_sample=False, temperature=0.0)         request = {      ...

[View in documentation](test_serve.py_docs.md)

### `dummy_model`

Occurrences: 6

Context: ...hello", finish_reason="stop", role="user", model="dummy_model@main"     )     chunk = dummy.chunk_to_sse_elemen...

[View in documentation](test_serve.py_docs.md)

### `exit_code`

Occurrences: 3

Context: ...output = cli("serve", "--help")     assert output.exit_code == 0     assert "serve" in output.output   @requi...

[View in documentation](test_serve.py_docs.md)

### `expected_choices_content`

Occurrences: 2

Context: ...NDATORY_FIELDS:         assert field in chunk     expected_choices_content = (         'choices":[{"delta":{"tool_calls":[{"...

[View in documentation](test_serve.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...inbound_messages(messages, modality)          for expected_output, output in zip(expected_outputs, outputs):       ...

[View in documentation](test_serve.py_docs.md)

### `expected_output_content`

Occurrences: 4

Context: ...ut in zip(expected_outputs, outputs):             expected_output_content = expected_output["content"]             output_c...

[View in documentation](test_serve.py_docs.md)

### `expected_output_content_item`

Occurrences: 6

Context: ...pected_output_content, list):                 for expected_output_content_item, output_content_item in zip(expected_output_conte...

[View in documentation](test_serve.py_docs.md)

### `expected_outputs`

Occurrences: 7

Context: ...       modality = Modality.LLM         messages = expected_outputs = [             {"role": "user", "content": "How ...

[View in documentation](test_serve.py_docs.md)

### `expected_outputs_multiple_text`

Occurrences: 2

Context: ...              ],             },         ]         expected_outputs_multiple_text = [             {                 "role": "user",...

[View in documentation](test_serve.py_docs.md)

### `extra_body`

Occurrences: 1

Context: ... True,             "max_tokens": 10,             "extra_body": {                 "generation_config": generati...

[View in documentation](test_serve.py_docs.md)

### `finish_reason`

Occurrences: 4

Context: ...hunk(         request_id="req0", content="hello", finish_reason="stop", role="user", model="dummy_model@main"    ...

[View in documentation](test_serve.py_docs.md)

### `finish_reasons`

Occurrences: 6

Context: ... the future, and this may need more logic         finish_reasons = [payload.choices[0].finish_reason for payload i...

[View in documentation](test_serve.py_docs.md)

### `first_item`

Occurrences: 5

Context: ...   self.assertTrue(len(resp.output) >= 1)         first_item = resp.output[0]         self.assertEqual(first_i...

[View in documentation](test_serve.py_docs.md)

### `first_part`

Occurrences: 3

Context: ....assertTrue(len(first_item.content) >= 1)         first_part = first_item.content[0]         self.assertEqual(...

[View in documentation](test_serve.py_docs.md)

### `first_tool_call`

Occurrences: 3

Context: ...lls[0] for payload in all_payloads[1:-1]]         first_tool_call = tool_calls[0]         self.assertEqual(first_to...

[View in documentation](test_serve.py_docs.md)

### `foo_bar`

Occurrences: 3

Context: ...       function=ChoiceDeltaToolCallFunction(name="foo_bar", arguments='{"foo1": "bar1", "foo2": "bar2"}'), ...

[View in documentation](test_serve.py_docs.md)

### `full_text`

Occurrences: 10

Context: ... all_payloads = self.run_server(request)          full_text = ""         for token in all_payloads:          ...

[View in documentation](test_serve.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...ectly passed into the generation call."""         generation_config = GenerationConfig(do_sample=False, temperature=0...

[View in documentation](test_serve.py_docs.md)

### `get_processor_inputs_from_inbound_messages`

Occurrences: 5

Context: ...write tests?"},         ]         outputs = Serve.get_processor_inputs_from_inbound_messages(messages, modality)         self.assertListEqual(...

[View in documentation](test_serve.py_docs.md)

### `httpx`

Occurrences: 5

Context: ...ead from unittest.mock import Mock, patch  import httpx from huggingface_hub import ChatCompletionStreamO...

[View in documentation](test_serve.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ittest.mock import Mock, patch  import httpx from huggingface_hub import ChatCompletionStreamOutput, InferenceClien...

[View in documentation](test_serve.py_docs.md)

### `image_url`

Occurrences: 2

Context: ...               {                         "type": "image_url",                         "image_url": {         ...

[View in documentation](test_serve.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...port require_openai, slow from transformers.utils.import_utils import is_openai_available   if is_openai_availab...

[View in documentation](test_serve.py_docs.md)

### `is_cancelled`

Occurrences: 4

Context: ...        while time.time() < deadline:             is_cancelled = scheduler.request_is_cancelled(request_id)     ...

[View in documentation](test_serve.py_docs.md)

### `is_openai_available`

Occurrences: 2

Context: ... slow from transformers.utils.import_utils import is_openai_available   if is_openai_available():     from openai impor...

[View in documentation](test_serve.py_docs.md)

### `iter_bytes`

Occurrences: 1

Context: ...chunks = 3             for i, _ in enumerate(resp.iter_bytes(chunk_size=None)):                 if i >= wait_f...

[View in documentation](test_serve.py_docs.md)

### `kill_server`

Occurrences: 3

Context: ...od     def tearDownClass(cls):         cls.server.kill_server()      @slow     def test_tool_call(self):       ...

[View in documentation](test_serve.py_docs.md)

### `last_seen`

Occurrences: 3

Context: ...) + 8.0  # generous but still CI-friendly         last_seen = None         while time.time() < deadline:     ...

[View in documentation](test_serve.py_docs.md)

### `max_attempts`

Occurrences: 3

Context: ...t     assert "top_p" not in event   def retry(fn, max_attempts=5, delay=2):     """     Retry a function up to `...

[View in documentation](test_serve.py_docs.md)

### `max_output_tokens`

Occurrences: 3

Context: ...Hello!",             "stream": True,             "max_output_tokens": 1,         }         all_payloads = self.run_se...

[View in documentation](test_serve.py_docs.md)

### `max_tokens`

Occurrences: 5

Context: ...efault_request", {}),             ("one_token", {"max_tokens": 1}),             ("different_model", {"model": ...

[View in documentation](test_serve.py_docs.md)

### `messages_multiple_text`

Occurrences: 2

Context: ...sertListEqual(expected_outputs, outputs)          messages_multiple_text = [             {                 "role": "user",...

[View in documentation](test_serve.py_docs.md)

### `messages_with_type`

Occurrences: 2

Context: ...sertListEqual(expected_outputs, outputs)          messages_with_type = [             {"role": "user", "content": [{"ty...

[View in documentation](test_serve.py_docs.md)

### `nb_attempts`

Occurrences: 3

Context: ...   """      def wrapper(*args, **kwargs):         nb_attempts = 0         while True:             nb_attempts +...

[View in documentation](test_serve.py_docs.md)

### `non_blocking`

Occurrences: 3

Context: ... = 8001         cls.server = Serve(port=cls.port, non_blocking=True)      @classmethod     def tearDownClass(cls...

[View in documentation](test_serve.py_docs.md)

### `num_inference_steps`

Occurrences: 1

Context: ...              },                                 "num_inference_steps": {                                     "type": "...

[View in documentation](test_serve.py_docs.md)

### `one_token`

Occurrences: 1

Context: ...           ("default_request", {}),             ("one_token", {"max_tokens": 1}),             ("different_mod...

[View in documentation](test_serve.py_docs.md)

### `openai`

Occurrences: 5

Context: ...ai_available   if is_openai_available():     from openai import APIConnectionError, OpenAI     from openai...

[View in documentation](test_serve.py_docs.md)

### `openai.types.chat.chat_completion_chunk`

Occurrences: 1

Context: ...openai import APIConnectionError, OpenAI     from openai.types.chat.chat_completion_chunk import ChoiceDeltaToolCall, ChoiceDeltaToolCallFu...

[View in documentation](test_serve.py_docs.md)

### `openai.types.responses`

Occurrences: 2

Context: ...ltaToolCall, ChoiceDeltaToolCallFunction     from openai.types.responses import (         Response,         ResponseComple...

[View in documentation](test_serve.py_docs.md)

### `other_tool_calls`

Occurrences: 3

Context: ...tool_call["function"]["arguments"], None)         other_tool_calls = tool_calls[1:]         self.assertTrue(all(tool...

[View in documentation](test_serve.py_docs.md)

### `output_content`

Occurrences: 3

Context: ..._content = expected_output["content"]             output_content = output["content"]              self.assertEqual...

[View in documentation](test_serve.py_docs.md)

### `output_content_item`

Occurrences: 5

Context: ...                for expected_output_content_item, output_content_item in zip(expected_output_content, output_content): ...

[View in documentation](test_serve.py_docs.md)

### `output_text`

Occurrences: 3

Context: ...elta.content for payload in all_payloads]         output_text = "".join([text for text in contents if text is n...

[View in documentation](test_serve.py_docs.md)

### `parallel_tool_calls`

Occurrences: 1

Context: ...datory fields)             output=[],             parallel_tool_calls=False,             tool_choice="auto",           ...

[View in documentation](test_serve.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... ChatCompletionStreamOutput, InferenceClient from parameterized import parameterized  from transformers import Ge...

[View in documentation](test_serve.py_docs.md)

### `randomize_seed`

Occurrences: 1

Context: ...nd 2147483647"},                                 "randomize_seed": {"type": "boolean", "default": True},          ...

[View in documentation](test_serve.py_docs.md)

### `request_flags`

Occurrences: 2

Context: ...    )     def test_requests(self, test_name: str, request_flags: dict):         """Tests that the completions app...

[View in documentation](test_serve.py_docs.md)

### `request_id`

Occurrences: 11

Context: ...hunk = dummy.build_chat_completion_chunk(         request_id="req0", content="hello", finish_reason="stop", ro...

[View in documentation](test_serve.py_docs.md)

### `request_is_cancelled`

Occurrences: 2

Context: ... < deadline:             is_cancelled = scheduler.request_is_cancelled(request_id)             if is_cancelled:         ...

[View in documentation](test_serve.py_docs.md)

### `require_openai`

Occurrences: 10

Context: ...ity, Serve from transformers.testing_utils import require_openai, slow from transformers.utils.import_utils import...

[View in documentation](test_serve.py_docs.md)

### `response_created`

Occurrences: 2

Context: ...ma.     """     dummy = Serve.__new__(Serve)      response_created = ResponseCreatedEvent(         type="response.cr...

[View in documentation](test_serve.py_docs.md)

### `retry`

Occurrences: 3

Context: ... the output     assert "top_p" not in event   def retry(fn, max_attempts=5, delay=2):     """     Retry a...

[View in documentation](test_serve.py_docs.md)

### `return_value`

Occurrences: 3

Context: ...      server_instance = Mock()         ServerMock.return_value = server_instance          # Call the serve CLI w...

[View in documentation](test_serve.py_docs.md)

### `run_server`

Occurrences: 9

Context: ...ontinuous_batching`).     """      @retry     def run_server(self, request):         with InferenceClient(f"ht...

[View in documentation](test_serve.py_docs.md)

### `running_continuous_batching_manager`

Occurrences: 3

Context: ...d in the future     cbm = getattr(serve_command, "running_continuous_batching_manager", None)     assert cbm is not None, "ServeCommand...

[View in documentation](test_serve.py_docs.md)

### `sequence_number`

Occurrences: 1

Context: ...edEvent(         type="response.created",         sequence_number=0,         response=Response(             id="res...

[View in documentation](test_serve.py_docs.md)

### `serve_command`

Occurrences: 2

Context: ...son in finish_reasons[:-1]))   def _get_scheduler(serve_command):     # Defensive navigation in case any layer is...

[View in documentation](test_serve.py_docs.md)

### `server_instance`

Occurrences: 6

Context: ...h("uvicorn.Server") as ServerMock,     ):         server_instance = Mock()         ServerMock.return_value = server...

[View in documentation](test_serve.py_docs.md)

### `setUpClass`

Occurrences: 4

Context: ...the Completions API."""      @classmethod     def setUpClass(cls):         """Starts a server for tests to con...

[View in documentation](test_serve.py_docs.md)

### `set_level`

Occurrences: 1

Context: ...ents through the CLI - non-blocking"""     caplog.set_level(100000)     # ^ hack to avoid an issue happening ...

[View in documentation](test_serve.py_docs.md)

### `start_mock`

Occurrences: 2

Context: ...k,         patch.object(Serve, "start_server") as start_mock,     ):         server_instance = Mock()         ...

[View in documentation](test_serve.py_docs.md)

### `start_server`

Occurrences: 2

Context: ...ver") as ServerMock,         patch.object(Serve, "start_server") as start_mock,     ):         server_instance =...

[View in documentation](test_serve.py_docs.md)

### `status_code`

Occurrences: 3

Context: ...ut=30,         ) as resp:             assert resp.status_code == 200              wait_for_n_chunks = 3        ...

[View in documentation](test_serve.py_docs.md)

### `system_fingerprint`

Occurrences: 1

Context: ..., "id", "choices", "created", "model", "object", "system_fingerprint"]      # Case 1: most fields are provided     chu...

[View in documentation](test_serve.py_docs.md)

### `tearDownClass`

Occurrences: 3

Context: ...ort, non_blocking=True)      @classmethod     def tearDownClass(cls):         cls.server.kill_server()      @slow...

[View in documentation](test_serve.py_docs.md)

### `test_build_chat_completion_chunk`

Occurrences: 1

Context: ...nce.run.assert_not_called()   @require_openai def test_build_chat_completion_chunk():     """     Tests that the chunks are correctl...

[View in documentation](test_serve.py_docs.md)

### `test_build_response_event`

Occurrences: 1

Context: ...ed_choices_content in chunk   @require_openai def test_build_response_event():     """     Tests that the events are correctl...

[View in documentation](test_serve.py_docs.md)

### `test_full_request`

Occurrences: 2

Context: ...s(cls):         cls.server.kill_server()      def test_full_request(self):         """Tests that an inference using t...

[View in documentation](test_serve.py_docs.md)

### `test_generation_config_in_request`

Occurrences: 1

Context: ... add "usage" field to output and test it      def test_generation_config_in_request(self):         """Tests that the generation confi...

[View in documentation](test_serve.py_docs.md)

### `test_healthcheck`

Occurrences: 1

Context: ...ead.daemon = True         thread.start()      def test_healthcheck(self):         """Tests that the healthcheck endp...

[View in documentation](test_serve.py_docs.md)

### `test_help`

Occurrences: 1

Context: ...esponseTextDoneEvent,     )   @require_openai def test_help(cli):     """Minimal test: we can invoke the help...

[View in documentation](test_serve.py_docs.md)

### `test_host_port_blocking`

Occurrences: 1

Context: ...rt "serve" in output.output   @require_openai def test_host_port_blocking(cli):     """Minimal test: we can set arguments t...

[View in documentation](test_serve.py_docs.md)

### `test_host_port_non_blocking`

Occurrences: 1

Context: ...ce.run.assert_called_once()   @require_openai def test_host_port_non_blocking(cli, caplog):     """Minimal test: we can set arg...

[View in documentation](test_serve.py_docs.md)

### `test_max_tokens_not_set_in_req`

Occurrences: 1

Context: ... sports topics."             )         )      def test_max_tokens_not_set_in_req(self):         request = {             "model": "...

[View in documentation](test_serve.py_docs.md)

### `test_name`

Occurrences: 1

Context: ...   ),         ]     )     def test_requests(self, test_name: str, request_flags: dict):         """Tests that...

[View in documentation](test_serve.py_docs.md)

### `test_non_streaming_request`

Occurrences: 1

Context: ...n("sports", full_text.lower())      @slow     def test_non_streaming_request(self):         """Tests that an inference using t...

[View in documentation](test_serve.py_docs.md)

### `test_processor_inputs_from_inbound_messages_llm`

Occurrences: 1

Context: ...ionsGenerateMockTests(unittest.TestCase):     def test_processor_inputs_from_inbound_messages_llm(self):         modality = Modality.LLM         me...

[View in documentation](test_serve.py_docs.md)

### `test_processor_inputs_from_inbound_messages_vlm_text_and_image_in_base_64`

Occurrences: 1

Context: ...sertListEqual(expected_outputs, outputs)      def test_processor_inputs_from_inbound_messages_vlm_text_and_image_in_base_64(self):         modality = Modality.VLM         me...

[View in documentation](test_serve.py_docs.md)

### `test_processor_inputs_from_inbound_messages_vlm_text_only`

Occurrences: 1

Context: ...expected_outputs_multiple_text, outputs)      def test_processor_inputs_from_inbound_messages_vlm_text_only(self):         modality = Modality.VLM         me...

[View in documentation](test_serve.py_docs.md)

### `test_request`

Occurrences: 1

Context: ...nd(payload)          return all_payloads      def test_request(self):         """Tests that an inference using t...

[View in documentation](test_serve.py_docs.md)

### `test_request_cancellation`

Occurrences: 1

Context: ... sports topics."             )         )      def test_request_cancellation(self):         """Tests that a request can be can...

[View in documentation](test_serve.py_docs.md)

### `test_requests`

Occurrences: 1

Context: ...        },             ),         ]     )     def test_requests(self, test_name: str, request_flags: dict):      ...

[View in documentation](test_serve.py_docs.md)

### `test_tool_call`

Occurrences: 1

Context: ...      cls.server.kill_server()      @slow     def test_tool_call(self):         """Tests that the tool call is cor...

[View in documentation](test_serve.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...li.serve import Modality, Serve from transformers.testing_utils import require_openai, slow from transformers.uti...

[View in documentation](test_serve.py_docs.md)

### `threading`

Occurrences: 1

Context: ...cense. import os import time import unittest from threading import Thread from unittest.mock import Mock, pat...

[View in documentation](test_serve.py_docs.md)

### `time`

Occurrences: 16

Context: ...# limitations under the License. import os import time import unittest from threading import Thread from...

[View in documentation](test_serve.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...           "generation_config": generation_config.to_json_string(),             },         }         all_payloads ...

[View in documentation](test_serve.py_docs.md)

### `tool_call`

Occurrences: 7

Context: ...support a list of ChoiceDeltaToolCall objects     tool_call = ChoiceDeltaToolCall(         index=0,         f...

[View in documentation](test_serve.py_docs.md)

### `tool_calls`

Occurrences: 6

Context: ...my.build_chat_completion_chunk(request_id="req0", tool_calls=[tool_call], model="dummy_model@main")     chunk ...

[View in documentation](test_serve.py_docs.md)

### `tool_choice`

Occurrences: 1

Context: ...           parallel_tool_calls=False,             tool_choice="auto",             metadata=None,         ),    ...

[View in documentation](test_serve.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...al fields should NOT be in the output     assert "top_p" not in event   def retry(fn, max_attempts=5, del...

[View in documentation](test_serve.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ent from parameterized import parameterized  from transformers import GenerationConfig from transformers.cli.ser...

[View in documentation](test_serve.py_docs.md)

### `transformers.cli.serve`

Occurrences: 1

Context: ...d  from transformers import GenerationConfig from transformers.cli.serve import Modality, Serve from transformers.testing_...

[View in documentation](test_serve.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ransformers.cli.serve import Modality, Serve from transformers.testing_utils import require_openai, slow from transformers.uti...

[View in documentation](test_serve.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...rs.testing_utils import require_openai, slow from transformers.utils.import_utils import is_openai_available   if is_openai_availab...

[View in documentation](test_serve.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...s under the License. import os import time import unittest from threading import Thread from unittest.mock i...

[View in documentation](test_serve.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import unittest from threading import Thread from unittest.mock import Mock, patch  import httpx from huggingface...

[View in documentation](test_serve.py_docs.md)

### `wait_for_n_chunks`

Occurrences: 2

Context: ...      assert resp.status_code == 200              wait_for_n_chunks = 3             for i, _ in enumerate(resp.iter_b...

[View in documentation](test_serve.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...l due to server not being ready.     """      def wrapper(*args, **kwargs):         nb_attempts = 0        ...

[View in documentation](test_serve.py_docs.md)

