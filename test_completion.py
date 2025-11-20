import requests
import json

URL = "http://localhost:8000/complete"

def test_completion(prompt: str, stream: bool = False):
    """Test the text completion endpoint"""
    
    payload = {
        "prompt": prompt,
        "max_tokens": 200,
        "temperature": 0.7,
        "stream": stream
    }
    
    print(f"\n{'='*60}")
    print(f"Testing {'streaming' if stream else 'non-streaming'} completion")
    print(f"{'='*60}")
    print(f"Prompt: {prompt}")
    print(f"{'-'*60}\n")
    
    try:
        if stream:
            # Streaming request
            response = requests.post(URL, json=payload, stream=True)
            response.raise_for_status()
            
            print("Response (streaming):")
            for line in response.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data: '):
                        data = line[6:]  # Remove 'data: ' prefix
                        if data == '[DONE]':
                            break
                        chunk = json.loads(data)
                        print(chunk['text'], end='', flush=True)
            print("\n")
        else:
            # Non-streaming request
            response = requests.post(URL, json=payload)
            response.raise_for_status()
            
            result = response.json()
            print("Response:")
            print(result['text'])
            print(f"\nTokens used: {result['usage']['total_tokens']}")
            
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to server. Is it running on http://localhost:8000?")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Test prompts
    prompts = [
        "Explain quantum computing in simple terms:",
        "Write a haiku about coding:",
        "What are the main differences between Python and JavaScript?"
    ]
    
    # Test non-streaming
    for prompt in prompts[:2]:
        test_completion(prompt, stream=False)
    
    # Test streaming
    test_completion(prompts[2], stream=True)
