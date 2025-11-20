# GPT-OSS-20B Text Completion API

Dockerized FastAPI application running OpenAI's gpt-oss-20b (20B parameter) model with llama-cpp-python for local text-to-text inference.

## Features
- 🚀 Fast local inference with llama.cpp
- 📝 Text completion with streaming support
- 🐳 Fully Dockerized
- 🎯 Simple REST API
- 💪 Runs on 16GB RAM
- ⚡ **GPU acceleration on macOS (Metal)**

## GPU Acceleration (macOS)

For **significantly faster inference** on MacBooks with Apple Silicon, use Metal GPU acceleration:

### Setup (One-time)
```bash
# Install llama-cpp-python with Metal backend
./setup_metal.sh
```

### Running Locally with GPU
```bash
# Download model (if not already done)
python3 download_model.py

# Run with GPU acceleration
./run_local.sh
```

### Verifying GPU Usage
1. Open **Activity Monitor**
2. Go to **Window > GPU History**
3. You should see GPU activity when processing requests

### Performance Comparison
- **CPU only**: ~5-10 tokens/second
- **Metal GPU**: ~20-50 tokens/second (2-5x faster)

> **Note**: Docker containers cannot access Metal APIs. For GPU acceleration, run locally using the scripts above.


## Quick Start

### 1. Download the Model
```bash
docker run --rm -v $(pwd)/models:/app/models -w /app gpt-oss-app python3 download_model.py
```

**Note**: Model file is 11.5GB. Ensure adequate disk space.

### 2. Build Docker Image
```bash
docker build -t gpt-oss-app .
```

### 3. Run Container
```bash
docker run -p 8000:8000 -v $(pwd)/models:/app/models gpt-oss-app
```

## API Usage

### Text Completion

**Non-streaming:**
```bash
curl -X POST http://localhost:8000/complete \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain quantum computing in simple terms:",
    "max_tokens": 200,
    "temperature": 0.7
  }'
```

**Streaming:**
```bash
curl -X POST http://localhost:8000/complete \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a haiku about coding:",
    "max_tokens": 100,
    "stream": true
  }'
```

**Using Python:**
```bash
python3 test_completion.py
```

### Health Check
```bash
curl http://localhost:8000/health
```

## API Reference

### POST /complete

**Request Body:**
```json
{
  "prompt": "Your text here",
  "max_tokens": 512,
  "temperature": 0.7,
  "stream": false
}
```

**Response (non-streaming):**
```json
{
  "text": "Generated text...",
  "usage": {
    "prompt_tokens": 10,
    "completion_tokens": 50,
    "total_tokens": 60
  }
}
```

**Response (streaming):**
Server-sent events with `data:` prefix, terminated by `data: [DONE]`

## Model Details
- **Model**: OpenAI gpt-oss-20b
- **Quantization**: Q4_0
- **File Size**: 11.5GB
- **Memory**: ~16GB RAM recommended
- **Architecture**: MoE (21B total, ~3.6B active parameters)
- **Context**: 2048 tokens

## Configuration

Edit `main.py` to adjust:
- `n_ctx`: Context window size (default: 2048)
- `n_gpu_layers`: GPU offloading (-1 for all layers)

## Troubleshooting

**Model Not Found:**
```bash
# Download the model first
docker run --rm -v $(pwd)/models:/app/models -w /app gpt-oss-app python3 download_model.py
```

**Out of Memory:**
- Close other applications
- Consider using a smaller quantization
- Reduce `n_ctx` in main.py

**Slow Responses:**
- **macOS users**: Run `./setup_metal.sh` for GPU acceleration (2-5x faster)
- Reduce `max_tokens` in requests
- Use streaming for better perceived performance

## License
Apache 2.0 (gpt-oss-20b model)
