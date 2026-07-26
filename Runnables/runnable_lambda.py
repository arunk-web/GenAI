# runnable lambda
# it helps to convert any python function into the runnables

# THIS IS how runnable lambda works
# from langchain_core.runnables import RunnableLambda

# def word_counter(text):
#     return len(text.split())

# runnable_word_counter = RunnableLambda(word_counter)

# result = runnable_word_counter.invoke('Hi there how are you?')
# print(result)


# now we are going to make application where we take a and print joke and going to count their words
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableSequence,RunnableParallel,RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

def word_count(text):
    return len(text.split())

prompt = PromptTemplate(
    template='write a joke about {topic}',
    input_variables={'topic'}
)

model = GoogleGenerativeAI(model='gemini-3.1-flash-lite')

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt,model,parser)


parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_gen_chain,parallel_chain)

result = final_chain.invoke({'topic': 'AI'});

print(result)

 

