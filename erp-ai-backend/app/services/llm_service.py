from langchain_community.chat_models import ChatOllama


def get_llm():
    print("Initializing LLM...")
    return ChatOllama(
        model="gemma3:1b",
        temperature=0
    )


