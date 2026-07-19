# from google import genai
# from dotenv import load_dotenv
# import os

# load_dotenv()
# print("API KEY:", os.getenv("GEMINI_API_KEY")[:10] + "...")
# print("MODEL:", os.getenv("MODEL"))
# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# print("Available models:\n")

# for model in client.models.list():
#     print(model.name)

from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Say hello in one sentence."
)

print(response.text)