# J.A.R.V.I.S. - Assistente de Estudos

Sistema de perguntas e respostas sobre suas anotações do Obsidian usando RAG com Ollama.

## Requisitos

- Python 3.8+
- Ollama instalado e rodando localmente
- Modelo de embeddings `nomic-embed-text` disponível no Ollama

## Funcionamento

O sistema processa apenas arquivos Markdown (.md) da sua pasta do Obsidian, criando um índice vetorial para realizar buscas semânticas nas suas anotações.

## Configuração

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```
OLLAMA_SERVER_URL=http://localhost:11434
OLLAMA_MODEL=llama3
FOLDER_OBSIDIAN=C:\caminho\para\seu\obsidian
```

- `OLLAMA_SERVER_URL`: URL do servidor Ollama
- `OLLAMA_MODEL`: Modelo de linguagem que será usado para gerar respostas
- `FOLDER_OBSIDIAN`: Caminho completo para a pasta do seu vault do Obsidian

O sistema usa `nomic-embed-text` para gerar os embeddings dos documentos.

## Instalação

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Executando

```bash
streamlit run jarvis.py
```

## Atalho PowerShell

Para facilitar a execução, adicione esta função ao seu perfil do PowerShell:

1. Abra o perfil do PowerShell:
```powershell
notepad $PROFILE
```

2. Adicione a função:
```powershell
function jarvis {
    Write-Host "Ativando ambiente virtual do J.A.R.V.I.S...." -ForegroundColor Cyan
    Set-Location "C:\Users\Lucas\OneDrive\Desktop\Projects\My\J.A.R.V.I.S_Obisidian"
    .\venv\Scripts\Activate.ps1
    Write-Host "Iniciando o J.A.R.V.I.S. no navegador..." -ForegroundColor Cyan
    streamlit run jarvis.py
}
```

3. Ajuste o caminho `Set-Location` para onde está seu projeto

4. Salve e recarregue o perfil:
```powershell
. $PROFILE
```

5. Execute de qualquer lugar no terminal:
```powershell
jarvis
```
