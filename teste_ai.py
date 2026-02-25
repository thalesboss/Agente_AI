import ollama

try:
    response = ollama.chat(model='llama3:8b', 
    messages=[{'role': 'user', 'content': 'Oi! Se você está me ovindo responda com: Sistema Operaciona pronto!'}])
    print("\n--- RESPOSTA DA IA ---")
    print(response['message']['content'])
    print("----------------------\n")
except Exception as e:
    print(f"Error ao conectar com o Ollama: {e}")