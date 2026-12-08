from dotenv import load_dotenv
from google import genai

load_dotenv()

client=genai.Client()

response=client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain the Difference between base models, instruction-tuned models, and chat models."
)

print(response.text)
print("\nToken Usage :",response.usage_metadata.prompt_token_count,"In, ",response.usage_metadata.candidates_token_count,"Out ")