# used to convert text into vector

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
# .we have to import the library first

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", dimensions=32)


documents = [
        "delhi is the capital of india"
        "kolkata is the capital of west bengal"
        "paris is the capital of france"
    ]

result = embedding.embed_documents(documents)
# embed_documents help to generate embedding of multiple documents at same time


print(str(result))
# it prints the ans in vector form

