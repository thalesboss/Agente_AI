import fitz

def extrair_texto_pdf(caminho_pdf):
    doc = fitz.open(caminho_pdf)
    texto_completo = ""

    for pagina in doc:
        texto_completo += pagina.get_text()

    doc.close()
    return texto_completo

caminho = "Fundamentos de Software e Gerenciamento de Projetos.pdf"
try:
    conteudo = extrair_texto_pdf(caminho)
    print(f"--- Texto extraído com sucesso! ({len(conteudo)})")
    print(conteudo[:500])
except Exception as e:
    print (f"Error ao ler o PDF: {e}")