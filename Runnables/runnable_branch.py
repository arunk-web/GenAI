# runnable branch => used for making conditional chains

from langchain_google_genai import GoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnableBranch,RunnablePassthrough
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

prompt1 = PromptTemplate(
    template='write a detailed report on {topic}',
    input_variables={'topic'}
)


prompt2 = PromptTemplate(
    template='Summarise the following text \n {text}',
    input_variables={'text'}
)

model = GoogleGenerativeAI(model='gemini-3.1-flash-lite')

parser = StrOutputParser()

report_gen_chain = RunnableSequence(prompt1,model,parser)

branch_chain = RunnableBranch(
    (lambda x : len(x.split()) > 300 , RunnableSequence(prompt2,model,parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_gen_chain,branch_chain);


result = final_chain.invoke({'topic ':'Russia vs Ukraine'});

print(result );