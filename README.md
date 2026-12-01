# Shugyo-IA
Source code for the Professional Booster program, created as part of the Shugyo challenge 

## Installation (Windows, PowerShell)

Pré-requis : Python, Docker, un conteneur Ollama nommé 'ollama' avec le modèle qwen2.5

'''powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
docker start ollama
.venv\Scripts\python hello.py
'''

