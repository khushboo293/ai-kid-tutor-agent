from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="mistral")

def ask(prompt):
    try:
        return llm.invoke(prompt)
    except Exception:
        return "Let's try another fun question!"