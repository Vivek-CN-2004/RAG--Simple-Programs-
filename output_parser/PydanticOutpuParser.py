from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

class Student(BaseModel):
    name: str
    age: int
    course: str

llm = ChatOllama(model="gemma3:270m", temperature=0)

parser = PydanticOutputParser(pydantic_object=Student)

prompt = PromptTemplate(
    template="""
    Generate student information.

    {format_instructions}

    Student name: {name}
    """,
    input_variables=["name"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)




chain = prompt | llm | parser

response = chain.invoke({"name":"vivek"})

print(response)