import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def image_analysis(url):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            max_output_tokens= 150,
            input=[
                {
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": "What's in this image?"},
                        {
                            "type": "input_image",
                            "image_url": url
                        }
                    ]
                }
            ]
        )

        return response.output_text
    except Exception as e:is}")
        return f"Error: {e}"

if __name__ == "__main__":
    while True:
        image_url = input("Enter the image URL: ")
        analysis = image_analysis(image_url)
        print(f"\nImage Analysis:\n{analys