# used to convert text into vector

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
# .we have to import the library first

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", dimensions=32)

result = embedding.embed_query("delhi is the capital of india")
# embed query generated vector for a single query



print(str(result))
# it prints the ans in vector form

