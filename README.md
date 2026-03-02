# Resumidor Inteligente com Ollama (PDF + PowerPoint)

Este projeto utiliza IA local (Llama3) para resumir PDFs e presentations em PowerPoint usando a técnica de Map-Reduce.

## Como usar:
1. Instale o Ollama e baixe o modelo: `ollama run llama3:8b`
2. Instale as dependências: `pip install PyMuPDF ollama python-pptx`
3. Coloque seu PDF ou PowerPoint na pasta do projeto.
4. Execute o script: `python3 agente_resumidor.py`
5. Escolha o tipo de arquivo (1 para PDF ou 2 para PowerPoint)
6. Digite o nome do arquivo com extensão

## Recursos:
- **PDFs**: Extrai todo o texto e cria resumos didáticos
- **PowerPoint**: Processa slides e gera resumos estruturados
- **Resumo Customizado**: Gerado por um "professor de IA" em Português
- **Saída Organizada**: Resumos salvos com estrutura clara