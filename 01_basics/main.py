from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model = "gemini-4-hydrogen"
)

response = model.invoke("Who is prime minister or Bharat?")

print(response.content)