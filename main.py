from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel
from llama_cpp import Llama
import uvicorn
import os
import json

app = FastAPI()

# Configuration
MODEL_PATH = "models/openai_gpt-oss-20b-Q4_0.gguf"
ABS_MODEL_PATH = os.path.abspath(MODEL_PATH)

# Global model variable
llm = None

class CompletionRequest(BaseModel):
    prompt: str
    max_tokens: int = 512
    temperature: float = 0.7
    stream: bool = False

@app.on_event("startup")
def startup_event():
    global llm
    if os.path.exists(ABS_MODEL_PATH):
        print(f"Loading model from {ABS_MODEL_PATH}...")
        print("=" * 60)
        try:
            llm = Llama(
                model_path=ABS_MODEL_PATH,
                n_ctx=500,  # Context window
                n_gpu_layers=20,  # Offload 20 layers to GPU (adjust based on your Mac's memory)
                n_threads=8,  # Optimize for multi-core CPUs
                n_batch=512,  # Batch size for prompt processing
                verbose=True
            )
            print("=" * 60)
            print("✅ Model loaded successfully!")
            print("")
            print("GPU Acceleration Status:")
            print("  • n_gpu_layers: 20 (hybrid GPU+CPU mode)")
            print("  • Metal: Enabled on macOS with Metal-built llama-cpp-python")
            print("  • Monitor GPU usage: Activity Monitor > Window > GPU History")
            print("  • Tip: Increase n_gpu_layers if you have more GPU memory available")
            print("=" * 60)
        except Exception as e:
            print("=" * 60)
            print(f"❌ Failed to load model: {e}")
            print("=" * 60)
    else:
        print(f"❌ Model not found at {ABS_MODEL_PATH}")
        print(f"   Please run: python download_model.py")

@app.post("/complete")
async def complete(request: CompletionRequest):
    if not llm:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        if request.stream:
            # Streaming response
            def generate():
                stream = llm(
                    request.prompt,
                    max_tokens=request.max_tokens,
                    temperature=request.temperature,
                    stream=True
                )
                for output in stream:
                    chunk = output['choices'][0]['text']
                    yield f"data: {json.dumps({'text': chunk})}\n\n"
                yield "data: [DONE]\n\n"
            
            return StreamingResponse(generate(), media_type="text/event-stream")
        else:
            # Non-streaming response
            response = llm(
                request.prompt,
                max_tokens=request.max_tokens,
                temperature=request.temperature
            )
            
            return JSONResponse(content={
                "text": response['choices'][0]['text'],
                "usage": {
                    "prompt_tokens": response['usage']['prompt_tokens'],
                    "completion_tokens": response['usage']['completion_tokens'],
                    "total_tokens": response['usage']['total_tokens']
                }
            })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "healthy", "model_loaded": llm is not None}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
