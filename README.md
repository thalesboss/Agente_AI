# Resumidor de PDF Inteligente com Ollama

Este projeto utiliza IA local (Llama3) para resumir PDFs grandes usando a técnica de Map-Reduce.

## Como usar:
1. Instale o Ollama e baixe o modelo: `ollama run llama3:8b`
2. Instale as dependências: `pip install PyMuPDF ollama`
3. Coloque seu PDF na pasta do projeto.
4. Execute o script: `python3 agente_resumidor.py`