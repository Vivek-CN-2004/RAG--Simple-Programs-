from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt_templete = ChatPromptTemplate.from_messages([("system",''' You are an experienced {role} and a professional technical instructor.

        Your responsibility is to teach concepts clearly to beginners.

       '''),
        ("human",'''  Teach me the below topic:
        
                Topic: {topic}
        
              
        ''')])
llm = ChatOllama(model='gemma3:270m',validate_model_on_init=True,
        temperature=0.8,
        num_predict=256,)
parser = StrOutputParser()

chain = prompt_templete | llm | parser

response = chain.invoke({
    "role" : "Python Developer",
    "topic" :"Python"
})
print(response)