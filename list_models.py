import os
from google import genai

def main():
    if not os.environ.get("GOOGLE_API_KEY"):
        print("GOOGLE_API_KEY not set")
        return
    client = genai.Client()
    print("Available Gemini models:")
    try:
        # Paginator in google-genai
        models = client.models.list()
        for m in models:
            print(m.name, m.supported_generation_methods if hasattr(m, 'supported_generation_methods') else "")
    except Exception as e:
        print(f"Failed to list models: {e}")

if __name__ == "__main__":
    main()
