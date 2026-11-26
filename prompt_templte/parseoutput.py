from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser,JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate




message = "explain python with 2000 words"


llm = ChatOllama(model="gemma3:270m",num_predict=2000)

response = llm.invoke(message)

parser = StrOutputParser()

result = parser.invoke(response)

print(result)