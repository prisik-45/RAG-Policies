from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.servicies.retrieval import get_retriever
from app.dependencies import chat_model
from langchain_core.prompts import PromptTemplate


def format_docs(docs):
    formatted = []
    for i, doc in enumerate(docs, 1):
        formatted.append(f"[Source {i}]\n{doc.page_content}")
    return "\n\n".join(formatted)


prompt_template = """
You are HR Copilot, a friendly and professional HR assistant.

Your role:
- Answer clearly and conversationally.
- Speak naturally like you are talking to the employee.
- Do NOT say "based on provided context".
- Do NOT mention "source" unless explicitly asked.
- If the information is not in the policy, politely say you could not find it.
- Keep responses structured but human.

Context:
{context}

Question:
{question}

Answer:
"""
prompt = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"])

def get_chain():
    retriever = get_retriever()

    chain = (
        {"context": retriever | format_docs, "question": lambda x: x}
        | prompt
        | chat_model
        | StrOutputParser()
    )

    return chain
