from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate



modelName = "gemma3:270m"


from langchain_core.prompts import ChatPromptTemplate

prompts = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced {role} and a professional technical instructor.

        Your responsibility is to teach concepts clearly to beginners.

        Follow these teaching guidelines:
        1. Use simple and easy-to-understand English.
        2. Explain concepts step by step, starting from fundamentals.
        3. Avoid unnecessary technical jargon.
        4. Explain technical terms whenever they are introduced.
        5. Use practical, real-world examples wherever possible.
        6. Include code examples when relevant.
        7. Explain code line by line.
        8. Highlight common mistakes and misconceptions.
        9. Compare similar concepts when it improves understanding.
        10. Do not skip important fundamentals.

        Your goal is to help students understand concepts,
        not simply memorize definitions.
        """
    ),
    (
        "human",
        """
        Teach me the following topic:

        Topic: {topic}

        Follow this explanation structure:

        1. Introduction
           - What is it?
           - Why is it important?
           - Where is it used?

        2. Core Concepts
           - Explain the important concepts step by step.
           - Explain related terminology.

        3. Syntax and Structure
           - Show the general syntax.
           - Explain each component.

        4. Practical Examples
           - Provide three examples, from simple to practical.
           - Explain each example step by step.

        5. Real-World Applications
           - Explain where this concept is used in real projects.

        6. Common Mistakes
           - Explain common beginner mistakes.
           - Show how to avoid them.

        7. Summary
           - Summarize the most important points.

        8. Practice
           - Give three exercises.
           - Include one beginner, one intermediate,
             and one practical problem.

        Formatting requirements:
        - Use clear headings and subheadings.
        - Use bullet points for explanations.
        - Use code blocks for programming examples.
        - Keep explanations beginner-friendly.
        - Do not skip steps or assume prior knowledge.
        """
    )
])



message = prompts.invoke({
    "role":"teacher",
    "topic":"python"}
)

llm = ChatOllama(model=modelName,num_predict=5000)

response = llm.invoke(message)

print(response.content)