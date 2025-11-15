# Documentation for src/transformers/cli/serve.py

## File Metadata

**Path:** `src/transformers/cli/serve.py`
**Size:** 1843 lines
**Purpose:** OpenAI-compatible API server for serving Transformers models

## High-Level Overview

The `serve.py` module implements a FastAPI-based server that exposes Transformers models via OpenAI-compatible endpoints. This enables:

- **Drop-in replacement** for OpenAI API in applications
- **Local/private model serving** without external API calls
- **Multiple model support** with automatic loading/unloading
- **Streaming and non-streaming** responses
- **Continuous batching** for throughput optimization

### Supported Endpoints

1. **POST /v1/chat/completions** - Chat with LLMs/VLMs
2. **POST /v1/responses** - OpenAI Response API format
3. **POST /v1/audio/transcriptions** - Speech-to-text
4. **GET /v1/models** - List available models

## Key Components

### Serve Class (Lines 351-1823)

The main server class managing:

- **Model lifecycle** - Loading, caching, timeout-based unloading
- **Request handling** - Routing to appropriate generation methods
- **API compatibility** - OpenAI request/response formatting
- **Configuration** - Quantization, attention, device placement

### TimedModel (Lines 298-349)

Wrapper that auto-deletes models after inactivity:

```python
class TimedModel:
    def __init__(self, model, timeout_seconds, processor):
        self._timer = threading.Timer(timeout_seconds, self.timeout_reached)
        self._timer.start()

    def reset_timer(self):
        # Extend lifetime on access
```

### Request Validation

Uses Pydantic for strict request validation:

```python
class TransformersCompletionCreateParamsStreaming(CompletionCreateParamsStreaming):
    generation_config: str  # Additional field for Transformers-specific config
```

### Generation Methods

**Standard Generation** (`generate_chat_completion`):
- Uses `model.generate()` with TextIteratorStreamer
- Supports tool calling for compatible models
- Manages KV cache reuse across requests

**Continuous Batching** (`continuous_batching_chat_completion`):
- Higher throughput via dynamic batching
- Concurrent request processing
- FIFO scheduling

## Inline Code Examples

### Example 1: Start Server

```bash
transformers serve \\
  --port 8000 \\
  --device cuda:0 \\
  --model-timeout 300
```

### Example 2: Chat Completion Request

```python
import openai

client = openai.OpenAI(base_url="http://localhost:8000/v1")

response = client.chat.completions.create(
    model="meta-llama/Llama-2-7b-chat",
    messages=[{"role": "user", "content": "Hello!"}],
    stream=True
)

for chunk in response:
    print(chunk.choices[0].delta.content)
```

### Example 3: With Quantization

```bash
transformers serve \\
  --quantization bnb-4bit \\
  --attn-implementation flash_attention_2
```

### Example 4: Continuous Batching

```bash
transformers serve \\
  --continuous-batching \\
  --port 8000
```

## Architecture & Design

### Model Loading Strategy

**Lazy Loading:** Models loaded on first request, cached for subsequent requests
**Auto-Unloading:** TimedModel removes unused models after timeout
**Multi-Model:** Different requests can use different models

### KV Cache Reuse

For chat continuation, the server reuses KV cache from previous turns:

```python
if self.is_continuation(req) and not must_discard_cache:
    last_kv_cache = self.last_kv_cache
```

**Benefits:**
- Faster multi-turn conversations (skip prefill on existing context)
- Reduced computation

**Challenges:**
- Must detect chat continuation correctly
- Cache invalidation on model switch

### OpenAI Compatibility

The server implements OpenAI's API surface to enable:
- Use with OpenAI SDKs
- Integration with tools expecting OpenAI (Cursor, Continue, etc.)
- Easy migration from OpenAI to local models

**Differences from OpenAI:**
- Additional `generation_config` parameter
- Some parameters unsupported (marked in `UNUSED_*_FIELDS`)

### Tool Calling Support

For compatible models (Qwen), the server parses tool call tokens:

```python
if result.strip() == _TOOL_CALL_TOKENS[tool_model_family]["start"]:
    tool_state.inside_tool_call = True
```

Emits tool call chunks with function name and arguments.

## Security Considerations

### Remote Code Execution

The `trust_remote_code` parameter allows models with custom code:

**Risk:** Malicious model could execute arbitrary Python
**Mitigation:** Only serve trusted models

### Network Security

**CORS:** Disabled by default, can enable with `--enable-cors`
**Recommendation:** Use reverse proxy (nginx) with authentication for production

### Input Validation

The `--input-validation` flag enables strict Pydantic validation:

**Enabled:** Rejects malformed requests
**Disabled (default):** More permissive, better compatibility

## Performance Optimization

### Continuous Batching

Batches multiple concurrent requests for improved throughput:

- **Dynamic batching:** Add/remove requests as they arrive/complete
- **FIFO scheduling:** Fair request ordering
- **Tradeoff:** Slightly higher latency per request

### Quantization

Reduces memory footprint:

- **bnb-4bit:** ~4x memory reduction, minimal quality loss
- **bnb-8bit:** ~2x memory reduction, negligible quality loss

### Flash Attention 2

Faster, more memory-efficient attention:

```bash
pip install flash-attn --no-build-isolation
transformers serve --attn-implementation flash_attention_2
```

## Common Usage Patterns

### Pattern 1: Local Development Server

```bash
# Simple local server for testing
transformers serve --port 8000 --force-model gpt2
```

### Pattern 2: Production Server

```bash
# Production with quantization, forced model, no auto-unload
transformers serve \\
  --port 8000 \\
  --host 0.0.0.0 \\
  --force-model meta-llama/Llama-3-8B-Instruct \\
  --quantization bnb-4bit \\
  --model-timeout -1 \\
  --enable-cors
```

### Pattern 3: Multi-GPU

```bash
# Spread model across GPUs
transformers serve --device auto --dtype bfloat16
```

## Related Files

- [serve.py_kw.md](./serve.py_kw.md) - Keywords
- [chat.py_docs.md](./chat.py_docs.md) - Client for this server
- [../../../docs/index.md](../../../docs/index.md) - Global index
