
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

modelName = "gemma3:270m"
llm = ChatOllama(
    model=modelName,
    temperature=0.3,
    num_predict=5000
)

messages = [
    SystemMessage(
        content="You are an experienced English teacher. "
                "Explain concepts in simple English with examples."
    ),
    HumanMessage(
        content="Explain all 12 English tenses. "
                "For each tense, provide its structure, usage, "
                "and three examples. Use headings and bullet points."
    )
]

response = llm.invoke(messages)

print(response.content)
