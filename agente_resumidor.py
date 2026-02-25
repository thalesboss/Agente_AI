import fitz
import ollama

# Faz a extração do texto do PDF usando fitz (PyMuPDF)
def extrair_texto_pdf(caminho_pdf):
    doc = fitz.open(caminho_pdf)
    texto = ""
    for pagina in doc:
        texto += pagina.get_text()
    doc.close()
    return texto

# Uma função para fatiar o pdf em partes menores evitando estouro de buffer
def fatiar_texto(texto, tamanho_chunk=2000):
    return [texto[i:i + tamanho_chunk] for i in range(0, len(texto), tamanho_chunk)]

# Função para fazer o resumo fique em português
def gerar_resumo_parcial(chunk):
    prompt = f"""
    Você é um professor de Engenharia de Software. 
    Explique de forma resumida, porém DIDÁTICA E DETALHADA, o conteúdo abaixo.
    Não use apenas palavras-chave; explique os conceitos encontrados.
    RESPOSTA OBRIGATÓRIA EM PORTUGUÊS.

    Conteúdo:
    {chunk}
    """
    response = ollama.chat(model='llama3:8b', messages=[{'role': 'user', 'content': prompt}])
    return response['message']['content']

# Função para juntar todos os resumos parciais em um resumo final unificado
def gerar_resumo_final(resumos_parciais):
    texto_agrupado = "\n".join(resumos_parciais)
    prompt = f"""
    Você recebeu vários resumos parciais de uma aula. 
    Sua tarefa é organizar um RESUMO EXPLICATIVO COMPLETO em Português.
    Mantenha as explicações técnicas e os detalhes importantes de cada parte.
    Estruture por seções (ex: Introdução, Conceitos Chave, Conclusão).

    Resumos parciais:
    {texto_agrupado}
    """
    response = ollama.chat(model='llama3:8b', messages=[{'role': 'user', 'content': prompt}])
    return response['message']['content']

# Código principal
if __name__ == "__main__":
    arquivo = input("Digite o nome do arquivo PDF (com extensão ex: aula.pdf): ")

# Fluxo de leitura, resumo parcial e resumo final 
    try:
        print(f"Iniciando leitura de {arquivo}...")
        texto_todo = extrair_texto_pdf(arquivo)
        
        # Fatiamento
        chunks = fatiar_texto(texto_todo)
        resumos_parciais = []
        print(f"Texto grande detectado ({len(texto_todo)} caracteres). Dividido em {len(chunks)} partes.")

        # Loop de Resumos Parciais (Map)
        for i, chunk in enumerate(chunks):
            print(f"Processando parte {i+1}/{len(chunks)}...")
            resumo = gerar_resumo_parcial(chunk)
            resumos_parciais.append(resumo)

        # Resumo Mestre (Reduce)
        print("Consolidando tudo no resumo final...")
        resumo_completo = gerar_resumo_final(resumos_parciais)

        print("\n=== RESUMO COMPLETO ===\n")
        print(resumo_completo)
        
        # Salvar o resumo completo em um arquivo de texto
        with open("resumo_completo.txt", "w", encoding="utf-8") as f:
            f.write(resumo_completo)

    except FileNotFoundError:
        print(f"Erro: O arquivo '{arquivo}' não foi encontrado na pasta.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")