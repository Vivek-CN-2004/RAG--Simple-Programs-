from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate(input_variables=["topic"],
                        template="Explain {topic} basic in simple words and use bullets points for answer and " \
                        "provide detaile information about topic")

message = prompt.format(topic="Python")

llm = ChatOllama(model='gemma3:270m',num_predict=500)
response = llm.invoke(message)