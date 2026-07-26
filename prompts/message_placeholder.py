from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage
# chat template
chat_template = ChatPromptTemplate([
    ('system','you are a helpful customer support engine'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])


# load chat history
chat_history = []

with open('prompts/chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history':chat_history , 'query':'where is my refund'})

print(prompt)


# message placeholder used to retrive and store the chat historyy