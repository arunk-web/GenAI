# RESEARCH ASSISTANT
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate



load_dotenv()

# model define karo
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

# main code
st.header('Research Tool')

# user_input = st.text_input('Enter your prompt')   
paper_input = st.selectbox("Select Research Paper name" : ["Attention is all you need",
"BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style.input = st.selectbox("Select Explanation style", ["Beginner-Friendly", "Technical",
"Code-Oriented", "Mathematical"])

length_input = st.selectbox("select explanation style", ["Short(1-2 paragraphs)","medium(3-5 paragraphs)",
"Long(detailed explanation)"])

# template
template = PromptTemplate(
    template="""
Please summarise the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style.input}
Explanation Lenght: {length_input}
1.Mathematical Details:
    -Include relevent mathematical equation if present in the paper
    -explain the mathematical concepts using simple,intuitive code snippets where
    applicable.
    2.Ana
) 

if st.button('Summarise'):
    result = model.invoke(paper_input)
    st.write(result.content)