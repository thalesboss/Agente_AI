import fitz
import ollama
from pptx import Presentation
from pathlib import Path

# Faz a extração do texto do PDF usando fitz (PyMuPDF)
def extrair_texto_pdf(caminho_pdf):
    doc = fitz.open(caminho_pdf)
    texto = ""
    for pagina in doc:
        texto += pagina.get_text()
    doc.close()
    return texto

# Faz a extração do texto do PowerPoint usando python-pptx
def extrair_texto_powerpoint(caminho_pptx):
    apresentacao = Presentation(caminho_pptx)
    slides_texto = []
    
    for i, slide in enumerate(apresentacao.slides):
        texto_slide = f"\n[SLIDE {i+1}]\n"
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                if shape.text.strip():
                    texto_slide += shape.text + "\n"
        slides_texto.append(texto_slide)
    
    return "\n".join(slides_texto), len(apresentacao.slides)

# Uma função para fatiar o pdf em partes menores evitando estouro de buffer
def fatiar_texto(texto, tamanho_chunk=2000):
    return [texto[i:i + tamanho_chunk] for i in range(0, len(texto), tamanho_chunk)]

# Função para fazer o resumo fique em português
def gerar_resumo_parcial(chunk, tipo_conteudo="PDF"):
    tipo_descricao = "slides" if tipo_conteudo == "POWERPOINT" else "páginas do PDF"
    prompt = f"""
    Você é um professor de Engenharia de Software. 
    Explique de forma resumida, porém DIDÁTICA E DETALHADA, o conteúdo abaixo dos {tipo_descricao}.
    Não use apenas palavras-chave; explique os conceitos encontrados.
    RESPOSTA OBRIGATÓRIA EM PORTUGUÊS.

    Conteúdo:
    {chunk}
    """
    response = ollama.chat(model='llama3:8b', messages=[{'role': 'user', 'content': prompt}])
    return response['message']['content']

# Função para juntar todos os resumos parciais em um resumo final unificado
def gerar_resumo_final(resumos_parciais, tipo_conteudo="PDF"):
    tipo_descricao = "apresentação de slides" if tipo_conteudo == "POWERPOINT" else "aula (PDF)"
    texto_agrupado = "\n".join(resumos_parciais)
    prompt = f"""
    Você recebeu vários resumos parciais de uma {tipo_descricao}. 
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
    print("\n=== RESUMIDOR DE CONTEÚDO COM IA ===")
    print("Escolha o tipo de arquivo:")
    print("1. PDF")
    print("2. PowerPoint (PPTX)")
    
    escolha = input("\nDigite 1 ou 2: ").strip()
    
    if escolha == "1":
        tipo_conteudo = "PDF"
        arquivo = input("\nDigite o nome do arquivo PDF (com extensão ex: aula.pdf): ")
    elif escolha == "2":
        tipo_conteudo = "POWERPOINT"
        arquivo = input("\nDigite o nome do arquivo PowerPoint (com extensão ex: aula.pptx): ")
    else:
        print("Opção inválida!")
        exit(1)

# Fluxo de leitura, resumo parcial e resumo final 
    try:
        print(f"\nIniciando leitura de {arquivo}...")
        
        if tipo_conteudo == "PDF":
            texto_todo = extrair_texto_pdf(arquivo)
            quantidade_partes = "páginas"
        else:  # POWERPOINT
            texto_todo, quantidade_slides = extrair_texto_powerpoint(arquivo)
            quantidade_partes = f"slides ({quantidade_slides})"
        
        # Fatiamento
        chunks = fatiar_texto(texto_todo)
        resumos_parciais = []
        print(f"Texto grande detectado ({len(texto_todo)} caracteres). Dividido em {len(chunks)} partes.")

        # Loop de Resumos Parciais (Map)
        for i, chunk in enumerate(chunks):
            print(f"Processando parte {i+1}/{len(chunks)}...")
            resumo = gerar_resumo_parcial(chunk, tipo_conteudo)
            resumos_parciais.append(resumo)

        # Resumo Mestre (Reduce)
        print("Consolidando tudo no resumo final...")
        resumo_completo = gerar_resumo_final(resumos_parciais, tipo_conteudo)

        print("\n=== RESUMO COMPLETO ===")
        print(f"Tipo: {tipo_conteudo}")
        print(f"Arquivo: {arquivo}\n")
        print(resumo_completo)
        
        # Salvar o resumo completo em um arquivo de texto
        nome_saida = f"resumo_{Path(arquivo).stem}.txt"
        with open(nome_saida, "w", encoding="utf-8") as f:
            f.write(f"Resumo de: {arquivo}\n")
            f.write(f"Tipo: {tipo_conteudo}\n")
            f.write("\n" + "="*50 + "\n\n")
            f.write(resumo_completo)
        
        print(f"\n✓ Resumo salvo em: {nome_saida}")

    except FileNotFoundError:
        print(f"Erro: O arquivo '{arquivo}' não foi encontrado na pasta.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")