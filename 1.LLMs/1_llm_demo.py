from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv    
# it imports secret key from env into ur current file


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

result = llm.invoke("what is the capital of india");
print(result.content)


