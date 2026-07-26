# RUNNABLE PASSTHROUGH TOPIC

from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough
from dotenv import load_dotenv
 
 
load_dotenv()
# there is a function ccallled invoke which worked in runnables 
# in runnable passthrough input and output is same 

prompt1 = PromptTemplate(
    template='write a joke about {topic}',
    input_variables={'topic'}
)

model = GoogleGenerativeAI(model='gemini-3.1-flash-lite')

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='explain the following joke - {text}',
    input_variables=['text']
)

# we first built the joke generator chain with the help of runnable sequence 
joke_gen_chain = RunnableSequence(prompt1 , model , parser)

# then we built a parrel chain with the help of runnable parallel (we put it in the form of dict)
parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2,model,parser)
})

# for connection we use the runnable sequence
final_chain = RunnableSequence(joke_gen_chain,parallel_chain)

result = final_chain.invoke({'topic':'cricket'});

print(result);






