import os
from litellm import completion
from dotenv import load_dotenv

load_dotenv()

def main():
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        raise ValueError(GEMINI_API_KEY="AIzaSyBQaY-ySsl0ytbk4ARrShRSK7oeFKVqoPw" )

    response = completion(
        model="gemini/gemini-1.5-flash" ,
        messages=[
            {"role": "user", "content": "Tell me about the founder of Pakistan?"}
        ],
        api_key=api_key 
    )

    print("Gemini Response:", response['choices'][0]['message']['content'])

if __name__ == "__main__":
    main()
