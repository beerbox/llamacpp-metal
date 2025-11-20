from huggingface_hub import hf_hub_download
import os

MODEL_REPO = "bartowski/openai_gpt-oss-20b-GGUF"
MODEL_FILENAME = "openai_gpt-oss-20b-Q4_0.gguf"

def download_model():
    print(f"Downloading {MODEL_FILENAME} from {MODEL_REPO}...")
    print("This is a 7.3GB file, it may take several minutes...")
    try:
        model_path = hf_hub_download(
            repo_id=MODEL_REPO,
            filename=MODEL_FILENAME,
            local_dir="models",
            local_dir_use_symlinks=False
        )
        print(f"Model downloaded to: {model_path}")
    except Exception as e:
        print(f"Error downloading model: {e}")

if __name__ == "__main__":
    download_model()
