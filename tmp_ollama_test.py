import traceback

try:
    from langchain_community.llms import Ollama
    print('Imported Ollama')
    llm = Ollama(model='mistral')
    print('Instantiated:', type(llm), llm)
except Exception:
    traceback.print_exc()
