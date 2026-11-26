
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Create prompt
prompts = ChatPromptTemplate.from_messages([
    ("human", "Hello, how are you?"),
    ("ai", "I'm doing well, thanks!"),
    ("human", "That's good to hear."),
])

# 2. Create model
llm = ChatOllama(
    model="gemma3:270m",
    temperature=0
)

# 3. Create parser
parser = StrOutputParser()

# 4. Create chain
chain = prompts | llm | parser

# 5. Execute chain
response = chain.invoke({})

print(response)
