# prompts

# two types of promps
# text based
# multimodel prompts (image,video)

# static prompt => new prompt written again and again to get new response



# RESEARCH ASSISTANT
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st


load_dotenv()

# model define karo
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

# main code
st.header('Research Tool')

user_input = st.text_input('Enter your prompt')

if st.button('Summarise'):
    result = model.invoke(user_input)
    st.write(result.content)